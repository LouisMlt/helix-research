"""Explore missing links, sibling ratios and sensitivity to capture after the locked test."""
from collections import defaultdict
from functools import lru_cache
import numpy as np
import pandas as pd
from .cx011_data import check,table,read,Cache
from .cx011_bound import BLOCK,WELL,records
from .cx011_margin import CODES,values,project,keyid,fiber


def stats(v):
    return (*values(v),sum(x*(x-1) for x in v))


def envelope(sets,n):
    # Dynamic programming, retaining the exact joint K,L range at each attainable K.
    f={0:(0,0)}
    t0=t1=0
    for s in sets:
        u={}
        for i,(l,h) in f.items():
            for a,b,_ in s:
                lo,hi=u.get(i+a,(np.inf,0))
                u[i+a]=(min(l+b,lo),max(h+b,hi))
        f=u
        t0+=min(x[-1] for x in s)
        t1+=max(x[-1] for x in s)
    ref=[(lo/k,hi/k) for k,(lo,hi) in f.items() if k]
    return np.array([[min(f),max(f)],
                     [min(v[0] for v in ref),max(v[1] for v in ref)],
                     [t0/n,t1/n]])


@lru_cache(maxsize=16384)
def gap(g):
    a=[values(v)[0] for v in fiber(g)]
    return max(a)-min(a)


def shuffle(rows):
    # Permute paired code multiset into fixed stratum sizes.
    rng=np.random.default_rng(411)
    samples=[]
    groups=defaultdict(list)
    for k,(g,c,_,_) in rows.items():
        if k[0]!="OCI":
            continue
        v=np.repeat(np.arange(4),c)
        groups[k[:-1]].append((tuple(x[0] for x in g),v))
    while len(samples)<100 or np.std(samples,ddof=1)/np.sqrt(len(samples))>.25:
        for _ in range(100):
            cost=0
            for z in groups.values():
                widths=[]
                for sizes,v in z:
                    p=rng.permutation(v)
                    i=0
                    g=[]
                    for n in sizes:
                        w=p[i:i+n]
                        g.append((n,int((w//2).sum()),int((w%2).sum())))
                        i+=n
                    widths.append(gap(tuple(sorted(g))))
                cost+=sum(np.cumsum(sorted(widths))>len(z)//5)
            samples.append(cost)
    return dict(seed=411,draws=len(samples),mean=np.mean(samples),
                se=np.std(samples,ddof=1)/np.sqrt(len(samples)),
                q025=np.quantile(samples,.025),q975=np.quantile(samples,.975),
                at_most_12=np.mean(np.array(samples)<=12))


def gather(c):
    w=records(c,True)
    p=project(c)
    buy=set(read("margins").query("by_gen_review==1").well)
    rows={}
    for key,v in w.groupby(WELL):
        h=keyid(key)
        k=key[:-1]+(h,)
        cnt=tuple(v.color.value_counts().reindex(CODES,fill_value=0))
        g=p[k][0]
        check(cnt in fiber(g),"fiber")
        rows[k]=(g,cnt,tuple(v.groupby("family").size()),h in buy)
    return rows


def examine(rows):
    by=defaultdict(list)
    for k,r in rows.items():
        if k[0]!="cord":
            by[k[:-1]].append(r)
    out=[]
    for key,block in by.items():
        for rule in ["pooled","by_gen","partial","full","all_labels"]:
            opts=[]
            n=0
            for g,c,allc,buy in block:
                if rule=="pooled":
                    g=(tuple(map(sum,zip(*g))),) if g else ()
                if rule=="all_labels":
                    c=allc
                n+=sum(c)
                known=rule in ("full","all_labels") or (rule=="partial" and buy)
                opts.append({stats(c)} if known else {stats(x) for x in fiber(g)})
            a,b,t=envelope(opts,n)
            out.append(dict(zip(BLOCK,key),rule=rule,wells=len(block),cells=n,
                             k0=a[0],k1=a[1],size0=b[0],size1=b[1],r0=t[0],r1=t[1]))
    d=pd.DataFrame(out)
    table("siblings",d)
    out=[]
    for (s,e,r),v in d.groupby(["source","experiment","rule"]):
        if len(v)!=2:
            continue
        p=v[v.arm=="PBS"].iloc[0]
        j=v[v.arm=="JQ-1"].iloc[0]
        # Absolute bound per changed cell is one success. The per-arm integer
        # certificate below is a sufficient robustness radius, not an attack.
        sep=p.k0*j.wells-j.k1*p.wells
        out.append(dict(source=s,experiment=e,rule=r,ratio_low=j.r0/p.r1,
                        ratio_high=j.r1/p.r0,size_low=j.size0/p.size1,size_high=j.size1/p.size0,
                        safe_relabels=max(-1,int((sep-1)//max(p.wells,j.wells))),
                        required_blank_PBS=max(0,int(np.ceil(p.k0*j.wells/j.k1-p.wells))),
                        density_ratio=j.cells*p.wells/(p.cells*j.wells)))
    table("detection",out)


def siblings(c):
    rows=gather(c)
    examine(rows)
    table("permutation",[shuffle(rows)])


if __name__=="__main__":
    import sys
    siblings(Cache(sys.argv[1]))
