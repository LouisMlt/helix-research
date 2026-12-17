"""Held-plate scores, including controls that keep the shared exposure schedule."""
import numpy as np
import pandas as pd

from .cx010_data import read, table, check, Inputs
from .cx010_transfer import inputs, fit, training, KEY


def swaps(x):
    rows=[]
    for (p,g),v in x.groupby(["plate","block"]):
        for i in v.itertuples():
            for kind,b in [("block",v),("close",v[abs(v.level-i.level)<=.15])]:
                a=b[b.well!=i.well]
                if not len(a):
                    continue
                rows.append(dict(plate=p,well=i.well,kind=kind,n=len(a),linked=i.mae,
                                 swapped=abs(a.prediction-i.observed).mean(),low=i.low))
    return pd.DataFrame(rows)


def score(c):
    f=read("transfer_forecasts")
    check(len(f)==2304,"lock")
    w=inputs(c,score=True)
    table("transfer_observed",w[KEY+["observed","drop","high"]])
    a=f.merge(w,on=KEY+["block"],validate="many_to_one").dropna(subset=["observed"])
    check(a.well.count()==6*w.observed.count(),"scoring set")
    a["bias"]=a.prediction-a.observed
    a["mae"]=abs(a.bias)
    a["width"]=a.upper-a.lower
    a["covered"]=(a.observed>=a.lower)&(a.observed<=a.upper)
    a["sign"]=np.sign(a.observed)==np.sign(a.prediction)
    a["low"]=a.current<13000
    y,z=a.observed>=1,a.prediction>=1
    a["tp"],a["fn"],a["tn"],a["fp"]=y&z,y&~z,~y&~z,~y&z
    table("transfer_errors",a[KEY+["model","low","bias","mae","covered","sign","tp","fn","tn","fp"]])
    summaries=[]
    for name,q in [("all",a),("low",a[a.low]),("high",a[~a.low])]:
        grouped=q.groupby(["plate","model"])
        mean=grouped[["prediction","observed","mae","bias","sign","width","covered"]].mean()
        counts=grouped[["tp","fn","tn","fp","high","drop"]].sum()
        summaries.append(mean.join(counts).assign(scope=name,n=grouped.size()).reset_index())
    result=pd.concat(summaries)
    table("transfer_scores",result)
    table("transfer_macro",result.groupby(["scope","model"])[
        ["mae","bias","sign","width","covered"]].mean().reset_index())
    table("transfer_history",a.groupby(["plate","block","model"])[
        ["prediction","observed","mae","covered"]].mean().reset_index())
    actual=a[a.model=="direct"]
    control=swaps(actual)
    table("transfer_control",control)
    calls=[]
    for j in read("transfer_pairs").itertuples():
        u=actual[actual.plate==j.plate].set_index("well").observed
        d=u.get(j.first,np.nan)-u.get(j.second,np.nan)
        calls.append(dict(plate=j.plate,first=j.first,second=j.second,prediction=j.prediction,
                          observed=d,correct=d>0,inside=j.lower<=d<=j.upper))
    table("transfer_calls",calls)
    stress=[]
    train,_=training(c)
    for setting,kw in [("shift_6",dict(plates=[1815],shift=6)),("no_offset",dict(offset=0))]:
        for p,v in inputs(c,score=True,**kw).dropna(subset=["observed"]).groupby("plate"):
            for k,y in fit(train,v).items():
                stress.append(dict(plate=p,setting=setting,model=k,n=len(v),mae=abs(y-v.observed).mean()))
    for b in a[a.plate==1815].block.unique():
        for k,g in a[(a.plate==1815)&(a.block!=b)].groupby("model"):
            stress.append(dict(plate=1815,setting="omit_"+b,model=k,n=len(g),mae=g.mae.mean()))
    table("transfer_stress",stress)


if __name__=="__main__":
    import sys
    score(Inputs(sys.argv[1]))
