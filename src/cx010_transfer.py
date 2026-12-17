"""Use only two historical readings on extra plates. Do not select by later track length."""
import re
from itertools import combinations

import numpy as np
import pandas as pd
import xlrd

from .cx010_data import EXTRA, check, table, Inputs
from .cx010_reader import TEST, at
from .cx010_forecast import ridge
from .cx010_late import fixed, frame

KEY=["plate","well"]
DOSE=["0","10","20","35","50","75","100","125","150","300"]


def inputs(c,plates=EXTRA,offset=1,shift=0,score=False):
    data=[]
    for p in plates:
        h=(574.55 if p==1815 else 696)+shift
        w=xlrd.open_workbook(file_contents=c.get("GH"+str(p))).sheet_by_index(0)
        check(w.cell_value(0,0)=="Elapsed" and w.name=="Normalized Data","units")
        clock=np.array(w.col_values(0,1),float)
        check((np.diff(clock)>0).all(),"clock")
        n=np.searchsorted(clock,h+(168 if score else 0)+1e-8,side="right")
        t=clock[:n]
        for j in range(1,w.ncols):
            label=w.cell_value(0,j)
            m=re.search(r"\(([B-G])(\d+)\)$",label)
            col=int(m[2])
            block=label[:m.start()].strip()
            if p==1815:
                check("Dox 100 nM" in label and (block.startswith("UT") if col==2
                      else block.startswith(DOSE[col-2]+" nM ")),"first dose")
                block=DOSE[col-2]+" nM"
            x=np.array([v if isinstance(v,(int,float)) else np.nan for v in w.col_values(j,1,n+1)])
            start,now=(at(t,x,a) for a in [h-72,h])
            ok=np.isfinite(start+now) and min(start,now)>0
            rec=dict(plate=p,well=m[1]+m[2],col=col,block=block,eligible=bool(ok),
                     current=now,landmark=h)
            if ok:
                rec.update(level=np.log2(now+offset),speed=np.log2((now+offset)/(start+offset))/3)
            if score:
                end=at(t,x,h+168)
                future=x[(t>=h)&np.isfinite(x)]
                rec.update(observed=np.log2((end+offset)/(now+offset)) if ok and end+offset>0 else np.nan,
                           drop=np.any(future[1:]<.5*future[:-1]),high=np.any(future>=30000))
            data.append(rec)
    v=pd.DataFrame(data)
    check(not v.duplicated(KEY).any(),"well")
    for p,u in v.groupby("plate"):
        check(len(u)==(24 if p==1907 else 60),"positions")
        check(u.groupby("block").size().eq(6 if p==1815 else 12).all(),"matched headers")
    return v


def weight(t):
    return 1/(t.groupby("plate").well.transform("size").to_numpy()*t.plate.nunique())


def fit(t,v):
    y=fixed(v,7)
    for k,j in [("snapshot",["level"]),("slope",["level","speed"])]:
        y[k]=ridge(t,v,t.inc.to_numpy(),weight(t),j,.1)
    return y


def training(c):
    t=frame(c,TEST,28)
    t["inc"]=np.log2((t.end+1)/(t.current+1))
    e=[]
    for i,w in t.groupby("plate"):
        a=fit(t[t.plate!=i],w)
        e.append(pd.DataFrame({k:abs(y-w.inc) for k,y in a.items()}).assign(weight=weight(w)))
    e=pd.concat(e)
    r={}
    for k in a:
        q=e.sort_values(k)
        r[k]=q[k].to_numpy()[np.searchsorted(q.weight.cumsum(),.8*q.weight.sum())]
    return t,r


def pairs(v):
    for (p,g),u in v.groupby(["plate","block"]):
        for i,j in combinations(u.itertuples(),2):
            if abs(i.level-j.level)<=.15:
                yield (i,j) if i.direct>=j.direct else (j,i)


def forecast(c):
    t,r=training(c)
    v=inputs(c)
    check("observed" not in v and len(v)==384,"test")
    table("transfer_counts",v.groupby("plate").eligible.agg(["size","sum"]).reset_index())
    a=v[v.eligible].copy()
    preds=fit(t,a)
    table("transfer_forecasts",pd.concat([a[KEY+["block"]].assign(model=k,prediction=y,
          lower=y-r[k],upper=y+r[k]) for k,y in preds.items()]))
    a["direct"]=preds["direct"]
    rows=[]
    for p,u in a.groupby("plate"):
        items=list(pairs(u))
        if not items:
            continue
        i,j=max(items,key=lambda q:q[0].direct-q[1].direct)
        d=i.direct-j.direct
        rows.append(dict(plate=p,block=i.block,first=i.well,second=j.well,level=i.level-j.level,
                         prediction=d,lower=d-2*r["direct"],upper=d+2*r["direct"]))
    table("transfer_pairs",rows)


if __name__=="__main__":
    import sys
    forecast(Inputs(sys.argv[1]))
