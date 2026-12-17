"""Trace prior-study overlap by physical well, entire time axis and raw-count sensitivity."""
import numpy as np
import xlrd
from .cx010_data import read, table, check, Inputs
from .cx010_reader import at


def audit(c):
    f=read("transfer_forecasts").query("model=='direct'").set_index(["plate","well"])
    obs=read("transfer_observed").set_index(["plate","well"])
    rows=[]
    for k in sorted(c.index):
        if "Inter-Treatment_Interval_pt" not in k:
            continue
        a=list(c.book(k).values)
        p=a[0][0].split()[1]
        h=next(i for i,row in enumerate(a) if row[1]=="Elapsed")
        t=np.array([r[1] for r in a[h+1:]],float)
        b=xlrd.open_workbook(file_contents=c.get(p)).sheet_by_index(0)
        check(np.allclose(t,b.col_values(0,1),rtol=0,atol=1e-6),"same frames")
        check(list(a[h][2:])==b.row_values(0)[1:],"same positions")
        for j,label in enumerate(a[h][2:],2):
            key=(int(p[2:]),label.split("(")[-1].rstrip(")"))
            x=np.array([r[j] for r in a[h+1:]],float)
            u,v,y=[np.log2(1+at(t,x,s)) for s in [624,696,864]]
            pred=(v-u)*7/3
            true=y-v
            rows.append(dict(plate=key[0],well=key[1],frames=len(t),source=k,
                             prior_interval="Int" in label,pred_change=pred-f.loc[key].prediction,
                             obs_change=true-obs.loc[key].observed,raw_error=abs(pred-true),
                             raw_double=true>=1))
    check(len(rows)==324 and sum(r["prior_interval"] for r in rows)==300,"reused series")
    table("overlap",rows)


if __name__=="__main__":
    import sys
    audit(Inputs(sys.argv[1]))
