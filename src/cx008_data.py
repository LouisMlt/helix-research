"""Study-specific reductions. No spreadsheet or individual records in Git."""
import csv
import hashlib
from dataclasses import dataclass
from io import BytesIO
from pathlib import Path
import subprocess

import numpy as np
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/cx008"
REPORT = ROOT / "reports/cx008"
ARMS = ("vehicle", "Plk4", "pac", "pac_Plk4", "vin", "vin_Plk4")
BLOCKS = ("Cal51_vin", "Cal51_eri", "231_pac")


def check(ok, label):
    if not ok:
        raise ValueError(label)


def save(path, rows):
    rows = list(rows)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: f"{v:.10g}" if isinstance(v, (float, np.floating)) else v
                             for k, v in row.items()})


def table(name, rows):
    save(OUT / (name + ".tsv"), rows)


def read(name):
    with (OUT / (name + ".tsv")).open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def books(folder, fetch=False, keys=("Z", "C")):
    with (REPORT / "access.tsv").open() as f:
        sources = {r["key"]: r for r in csv.DictReader(f, delimiter="\t")}
    for key in keys:
        path = folder / key
        s = sources[key]
        if fetch and not path.exists():
            folder.mkdir(parents=True, exist_ok=True)
            data = subprocess.check_output(["curl", "--proto", "=https", "--proto-redir",
                                            "=https", "-fsSL", "--max-filesize", s["body"], s["url"]])
            check(hashlib.sha256(data).hexdigest() == s["sha256"], key + " download")
            path.write_bytes(data)
        data = path.read_bytes()
        check(hashlib.sha256(data).hexdigest() == s["sha256"], key + " digest")
        yield load_workbook(BytesIO(data), data_only=True, read_only=True)


def numeric(ws, region):
    a = np.array([[c.value for c in row] for row in ws[region]], float) / 100
    check(np.all(np.isfinite(a)) and a.min() >= 0 and a.max() <= 1, ws.title)
    return a


def daughters(z, reveal=False):
    """4A is transposed by fate. Discard labels and order in the held-out arms."""
    raw = list(z["Figure 4A"].values)
    for arm in range(6):
        for j in range(3):
            i = 12*j + 2*arm
            check(raw[3][i:i+2] == ("live", "dead"), "4A header")
            records = [(v, y) for row in raw[4:] for y, v in enumerate(row[i:i+2])
                       if v is not None]
            dna = np.array([v for v, _ in records], float)/100
            check(np.all(np.isfinite(dna)) and dna.min() > 0, "4A content")
            if arm >= 4 and not reveal:
                yield arm, j, np.sort(dna), None
            else:
                yield arm, j, dna, np.array([y for _, y in records], float)


def spindle(z):
    return numeric(z["Figure 2E"], "B4:M9").reshape(6, 3, 4)


@dataclass
class Block:
    # Rows: vehicle, inhibitor, microtubule drug, combination. Last axis: movies.
    name: str
    counts: np.ndarray  # arms x nonzero K x replicates
    early: np.ndarray
    death: np.ndarray   # only first 3 arms returned on test blocks until reveal

    def omit(self, j):
        return Block(self.name, *(np.delete(a, j, axis=-1)
                                  for a in (self.counts, self.early, self.death)))


def cancer(z, c, reveal=False):
    blocks = [
        Block(BLOCKS[0], numeric(z["Figure 6E"], "B4:M7").reshape(4, 3, 4).transpose(0, 2, 1),
              numeric(z["Figure 6C"], "B4:E6").T, numeric(z["Figure 6F"], "B3:E5").T),
        Block(BLOCKS[1], numeric(c["6D"], "B3:J6").reshape(4, 3, 3),
              numeric(c["6B"], "B3:E5").T, numeric(c["6E"], "B3:E5" if reveal else "B3:D5").T),
        Block(BLOCKS[2], numeric(c["6L"], "B2:M5").reshape(4, 3, 4),
              numeric(c["6H"], "A2:D5").T, numeric(c["6M"], "A2:D5" if reveal else "A2:C5").T)]
    for b in blocks:
        check(np.all(b.counts.sum(axis=1) <= 1), b.name + " K categories")
    return blocks


def audit(z, c):
    data = list(daughters(z))
    p = spindle(z)
    rows = []
    for a, j, x, y in data:
        rows.append(dict(arm=ARMS[a], experiment=j+1, scored=len(x), minimum=x.min(),
                         mean=x.mean(), maximum=x.max(), low=(x <= .8).mean(),
                         deaths="masked" if y is None else int(sum(y)), mass=p[a, j].sum(),
                         early=p[a, j, 1:].sum(), anaphase=p[a, j, 2:].sum(),
                         persistent=p[a, j, 3]))
    table("daughter_inputs", rows)
    rows = []
    for b in cancer(z, c):
        k = b.counts.sum(axis=1)
        for i, label in enumerate(("vehicle", "GSK", "drug", "combo")):
            extra = numeric(c["6K"], "A2:D5").T[i] if b.name == BLOCKS[2] else None
            rows.append(dict(block=b.name, arm=label, movies=len(k[i]), early=b.early[i].mean(),
                             any_k=k[i].mean(), two_up=b.counts[i, 1:].sum(0).mean(),
                             three_up=b.counts[i, 2:].sum(0).mean(), top=b.counts[i, -1].mean(),
                             any_6K="" if extra is None else extra.mean(),
                             max_gap="" if extra is None else abs(k[i]-extra).max(),
                             death=b.death[i].mean() if i < len(b.death) else "masked"))
    table("cancer_inputs", rows)


if __name__ == "__main__":
    import sys
    audit(*books(Path(sys.argv[1])))
