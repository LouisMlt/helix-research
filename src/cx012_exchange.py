"""Conserved activity exchange. Pair mass conditional on retained total."""
from functools import lru_cache
import numpy as np
from scipy.stats import binom
from .cx012_lineage import matrix, hill, interval, save
from .cx012_pulse import outputs


@lru_cache(maxsize=32)
def blocks(n,scheme="opposite"):
    """Couple lower and upper quantiles in the nonzero sister half-gap."""
    rows=[]
    for N in range(1,2*n+1):
        gap=np.arange(N%2 or 2,N+1,2)/2
        w=2*binom.pmf(gap+N/2,N,.5)
        cum=w.cumsum()
        half=cum[-1]/2
        t=cum if scheme=="parallel" else 2*half-cum
        t=t-half if scheme=="parallel" else t
        edges=np.unique(np.clip(np.r_[0,cum,t,half],0,half))
        for l,h in zip(edges,edges[1:]):
            if h-l<1e-16:
                continue
            u=(h+l)/2
            a=gap[np.searchsorted(cum,u)]
            b=gap[min(len(gap)-1,np.searchsorted(cum,half+u if scheme=="parallel" else 2*half-u))]
            if a<b:
                rows.append([N,a,b,h-l])
    return np.array(rows).T


@lru_cache(maxsize=4)
def pairs(n,p,scheme="opposite"):
    N,a,b,w=blocks(n,scheme)
    v=binom.pmf(np.arange(2*n+1),2*np.arange(n+1)[:,None],p)
    i,j=np.column_stack([np.where(v[k:k+25,N.astype(int)]*w>1.e-19)+np.array([[k],[0]])
                         for k in range(0,n+1,25)])
    return i,N[j]/2,a[j],b[j],w[j]*v[i,N[j].astype(int)]


def exchange(n,p,m=50,h=6,r=.5,limit=.35,f=1.,scheme="opposite",subset=0):
    x=np.arange(n+1)
    K=matrix(n,p)
    base=K*hill(r*x[:,None]+(1-r)*x,m,h)
    i,z,a,b,w=pairs(n,p,scheme)
    ok=((1-r)*b<=limit*r*i)&(a>=subset*np.sqrt(z/2))
    i,z,a,b,w=[t[ok] for t in (i,z,a,b,w)]
    w=w*f
    freq=np.bincount(i,2*w,minlength=n+1)
    rms=np.sqrt(np.bincount(i,w*(a*a+b*b)*((1-r)/(r*i))**2,minlength=n+1))
    out=[]
    for mode in [1,-1]:
        M=base.copy()
        for gap,pulse in [(a,mode*b),(b,-mode*a)]:
            for sign in (-1,1):
                j=(z+sign*gap).astype(int)
                val=r*i+(1-r)*j
                change=hill(val+(1-r)*sign*pulse,m,h)-hill(val,m,h)
                M+=np.bincount(i*(n+1)+j,np.where(j>n,0,.5*w*change),
                               minlength=(n+1)**2)[:(n+1)**2].reshape(M.shape)
        out.append(M)
    return out+[.5*(out[0]+out[1]),base],freq,rms


def noise(n,p,m=50,h=6,r=.5,limit=.40,f=1.,scheme="opposite",align=-1,
          shift=.02,center=1.):
    # exchange large and small spread, centered at -(a+b)/2 in signed coordinates
    x=np.arange(n+1)
    K=matrix(n,p)
    base=K*hill(r*x[:,None]+(1-r)*x,m,h)
    i,z,a,b,w=pairs(n,p,scheme)
    a=align*a
    c=-center*(a+b)*(1-r)/2
    d=limit*r*i-abs(c)
    low=abs(c)*(1+shift) if shift>0 else np.zeros_like(c)
    ok=d>low
    i,z,a,b,w,c,d,low=[t[ok] for t in (i,z,a,b,w,c,d,low)]
    w=w*f
    freq=np.bincount(i,2*w,minlength=n+1)
    rms=np.sqrt(np.bincount(i,w*(2*c*c+d*d+low*low)*(1/(r*i))**2,minlength=n+1))
    out=[]
    for mode in [1,-1]:
        M=base.copy()
        for gap,spread in [(a,d if mode==1 else low),(b,low if mode==1 else d)]:
            for sign in (-1,1):
                j=(z+sign*gap).astype(int)
                val=r*i+(1-r)*j
                v=val+sign*c
                change=(hill(v+spread,m,h)+hill(v-spread,m,h))/2-hill(val,m,h)
                M+=np.bincount(i*(n+1)+j,np.where(j>n,0,.5*w*change),
                               minlength=(n+1)**2)[:(n+1)**2].reshape(M.shape)
        out.append(M)
    return out+[.5*(out[0]+out[1]),base],freq,rms
