"""Temporal forecast using the post-release trajectory only through day 21 on test plates."""
import numpy as np
import pandas as pd

from .cx010_data import Inputs, check, table
from .cx010_reader import ID, TEST, BT, measure
from .cx010_forecast import TRAIN, features, weights, ridge, H, S, C

A = S+["level"]
B = H+["week"]
LATE = dict(snapshot=A, schedule=A+B, slope=A+["speed"], both=A+["speed"]+B,
            relative=S+["speed"])
F = ["persist","direct","limited","mixture"]


def envelope(x,y,e=0,l=.25,u=8):
    q = 2.**e
    yl,yu=max(y/q,l*x/q),min(y*q,u*x*q)
    if yl>yu:
        return np.nan,np.nan
    return yl**2/min(x*q,yl/l)/q, ((l+u)*yu-l*u*max(x/q,yu/u))*q


def fixed(v,h):
    n=v.current.to_numpy()+1
    s=v.speed.to_numpy()
    z=2**(h*s)
    # 1 / past-to-current growth = today's weighted inverse multipliers
    p=np.clip((2**(3/7)-2**(-3*s))/(2**(3/7)-.5),0,1)
    limited=z/(1+np.maximum(0,z-1)*np.minimum(1,n/40000))
    return dict(persist=np.zeros(len(v)),direct=s*h,limited=np.log2(limited),
                mixture=np.log2((1-p)*2**(-h/7)+p*2**(h/3)))


def estimate(t,v,h):
    inc=fixed(v,h)
    if v.line.iloc[0]=="MCF7":
        w=weights(t)
        y=(t.outcome-t.known).to_numpy()
        inc["mean"]=np.full(len(v),w@y)
        for k,cols in LATE.items():
            inc[k]=ridge(t,v,y,w,cols,.1)
        cols=["early_"+k for k in C+H]
        inc["release"]=ridge(t,v,t.outcome.to_numpy(),w,cols,.1)-v.known.to_numpy()
    return {k:np.clip(v.known.to_numpy()+a,-8,8) for k,a in inc.items()}


def frame(c,panels,day=None):
    v=features(measure(c,panels,21,day))
    for j in [0,14,18]:
        u=measure(c,panels,j)
        check(u[ID].equals(v[ID]),"landmarks")
        if j==0:
            for k in C+H:
                v["early_"+k]=u[k]
        elif j==14:
            v["previous"]=u.current
        else:
            v["speed"]=(v.level-u.level)/3
    return v


def forecast(c):
    v=frame(c,TEST)
    check(len(v)==162 and "end" not in v.columns,"test set")
    rows,limits,bands=[],[],[]
    for z in v.itertuples():
        for e in [0,.1,.25]:
            lo,hi=envelope(z.previous+1,z.current+1,e)
            limits.append(dict(plate=z.plate,col=z.col,well=z.well,tolerance=e,possible=np.isfinite(lo),
                               lower=lo-1,upper=hi-1))
    for d in [28,33]:
        h=d-21
        t=frame(c,[i for i in TRAIN if i not in BT],d).dropna(subset=["outcome"])
        err=[]
        for i,u in t.groupby("plate"):
            y=estimate(t[t.plate!=i],u,h)
            err.append(pd.DataFrame({k:abs(a-u.outcome) for k,a in y.items()}).assign(w=weights(u)))
        a=pd.concat(err)
        r={}
        for k in y:
            q=a.sort_values(k)
            r[k]=q[k].to_numpy()[np.searchsorted(q.w.cumsum(),.8*q.w.sum())]
            bands.append(dict(day=d,model=k,plates=t.plate.nunique(),n=len(t),radius=r[k]))
        for line,g in v.groupby("line"):
            for k,values in estimate(t,g,h).items():
                for j,p in zip(g.itertuples(),values):
                    rows.append(dict(day=d,plate=j.plate,col=j.col,history=j.history,well=j.well,
                                     model=k,prediction=p,increment=p-j.known,
                                     lower=max(-8,p-r[k]),upper=min(8,p+r[k])))
    table("late_forecasts",rows)
    table("late_bands",bands)
    table("envelope",limits)


if __name__=="__main__":
    import sys
    forecast(Inputs(sys.argv[1]))
