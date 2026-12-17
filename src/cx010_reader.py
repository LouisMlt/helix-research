"""Map physical identifiers before applying the time mask."""
import re
import xlrd
import numpy as np
import pandas as pd
from .cx010_data import PANELS, check

TEST = (1830,1831,1835)
BT = (1825,1826,1827,1828,1835)
STOP = dict(zip(PANELS,[62,69+25/60,66,57,77+35/60,66,57.25,57.25,62.38,
                        66+55/60,54,63,54,62.4]))
PRIOR = {1817:[2],1818:[],1819:[2,2],1825:[],1826:[2],1827:[2,2],1828:[4],
         1829:[4],1832:[4,4],1902:[4,4,4]}
ID = ["plate","col","well"]
ARM = ["plate","col","history"]


def metadata(p,label):
    well = re.search(r"\(([B-G])(\d+)\)$",label)
    row,col = well[1],int(well[2])
    dose = 35 if p in BT else 75
    if p == 1820:
        if col < 5:
            return
    elif f" Dox {dose} nM " not in label:
        return
    if p == 1830:
        gaps = [] if "UT Ctrl" in label else [int(t) for t in label.split()[0].split("/")]
        check((col==10)==(not gaps) and (col!=11 or gaps==[2,1]),"interval order")
    elif p in (1820,1831,1835):
        if "5XT" in label:
            return
        gaps = [] if ("UT Ctrl" in label or "Untreated" in label) else [int(label.split()[0])]
    else:
        gaps = PRIOR[p]
    prior = [dose]*len(gaps) if p!=1819 else [75,100]
    ages = np.cumsum(gaps[::-1])
    seed = int(re.search(r"(\d+)K cells",label)[1])
    return dict(plate=p,well=row+str(col),col=col,line="BT474" if p in BT else "MCF7",
                seed=seed,history="/".join(map(str,gaps)) or "naive",ever=int(bool(gaps)),
                number=len(gaps),last=gaps[-1] if gaps else 0,
                short=np.sum(np.array(prior[::-1])*2.**(-ages)/dose),
                long=np.sum(np.array(prior[::-1])*2.**(-ages/4)/dose),cumulative=sum(prior)/dose)


def series(cache,p,through,alternate=False):
    book = xlrd.open_workbook(file_contents=cache.get("GH"+str(p)),on_demand=True)
    b = book.sheet_by_index(int(alternate))
    h,ix = (28,1) if alternate else (0,0)
    if p==1830 and not alternate:
        check(b.name=="Raw Data","raw endpoint")
    check(b.cell_value(h,ix)=="Elapsed","elapsed")
    t = np.asarray(b.col_values(ix,h+1),float)
    check(np.all(np.diff(t)>0) and t[0]==0,"axis")
    end = int(np.searchsorted(t,through+1e-8,side="right"))
    for j in range(ix+1,ix+61):
        m = metadata(p,b.cell_value(h,j))
        if m is None:
            continue
        x = np.array([v if isinstance(v,(int,float)) else np.nan
                      for v in b.col_values(j,h+1,h+1+end)])
        yield m,t[:end],x


def at(t,x,h,width=6):
    w = np.isfinite(x)&(t<=h+1e-8)
    a = x[w & (t>h-width+1e-8)]
    if not len(a):
        a = x[w & (t>=h-12)][-1:]
    return np.median(a) if len(a) else np.nan


def measure(cache,panels,landmark,day=None,width=6,offset=1,shift=0,alt=False):
    out = []
    for p in panels:
        zero = STOP[p]+shift
        h = zero+landmark*24
        stop = h if day is None else zero+day*24
        for m,t,x in series(cache,p,stop,alt):
            base = np.median(x[t<=1])
            n = at(t,x,zero,width)
            a,b,c = (at(t,x,h-i*24,width) for i in [0,1,2])
            check(min(base,n,a,b,c)>0 and np.isfinite(base+n+a+b+c),"missing input")
            def log(u):
                return np.log2(u+offset)
            r = dict(**m,start=base,release=n,current=a,seedlog=np.log2(m["seed"]),
                     level=log(a),relative=log(a)-log(base),slope=log(a)-log(b),
                     change=log(a)-2*log(b)+log(c),known=log(a)-log(n),burden=log(n)-log(base))
            if day is not None:
                v = at(t,x,stop,width)
                y = x[(t>=zero)&np.isfinite(x)]
                r.update(end=v,outcome=np.clip(log(v)-log(n),-8,8),
                         drop=int(np.any(y[1:]<.5*y[:-1])),crowded=int(np.any(y>=30000)))
            out.append(r)
    u = pd.DataFrame(out)
    check(not u.duplicated(ID).any() and (u.groupby(ARM).size()==6).all(),"replicates")
    return u
