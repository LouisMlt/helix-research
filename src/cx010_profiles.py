"""Two unknown recovery profiles. Post hoc partial identification from aggregate counts."""
import numpy as np
import pandas as pd
from scipy.optimize import linprog
from .cx010_reader import series, at, STOP
from .cx010_data import table, check, Inputs
from .cx010_stress import necessary

HIST={5:"4/2",7:"3/2",9:"2/2"}
EPS=[.1,.25]


def interval(x,y,e):
    """x has fast and slow columns, y is candidate middle. Day zero is the first row.

    Variables are u=a/Y0, v=b/Y0, t=1/Y0 and w=a*F0/Y0 for adjusted counts.
    Scale by observed y0 internally. The output is a dimensionless share.
    """
    x,y=np.asarray(x,float),np.asarray(y,float)
    if np.min(x)<=0 or np.min(y)<=0 or e<0:
        raise ValueError("positive trajectories required")
    x=x/y[0]
    y=y/y[0]
    q=2.**e
    A=[[x[0,0]/q,0,0,-1],[-x[0,0]*q,0,0,1],[0,x[0,1]/q,0,1],[0,-x[0,1]*q,0,-1]]
    b=[0,0,1,-1]
    for (f,s),m in zip(x[1:],y[1:]):
        A.extend([[f,s,-m*q*q,0],[-f,-s,m/q**2,0]])
        b.extend([0,0])
    bounds=[(0,None),(0,None),(1/q,q),(0,1)]
    vals=[]
    for sign in [1,-1]:
        res=linprog([0,0,0,sign],A,b,bounds=bounds)
        check(res.status in [0,2],"fractional program")
        if not res.success:
            return np.nan,np.nan
        vals.append(res.x[3])
    return tuple(vals)


def profile(c):
    curves,diag,yields=[],[],[]
    for name,width,alt in [("raw",6,False),("3h",3,False),("12h",12,False),("corrected",6,True)]:
        data=[]
        h=STOP[1830]
        for m,t,x in series(c,1830,h+33*24,alt):
            if m["col"] not in [5,7,9,11]:
                continue
            r=np.median(x[t<=1])
            release=at(t,x,h,width)
            for d in range(34):
                value=at(t,x,h+d*24,width)
                data.append(dict(col=m["col"],history=m["history"],day=d,row=m["well"][0],
                                 count=value,start=r,release=release))
        u=pd.DataFrame(data)
        check((u["count"]>0).all(),"positive daily counts")
        if name=="raw":
            curves=u.copy()
            curves["log_ratio"]=np.log2((u["count"]+1)/(u.release+1))
            table("trajectories",curves[["history","row","day","log_ratio"]])
        for skip in (["-"]+list("BCDEFG") if name=="raw" else ["-"]):
            s=u[u.row!=skip]
            a=s.groupby(["day","col"])["count"].sum().unstack()
            for col in a.columns:
                block=s[(s.col==col)&(s.day==0)]
                for d in [0,7,14,21,28,33]:
                    rate=a.loc[d,col]/a.loc[0,col]
                    rr=a.loc[d,7]/a.loc[0,7]/rate
                    yields.append(dict(setting=name,omit=skip,col=col,day=d,
                        start=block.start.mean(),release=block.release.mean(),end=a.loc[d,col]/len(block),
                        retained=a.loc[0,col]/block.start.sum(),per_release=rate,
                        per_start=a.loc[d,col]/block.start.sum(),ratio=rr))
            for d in [7,14,21,28,33]:
                for j in HIST:
                    x=a.loc[:d,[i for i in [7,9,5] if i!=j]].to_numpy()
                    y=a.loc[:d,j].to_numpy()
                    e=necessary(x,y)
                    for tol in EPS:
                        low,high=interval(x,y,tol)
                        check(np.isfinite(low)==(e<=tol+1e-8),"feasibility")
                        diag.append(dict(setting=name,omit=skip,through=d,middle=HIST[j],required=e,
                                         allowance=tol,feasible=np.isfinite(low),low=low,high=high))
    table("profiles",diag)
    table("pools",yields)


if __name__=="__main__":
    import sys
    profile(Inputs(sys.argv[1]))
