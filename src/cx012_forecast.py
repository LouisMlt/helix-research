"""Outcome masking, public source integrity and locked predictions."""
from pathlib import Path
import csv
from io import BytesIO
from hashlib import sha256
import subprocess
import numpy as np
import pandas as pd
import openpyxl

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"results/cx012"
REP=ROOT/"reports/cx012"


def save(name,v):
    OUT.mkdir(exist_ok=True,parents=True)
    pd.DataFrame(v).to_csv(OUT/(name+".tsv"),sep="\t",index=False,float_format="%.11g",na_rep="NA")


def read(name):
    return pd.read_csv(OUT/(name+".tsv"),sep="\t")


class Data:
    def __init__(self,path,fetch=False):
        self.home=Path(path)
        self.fetch=fetch

    def book(self,k):
        with (REP/"access.tsv").open() as f:
            rec=next(t for t in csv.DictReader(f,delimiter="\t") if t["key"]==k)
        src=self.home/k
        if not src.exists() and self.fetch:
            self.home.mkdir(parents=True,exist_ok=True)
            data=subprocess.check_output(["curl","-fsSL","--proto","=https","--proto-redir","=https",
                                          "--max-filesize",rec["body"],rec["url"]])
            if sha256(data).hexdigest()!=rec["sha256"]:
                raise ValueError(k)
            src.write_bytes(data)
        data=src.read_bytes()
        if sha256(data).hexdigest()!=rec["sha256"]:
            raise ValueError(k)
        return openpyxl.load_workbook(BytesIO(data),read_only=True,data_only=True)


def pairs(w,training=False,reveal=False):
    key="Fig3d" if training else "Fig6e-f, FigS9d"
    z=[]
    for r in w[key].iter_rows(min_row=2,values_only=True):
        if not r[0]:
            continue
        a,b=r[6],r[12]
        if not all(isinstance(x,(float,int)) and np.isfinite(x) and x>=0 and int(x)==x for x in (a,b)):
            raise ValueError("unscorable foci")
        tag=r[0].removeprefix("Projection_").split("_")
        d=dict(clone=int(tag[0][1:]),hour=-1 if training else int(tag[-1][:-1]),n=a+b)
        if training or reveal:
            d.update(image=r[1],mid=r[2],left=r[4],right=r[10],a=a,b=b,area1=r[5],area2=r[11],
                     intensity1=r[9],intensity2=r[15])
        z.append(d)
    return pd.DataFrame(z)


def fit(a):
    x=1/a.n.to_numpy(float)
    y=((a.a-a.b)/a.n).values**2
    b=max(1.,x@y/(x@x))
    rho=np.clip((1-x)@(y-x)/max(1e-12,(1-x)@(1-x)),0,1)
    return b,rho


def predict(x,b,rho):
    return dict(independent=1/x,packet=np.minimum(1,b/x),common=1/x+rho*(1-1/x))


def forecast(c):
    w=c.book("pldat2")
    train=pairs(w,True)
    future=pairs(w)
    pars=[]
    forecasts=[]
    for i,d in train.groupby("clone"):
        a=d.query("n>0")
        b,rho=fit(a)
        pars.append(dict(clone=i,rows=len(d),positive=len(a),median=a.n.median(),
                         b=b,rho=rho,D2=(((a.a-a.b)/a.n)**2).mean()))
        for (h,n),r in future.query("clone==@i and n>0").groupby(["hour","n"]):
            forecasts.append(dict(clone=i,hour=h,n=n,pairs=len(r),**predict(n,b,rho)))
    save("baseline",pars)
    save("forecast",forecasts)
    r=next(c.book("regdat2")["Figure5"].iter_rows(min_row=6,max_row=6,max_col=14,values_only=True))
    q=np.mean(r[11:14])/np.mean(r[8:11])
    save("erosion_lock",[dict(week=i,constant=q**i,flat=q) for i in range(1,5)])


if __name__=="__main__":
    import sys
    forecast(Data(sys.argv[1]))
