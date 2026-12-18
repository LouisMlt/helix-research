"""Joint inheritance of functional templates and an inherited activity pulse."""
from functools import lru_cache
import numpy as np
from scipy.stats import binom
from .cx012_lineage import matrix, hill, interval, save


@lru_cache(maxsize=24)
def law(p,n,mode="rank"):
    # probability of drawing a daughter with j copies, and drawing one
    # with j copies and large pulse when larger gaps favor the richer sister
    P=matrix(n,p)
    A=np.zeros_like(P)
    for i in range(1,n+1):
        # given j, the other daughter has Bin(2i-j,p/(2-p))
        t=np.arange(2*i+1)
        j=t[:n+1]
        q=p/(2-p)
        # polynomial powering via FFT, one retained copy contributes +1 or -1
        L=4*i+1
        v=np.fft.irfft((1-p+p*np.cos(2*np.pi*np.arange(2*i+1)/L))**(2*i),n=L)
        w=np.maximum(0,v[1:2*i+1])
        if mode=="cov":
            w=w*t[1:]
        elif mode=="all":
            w=w*0
        elif mode!="rank":
            raise ValueError(mode)
        if w.sum():
            r=w.cumsum()
            b=np.searchsorted(r,.5*r[-1])
            frac=(r[b]-.5*r[-1])/w[b]
            g=b+1
        else:
            g,frac=1,1.
        M=2*i-j
        # below: large pulse goes to lower-copy daughter for smaller gaps
        delta=binom.cdf(j-1,M,q)+.5*binom.pmf(j,M,q)
        def below(x):
            return binom.cdf(x-1,M,q)+frac*binom.pmf(x,M,q)
        diff=below(j-g)-(binom.sf(j+g,M,q)+frac*binom.pmf(j+g,M,q))
        A[i,:len(j)]=P[i,:len(j)]*(1-delta+diff)
    A[0,0]=.5
    return P,A


def edge(n,p,m=50,h=6,e=.3,r=.5,mode="rank",strength=1.):
    x=np.arange(n+1);K,A=law(p,n,mode)
    L=hill((1-r)*x+r*x[:,None]*(1-e),m,h)
    H=hill((1-r)*x+r*x[:,None]*(1+e),m,h)
    return [K*(L+H)/2+u*(A-K/2)*(H-L) for u in (strength,-strength,0.)]


def outputs(M,x=60,horizon=24,m=50,h=6):
    v=np.ones(len(M))
    y=[]
    for _ in range(horizon):
        y.append(hill(x,m,h)*v[x])
        v=M@v
    return np.array(y)
