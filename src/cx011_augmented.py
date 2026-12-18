"""Post-score extension to every OCI cell, with one additional known disjoint total."""
import numpy as np
from .cx011_data import read,table,check,Cache
from .cx011_bound import audit_mask
from .cx011_siblings import gather
from .cx011_trial import singles
from .cx011_margin import fiber,values


def augmented(c):
    w=gather(c)
    truth=read("family_truth")
    out=[]
    for b in sorted(set(k[:-1] for k in w if k[0]=="OCI")):
        v=[u for k,u in sorted(w.items()) if k[:-1]==b]
        e,arm=b[1],b[-1]
        r=truth[(truth.source=="OCI")&(truth.arm==arm)&(truth.experiment==e)].iloc[0]
        for rule in ["pooled","by_gen"]:
            z=[]
            for g,h,allc,reviewed in v:
                # The remaining cells supply one separately counted auxiliary label.
                # Test this assumption against the full within-well family multiset.
                y=sum(allc)-sum(h)
                check(y>=0 and sorted(i for i in (*h,y) if i)==sorted(allc),"auxiliary count mismatch")
                if rule=="pooled" and g:
                    g=(tuple(map(sum,zip(*g))),)
                opts=[(*s,y) for s in fiber(g)]
                k=[values(s)[0] for s in opts]
                u=[singles(s) for s in opts]
                z.append([min(k),max(k),values(allc)[0],min(u),max(u),singles(allc),reviewed])
            lo,hi,k,l,h,u,bought=np.array(z,int).T
            check(k.sum()==r.all_success and u.sum()+k.sum()==r.all_families,"full scope")
            # Match the original absolute tolerance, 0.20 multicell families per well.
            m=audit_mask(lo,hi,len(k)//5)
            if rule=="by_gen":
                check(np.array_equal(m,bought.astype(bool)),"unchanged plan")
            out.append(dict(experiment=e,arm=arm,method=rule,wells=len(v),cells=r.all_n,
                     auxiliary=r.all_n-r.restricted_n,reviews=m.sum(),
                     multi_low=np.where(m,k,lo).mean(),multi_high=np.where(m,k,hi).mean(),
                     multi=k.mean(),single=u.mean(),exact_single_reads=(l!=h).sum()))
    table("auxiliary",out)


if __name__=="__main__":
    import sys
    augmented(Cache(sys.argv[1]))
