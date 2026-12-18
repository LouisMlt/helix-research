"""What if an unpaired acute observation changes the gain on new synthesis?"""
import numpy as np
from .cx012_lineage import save
from .cx012_study import grouping


def timing(p=.915,x=60,r=.75):
    i,j,l,P,c,d,e=grouping(p=p,r=r)
    use=i==x
    j,l,P,c,d,e=[t[use] for t in (j,l,P,c,d,e)]
    # All in activity units, equal weight for left/right is automatic for even powers.
    s=np.tile((j-l)/2,2)
    w=np.tile(P/2,2)
    t1=np.r_[c+d,c-d]
    t2=np.r_[c+e,c-e]
    cross=w@(s*s*(t1*t1-t2*t2))
    rows=[]
    for b in [0,.125,.25,.375,.5,.75,1,1.5,2]:
        A=(t1+b*s)**4
        B=(t2+b*s)**4
        signal=w@(A-B)
        theory=6*b*(b-(1-r))*cross
        assert np.isclose(signal,theory,atol=1.e-9)
        variance=w@((A-w@A)**2+(B-w@B)**2)
        rows.append(dict(new_gain=b,small=w@A,large=w@B,difference=signal,prediction=theory,
                         half95_300=1.96*np.sqrt(variance/300),
                         per_group_80=int(np.ceil((1.96+.84)**2*variance/signal**2))
                         if abs(theory)>1e-8 else np.nan))
    return rows


if __name__=="__main__":
    save("timing",timing())
