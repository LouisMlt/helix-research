"""Finite sensitivity, establishment and observation calculations."""
from functools import lru_cache
import numpy as np
from scipy.stats import binom
from scipy.optimize import minimize_scalar
from .cx012_lineage import matrix, hill, interval, envelope, save
from .cx012_exchange import pairs, noise, exchange, blocks
from .cx012_pulse import edge, outputs


def bound(p,n,x=60):
    # Uniform random lineage, cost of omitting any ancestor above n.
    P=matrix(n,p)
    cross=binom.sf(n,2*np.arange(n+1),p/2)
    v=0.*cross
    out=[]
    for t in range(1,25):
        out.append(1.9**t*v[x])
        v=P@v+cross
    return np.array(out)


def delay_upper(p,t,m=50,x=60,h=6,k=1):
    a=np.ones((t+1,t))
    for j in range(1,t+1):
        a[j,-j:]-=1/j

    def worst(s):
        v=0.
        for i in a.T[::-1]:
            v=i*s*k+2*np.logaddexp(np.log1p(-p/2),np.log(p/2)+v)
        intercept=(t-1)*np.log(envelope(m,1,s,h))+np.log(hill(x*k,m,h))
        return np.max(intercept+x*(v+(t-a.sum(1)-1)*s*k))

    fit=minimize_scalar(worst,bounds=(.00001,.05/k),method="bounded")
    return fit.x,np.exp(fit.fun)


def carry():
    rows=[]
    for p in [.89,.9,.91,.95]:
        for k in (1,2,4):
            n=int(150/k)
            x=60//k
            for h in (3,6,12):
                w=max(np.roots([(h+1)*1.9,2,-(h-1)*.1]))
                j=int(np.ceil(50*w**(1/h)/k))
                A=matrix(n,p)*hill(k*np.arange(n+1)[:,None],50,h)
                rho=interval(A,j)[0]
                for t in (12,16,24):
                    s,upper=delay_upper(p,t,x=x,h=h,k=k)
                    lo=hill(60,50,h)/1.9*np.linalg.matrix_power(A[j:,j:],t)[x-j].sum()
                    rows.append(dict(p=p,cargo=k,h=h,T=t,band=j,rate_lower=rho,
                                     lower=lo,slope=s,upper=min(1.9**t,upper)))
    save("carry",rows)


def grouping(n=150,p=.915,r=.75,limit=.24,center=1.,f=1.,scheme="opposite"):
    """Generate intact daughter pairs including all unmodified residual mass."""
    ii,z,a,b,w=pairs(n,p,scheme)
    c=center*(a-b)*(1-r)/2
    d=limit*r*ii-abs(c)
    low=1.02*abs(c)
    keep=d>low
    ii,z,a,b,w,c,d,low=[t[keep] for t in (ii,z,a,b,w,c,d,low)]
    w*=f
    # Residual follows the ordinary multinomial with equal provisioning.
    grids=np.indices((n+1,2*n+1))
    v=binom.pmf(grids[1],grids[0]*2,p)
    N,J=np.triu_indices(2*n+1)
    N,J=J,N
    mid=J>=N/2
    N,J=N[mid],J[mid]
    probs=binom.pmf(J,N,.5)*np.where(J*2==N,1,2)
    i,j=np.column_stack([np.where(v[k:k+16,N]*probs>1e-21)+np.array([[k],[0]])
                         for k in range(0,n+1,16)])
    base=v[i,N[j]]*probs[j]
    L=2*n+1
    key=(i*L+J[j])*L+N[j]-J[j]
    additions=[]
    for gap in (a,b):
        additions.append(((ii*L+z+gap)*L+z-gap).astype(int))
    u=np.r_[key,*additions]
    ind,idx=np.unique(u,return_inverse=True)
    wt=np.bincount(idx,np.r_[base,-w,-w])
    assert wt.min()>-1e-12
    good=wt>1.e-16
    ind,wt=ind[good],wt[good]
    i,l,j=ind//(L*L),ind%L,ind//L%L
    # Each row has a pair of opposed pulses and two possible widths.
    zero=wt*0
    return [np.r_[x,y,t] for x,y,t in zip((i,j,l,wt,zero,zero,zero),
            (ii,z-a,z+a,w,c,d,low),(ii,z+b,z-b,w,c,low,d))]


