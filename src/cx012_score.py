"""Scoring numerical locks and probing the observation process."""
import numpy as np
import pandas as pd
from .cx012_forecast import Data,pairs,read,save,fit

METHODS=["independent","packet","common"]


def score(c):
    rng=np.random.default_rng(1285)
    w=c.book("pldat2")
    base=pairs(w,True)
    future=pairs(w,reveal=True)
    assert not len(base.merge(future,on=["clone","image","left","right","mid","n"]))
    pred=read("forecast")
    u=future.merge(pred,on=["clone","hour","n"],validate="many_to_one")
    assert len(u)==len(future)==pred.pairs.sum()
    y=((u.a-u.b)/u.n)**2
    scores=[]
    for k in METHODS:
        u[k]=(u[k]-y)**2
    for h,v in u.groupby("hour"):
        samples=[]
        for i,z in v.groupby("clone"):
            s=z.groupby("image")
            counts=s.size().values
            weights=rng.multinomial(len(counts),np.full(len(counts),1/len(counts)),5000)
            samples.append(weights@s[METHODS].sum().values/(weights@counts[:,None]))
            scores.append(dict(hour=h,clone=i,pairs=len(z),images=len(counts),**z[METHODS].mean()))
        m=v.groupby("clone")[METHODS].mean()
        b=np.mean(samples,axis=0)
        gain=1-b[:,2]/b[:,:2].min(axis=1)
        scores.append(dict(hour=h,clone="equal",pairs=len(v),images=sum(y.image.nunique() for _,y in v.groupby("clone")),
                       gain=1-m.common.mean()/m.mean().iloc[:2].min(),
                       lo=np.quantile(gain,.025),hi=np.quantile(gain,.975),
                       wins=(m.idxmin(axis=1)=="common").sum(),**m.mean()))
    save("score",scores)
    qc=[]
    for (h,i),z in pd.concat([base,future]).groupby(["hour","clone"]):
        ids=pd.concat([z.image+":"+z[k].astype(str) for k in ["left","right"]])
        for setting,b in [("raw",z),("matched",z[(z.area1/z.area2).between(.8,1.25)]),
                          ("high",z[z.n>=40]),("high_matched",z[(z.n>=40)&(z.area1/z.area2).between(.8,1.25)])]:
            if len(b)<2:
                continue
            d=(b.a-b.b)/b.n
            sz=(b.area1-b.area2)/(b.area1+b.area2)
            mass=(b.intensity1-b.intensity2)/(b.intensity1+b.intensity2)
            qc.append(dict(hour=h,clone=i,setting=setting,n=len(b),median=b.n.median(),
                           cells_reused=ids.duplicated().sum(),duplicates=z.duplicated(["image","left","right"]).sum(),
                           D2=(d*d).mean(),expected=(1/b.n).mean(),rho=fit(b)[1],
                           area_r=d.corr(sz),mass_r=d.corr(mass),zero=((b.a*b.b)==0).sum()))
    save("quality",qc)
    sheet=list(c.book("regdat2")["Figure5"].values)
    lock=read("erosion_lock")
    t=[]
    for j,r in enumerate(sheet[5:]):
        if j<4:
            lock.loc[j,"observed"]=np.mean(r[11:14])/np.mean(r[8:11])
        assert r[16]==r[29]>0
        v=np.array([r[i:i+5] for i in [17,22,30,35]])
        assert np.min(v)>0
        # Nominal independent well resampling, no claim of independent preparations.
        wt=rng.multinomial(5,np.repeat(.2,5),size=(40000,4))
        a=np.vstack([v.mean(1),(v*wt).mean(2)])
        ratio=a[:,1]*a[:,2]/(a[:,0]*a[:,3])
        lo,hi=np.quantile(ratio[1:],[.025/7,1-.025/7])
        t.append(dict(dose=r[16],ec=a[0,0],ec_after=a[0,1],parent=a[0,2],parent_after=a[0,3],
                      relative=ratio[0],lo=lo,hi=hi,log_advantage=-np.log(ratio[0])))
    save("response",t)
    for k in ("constant","flat"):
        lock[k+"_error"]=abs(np.log(lock[k]/lock.observed))
    save("erosion",lock)


if __name__=="__main__":
    import sys
    score(Data(sys.argv[1]))
