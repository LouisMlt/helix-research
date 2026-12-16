"""Ledger-backed cache and deterministic reductions for CX-009."""
from pathlib import Path
import csv
import hashlib
from io import BytesIO
import subprocess

from openpyxl import load_workbook
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/cx009"
REPORT = ROOT / "reports/cx009"


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def rows(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def read(key):
    return rows(OUT / (key+".tsv"))


def table(key, data):
    data = list(data)
    OUT.mkdir(exist_ok=True, parents=True)
    with (OUT / (key+".tsv")).open("w") as f:
        writer = csv.DictWriter(f, fieldnames=data[0], delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for row in data:
            check(row.keys() == data[0].keys(), key)
            writer.writerow({k: f"{v:.10g}" if isinstance(v, (float, np.floating)) else v
                             for k, v in row.items()})


def sources():
    for s in rows(REPORT/"access.tsv"):
        k = s["key"]
        if k.endswith(".xlsx") or k in {"map", "A5", "tmap", "G9", "X9", "G10", "G11", "X10", "X11"}:
            yield k, s


class Cache:
    def __init__(self, path, fetch=False):
        self.path, self.fetch = Path(path), fetch
        self.entries = dict(sources())
        check(len(self.entries) == len(list(sources())), "Duplicate cache keys")

    def get(self, k):
        s = self.entries[k]
        path = self.path / k
        if not path.exists() and self.fetch:
            self.path.mkdir(exist_ok=True, parents=True)
            data = subprocess.check_output(["curl", "--proto", "=https", "--proto-redir",
                                            "=https", "-fsSL", "--max-filesize", s["body"], s["url"]])
            check(hashlib.sha256(data).hexdigest() == s["sha256"], k+" download")
            path.write_bytes(data)
        data = path.read_bytes()
        check(hashlib.sha256(data).hexdigest() == s["sha256"], k+" digest")
        return data

    def book(self, k):
        return load_workbook(BytesIO(self.get(k)), read_only=True, data_only=True).active
