"""Post-lock sensitivity on already opened observations."""
import numpy as np
from .cx012_forecast import Data,pairs,fit,save,predict


def clipped(a):
    # Active set changes exactly at each observed n.
    x=a.n.to_numpy(float)
    y=((a.a-a.b)/a.n).values**2
    edges=np.unique(np.r_[1,x])
    candidates=list(edges)
    for l,h in zip(edges,edges[1:]):
        z=x>l
        u=1/x[z]
        candidates.append(np.clip((u@y[z])/(u@u),l,h))
    return min(candidates,key=lambda b:np.mean((np.minimum(1,b/x)-y)**2))


def robust(data):
    w=data.book("pldat2")
    train=pairs(w,True)
    future=pairs(w,reveal=True)
    records=[]
    for setting in ["all","area"]:
        def restrict(z):
            return z if setting=="all" else z[(z.area1/z.area2).between(.8,1.25)]

        for (h,i),t in future.groupby(["hour","clone"]):
            a=restrict(train[train.clone==i])
            b=clipped(a)
            rho=fit(a)[1]
            z=restrict(t)
            v=predict(z.n,b,rho)
            d=((z.a-z.b)/z.n)**2
            # area-based allocation probabilities estimated from the same
            # daughter images, a post hoc measurement diagnostic only.
            s=(z.area1-z.area2)/(z.area1+z.area2)
            v["area"]=1/z.n+(1-1/z.n)*s*s
            records.append(dict(setting=setting,h=h,clone=i,pairs=len(z),b=b,rho=rho,
                                **{k:np.mean((v[k]-d)**2) for k in v}))
    save("rival",records)


if __name__=="__main__":
    import sys
    robust(Data(sys.argv[1]))
