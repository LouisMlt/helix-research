"""Prior observation. Compare denominators and order of aggregation."""
from io import BytesIO
import numpy as np
from .cx009_pair import layout, RUNS
from .cx010_data import Inputs, check, table


def audit(c):
    m = layout(c)
    check(m[22]==(1,"D4",("Gem",30),(None,None)), "Gem")
    check(m[49]==(2,"D6",("Palbo",50),("Gem",30)), "Pair")
    check(all(m[i][1]=="A1" for i in [1,26]), "vehicles")
    data = []
    for run in RUNS:
        def array(tag):
            return np.loadtxt(BytesIO(c.get(tag+str(run))),delimiter=",",skiprows=1).T
        n = array("G")
        f = array("X")/100
        check(np.all(n[0]==n[25]) and np.allclose(n[0],np.arange(193)/2),"clock")
        for t in range(4,97):
            def med(a):
                return np.median(a[:,2*t-8:2*t+1],axis=1)
            base = np.median(n[:,:3],axis=1)
            base[base==0] = 1
            g = med(n)/base
            adj = g[1]/g[26]
            for label,y in [("separate",g*(1-med(f))),("together",med(n*(1-f))/base)]:
                raw = y[49]/y[22]
                data.append(dict(run=run,hour=t,method=label,gem_total=g[22],pair_total=g[49],
                                 gem=y[22],pair=y[49],vehicle1=g[1],vehicle2=g[26],raw=raw,
                                 common=(y[49]/g[1])/(y[22]/g[1]),adjusted=raw*adj,
                                 gem_adj=y[22]/g[1],pair_adj=y[49]/g[26]))
    table("audit", data)


if __name__=="__main__":
    import sys
    audit(Inputs(sys.argv[1]))
