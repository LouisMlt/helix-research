"""Read the predeclared panels without redistributing publisher workbooks."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import csv
import subprocess

from openpyxl import load_workbook
import numpy as np

OUT = Path("results/cx007")
DOC = Path("reports/cx007")
MODEL = Path("models/cx007")
CACHE = Path("build/raw/cx007")
SELECT = Path("build/cx007/selection")


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def rows(path):
    with Path(path).open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def result(name):
    return rows(OUT / (name+".tsv"))


def write(path, items):
    path.parent.mkdir(parents=True, exist_ok=True)
    records = list(items)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=records[0].keys(), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for rec in records:
            writer.writerow({k: format(v, ".10g") if isinstance(v, (float, np.floating)) else v
                             for k, v in rec.items()})


def table(name, items):
    write(OUT / (name+".tsv"), items)


def source(key, folder=CACHE, fetch=False):
    ledger = DOC.parent/"cx006/additional-access.tsv" if key == "g16" else DOC/"access.tsv"
    rec = next(r for r in rows(ledger) if r["key"] == key)
    require(rec["http"] == "200" and rec["curl"] == "0", "Unavailable source")
    path = folder / key
    if not path.exists() and fetch:
        b = subprocess.check_output(["curl", "-fsSL", "--proto", "=https", "--proto-redir",
                                     "=https", "--max-time", "75", "--max-filesize",
                                     rec["body"], rec["url"]])
        require(sha256(b).hexdigest() == rec["sha256"], "Unexpected download "+key)
        folder.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b)
    b = path.read_bytes()
    require(sha256(b).hexdigest() == rec["sha256"], "Changed source "+key)
    return b


def experiments(dirpath=CACHE, fetch=False, train_only=False):
    out = {}
    for key in (["m17"] if train_only else ["m17", "m20"]):
        book = load_workbook(BytesIO(source(key, dirpath, fetch)), read_only=True, data_only=True)
        spec = ([("WT", "Fig 2c", 13, 4), ("KO", "Fig 2d", 13, 3)] if key == "m17" else
                [("Swiss", "Extended Data Fig 2c", 12, 3), ("U2OS", "Extended Data Fig 2d", 12, 3)])
        for label, sheet, first, header in spec:
            ws = book[sheet]
            require("experiment" in ws.cell(header-1, first-3).value, "Expected experiment means")
            for j, (drug, marker) in enumerate(zip("NPD", ("Nocod", "Paclitaxel", "Discodermolide"))):
                if train_only and j:
                    continue
                require(marker in ws.cell(header, first+j).value, "Wrong compound")
                ys = [v for (v,) in ws.iter_rows(min_row=header+1, min_col=first+j,
                      max_col=first+j, values_only=True) if v is not None]
                require(len(ys) == 3 and min(ys) > 0, (label, drug, "Three positive averages required"))
                out[label, drug] = np.asarray(ys)
        if not train_only:
            for label, sheet in ([("WT", "Fig 2h")] if key == "m17" else [
                    ("Swiss", "Extended Data Fig 2i"), ("U2OS", "Extended Data Fig 2j")]):
                ws = book[sheet]
                require("Paclitaxel" in ws["C2"].value and "Discodermolide" in ws["D2"].value,
                        "Wrong p-MLC inputs")
                for i, drug in enumerate("VPD", 2):
                    ys = np.asarray([ws.cell(j, i).value for j in range(3, 7)], dtype=float)
                    require(np.isfinite(ys).all(), "p-MLC row changed")
                    out[label, "M"+drug] = ys
        book.close()
    return out


def rho():
    raw = rows("results/cx006/rho_signal.tsv")
    return np.array([next(float(r["minus_vehicle"]) for r in raw if
                          r["genotype"] == g and r["stimulus"] == d)
                     for d in ("Nocodazole", "Taxol", "Discodermolide")
                     for g in ("WT", "KO") if (d, g) != ("Discodermolide", "KO")])


ARMS = ("WT_N", "KO_N", "WT_P", "KO_P", "WT_D", "KO_D")
SWITCHES = ("bulk", "gate", "difference", "switch", "loss", "stress", "polymer")


def drivers(r):
    n, kn, p, kp, d = r
    return dict(bulk=np.array([1, kn/n, p/n, kp/n, d/n, 0]),
                gate=np.array([1, 0, p/n, 0, d/n, 0]),
                difference=np.array([1, 0, (p-kp)/(n-kn), 0, 0, 0]),
                switch=np.array([1, 0, 1, 0, 0, 0]),
                loss=np.array([1, 0, 0, 0, 0, 0]),
                stress=np.ones(6), polymer=np.array([1, 1, 0, 0, 0, 0]),
                null=np.zeros(6))
