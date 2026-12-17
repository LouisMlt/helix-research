"""Sharp finite forest envelopes, independent of kinetic or mixture parameters."""
from itertools import product
from functools import lru_cache
import numpy as np
import pandas as pd
from .cx011_data import Cache, table, check

BLOCK=["source","experiment","time","origin","arm"]
WELL=BLOCK+["well"]
METHODS=["total","split","mass","depth","one"]
TABS={3:"cord",8:"OCI",11:"S9k",12:"S9o"}


def records(c,links=False):
    book=c.book("amldat")
    v=[]
    fields=["Experiment","Culture_time","Original_cell","Condition","Well","Generation"]
    if links:
        fields+=["Family","Cell_color"]
    for ix,k in TABS.items():
        sh=book.worksheets[ix]
        it=iter(sh.values)
        head=list(next(it))
        indices=[head.index(i) for i in fields]
        for r in it:
            vals=[r[i] for i in indices]
            if vals[0] is None:
                continue
            check(all(j is not None for j in vals[:5]),"well key")
            g=vals[5]
            g=int(g) if isinstance(g,(int,float)) and int(g)==g and 0<=g<=30 else -1
            v.append([k]+[str(j).strip() for j in vals[:5]]+[g]+vals[6:])
    return pd.DataFrame(v,columns=WELL+["g"]+(["family","color"] if links else []))


def total(n,m):
    return int(n>m),min(n//2,m)


def split(t,b):
    if b<0 or (b==0 and t>0):
        return None
    return total(t,b)


@lru_cache(maxsize=16384)
def depth(g,m=4):
    """Minimum and maximum number of founders with at least two observed leaves."""
    if any(x<0 for x in g):
        return None
    b=m-g.count(0)
    scale=1<<max(g,default=0)
    w=sorted((scale>>x for x in g if x),reverse=True)
    t=len(w)
    if sum(w)>b*scale:
        return None
    hi=min(t//2,b)
    for k in range(hi+1):
        if sum(w[b-k:])<=k*scale:
            return k,hi
    raise ArithmeticError("no attainable lower endpoint")


def envelopes(g,m=4):
    g=tuple(sorted(map(int,g)))
    a=total(len(g),m)
    b=m-g.count(0)
    t=len(g)-g.count(0)
    u=depth(g,m)
    s=split(t,b) if min(g,default=0)>=0 else None
    z=sum(2.**(-j) for j in g if j>0)
    mass=(max(s[0],int(np.ceil(2*z-b))),s[1]) if u else a
    # A single arbitrary corrupted depth. Replacing with depth 30 minimizes load
    # among positive alternatives. A possible true generation zero is separate.
    options=[j for j in [u] if j]
    for i,x in product(range(len(g)),[0,30]):
        p=depth(tuple(sorted(g[:i]+(x,)+g[i+1:])),m)
        if p:
            options.append(p)
    one=(min(q[0] for q in options),max(q[1] for q in options)) if options else a
    return dict(total=a,split=s or a,mass=mass,depth=u or a,one=one),z,u is not None


def audit_mask(lo,hi,maxgap):
    gap=np.asarray(hi)-np.asarray(lo)
    order=np.argsort(-gap,kind="stable")
    keep=np.zeros(len(gap),bool)
    remaining=gap.sum()
    for i in order:
        if remaining<=maxgap:
            break
        remaining-=gap[i]
        keep[i]=True
    return keep


def masked(c):
    w=records(c)
    check("family" not in w and "color" not in w,"blind")
    out=[]
    for key,v in w.groupby(WELL,sort=True):
        e,z,ok=envelopes(v.g)
        r=dict(zip(WELL,key))
        # One-way key hides the original identifier in published forecasts.
        from hashlib import sha256
        r["well"]=sha256("|".join(key).encode()).hexdigest()[:14]
        out.append(dict(**r,n=len(v),invalid=int(not ok),proxy=z,
                        **{k+s:y for k in e for s,y in zip(["_lo","_hi"],e[k])}))
    u=pd.DataFrame(out).sort_values(WELL).reset_index(drop=True)
    rows=[]
    for key,x in u.groupby(BLOCK):
        for k in METHODS:
            lo=x[k+"_lo"]
            hi=x[k+"_hi"]
            n=4*len(x)
            m=audit_mask(lo,hi,n//20)
            u.loc[x.index,k+"_review"]=m.astype(int)
            rows.append(dict(zip(BLOCK,key),model=k,slots=n,wells=len(x),invalid=x.invalid.sum(),
                             lo=lo.sum()/n,hi=hi.sum()/n,review=int(m.sum()),
                             unreviewed_low=lo[~m].sum()/n,unreviewed_high=hi[~m].sum()/n))
    for k in METHODS:
        u[k+"_review"]=u[k+"_review"].astype(int)
    table("anonymous",u)
    table("regions",rows)


if __name__=="__main__":
    import sys
    masked(Cache(sys.argv[1]))
