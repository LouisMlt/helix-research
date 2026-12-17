"""Worst-case singleton artefact under unequal, individually independent detection."""
import numpy as np
from numpy.polynomial import Polynomial
from .cx011_data import check,table,Cache,read
from .cx011_bound import records
from .cx011_loss import pool


def excess(v):
    # Polynomial in the additional probability of missing a control detection.
    n=np.bincount(v.ravel())[1:]/len(v)
    return Polynomial(n*np.arange(1,len(n)+1))*Polynomial([1,-1])-n[0]


def maximum(f,b):
    cand=[0.,b]+[r.real for r in f.deriv().roots() if abs(r.imag)<1e-8 and 0<r.real<b]
    return max(map(f,cand))


def sensitivity(c):
    w=records(c,True)
    h={}
    for e,a in w[(w.source=="OCI")&(w.arm=="PBS")].groupby("experiment"):
        h[e]=excess(pool(a,"PBS",False)[1])
    h["equal_average"]=sum(h.values())/len(h)
    rows=[]
    for e,f in h.items():
        # Coefficient of highest degree is minus last weighted count, not -H_1.
        # Recover H_1 exactly from the boundary where nothing survives.
        a=-f(1.)
        check(a>0 and abs(f(0))<1e-9,"control distribution")
        for t in [.02,.05,.10,.15,.20,.35]:
            downward=maximum(f,t)
            upper=t*a
            rows.append(dict(experiment=e,tolerance=t,control=a,down=downward,up_bound=upper,
                              worst=max(downward,upper)))
    table("capture_sensitivity",rows)
    x=read("family_scores").query("source=='OCI'").groupby("model").reviews.sum()
    s=read("singleton_reads").query("source=='OCI' and width_goal==0").groupby("method").reads.sum()
    table("cost",[dict(endpoint=k,baseline=i,prior=a[i],stratified=a.by_gen,
                       break_even=(a[i]-a.by_gen)/220)
                  for k,a in [("multicell",x),("singleton",s)] for i in ["count","pooled"]])


if __name__=="__main__":
    import sys
    sensitivity(Cache(sys.argv[1]))
