"""Independent resampling of whole well tables plus perturbation of recorded links."""
from functools import lru_cache
import numpy as np
from .cx011_data import check,table,Cache
from .cx011_bound import records
from .cx011_margin import CODES,from_hist,fiber,values
from .cx011_trial import singles,limits


@lru_cache(maxsize=65536)
def summary(g):
    u,r,_,n=from_hist(g)
    v=[singles(s) for s in fiber(g)]
    pairs=[u[k] for k in ["count","pooled","by_gen","one_bit"]]
    return np.array([*np.ravel(pairs),r,min(v),max(v),*limits(n)])


def purchase(x,y,t):
    # Sort once per panel. Costs and post-read intervals for true targeted review.
    lo,hi=x[...,0],x[...,1]
    ix=np.argsort(hi-lo,axis=1,kind="stable")
    retain=np.cumsum(np.take_along_axis(hi-lo,ix,axis=1),axis=1)<=t
    use=np.take_along_axis(retain,np.argsort(ix,axis=1),axis=1)
    return (~use).sum(1),np.where(use,lo,y).sum(1),np.where(use,hi,y).sum(1)


def stress(c):
    rng=np.random.default_rng(4113)
    d=records(c,True)
    base=[]
    for _,v in d[(d.source=="OCI")&(d.arm=="PBS")].groupby(["experiment","well"]):
        base.append(tuple((g,CODES.index(k)) for g,k in zip(v.g,v.color) if k in CODES))
    rows=[]
    for mode in ["resample","cell65","whole65","one_flip","two_flips","collision"]:
        cells=[]
        for i in rng.integers(len(base),size=2500*32):
            z=base[i]
            if mode=="cell65":
                z=[u for u,b in zip(z,rng.random(len(z))) if b<.65]
            if mode=="whole65":
                keep=rng.random(4)<.65
                z=[u for u in z if keep[u[1]]]
            truth=tuple(sum(j==k for _,j in z) for k in range(4))
            v=list(z)
            if mode in ["one_flip","two_flips"] and v:
                for _ in range(1 if mode=="one_flip" else 2):
                    j=rng.integers(len(v))
                    g,k=v[j]
                    v[j]=(g,k^int(rng.integers(1,3)))
            if mode=="collision":
                v=[(g,min(2,k)) for g,k in v]
            a={}
            for g,k in v:
                t=a.setdefault(g,[0,0,0])
                t[0]+=1
                t[1]+=k//2
                t[2]+=k%2
            g=tuple(sorted(map(tuple,a.values())))
            cells.append((*summary(g),values(truth)[0],singles(truth)))
        b=np.array(cells).reshape(2500,32,-1)
        for j,k in enumerate(["count","pooled","by_gen","one_bit","S_stratified","S_count"]):
            s=j>=4
            x=b[:,:,2*j+int(s):2*j+int(s)+2]
            y=b[:,:,-1 if s else -2]
            scale=32 if s else 128
            cost,l,h=purchase(x,y,0 if s else 6)
            total=y.sum(1)
            rows.append(dict(mode=mode,method=k,panels=len(x),wells=32,
                 well_miss=np.mean((x[:,:,0]>y)|(x[:,:,1]<y)),reads=cost.mean(),
                 pre_width=np.mean((x[:,:,1]-x[:,:,0]).sum(1))/scale,
                 post_width=np.mean(h-l)/scale,post_coverage=np.mean((l<=total)&(total<=h)),
                 post_exact=np.mean(l==h),midpoint_mae=np.mean(abs(x.mean(2).sum(1)-total))/scale,
                 random_pair_mae=None if s else np.mean(abs(b[:,:,8].sum(1)-total))/scale))
    table("mask_stress",rows)


if __name__=="__main__":
    import sys
    stress(Cache(sys.argv[1]))
