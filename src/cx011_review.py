"""Partial disclosure gate. Reveal joint code only for the locked primary review set."""
from collections import Counter
import pandas as pd
from .cx011_data import read, table, Cache, check
from .cx011_bound import BLOCK,TABS
from .cx011_margin import CODES,keyid,values


def review(c):
    a=read("margins")
    v=a[a.by_gen_review==1].copy()
    keep=set(v.well)
    check(len(keep)==25,"audit budget")
    book=c.book("amldat")
    joint={k:Counter() for k in keep}
    for ix,k in TABS.items():
        it=iter(book.worksheets[ix].values)
        head=list(next(it))
        idx=[head.index(i) for i in ["Experiment","Culture_time","Original_cell","Condition","Well"]]
        for r in it:
            if r[idx[0]] is None:
                continue
            j=keyid((k,)+tuple(str(r[i]).strip() for i in idx))
            if j in keep and r[head.index("Color")] in CODES:
                joint[j][r[head.index("Color")]]+=1
    v["resolved"]=[values(joint[j].values())[0] for j in v.well]
    check(v.resolved.between(v.by_gen_lo,v.by_gen_hi).all(),"audit within forecast")
    u=read("margin_plan").query("rule=='by_gen'").copy()
    u=u.merge(v.groupby(BLOCK).resolved.sum().reset_index(),on=BLOCK,how="left").fillna(0)
    for k in ["low","high"]:
        u[k]=u["blind_"+k]+u.resolved/u.slots
    check((u.high-u.low<=.050000001).all(),"width")
    table("sealed_groups",u)


if __name__=="__main__":
    import sys
    review(Cache(sys.argv[1]))
