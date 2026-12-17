"""Train by history and plate. No reserved endpoint can enter this module."""
from itertools import product
import numpy as np
import pandas as pd
from .cx010_reader import ARM, TEST, measure
from .cx010_data import PANELS, Inputs, check, table

TRAIN = [k for k in PANELS if k not in TEST]
S = ["relative","seedlog"]
C = S+["slope","change"]
H = ["ever","number","last"]
G = ["ever","week"]
SPEC = {"snapshot":S, "density":S+["level"], "schedule":S+H, "trend":C,
        "both":C+H, "recent":C+["ever","last"], "short":C+["short"],
        "long":C+["long"], "total":C+["cumulative"], "gate":S+G, "gate_trend":C+G}
MODELS = ["persist","direct","average"]+list(SPEC)
FOCUS = [(1830,11,9),(1830,11,5),(1831,9,8),(1835,10,9)]


def weights(t):
    w = 1/t.groupby(ARM).well.transform("size").to_numpy()
    return w/w.sum()


def ridge(t,v,y,w,cols,pen):
    a,b = t[cols].to_numpy(float),v[cols].to_numpy(float)
    center = w@a
    sd = np.sqrt(w@(a-center)**2)
    ok = sd>1e-8
    u,z = ((q-center)[:,ok]/sd[ok] for q in (a,b))
    beta = np.linalg.solve((u.T*w)@u+pen*np.eye(ok.sum()),u.T@(w*(y-w@y)))
    return w@y+z@beta


def fit(t,v,horizon,pen=.1):
    w = weights(t)
    y = (t.outcome-t.known).to_numpy()
    b = dict(persist=np.zeros(len(v)),direct=v.slope.to_numpy()*horizon,average=np.full(len(v),w@y))
    for k,c in SPEC.items():
        b[k] = ridge(t,v,y,w,c,pen)
    return {k:np.clip(v.known.to_numpy()+z,-8,8) for k,z in b.items()}


def bands(t,horizon):
    errors = []
    for p in t.plate.unique():
        v=t[t.plate==p]
        b=fit(t[t.plate!=p],v,horizon)
        errors.append(pd.DataFrame(dict(**{k:abs(z-v.outcome.to_numpy()) for k,z in b.items()},
                                       weight=weights(v))))
    w = pd.concat(errors)
    def radius(k):
        a=w.sort_values(k)
        return a[k].to_numpy()[np.searchsorted(a.weight.cumsum(),.8*a.weight.sum())]
    return {k:radius(k) for k in MODELS}


def features(u):
    return u.assign(week=(u["last"]==1).astype(int))


def forecast(c):
    rows, design, paired, calibration = [], [], [], []
    for day,land in product([14,21],[0,7]):
        train = features(measure(c,TRAIN,land,day))
        test = features(measure(c,TEST,land))
        check(len(test)==162 and "end" not in test,"holdout")
        for line,v in test.groupby("line"):
            u = train[train.line==line]
            t = u.dropna(subset=["outcome"])
            meta = dict(day=day,landmark=land,line=line)
            h = day-land
            b = fit(t,v,h)
            r = bands(t,h)
            fitted = fit(t,t,h)
            if land==0:
                for (plate,col,history),a in u.groupby(ARM):
                    design.append(dict(**meta,plate=plate,col=col,history=history,n=len(a),
                                       scoreable=a.outcome.count(),mean=a.outcome.mean()))
            for k,y in b.items():
                calibration.append(dict(**meta,model=k,n=len(t),plates=t.plate.nunique(),radius=r[k],
                                        train_mae=weights(t)@abs(fitted[k]-t.outcome.to_numpy())))
                for i,z in zip(v.itertuples(),y):
                    rows.append(dict(**meta,plate=i.plate,col=i.col,well=i.well,history=i.history,
                                     model=k,prediction=z,lower=max(-8,z-r[k]),upper=min(8,z+r[k]),
                                     per_start=2**(i.burden+z)))
                for p,l,j in FOCUS:
                    if p not in v.plate.values:
                        continue
                    d = y[(v.plate==p)&(v.col==j)].mean()-y[(v.plate==p)&(v.col==l)].mean()
                    paired.append(dict(**meta,plate=p,base=l,other=j,model=k,pred=d,
                                       low=max(-16,d-2*r[k]),high=min(16,d+2*r[k])))
            if line=="MCF7":
                a=t[t.plate==1820].groupby("col").outcome.mean()
                for p,l,j in FOCUS[:3]:
                    paired.append(dict(**meta,plate=p,base=l,other=j,model="carry_contrast",
                                       pred=a[9]-a[10],low=-16,high=16))
    table("forecasts",rows)
    table("training",design)
    table("radii",calibration)
    table("contrasts",paired)


if __name__=="__main__":
    import sys
    forecast(Inputs(sys.argv[1]))
