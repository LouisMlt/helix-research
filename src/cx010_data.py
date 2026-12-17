"""Small pinned sources and shared reductions."""
from pathlib import Path
import hashlib
import subprocess
import pandas as pd
from .cx009_data import ROOT, rows, check, sources

REP = ROOT/"reports/cx010"
OUT = ROOT/"results/cx010"
PANELS = [1817,1818,1819,1820,1825,1826,1827,1828,1829,1830,1831,1832,1835,1902]
EXTRA = [1815,1910,1911,1919,1920,1907,1908]


def table(k, data):
    OUT.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(data).to_csv(OUT/(k+".tsv"),sep="\t",index=False,float_format="%.10g",na_rep="NA")


def read(k):
    return pd.read_csv(OUT/(k+".tsv"),sep="\t")


class Inputs:
    def __init__(self, path, fetch=False):
        self.path = Path(path)
        keys = {"GH"+str(n) for n in PANELS+EXTRA}
        self.index = {r["key"]: r for r in rows(REP/"access.tsv") if r["key"] in keys}
        self.index.update({k:v for k,v in sources() if "Inter-Treatment_Interval_pt" in k or k in ["G9","G10","G11","X9","X10","X11","map"]})
        check(len(self.index) == len(keys)+13,"missing keys")
        self.fetch = fetch

    def get(self,k):
        r = self.index[k]
        f = self.path/k
        if not f.exists() and self.fetch:
            self.path.mkdir(exist_ok=True,parents=True)
            data = subprocess.check_output(["curl","-fsSL","--proto","=https","--proto-redir","=https",
                                            "--max-filesize",r["body"],r["url"]])
            check(hashlib.sha256(data).hexdigest()==r["sha256"], k)
            f.write_bytes(data)
        data = f.read_bytes()
        check(hashlib.sha256(data).hexdigest()==r["sha256"], k)
        return data

    def book(self,k):
        from openpyxl import load_workbook
        from io import BytesIO
        return load_workbook(BytesIO(self.get(k)),read_only=True,data_only=True).active
