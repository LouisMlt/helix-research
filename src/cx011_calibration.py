"""Independent recovery control in the same paper. Published nominal recovery known."""
from scipy.stats import binom
from .cx011_data import Cache,table,check


def forecast(c):
    w=c.book("amldat").worksheets[13]
    v=[]
    for i,(n,) in enumerate(w.iter_rows(min_row=2,max_col=1,values_only=True),2):
        if n is None:
            continue
        lo,hi=binom.interval(.95,n,.6)
        v.append(dict(row=i,microscope=n,mean=.6*n,single=binom.pmf(1,n,.6),
                      blank=binom.pmf(0,n,.6),low=lo,high=hi,small=int(n<=10)))
    check(len(v)==41,"recovery pairs")
    table("recovery_lock",v)


if __name__=="__main__":
    import sys
    forecast(Cache(sys.argv[1]))
