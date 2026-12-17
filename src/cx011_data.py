"""Pinned numerical sources, kept outside Git."""
from pathlib import Path
from io import BytesIO
from hashlib import sha256
import subprocess
import pandas as pd
import numpy as np
from openpyxl import load_workbook
from .cx009_data import ROOT, rows, check

REP=ROOT/"reports/cx011"
OUT=ROOT/"results/cx011"


def table(k,x):
    OUT.mkdir(exist_ok=True,parents=True)
    pd.DataFrame(x).to_csv(OUT/(k+".tsv"),sep="\t",index=False,float_format="%.10g",na_rep="NA")


def read(k):
    return pd.read_csv(OUT/(k+".tsv"),sep="\t")


class Cache:
    def __init__(self,path,fetch=False):
        self.path=Path(path)
        self.fetch=fetch
        keys=["amldat","chdata","bfm","bfmix","GH1830","GH1820","GH1831"]
        self.idx={r["key"]:r for d in ["cx010","cx011"] for r in rows(ROOT/"reports"/d/"access.tsv")
                  if r["key"] in keys}
        check(set(keys)==set(self.idx),"ledger")

    def get(self,k):
        f=self.path/k
        r=self.idx[k]
        if not f.exists() and self.fetch:
            self.path.mkdir(exist_ok=True,parents=True)
            data=subprocess.check_output(["curl","-fsSL","--proto","=https","--proto-redir","=https",
                                          "--max-filesize",r["body"],r["url"]])
            check(sha256(data).hexdigest()==r["sha256"],"download "+k)
            f.write_bytes(data)
        b=f.read_bytes()
        check(sha256(b).hexdigest()==r["sha256"],"digest "+k)
        return b

    def book(self,k):
        return load_workbook(BytesIO(self.get(k)),read_only=True,data_only=True)
