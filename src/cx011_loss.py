"""Post-reveal moment diagnostics. Conditional on the set of represented wells."""
import numpy as np
from .cx011_data import read,table,check,Cache
from .cx011_bound import records
from .cx011_margin import CODES


def pool(block,arm,all_labels):
    a=block[block.arm==arm]
    names=a.well.unique()
    if not all_labels:
        a=a[a.color.isin(CODES)]
    cnt=a.groupby(["well","family"]).size().unstack(fill_value=0).reindex(names,fill_value=0).values
    gen=a.groupby(["well","g"]).size().unstack(fill_value=0).reindex(
        index=names,columns=range(6),fill_value=0).values
    n=cnt.sum(axis=1)
    check(np.array_equal(n,gen.sum(axis=1)),"generation support")
    return np.c_[n,(cnt*(cnt-1)).sum(axis=1),n*(n-1),(cnt>=2).sum(axis=1),gen],cnt


def metrics(a,b):
    # a is the lower-count arm, b the other. Divide by the observed well count.
    d=a[...,0]/b[...,0]
    r=(a[...,1]/a[...,0])/(b[...,1]/b[...,0])
    h=(a[...,1]/a[...,2])/(b[...,1]/b[...,2])
    f=a[...,4:]/a[...,:1]-b[...,4:]/b[...,:1]
    return np.stack([d,r,h,r/d,f@np.arange(6),np.abs(f).sum(axis=-1)/2,
                     a[...,3]/b[...,3]],axis=-1)


def loss(c):
    rng=np.random.default_rng(1284)
    w=records(c,True)
    check(w.groupby(["experiment","well"]).ngroups==1229,"physical identifiers")
    out=[]
    for (s,e),block in w[w.source!="cord"].groupby(["source","experiment"]):
        if block.arm.nunique()!=2:
            continue
        for all_labels in [False,True]:
            x,_=pool(block,"JQ-1",all_labels)
            y,v=pool(block,"PBS",all_labels)
            if x[:,0].mean()>y[:,0].mean():
                x,y=y,x
                _,v=pool(block,"JQ-1",all_labels)
                low="PBS"
            else:
                low="JQ-1"
            m=metrics(x.mean(0),y.mean(0))
            check(0<m[0]<1,"orientation")
            q=m[0]
            cnt=v[v>0]
            thin=np.sum(1-(1-q)**cnt-cnt*q*(1-q)**(cnt-1))/(cnt>=2).sum()
            # Preserve intra-well clustering. Descriptive only, sampling within experiment.
            def draw(z):
                return z[rng.integers(len(z),size=(10000,len(z)))].mean(axis=1)
            boot=metrics(draw(x),draw(y))
            check(np.isfinite(boot).all(),"bootstrap")
            a=dict(source=s,experiment=e,labels="all" if all_labels else "four",
                   numerator=low,k_independent=thin,k_complete=q)
            for k,val,lo,hi in zip(["density","sibling","pair_share","normalized","generation","tv","k_ratio"],
                                   m,*np.quantile(boot,[.025,.975],axis=0)):
                a[k]=val
                a[k+"_lo"]=lo
                a[k+"_hi"]=hi
            out.append(a)
    table("loss",out)


if __name__=="__main__":
    import sys
    loss(Cache(sys.argv[1]))
