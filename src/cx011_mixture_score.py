"""Reveal the withheld mixed-culture concentration and check density transport."""
from io import BytesIO
import numpy as np
from scipy.io import loadmat
from .cx011_data import read, table, Cache
from .cx011_mixtures import RECIPES


def score(c):
    mono,mix=[loadmat(BytesIO(c.get(k))) for k in ["bfm","bfmix"]]
    v=read("mixture_predictions")
    audit=[]
    for group in list(RECIPES)+[k for k in mono if not k.startswith("_")]:
        z=(mix if group in RECIPES else mono)[group][:,7,:]
        s=z[np.isfinite(z[:,0]+z[:,-1])]
        fold=s[:,-1].sum()/s[:,0].sum()
        audit.append(dict(group=group,n=len(s),initial=s[:,0].mean(),fold=fold,
                          sd_well=np.std(s[:,-1]/s[:,0],ddof=1)))
        v.loc[v.group==group,"actual"]=fold
    v["error"]=abs(v.actual-v.pred)
    v["inside"]=v.actual.between(v.low,v.high).where(v.low.notna())
    table("dose_audit",audit)
    table("mixture_scores",v)


if __name__=="__main__":
    import sys
    score(Cache(sys.argv[1]))
