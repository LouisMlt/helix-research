"""Unmask the recorded family answers. Separate loading, fate, and label questions."""
import pandas as pd
import numpy as np
from .cx011_data import read, table, check, Cache
from .cx011_bound import records, METHODS, BLOCK,WELL
from .cx011_margin import CODES,RULES,values,keyid


def target(x):
    rows=[]
    for key,v in x.groupby(WELL):
        cnt=v.groupby("family").size()
        a=v[v.color.isin(CODES)]
        sub=a.groupby("family").size()
        row=dict(zip(WELL,key))
        row["well"]=keyid(key)
        ok=not (v.groupby("family").color.nunique()>1).any() and not (v.groupby("color").family.nunique()>1).any()
        over=v.assign(weight=2.**(-v.g)).groupby("family").weight.sum().gt(1).sum()
        rows.append(dict(**row,all_success=values(cnt)[0],all_yield=values(cnt)[1],
                         all_n=len(v),all_families=len(cnt),more4=int(len(cnt)>4),overflow=over,
                         match=int(ok),restricted=values(sub)[0],restricted_yield=values(sub)[1],
                         restricted_n=len(a),occupied=len(sub),
                         codes=values(a.groupby("color").size())[0]))
    return pd.DataFrame(rows)


def score(c):
    w=records(c,True)
    y=target(w)
    check(w.groupby("family").ngroups==y.all_families.sum(),"repeated family key")
    summaries=[]
    for name,file,methods,k in [("A","anonymous",METHODS,"all_success"),("A2","margins",RULES,"codes")]:
        d=read(file).merge(y,on=WELL,validate="one_to_one")
        check(len(d)==len(y),"join")
        for key,v in d.groupby(BLOCK):
            for m in methods:
                lo,hi=v[m+"_lo"],v[m+"_hi"]
                sel=v[m+"_review"].astype(bool)
                s=v[k]
                n=len(v)*4
                base=v.proxy if name=="A" else v.random_pair
                summaries.append(dict(zip(BLOCK,key),study=name,model=m,wells=len(v),slots=n,
                       lo=lo.sum()/n,hi=hi.sum()/n,true=s.sum()/n,
                       lower=lo.where(~sel,s).sum()/n,upper=hi.where(~sel,s).sum()/n,
                       reviews=sel.sum(),miss=(~s.between(lo,hi)).sum(),
                       mid_error=abs((lo+hi)/2-s).mean()/4,proxy_error=abs(base-s).mean()/4,
                       mid_group=abs(((lo+hi)/2-s).sum())/n,proxy_group=abs((base-s).sum())/n))
    t=pd.DataFrame(summaries)
    t["inside"]=(t.true>=t.lower)&(t.true<=t.upper)
    u=read("sealed_groups").merge(t.query("model=='by_gen'"),on=BLOCK,validate="one_to_one")
    check(np.allclose(u.low,u.lower) and np.allclose(u.high,u.upper),"sealed bounds")
    d=read("margins").merge(y,on=WELL)
    check(d.restricted_yield.between(d.cells_lo,d.cells_hi).all(),"output mass")
    q=y.groupby(BLOCK).sum(numeric_only=True).reset_index()
    q["wells"]=y.groupby(BLOCK).size().values
    q["per_success"]=q.restricted_yield/q.restricted
    q["all_per_success"]=q.all_yield/q.all_success
    table("family_truth",q)
    table("family_scores",t)
    table("sealed_test",u[BLOCK+["slots_x","reviews_x","low","high","true","inside","miss"]]
          .rename(columns={"slots_x":"slots","reviews_x":"reviews"}))
    rows=[]
    for (src,exp),g in q[q.source!="cord"].groupby(["source","experiment"]):
        if set(g.arm)!={"PBS","JQ-1"}:
            continue
        def rec(arm):
            return g[g.arm==arm].iloc[0],u[(u.source==src)&(u.experiment==exp)&(u.arm==arm)].iloc[0]
        a,p=rec("JQ-1")
        b,r=rec("PBS")
        rows.append(dict(source=src,experiment=exp,lo=p.low-r.high,hi=p.high-r.low,difference=p.true-r.true,
                         conditional=a.per_success/b.per_success,all_conditional=a.all_per_success/b.all_per_success,
                         all_difference=a.all_success/a.wells-b.all_success/b.wells,
                         all_per_cell=a.all_yield/a.all_n-b.all_yield/b.all_n,
                         frequency=p.true/r.true,
                         output=a.restricted_yield/a.wells/(b.restricted_yield/b.wells)))
    table("comparisons",rows)


if __name__=="__main__":
    import sys
    score(Cache(sys.argv[1]))
