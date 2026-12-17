"""Independent reductions from workbook cells and a second formulation of the mixture bound."""
import math
import statistics
import re
import xlrd
import numpy as np
from scipy.optimize import linprog
from .cx010_data import read, check, EXTRA, Inputs


def median(sheet,j,h):
    return statistics.median(sheet.cell_value(i,j) for i in range(1,sheet.nrows)
                             if h-6 < sheet.cell_value(i,0)<=h)


def verify(c):
    w=xlrd.open_workbook(file_contents=c.get("GH1830"))
    b=w.sheet_by_name("Raw Data")
    log=w.sheet_by_index(1)
    names=["4/4","4/3","3/4","4/2","3/3","3/2","2/3","2/2","UT","2/1"]
    for row,first in [(17,"11/6/18"),(19,"11/13/18"),(21,"11/20/18")]:
        label=str(log.row_values(row))
        check(first in label and "12/4/18" in label,"shared second treatment date")
    check("1:40 PM 12/19/18" in str(log.row_values(5)),"washout time")
    vals=read("history_errors").query("day==21 & landmark==0 & plate==1830 & model=='trend'")
    daily={5:[],7:[],9:[]}
    h=67-1/12
    for col,name in enumerate(names,2):
        js=range(6*(col-2)+1,6*(col-2)+7)
        ratios=[]
        for row,j in zip("BCDEFG",js):
            title=b.cell_value(0,j)
            check(title.startswith(name) and title.endswith("("+row+str(col)+")"),"map")
            ratios.append(math.log2((median(b,j,h+504)+1)/(median(b,j,h)+1)))
        check(abs(statistics.mean(ratios)-vals[vals.col==col].outcome.item())<1e-8,"release")
        if col in daily:
            daily[col]=[sum(median(b,j,h+24*d) for j in js) for d in range(22)]
    # Minimize symmetric relative residual by LP instead of log-radius bisection.
    a=np.column_stack([daily[7],daily[9]])/np.array(daily[5])[:,None]
    u=np.c_[np.vstack([a,-a]),-np.ones(44)]
    sol=linprog([0,0,1],u,np.repeat([1,-1],22))
    e=np.log2((1+sol.fun)/(1-sol.fun))/4
    q=read("profiles").query("setting=='raw' & omit=='-' & through==21 & middle=='4/2'")
    check(sol.success and np.allclose(q.required,e,atol=1e-7),"mixture error")
    # Explicitly test the two extreme coordinates without the variable substitution.
    for r in q.itertuples():
        f,s=a[0]
        for j in [r.low-.0001,r.low,r.high,r.high+.0001]:
            z=2**(2*r.allowance)
            # Original plane (a,b). For given w, the common release M must lie
            # in all three intervals centered on 1, af/w and bs/(1-w).
            centers=np.array([[0,0,1],[f/j,0,0],[0,s/(1-j),0]])
            rws=np.array([i-z*l for i in centers for l in centers])
            mat=np.vstack([a[1:],-a[1:],rws[:,:2]])
            rhs=np.r_[np.repeat([z,-1/z],21),-rws[:,2]]
            ok=linprog([0,0],mat,rhs).success
            check(ok==(r.low<=j<=r.high),"endpoint LP")
    p=read("transfer_forecasts").query("model=='direct'").set_index(["plate","well"])
    obs=read("transfer_observed").set_index(["plate","well"])
    for plate in EXTRA:
        b=xlrd.open_workbook(file_contents=c.get("GH"+str(plate))).sheet_by_index(0)
        h=574.55 if plate==1815 else 696
        for j in range(1,b.ncols):
            key=(plate,re.search(r"\(([B-G]\d+)\)$",b.cell_value(0,j))[1])
            l,m,n=[math.log2(median(b,j,t)+1) for t in (h-72,h,h+168)]
            check(abs(p.loc[key].prediction-7*(m-l)/3)<1e-8,"transfer input")
            check(abs(obs.loc[key].observed-(n-m))<1e-8,"transfer outcome")
    print("Independently checked 60 release wells, 384 direct forecasts and mixture limits.")


if __name__=="__main__":
    import sys
    verify(Inputs(sys.argv[1]))
