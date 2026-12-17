"""Independent positive cone calculation and empirical technical stress test."""
from datetime import datetime
from itertools import combinations
import numpy as np
import xlrd
from scipy.optimize import linprog
from .cx010_reader import series, at, STOP
from .cx010_profiles import interval
from .cx010_stress import necessary
from .cx011_data import check,table,Cache


def cube(c,p,width=6,shift=0,alt=False):
    a={}
    h=STOP[p]+shift
    for m,t,x in series(c,p,h+24*21,alt):
        k=m["col"]
        a.setdefault(k,{})[m["well"][0]]=[at(t,x,h+24*d,width) for d in range(22)]
    z=np.array([[a[k][r] for r in "BCDEFG"] for k in sorted(a)])
    check(np.all(z>0),"nonpositive or missing")
    return z


def solve(x,y):
    a=x/y[:,None]
    u=np.c_[np.vstack([a,-a]),-np.ones(2*len(y))]
    opt=linprog([0,0,1],u,np.repeat([1,-1],len(y)))
    check(opt.success and opt.fun<1,"positive cone")
    d=opt.fun
    eps=np.log2((1+d)/(1-d))/4
    gap=np.log2(a@opt.x[:2]/np.sqrt(1-d*d))
    check(np.allclose(np.max(abs(gap)),2*eps),"witness")
    return eps,gap


def audit(c):
    w=xlrd.open_workbook(file_contents=c.get("GH1830"))
    b=w.sheet_by_index(1)
    start=xlrd.xldate_as_datetime(b.cell_value(29,0),w.datemode)
    end=datetime(2018,12,19,13,40)
    check(start==datetime(2018,12,16,18,45) and (end-start).total_seconds()/3600==STOP[1830],"clock")
    for row,text in [(1,"Green Object Count (1/Well)"),(5,"1:40 PM 12/19/18"),(9,"1:45 PM 12/18/18"),
                     (17,"11/6/18"),(19,"11/13/18"),(21,"11/20/18"),(20,"69.0")]:
        check(text in str(b.row_values(row)),"notes")
    for j,title in enumerate(w.sheet_by_name("Raw Data").row_values(0)[1:61]):
        col,row=divmod(j,6)
        name="4/4 4/3 3/4 4/2 3/3 3/2 2/3 2/2 UT 2/1".split()[col]
        check(title.startswith(name+" ") and title.endswith("("+ "BCDEFG"[row]+str(col+2)+")"),"map")
    out=[]
    daily=[]
    for rule,width,shift,alt in [("raw",6,0,False),("3h",3,0,False),("12h",12,0,False),
                                 ("69h",6,69-STOP[1830],False),("export",6,0,True)]:
        z=cube(c,1830,width,shift,alt)
        for omit in ("-BCDEFG" if rule=="raw" else "-"):
            a=z[:,[r!=omit for r in "BCDEFG"]].mean(axis=1)
            for m,f,s in [(5,7,9),(7,5,9),(9,7,5)]:
                x,y=a[[f-2,s-2]].T,a[m-2]
                eps,gap=solve(x,y)
                lo,hi=interval(x,y,.10)
                F,S=(x/x[0]).T
                M=y/y[0]
                wt=(M[-1]-S[-1])/(F[-1]-S[-1])
                fit=wt*F+(1-wt)*S
                active=",".join(str(i)+("+" if gap[i]>0 else "-")
                                for i in np.flatnonzero(np.isclose(abs(gap),2*eps)))
                out.append(dict(rule=rule,omit=omit,middle=m,epsilon=eps,active=active,
                                low=lo,high=hi,coordinate=wt,day11=M[11],fit11=fit[11],day21=M[21]))
                if m==5 and rule=="raw" and omit=="-":
                    check(abs(eps-necessary(x,y))<1e-7,"independent cone")
                    for i in range(len(y)):
                        daily.append(dict(day=i,F=F[i],M=M[i],S=S[i],pred=fit[i],middle_log_shift=gap[i]/2,
                                          references_log_shift=-gap[i]/2))
    table("compatibility",out)
    table("witness",daily)


