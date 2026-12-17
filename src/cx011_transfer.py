"""A matched calibration laboratory, not fitted to the HCT116 movie."""
import numpy as np
from .cx011_data import check,table,Cache
from .cx011_plate import noise,resample

CASES=["shared","induced_same","rare","coincident","boundary","third","delayed","history",
       "crowding","normalization","plate","interaction"]


def generate(pool,rng,case,n=2500):
    # Three histories. Each has 600 founders. One matched six-well technical sample.
    a=.2 if case!="boundary" else 0
    p=np.array([0,a,1.])
    nf=rng.binomial(600,p,(n,3))
    slow=.01 if case=="rare" else .08
    s=rng.binomial(600-nf,slow)
    f=rng.binomial(nf,.48)
    delay=rng.binomial(600-s-f,.60)
    if case=="delayed":
        delay[:,1]=600-s[:,1]-f[:,1]
    if case=="coincident":
        # Identical expected count paths, very different success rates.
        x=np.ones((n,3,6))
        x[:,:,-1]=(s*12+f*2)/600
    else:
        vs=[1,1,1,2,2,3] if case!="rare" else [1,2,3,6,12,24]
        x=(s[...,None]*vs+f[...,None]*[1,1,2,2,4,5]+
           delay[...,None]*[1,1,1,0,0,0]+(600-s-f-delay)[...,None]*[1,0,0,0,0,0])/600
    target=(1-a)*slow+a*.48
    if case=="third":
        target=.30
        x[:,1]=np.array([1.,1.,1.,1.,0.,0.])
        x[:,1,4:]=rng.binomial(600,target,n)[:,None]*[2,3]/600
    if case=="history":
        # Mean-preserving reallocation. Only half the successes contribute twice as much.
        target/=2
        x[:,1,-1]=(6*rng.binomial(s[:,1],.5)+10*rng.binomial(f[:,1],.5))/600
    if case=="interaction":
        x[:,1,3:]*=1+3*a*(1-a)
    if case=="crowding":
        # Fluorescence saturation at unequal density.
        x=x/(1+np.array([.1,1,.1])[None,:,None]*x)
    u=resample(pool,rng,n,3)
    x*=u[:,:,[3,7,10,14,17,21]]/u[:,:,:1]
    if case=="normalization":
        x[:,1]/=.75
    if case=="plate":
        x[:,1]*=np.exp2(rng.normal(0,.35,(n,1)))
    d=x[:,2]-x[:,0]
    b=x[:,1]-x[:,0]
    ss=(d*d).sum(1)
    w=(d*b).sum(1)/np.maximum(ss,1e-14)
    v=np.divide(b[:,-1],d[:,-1],out=np.full(n,.5),where=abs(d[:,-1])>1e-8)
    ref=(s+f)/600
    def prediction(t):
        return ref[:,0]+np.clip(t,0,1)*(ref[:,2]-ref[:,0])
    est=np.column_stack([prediction(w),prediction(v),prediction(.5),np.minimum(x[:,1,-1]/2,1)])
    fit=np.linalg.norm(b-w.clip(0,1)[:,None]*d,axis=1)
    future=rng.binomial(600,target,n)/600
    return est,target,future,fit,(w<0)|(w>1)


def transfer(c):
    rng=np.random.default_rng(4118)
    pool=noise(c)
    def quant(a):
        return np.sort(a,axis=0)[int(np.ceil(.95*(len(a)+1)))-1]
    z,u,f,s,_=generate(pool,rng,"shared")
    mean=quant(abs(z-u))
    pred=quant(abs(z-f[:,None]))
    threshold=quant(s)
    robust=mean.copy()
    gate=threshold
    calibration=np.random.default_rng(4119)
    for r in ["coincident","boundary","rare"]:
        y,t,_,g,_=generate(pool,calibration,r)
        robust=np.maximum(robust,quant(abs(y-t)))
        gate=max(gate,quant(g))
    rows=[]
    for case in CASES:
        z,u,f,s,out=generate(pool,rng,case)
        for j,k in enumerate(["path","last","mean","ceiling"]):
            e=z[:,j]
            def score(v,h):
                a=np.maximum(e-h,0)
                b=np.minimum(e+h,1)
                return np.mean((a<=v)&(v<=b)),np.mean(b-a),np.mean(b-a>.150000001)
            cv,wd,inc=score(u,mean[j])
            cp,wp,_=score(f,pred[j])
            rc,rw,ri=score(u,robust[j])
            rows.append(dict(scenario=case,method=k,trials=len(z),p=u,mae=abs(e-u).mean(),
                             reject=np.mean(s>threshold),threshold=threshold,outside=out.mean(),
                             mean_cover=cv,mean_width=wd,too_wide=inc,new_cover=cp,new_width=wp,
                             broad_cover=rc,broad_width=rw,broad_unresolved=ri,broad_reject=np.mean(s>gate)))
    table("transfer_stress",rows)


if __name__=="__main__":
    import sys
    transfer(Cache(sys.argv[1]))
