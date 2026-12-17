"""Post-score diagnostics of the release forecasts. Keep days after 21 sealed."""
from itertools import permutations, product, combinations

import numpy as np
import pandas as pd
from scipy.optimize import linprog, linear_sum_assignment

from .cx010_reader import ARM, TEST, measure
from .cx010_data import Inputs, check, table
from .cx010_forecast import C, H, TRAIN, fit, features, weights, ridge


def necessary(x,y):
    """Minimum common log2 perturbation per reading. x contains nonnegative amounts."""
    x,y = np.asarray(x,float), np.asarray(y,float)
    if np.min(x)<0 or np.min(y)<0:
        raise ValueError("negative amount")
    # Positive productivity on any state in an exactly zero output is ruled out.
    x = x[:,~(x[y==0]>0).any(0)]
    x,y = x[y>0],y[y>0]
    if not len(y):
        return 0.
    if (x.sum(1)==0).any():
        return np.inf
    a = x/y[:,None]
    lo,hi = 0.,float(np.ptp(np.log2(a.sum(1)))/4)
    if a.shape[1]==1:
        return hi
    for _ in range(36):
        mid = (lo+hi)/2
        q = 2**(2*mid)
        lp = linprog(np.zeros(x.shape[1]),np.vstack([a,-a]),np.repeat([q,-1/q],len(y)),
                     bounds=(0,None),method="highs",options={"primal_feasibility_tolerance":1e-9})
        check(lp.status in (0,2),"LP status")
        if lp.success:
            hi=mid
        else:
            lo=mid
    return hi


def match(a,b,caliper=.15):
    dist = abs(np.subtract.outer(np.asarray(a),np.asarray(b)))
    i,j = linear_sum_assignment(dist+(dist>caliper)*(len(a)+len(b)+1))
    good = dist[i,j]<=caliper
    return i[good],j[good]


def joint(v,groups,tag):
    a=v.assign(lo=np.where(v.release<=v.release.median(),v.release,0),
               hi=np.where(v.release>v.release.median(),v.release,0))
    for k,b in [("all",a)]+[("seed%d"%s,h) for s,h in a.groupby("seed")]+[
            ("two",a[a["last"]==2]),("matched",a[a.col.isin([5,7])])]:
        z=b.groupby("col")[["release","end","lo","hi"]].sum()
        groups.append(dict(scope=k,setting=tag,n=len(z),cut=v.release.median(),
                           one=necessary(z[["release"]],z.end),two=necessary(z[["lo","hi"]],z.end)))


def paired(v,out,tag):
    for l,j in combinations(sorted(v.col.unique()),2):
        a,b=[v.loc[v.col==i].sort_values("well") for i in [l,j]]
        same=a["last"].iloc[0]==b["last"].iloc[0]
        if not same and 11 not in [l,j]:
            continue
        def delta(f):
            return f(b).to_numpy()-f(a).to_numpy()
        d=delta(lambda t:t.outcome)
        i,u=match(a.level,b.level)
        out.append(dict(setting=tag,base=l,other=j,same_seed=a.seed.iloc[0]==b.seed.iloc[0],
                        same_gap=same,release=delta(lambda t:t.level).mean(),effect=d.mean(),
                        min_drop=(d.sum()-max(d))/5,max_drop=(d.sum()-min(d))/5,
                        initial=delta(lambda t:t.burden).mean(),
                        final=delta(lambda t:t.burden+t.outcome).mean(),
                        end=delta(lambda t:np.log2(t.end+1)).mean(),matched=len(i),
                        matched_effect=(b.iloc[u].outcome.values-a.iloc[i].outcome.values).mean() if len(i) else None,
                        pairs=" ".join(a.iloc[h].well+"-"+b.iloc[g].well for h,g in zip(i,u)) or "-"))


def unpair(t,v):
    # Reassign only the first interval. 2/3 is seeded at 4K, unlike 3/3 and 4/3.
    blocks=[tuple(x.col.unique()) for _,x in v.groupby(["last","seed"]) if x.col.nunique()>1]
    pool=v.groupby("col").first()
    out=[]
    for perm in product(*(permutations(b) for b in blocks)):
        remap={i:j for a,b in zip(blocks,perm) for i,j in zip(a,b)}
        for k in ["short","long"]:
            z=v.copy()
            z[k]=v.col.map(lambda j:pool.loc[remap.get(j,j),k])
            y=ridge(t,z,t.outcome.to_numpy(),weights(t),C+[k],.1)
            err=abs(np.clip(y,-8,8)-v.outcome)
            out.append(dict(model=k,identity=tuple(blocks)==perm,
                            columns=",".join(str(remap.get(i,i)) for i in range(2,12)),
                            mae=err.mean(),two=err[v["last"]==2].mean()))
    check(len(out)==48,"permutations")
    table("shuffles",out)


def diagnostic(c):
    pairs,groups,rows,overlap=[],[],[],[]
    for tag,kw in [("original",{}),("3h",dict(width=3)),("12h",dict(width=12)),
                   ("no_offset",dict(offset=0)),("corrected",dict(alt=True)),("cap",{})]:
        u=features(measure(c,TRAIN,0,21,**({} if tag=="corrected" else kw))).dropna(subset=["outcome"])
        z=features(measure(c,[1830] if tag=="corrected" else TEST,0,21,**kw))
        if tag=="cap":
            for a in [u,z]:
                a["end"]=a.end.clip(upper=30000)
                a["outcome"]=np.log2((a.end+1)/(a.release+1)).clip(-8,8)
        raw=z[z.plate==1830]
        joint(raw,groups,tag)
        paired(raw,pairs,tag)
        for plate,v in z.groupby("plate"):
            t=u[u.line==v.line.iloc[0]]
            def report(train,test,name,pen=.1):
                b=fit(train,test,21,pen)
                e={k:abs(y-test.outcome).mean() for k,y in b.items()}
                rows.append(dict(plate=plate,setting=name,n=len(test),**e,
                                 gain=e["trend"]-e["both"],gain_s=e["snapshot"]-e["schedule"]))
            report(t,v,tag)
            if tag!="original":
                continue
            for key in C+H+["week","level","short","long","cumulative"]:
                low,high=t[key].min(),t[key].max()
                overlap.append(dict(plate=plate,feature=key,low=low,high=high,
                                    below=(v[key]<low).sum(),above=(v[key]>high).sum()))
            for pen in [.01,1]:
                report(t,v,"pen_"+str(pen),pen)
            for p in t.plate.unique():
                report(t[t.plate!=p],v,"omit_train_"+str(p))
            for j in v.col.unique():
                report(t,v[v.col!=j],"omit_col_"+str(j))
            for r in "BCDEFG":
                w=v[v.well.str[0]!=r]
                report(t,w,"omit_row_"+r)
                if plate==1830:
                    joint(w,groups,"omit_row_"+r)
            if plate==1830:
                unpair(t,v)
    table("sensitivity",rows)
    table("support",overlap)
    table("joint",groups)
    table("matched",pairs)


if __name__=="__main__":
    import sys
    diagnostic(Inputs(sys.argv[1]))
