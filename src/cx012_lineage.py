"""Lineage change of measure and finite certificates. Units, not DNA mass."""
import numpy as np
from scipy.stats import binom
from scipy.special import expit
from scipy.optimize import minimize_scalar
from .cx012_forecast import save


def tilt(p,r=0.):
    # Replicas each retained with probability p. Conditional on retaining both,
    # their sister-destination signs have correlation r.
    b=p*p*(1+r)/4
    a=b+1-p
    return .5*np.log(a/b),-np.log(1-(np.sqrt(a)-np.sqrt(b))**2)


def matrix(n,p,r=0.):
    if not r:
        return binom.pmf(np.arange(n+1),2*np.arange(n+1)[:,None],p/2)
    b=p*p*(1+r)/4
    a=b+1-p
    y=np.zeros((n+1,n+1))
    y[0,0]=1.
    for j in range(1,n+1):
        y[j]=np.convolve(y[j-1],[a,1-a-b,b])[:n+1]
    return y


def double(x):
    return 2*np.ones_like(x,dtype=float)


def interval(K,floor):
    # Positive witness from power method. The quoted limits are verified by
    # row-wise inequalities, not optimizer success or asymptotic convergence.
    a=K[floor:,floor:]
    x=np.ones(len(a))
    for j in range(20000):
        y=a@x
        if not np.all(y>0):
            raise ArithmeticError("nonpositive")
        d=y/x
        if d.max()-d.min()<1e-10:
            return d.min(),d.max(),j+1
        x=y/y.max()
    raise ArithmeticError("unresolved")


def survival(cap,p,k,m,g=1.,horizon=12):
    # For r=0, 2x trials, multinomial left/right/lost. Average over total retained
    # first, using a convolution to keep sister dependence. States above cap count
    # as failed in this lower process. Below-threshold daughters also fail.
    dist=binom.pmf(np.arange(2*cap+1),2*np.arange(cap+1)[:,None],p)
    q=np.zeros(2*cap+1)
    q[int(np.ceil(m/k)):cap+1]=1.
    splits=[binom.pmf(np.arange(i+1),i,.5) for i in range(len(q))]
    for _ in range(horizon):
        z=[]
        for i,b in enumerate(splits):
            v=q[:i+1]
            z.append(b@(v+v[::-1]-v*v[::-1]))
        q[:cap+1]=g*(dist@z)
        q[:int(np.ceil(m/k))]=0
    return q[:cap+1]


def hard():
    rows=[]
    for p in [.9,.95]:
        for m in [25,50,100,150,200]:
            for k in [1,2,4]:
                floor=int(np.ceil(m/k))
                cap=int(2*floor)
                u,c=tilt(p)
                K=matrix(cap,p)*2
                lo,hi,it=interval(K,floor)
                rows.append(dict(p=p,m=m,cargo=k,units=floor,cap=cap,unlimited_upper=2*np.exp(-c*floor),
                                 lower=lo,cap_upper=hi,iterations=it))
    save("barrier",rows)


def hill(x,m,h=6,low=.1,high=1.9):
    return low+(high-low)*expit(h*np.log(np.maximum(x,1e-40)/m))


def envelope(m,k,c,h=6,low=.1,high=1.9):
    # For z>0 the sign of B'(z)/B(z)-c/k has at most two changes.
    # Single peak of the log derivative, solve for it by polynomial identity.
    from scipy.optimize import brentq
    a=high
    w=max(np.roots([(h+1)*a,low+a,-(h-1)*low]))
    peak=m*w**(1/h)
    def der(z):
        d=(z/m)**h
        return (high-low)*h*d/(z*(1+d)*(low+high*d))-c/k
    if der(peak)<=0:
        return low
    z=brentq(der,peak,h*k/c+m)
    return max(low,hill(z,m,h,low,high)*np.exp(-c*z/k))


def soft():
    rows=[]
    for p in [.89,.90,.91,.95]:
        for m in [25,50,100,150,200]:
            for k in [1,2,4]:
                cap=int(3*m/k)
                x=np.arange(cap+1)
                K=matrix(cap,p)
                for h in [3,6,12]:
                    u,c=tilt(p)
                    upper=envelope(m,k,c,h)
                    v=hill(x*k,m,h)
                    direct=interval(K*v[:,None],1)[0]
                    candidates=[]
                    for frac in [1.,1.15,1.30,1.45,1.6,1.8,2]:
                        j=int(np.ceil(m*frac/k))
                        candidates.append((interval(K,j)[0]*v[j],j))
                    lower,j=max(candidates)
                    rows.append(dict(p=p,m=m,h=h,cargo=k,upper=upper,direct=direct,
                                     lower=lower,floor=j,cap=cap))
    save("soft",rows)


if __name__=="__main__":
    hard()
    soft()
