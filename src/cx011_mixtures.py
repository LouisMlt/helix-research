"""Independent reimplementation of the PhenoPop two-component mean and Gaussian objective."""
from io import BytesIO
import numpy as np
from scipy.io import loadmat
from scipy.optimize import minimize
from scipy.special import expit
from .cx011_data import Cache, check, table

DOSES=np.array([0,.03125,.0625,.125,.25,.375,.5,1.25,2.5,3.75,5.])
TRAIN=np.arange(len(DOSES))!=7
RECIPES={"BF_11":.5,"BF_12":1/3,"BF_21":2/3,"BF_41":.8}
T=np.arange(3,40,3)


def growth(x,conc):
    alpha,b,le,h=x
    l=np.log(np.maximum(conc,1e-50))-le
    z=expit(h*l)
    z[conc==0]=0
    f=1-(1-b)*z
    vals=np.exp((alpha/100+np.log(f))[:,None]*T)
    w=(1-b)*z*(1-z)/f
    der=np.stack([np.full_like(f,.01),z/f,h*w,-l*w])
    return vals,der[:,:,None]*vals*T


def response(x,conc):
    y1,g1=growth(x[:4],conc)
    y2,g2=growth(x[4:8],conc)
    p=x[8]
    return p*y1+(1-p)*y2,np.concatenate([p*g1,(1-p)*g2,(y1-y2)[None]])


def objective(d):
    # Sufficient statistics of sum of squared residuals in original count units.
    x0,t=d[:,:,:1],d[:,:,1:]
    a=np.nansum(x0**2*np.isfinite(t),axis=0)
    b=np.nansum(x0*t,axis=0)
    c=np.nansum(t**2*np.isfinite(x0),axis=0)
    # Authors' thresholds are passed as numbers, not sorted indices.
    group=(DOSES[TRAIN,None]<=6)&(T>=14)
    def score(x):
        y,grad=response(x,DOSES[TRAIN])
        s=a*y*y-2*b*y+c
        v=0
        g=np.zeros(len(x))
        for use in [group,~group]:
            n=d.shape[0]*use.sum()
            sigma2=np.clip(s[use].sum()/n,1e-10,2500**2)
            v+=.5*(s[use].sum()/sigma2+n*np.log(sigma2))
            g+=np.sum(grad[:,use]*(a*y-b)[use],axis=1)/sigma2
        return v,g
    return score


def hill(d,rng):
    score=objective(d)
    fits=[]
    bounds=[(0,10),(1e-7,1),(-13.81551,np.log(50)),(.001,20)]*2+[(0,.5)]
    # Require replicated optimum from dispersed starts, otherwise retain and flag.
    for j in range(1000):
        x=np.r_[np.array([[rng.uniform(1,7),rng.uniform(.65,1),rng.uniform(-4,1),
                          rng.uniform(.5,4)] for _ in range(2)]).ravel(),rng.uniform(.05,.5)]
        res=minimize(score,x,jac=True,bounds=bounds,method="L-BFGS-B",
                     options=dict(ftol=1e-12,gtol=1e-6,maxiter=1800,maxls=50))
        fits.append(res)
        best=min(fits,key=lambda a:a.fun)
        near=[f for f in fits if f.success and f.fun-best.fun<.02]
        if len(near)>=4 and j>=19 and np.ptp([response(f.x,DOSES)[0][7,-1] for f in near])<.01:
            break
    x=best.x
    s1,s2=[growth(z,DOSES)[0] for z in [x[:4],x[4:8]]]
    p=x[8] if s1[-1,-1]/s1[0,-1]<s2[-1,-1]/s2[0,-1] else 1-x[8]
    return response(x,DOSES)[0][7,-1],p,dict(starts=j+1,near=len(near),
          converged=sum(f.success for f in fits),loss=best.fun,success=best.success,
          **{"par"+str(i):u for i,u in enumerate(x)})


def bootstrap(x,rng):
    b=[]
    for z in x.transpose(1,0,2):
        v=z[np.isfinite(z[:,0]+z[:,-1])][:,[0,-1]]
        a=rng.multinomial(len(v),np.full(len(v),1/len(v)),size=2000)
        pairs=np.vstack([v.sum(0),a@v])
        b.append(pairs[:,1]/pairs[:,0])
    return np.stack(b,axis=1)


def forecast(c):
    mono,mix=[loadmat(BytesIO(c.get(k))) for k in ["bfm","bfmix"]]
    rng=np.random.default_rng(129)
    opt=np.random.default_rng(128)
    s,r=[bootstrap(mono[k+"_500_BF"],rng) for k in ["SENSITIVE","RESISTANT"]]
    rows,diag=[],[]
    for k,target in RECIPES.items():
        d=mix[k][:,TRAIN,:]
        y=bootstrap(d,rng)
        delta=(s-r)[:,TRAIN]
        contrast=s[:,7]-r[:,7]
        p=np.clip(((y-r[:,TRAIN])*delta).sum(1)/(delta**2).sum(1),0,1)
        m=np.stack([s[:,TRAIN],r[:,TRAIN]],axis=2)
        beta=(np.linalg.pinv(m)@y[:,:,None])[:,:,0]
        vals=dict(recipe=r[:,7]+target*contrast,mean=(s[:,7]+r[:,7])/2,
                  nearest=y[:,6],projection=r[:,7]+p*contrast,
                  regression=beta[:,0]*s[:,7]+beta[:,1]*r[:,7])
        h,ph,info=hill(d,opt)
        diag.append(dict(group=k,recipe=target,projection=p[0],hill=ph,sensitive=s[0,7],
                         resistant=r[0,7],**info))
        for method,b in vals.items():
            rows.append(dict(group=k,model=method,pred=b[0],
                        low=np.quantile(b[1:],.025),high=np.quantile(b[1:],.975)))
        rows.append(dict(group=k,model="hill",pred=h,low=None,high=None))
    table("mixture_fit",diag)
    table("mixture_predictions",rows)


if __name__=="__main__":
    import sys
    forecast(Cache(sys.argv[1]))
