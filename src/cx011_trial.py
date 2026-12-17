"""Prospective singleton witness. Exact within-template distribution, simulated cohorts."""
import numpy as np
from scipy.stats import t, nct
from .cx011_data import check,table,Cache
from .cx011_bound import BLOCK,records,audit_mask
from .cx011_loss import pool
from .cx011_siblings import gather
from .cx011_margin import fiber


def singles(v):
    return sum(i==1 for i in v)


def limits(n):
    return (int(n==1), n if n<=4 else 3)


def minimal_reads(c):
    rows=gather(c)
    out=[]
    for block in sorted(set(k[:-1] for k in rows if k[0]!="cord")):
        w=[v for k,v in sorted(rows.items()) if k[:-1]==block]
        for rule in ["count","pooled","by_gen","old_review"]:
            steps=[]
            for g,codes,_,buy in w:
                if rule=="pooled" and g:
                    g=(tuple(map(sum,zip(*g))),)
                z=[singles(u) for u in fiber(g)]
                l,h=limits(sum(codes)) if rule=="count" else (min(z),max(z))
                u=singles(codes)
                check(l<=u<=h,"singleton envelope")
                steps.append([l,h,u,int(buy)])
            a,b,tgt,old=np.array(steps).T
            for tol in (0,.025,.10):
                take=old>0 if rule=="old_review" else audit_mask(a,b,int(len(w)*tol))
                out.append(dict(zip(BLOCK,block),method=rule,wells=len(w),width_goal=tol,
                              reads=sum(take),mean=tgt.mean(),
                              low=np.where(take,tgt,a).mean(),high=np.where(take,tgt,b).mean()))
                if rule=="old_review":
                    break
    table("singleton_reads",out)


def spectrum(v,scenario,q):
    # Probabilities of 0..4 singleton codes after thinning, jointly with blank wells.
    if scenario=="cell":
        p=v*q*(1-q)**np.maximum(0,v-1)
        empty=(1-q)**v
    else:
        f=(v==1).sum()/v.sum()
        keep=np.where(v==1,1,(q-f)/(1-f)) if scenario=="selective" else q
        p=(v==1)*keep
        empty=np.where(v>0,1-keep,1.)
    a=np.mean([np.convolve(np.convolve([1-x,x],[1-y,y]),np.convolve([1-z,z],[1-w,w]))
               for x,y,z,w in p],axis=0)
    return a,np.prod(empty,axis=1).mean()


def design(c):
    d=records(c,True)
    cases=[np.sort(pool(a,"PBS",False)[1],axis=1)[:,-4:] for _,a in d[(d.source=="OCI")&(d.arm=="PBS")].groupby("experiment")]
    rng=np.random.default_rng(81549)
    rows=[]
    for scenario,q,omit in [("null",1,False),("selective",.65,False),("selective",.65,True),
                            ("whole",.65,False),("cell",.5,False),("cell",.65,False),
                            ("cell",.8,False),("cell",.65,True)]:
        def pmf(a,k,r):
            v,b=spectrum(a,k,r)
            if omit:
                v[0]-=b
                v/=1-b
            return v
        p=np.array([[pmf(a,"null",1),pmf(a,scenario,q)] for a in cases])
        val=p@np.arange(5)
        effect=(val[:,1]-val[:,0]).mean()
        for wells in (32,96):
            # One randomly selected control profile per paired independent preparation.
            prep=rng.integers(4,size=(2500,49))
            samp=np.empty_like(prep,dtype=float)
            for i,a in enumerate(p):
                m=(prep==i).sum()
                x,y=[rng.multinomial(wells,u,size=m)@np.arange(5)/wells for u in a]
                samp[prep==i]=y-x
            for n in (6,12,24,48):
                z=samp[:,:n]
                avg=z.mean(axis=1)
                sd=z.std(axis=1,ddof=1)
                half=t.ppf(.975,n-1)*sd/np.sqrt(n)
                pos=avg>half
                neg=avg< -half
                rows.append(dict(scenario=scenario,retained=q,drop_blank=int(omit),pairs=n,
                    wells_per_arm=wells,draws=len(z),effect=effect,between=samp.std(),
                    mean_width=2*half.mean(),coverage=np.mean(abs(avg-effect)<=half),
                    positive=pos.mean(),above_037=np.mean(avg-half>.037),negative=neg.mean(),unresolved=np.mean(~(pos|neg)),
                    new_coverage=np.mean(abs(samp[:,-1]-avg)<=half*np.sqrt(n+1)),
                    new_width=2*half.mean()*np.sqrt(n+1)))
    table("trial",rows)
    rows=[]
    for delta in [.05,.10,.103,.14,.20]:
        for sd in [.10,.15,.20,.25,.30]:
            n=2
            while True:
                power=nct.sf(t.ppf(.975,n-1),n-1,np.sqrt(n)*delta/sd)
                if power>=.80:
                    break
                n+=1
            rows.append(dict(delta=delta,sd=sd,required_pairs=n,power=power))
    table("sizing",rows)


def trial(c):
    minimal_reads(c)
    design(c)


if __name__=="__main__":
    import sys
    trial(Cache(sys.argv[1]))
