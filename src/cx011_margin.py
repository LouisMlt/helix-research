"""Masked margins, without a family column or joint counts in the forecaster."""
from hashlib import sha256
from math import comb
from functools import lru_cache

import numpy as np
import pandas as pd
from .cx011_data import Cache, table, check
from .cx011_bound import WELL, BLOCK, TABS, audit_mask, total

CODES=("CF","CV","VC","VI")
ORDERS=[(0,1,2,3),(0,1,3,2),(0,2,3,1)]
RULES=["count","single","pooled","by_gen","one_bit","order2","order3"]


def keyid(key):
    return sha256("|".join(key).encode()).hexdigest()[:14]


def project(c):
    # Raw code strings exist only during reduction. Never read Family.
    book=c.book("amldat")
    groups={}
    for ix,k in TABS.items():
        it=iter(book.worksheets[ix].values)
        head=list(next(it))
        idx=[head.index(i) for i in ["Experiment","Culture_time","Original_cell","Condition","Well"]]
        for r in it:
            if r[idx[0]] is None:
                continue
            key=(k,)+tuple(str(r[j]).strip() for j in idx)
            u=groups.setdefault(key,[{}, {}, {}])
            code=r[head.index("Color")]
            if code not in CODES:
                continue
            for z,order in zip(u,ORDERS):
                h=z.setdefault(r[head.index("Generation")],[0,0,0])
                first,second=divmod(order[CODES.index(code)],2)
                h[0]+=1
                h[1]+=first
                h[2]+=second
    return {key[:-1]+(keyid(key),):[tuple(sorted(tuple(x) for x in z.values())) for z in v]
            for key,v in groups.items()}


def fiber(g):
    n=sum(t[0] for t in g)
    a=sum(t[1] for t in g)
    b=sum(t[2] for t in g)
    lo=sum(max(0,i+j-h) for h,i,j in g)
    hi=sum(min(i,j) for h,i,j in g)
    return [(n-a-b+x,b-x,a-x,x) for x in range(lo,hi+1)]


def values(s):
    return sum(i>=2 for i in s),sum(i for i in s if i>=2)


def bounds(g,noise=False):
    arr=[g]
    if noise:
        for i,row in enumerate(g):
            for j in (1,2):
                for v in [-1,1]:
                    shifted=list(row)
                    shifted[j]+=v
                    if 0<=shifted[j]<=row[0]:
                        arr.append(g[:i]+(tuple(shifted),)+g[i+1:])
    a,b=zip(*(values(s) for u in arr for s in fiber(u)))
    return min(a),max(a),min(b),max(b)


def random_pair(g):
    p=np.array([1.])
    for n,a,b in g:
        q=[comb(a,x)*comb(n-a,b-x)/comb(n,b) if b-x<=n-a else 0
           for x in range(min(a,b)+1)]
        p=np.convolve(p,q)
    s=fiber(g)
    return float(p[-len(s):]@[values(v)[0] for v in s])


@lru_cache(maxsize=16384)
def from_hist(g):
    n,a,b=[sum(t[i] for t in g) for i in range(3)]
    both=bounds(g)
    u,v=total(a,2)
    x,y=total(n-a,2)
    return dict(count=total(n,4),single=(u+x,v+y),pooled=bounds(((n,a,b),))[:2],
                by_gen=both[:2],one_bit=bounds(g,True)[:2]),random_pair(g),both[2:],n


def plan(c):
    rows=[]
    for key,(g,u,v) in sorted(project(c).items()):
        z,r,cell,n=from_hist(g)
        z=dict(z,order2=bounds(u)[:2],order3=bounds(v)[:2])
        rows.append(dict(zip(WELL,key),n=n,random_pair=r,cells_lo=cell[0],cells_hi=cell[1],
                         **{k+s:y for k in z for s,y in zip(["_lo","_hi"],z[k])}))
    a=pd.DataFrame(rows)
    check(not a.well.duplicated().any(),"well key collision")
    regions=[]
    for key,b in a.groupby(BLOCK):
        for k in RULES:
            lo,hi=b[k+"_lo"],b[k+"_hi"]
            n=4*len(b)
            audit=audit_mask(lo,hi,n//20)
            a.loc[b.index,k+"_review"]=audit.astype(int)
            regions.append(dict(zip(BLOCK,key),rule=k,slots=n,n_cells=b.n.sum(),
                                reviews=audit.sum(),lo=lo.sum()/n,hi=hi.sum()/n,
                                blind_low=lo[~audit].sum()/n,blind_high=hi[~audit].sum()/n))
    for k in RULES:
        a[k+"_review"]=a[k+"_review"].astype(int)
    table("margins",a)
    table("margin_plan",regions)


if __name__=="__main__":
    import sys
    plan(Cache(sys.argv[1]))
