"""Score only after the remote numerical forecast is verified."""
import numpy as np
import pandas as pd
from .cx010_reader import TEST, ID, ARM, measure
from .cx010_data import read, table, check, Inputs


def score(c):
    u=pd.concat([measure(c,TEST,21,d).assign(day=d) for d in [28,33]])
    check(u.outcome.notna().all(),"missing outcomes")
    u["focus"]=(u.plate==1830)&(u.seed==4)&u["last"].isin([1,2])
    check(u.groupby("day").focus.sum().eq(24).all(),"four low-count histories")
    u["increment_true"]=u.outcome-u.known
    u["doubled"]=u.increment_true>=1
    u["yield_start"]=2**(u.burden+u.outcome)
    keys=["day"]+ID+["history"]
    obs=["outcome","increment_true","doubled","drop","crowded","focus","yield_start"]
    table("late_observed",u[keys+obs])
    u["capped"]=np.log2((u.end.clip(upper=30000)+1)/(u.release+1)).clip(-8,8)
    f=read("late_forecasts")
    a=f.merge(u[keys+obs+["capped"]],on=keys,validate="many_to_one")
    check(len(a)==len(f)==2892,"complete predictions")
    a["bias"]=a.prediction-a.outcome
    a["mae"]=abs(a.bias)
    a["mae_cap"]=abs(a.prediction-a.capped)
    a["positive"]=a.increment>=1
    a["correct"]=a.positive==a.doubled
    a["sign"]=np.sign(a.increment)==np.sign(a.increment_true)
    a["hit"]=a.positive & a.doubled
    a["width"]=a.upper-a.lower
    a["covered"]=(a.outcome>=a.lower)&(a.outcome<=a.upper)
    table("late_errors",a[keys+["model","mae","bias","correct","sign","covered"]])
    fields=["prediction","outcome","mae","bias","mae_cap","positive","doubled","correct",
            "sign","hit","width","covered","drop","crowded"]
    h=a.groupby(["day","model"]+ARM)[fields].mean().reset_index()
    table("late_history",h)
    sub=a[a.focus]
    rows=[]
    for name,q in [("plate",a),("focus",sub),("all_4K",a[(a.plate==1830)&a.col.isin([5,7,8,9,11])])]+[("omit"+str(j),sub[sub.col!=j]) for j in [5,7,9,11]]:
        rows.append(q.groupby(["day","plate","model"])[fields].mean().reset_index().assign(scope=name))
    table("late_scores",pd.concat(rows))
    e=read("envelope").merge(u.loc[u.day==28,ID+["history","focus","crowded","end"]],on=ID,
                             validate="many_to_one")
    e["inside"]=e.possible & (e.end>=e.lower)&(e.end<=e.upper)
    e["miss_low"]=e.end<e.lower
    e["miss_high"]=e.end>e.upper
    e["width"]=np.log2((e.upper+1)/(e.lower+1))
    table("shape_scores",e)


if __name__=="__main__":
    import sys
    score(Inputs(sys.argv[1]))