def family(n=150,p=.915,r=.75,limit=.24,m=50,h=12,x=60):
    i,j,l,P,c,d,e=grouping(n,p,r,limit)
    i,j,l=[t.astype(int) for t in (i,j,l)]
    assert np.max(abs(np.bincount(i,P)-1))<2e-12
    rows=[]
    for label,width in zip(("small","large"),(d,e)):
        H=r*i+(1-r)*j+c
        L=r*i+(1-r)*l-c
        hp,hm,lp,lm=[hill(t,m,h)/2 for t in (H+width,H-width,L+width,L-width)]
        left=P*(hp+hm)/2
        right=P*(lp+lm)/2
        joint=P*(hp*lm+hm*lp)/2
        u=np.zeros(2*n+1)
        u[:n+1]=1.
        y=u.copy()
        for t in range(1,25):
            rows.append(dict(placement=label,T=t,any_active=u[x]*hill(x,m,h)/2,
                             mean=y[x]*hill(x,m,h),cap=n))
            u[:n+1]=np.bincount(i,left*u[j]+right*u[l]-joint*u[j]*u[l])
            y[:n+1]=np.bincount(i,left*y[j]+right*y[l])
    return rows


def marker(n=150,p=.915,x=60,r=.75,limit=.24):
    i,j,l,P,c,d,e=grouping(n,p,r,limit)
    out=[]
    use=i==x
    j,l,P,c,d,e=[t[use] for t in [j,l,P,c,d,e]]
    g=(j-l)/(2*x)**.5
    for name,q in zip(("small","large"),(d,e)):
        G=np.r_[g,g]
        A=np.r_[c+q,c-q]/(r*x)
        W=np.r_[P,P]/2
        Y=A*A
        S=(G**2-W@G**2)*(Y-W@Y)
        V=W@S
        se=np.sqrt(W@(S-V)**2)
        out.append(dict(placement=name,cv=np.sqrt(W@Y),signed=W@(G*A),
                        cov2=V,sd=se,n=300,half95=1.96*se/np.sqrt(300)))
    return out


def study():
    opts=dict(n=150,p=.915,h=12,r=.75,limit=.24,center=1.,f=1.,scheme="opposite",m=50)
    experiments=[("example",{})]
    for key,vals in dict(p=[.90,.905,.91,.912,.913,.914,.916,.917,.918,.92,.925,.93,.95,1.],
                         h=[3,6,9,16],r=[.25,.5,.65,.85,.9,1.],limit=[.01,.10,.18,.3],
                         f=[.15,.5],center=[0.,.5,1.2],scheme=["parallel"],m=[45,48,52,55],
                         n=[100,180,210]).items():
        experiments.extend((key,{key:v}) for v in vals)
    experiments.extend([("wide",dict(r=.5,limit=.4)),("shallow",dict(r=.5,limit=.4,h=6)),
                        ("reference",dict(n=300,p=1.))])
    data=[]
    for test,kw in experiments:
        g=opts|kw
        K,freq,rms=noise(**g)
        err=bound(g['p'],g['n'])
        for name,M in zip(("small","large","shuffle","equal"),K):
            lo,hi,_=interval(M,1)
            y=outputs(M,60,24,g['m'],g['h'])
            data.append(dict(test=test,placement=name,**g,cv=rms[60] if name!="equal" else 0,incidence=freq[60] if name!="equal" else 0,
                             lower=lo,upper=hi,omitted12=err[11],omitted24=err[-1],
                             **{"Y"+str(t):val for t,val in enumerate(y,1)}))
    save("sensitivity",data)
    rows=[]
    for p,n in [(.915,180),(1.,300)]:
        K=noise(**(opts|dict(p=p,n=n)))[0]
        for frac in [0,.01,.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,.95,1]:
            M=frac*K[0]+(1-frac)*K[1]
            y=outputs(M,60,24,50,12)
            rows.append(dict(p=p,small_weight=frac,rate=interval(M,1)[0],Y12=y[11],Y24=y[23],
                             fixed12=frac*outputs(K[0],60,24,50,12)[11]+
                             (1-frac)*outputs(K[1],60,24,50,12)[11]))
    save("mixtures",rows)
    save("marker",marker())
    save("families",family())


def earlier():
    rows=[]
    for p in [.915,.92,.922,1]:
        for mode in ["rank","cov","all","signed","parallel"]:
            if mode in ["signed","parallel"]:
                Ms=exchange(150,p,scheme="opposite" if mode=="signed" else mode)[0]
            else:
                Ms=edge(150,p,mode=mode)
            for label,M in zip(["first","second","average"],Ms):
                y=outputs(M)
                rows.append(dict(p=p,model=mode,case=label,Y2=y[1],Y12=y[11],Y24=y[23],
                                 rate=interval(M,1)[0]))
    save("preliminary",rows)


if __name__=="__main__":
    carry()
    earlier()
    study()
