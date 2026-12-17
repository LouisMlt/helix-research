"""Keyed evaluation after the numerical lock. Group means respect history blocks."""
from itertools import product
import numpy as np
import pandas as pd
from .cx010_data import read, table, check, Inputs
from .cx010_reader import TEST, ARM, ID, measure


def score(cache):
    p = read("forecasts")
    check(len(p)==9072,"complete forecasts")
    outcomes=[]
    for d in [14,21]:
        v = measure(cache,TEST,0,d)
        v["day"]=d
        outcomes.append(v)
    y=pd.concat(outcomes,ignore_index=True)
    check(y.outcome.notna().all(),"missing outcomes")
    y["initial_yield"]=2**y.burden
    y["final_yield"]=2**(y.burden+y.outcome)
    y["land_log"]=np.log2(1+y.release)
    tab=y.groupby(["day"]+ARM).agg(n=("well","size"),seed=("seed","mean"),
        release=("land_log","mean"),start_ratio=("initial_yield","mean"),observed=("outcome","mean"),
        final_ratio=("final_yield","mean"),drops=("drop","sum"),high=("crowded","sum"),
        sd=("outcome","std"),minimum=("outcome","min"),maximum=("outcome","max")).reset_index()
    table("observed",tab)
    keys=ID+["day"]
    a=p.merge(y[keys+["outcome","burden"]],on=keys,validate="many_to_one")
    check(len(a)==len(p),"join")
    a["bias"]=a.prediction-a.outcome
    a["mae"]=a.bias.abs()
    a["covered"]=(a.outcome>=a.lower)&(a.outcome<=a.upper)
    a["width"]=a.upper-a.lower
    a["positive"]=a.outcome>0
    a["sign"]=np.sign(a.outcome)==np.sign(a.prediction)
    a["mae_start"]=abs(np.log2(a.per_start)-a.outcome-a.burden)
    group=["day","landmark","plate","model"]
    fields=["prediction","outcome","mae","bias","covered","width","sign","mae_start"]
    b=a.groupby(group+["col","history"])[fields].mean().reset_index()
    table("history_errors",b)
    z=b.groupby(group)[fields].mean().reset_index()
    table("scores",z)
    table("paired_errors",a[keys+["history","landmark","model","bias","mae","covered"]])
    contrasts=[]
    for r in read("contrasts").itertuples():
        w=y[(y.plate==r.plate)&(y.day==r.day)]
        s,t=[w[w.col==j].set_index(w[w.col==j].well.str[0]) for j in [r.base,r.other]]
        q=t.outcome-s.outcome
        skip=(q.sum()-q)/(len(q)-1)
        contrasts.append(dict(day=r.day,landmark=r.landmark,plate=r.plate,base=r.base,other=r.other,
                              model=r.model,pred=r.pred,observed=q.mean(),error=r.pred-q.mean(),
                              covered=r.low<=q.mean()<=r.high,omit_min=skip.min(),omit_max=skip.max(),
                              positive=(q>0).sum(),start_contrast=(t.burden-s.burden).mean()+q.mean()))
    table("contrast_scores",contrasts)


if __name__=="__main__":
    import sys
    score(Inputs(sys.argv[1]))
