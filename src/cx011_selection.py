"""Which whole-family deletions could mimic two recorded moments?"""
import numpy as np
from scipy.optimize import linprog
from .cx011_data import check,table,Cache
from .cx011_loss import pool
from .cx011_bound import records


def moments(cnt):
    h=np.bincount(cnt.ravel(),minlength=10)[1:]/len(cnt)
    n=np.arange(1,len(h)+1)
    return h*np.array([n,n*(n-1),n*(n-1)*(n-2)])


def rival(A,b):
    # All size-selective fractional deletion laws, holding mean cell count fixed.
    def limits(i):
        sol=[linprog(s*A[i],A_eq=A[:i],b_eq=b[:i],bounds=(0,1)) for s in [1,-1]]
        check(all(u.success for u in sol),"deletion feasibility")
        return sol[0].fun,-sol[1].fun
    low,high=limits(1)
    # Construct explicit monotone retention: mix the smallest-first fractional
    # knapsack with size-independent retention. Applied when observed r <= 1.
    v=A.sum(axis=1)
    d=b[0]/v[0]
    greedy=np.minimum(A[0],np.maximum(0,b[0]-np.r_[0,np.cumsum(A[0])[:-1]]))
    g=np.divide(greedy,A[0],out=np.zeros_like(greedy),where=A[0]>0)
    check(abs(A[1]@g-low)<1e-8,"greedy")
    w=(b[1]-low)/(v[1]*d-low)
    p=w*d+(1-w)*g
    check(0<=w<=1 and np.allclose((A@p)[:2],b[:2]),"monotone deletion")
    l,h=limits(2)
    return dict(d=d,observed=b[1]/v[1]/d,minimum=low/v[1]/d,maximum=high/v[1]/d,
                uniform_weight=w,third_min=l/d/v[2],third_max=h/d/v[2],third=b[2]/d/v[2],
                third_cell=d*d,**{"keep"+str(i+1):f for i,f in enumerate(p) if A[0,i]})


def select(c):
    w=records(c,True)
    out=[]
    s=[]
    for e,block in w[w.source=="OCI"].groupby("experiment"):
        for all_labels in [False,True]:
            y=pool(block,"PBS",all_labels)[1]
            record=dict(experiment=e,labels="all" if all_labels else "four")
            A=moments(y)
            a=A[0,0]
            cnt=y[y>0]
            if block.arm.nunique()==2:
                b=moments(pool(block,"JQ-1",all_labels)[1])
                out.append(dict(**record,**rival(A,b.sum(axis=1))))
            else:
                b=None
            for q in [.5,.65,.8]+([b.sum(axis=1)[0]/A.sum(axis=1)[0]] if b is not None else []):
                t=np.sum(cnt*q*(1-q)**(cnt-1))/len(y)
                s.append(dict(**record,q=q,control=a,whole=q*a,cell=t,excess=t-a,
                              observed=b[0,0] if b is not None else np.nan))
    table("selective_loss",out)
    table("singletons",s)


if __name__=="__main__":
    import sys
    select(Cache(sys.argv[1]))
