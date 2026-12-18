"""Audit denominators before inferring an effective hit per segregating unit."""
import numpy as np
from openpyxl.utils import column_index_from_string as col
from .cx012_forecast import Data,save

BASE=[
 ("Extended Figure9","HeLa","DHFR","OP","VW",["vehicle","dBET6"]),
 ("Figure1","SNU16","MYC","BC","NO",["vehicle","A485"]),
 ("Figure1","SNU16","FGFR2","FG","RS",["vehicle","A485"]),
 ("Figure2","MSTO211H","MYC","CDEF","JKLM",["pre_ctrl","pre_dBET6","post_ctrl","post_dBET6"]),
 ("Figure2","MSTO211H","MYC","QRS","WXY",["combo_ctrl","AU15330","combo"])
]


def panels(c,spec=BASE):
    book=c.book("regdat2")
    for title,line,gene,x,y,names in spec:
        w=list(book[title].values)
        for j,k,name in zip(x,y,names,strict=True):
            def values(s):
                a=[r[col(s)-1] for r in w if isinstance(r[col(s)-1],(int,float))]
                return np.array(a,float)
            yield dict(panel=title,line=line,gene=gene,arm=name),values(j),values(k)/100


def audit(c):
    rng=np.random.default_rng(126)
    rows=[]
    for key,d,f in panels(c):
        assert np.all((d>=0)&(d==np.floor(d))) and np.all((0<=f)&(f<=1))
        ok=len(d)==len(f) and np.array_equal(d==0,f==0)
        frac=0
        if ok and np.any(f>0):
            x=d[f>0]/f[f>0]
            frac=(abs(x-np.round(x))<=.05).mean()
        # Even with unpaired marginal samples the population mean of sqrt(D*f)
        # cannot exceed sqrt(E D * E f) if both measure the asserted quantities.
        u=rng.choice(d,(4000,len(d))).mean(1)
        v=rng.choice(f,(4000,len(f))).mean(1)
        l,h=np.quantile(np.sqrt(u*v),[.025,.975])
        rows.append(dict(**key,count_n=len(d),percent_n=len(f),count_zero=sum(d==0),
                         percent_zero=sum(f==0),match=ok,integer_fraction=frac,
                         eligible=bool(ok and frac>=.95),mean_count=d.mean(),mean_fraction=f.mean(),
                         cs=np.sqrt(d.mean()*f.mean()),lo=l,hi=h))
    save("detachment",rows)


if __name__=="__main__":
    import sys
    audit(Data(sys.argv[1]))