def noise(c):
    pools=[]
    diag=[]
    for p in (1820,1831):
        a=cube(c,p)
        pools.append(a/a.mean(axis=1,keepdims=True))
        raw=[]
        for m,t,x in series(c,p,STOP[p]+24*21):
            y=np.log2(x[t>=STOP[p]])
            raw.extend(np.diff(y,n=2)/np.sqrt(6))
        for d in [0,1,7,11,21]:
            err=np.log2(a[:,:,d]).std(axis=1,ddof=1)
            diag.append(dict(plate=p,arms=len(a),day=d,median_column_sd=np.median(err),
                             min_sd=min(err),max_sd=max(err),
                             roughness=np.nanmedian(np.abs(raw))/.67449))
    table("noise",diag)
    return np.concatenate(pools)


def scan(a):
    # Re-order each sample on day 21. Evaluate a chosen trio, then all possible trios.
    def statistics(v):
        s,m,f=v
        dif=f-s
        ep=np.divide(m[...,-1]-s[...,-1],dif[...,-1],out=np.full(m.shape[:-1],.5),
                     where=abs(dif[...,-1])>1e-12)
        ls=((m-s)*dif).sum(-1)/np.maximum(1e-15,(dif*dif).sum(-1))
        z=[]
        for w in [ep,ls]:
            pred=s+dif*w.clip(0,1)[...,None]
            z.append(np.abs(np.log2(m[...,1:]/pred[...,1:])))
        return np.stack(z)
    sel=statistics(a[:,[0,1,9]].transpose(1,0,2))
    fixed=sel[0,:,10]
    day=sel[0].max(axis=-1)
    model=sel.max(axis=(0,2))
    order=np.take_along_axis(a,np.argsort(a[:,:,-1])[:,:,None],axis=1)
    u=statistics(order[:,np.array(list(combinations(range(10),3)))].transpose(2,0,1,3))
    return np.array([fixed,day,model,u[0].max(axis=(1,2)),u.max(axis=(0,2,3))]).T


def resample(pool,rng,n,arms=10):
    # Whole time vectors, never independent visits. Six wells from one prior condition.
    k=rng.integers(len(pool),size=(n,arms,1))
    v=rng.integers(6,size=(n,arms,6))
    return pool[k,v].mean(axis=2)


def selection(c,pool):
    rng=np.random.default_rng(763)
    d=np.arange(22)/21
    s=.30+.70*np.exp(-6*d)
    f=s+2*d**5
    y=s+(f-s)*np.array([0,.16,.24,.31,.43,.52,.65,.76,.9,1])[:,None]
    z=cube(c,1830).mean(axis=1)[[7,3,0,1,2,4,6,8,9,5]]
    obs=scan((z/z[:,:1])[None])[0]
    def run(drop):
        v=[]
        for _ in range(25):
            a=resample(pool,rng,100)*y
            a[:,1,11]*=1-drop
            v.append(scan(a/a[:,:,:1]))
        return np.concatenate(v)
    train=run(0)
    cutoff=np.quantile(train,.95,axis=0,method="higher")
    out=[]
    for drop in (0,.14,.35):
        q=run(drop)
        for j,k in enumerate(["fixed","days","days_models","days_triples","days_triples_models"]):
            out.append(dict(test=k,drop=drop,n=len(q),observed=obs[j],cutoff=cutoff[j],
                            exceed_fixed_observed=np.mean(q[:,j]>=obs[0]),
                            reject_naive=np.mean(q[:,j]>cutoff[0]),reject=np.mean(q[:,j]>cutoff[j])))
    table("scan",out)


def plate(c):
    audit(c)
    selection(c,noise(c))


if __name__=="__main__":
    import sys
    plate(Cache(sys.argv[1]))
