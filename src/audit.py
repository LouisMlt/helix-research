"""Small standard-library cross-check of the published RNA and model summaries."""
import argparse
import csv
import gzip
import json
import math
from itertools import product
from pathlib import Path
from statistics import fmean, median

from .model import rates

GROUPS = ("KP1.N", "KP1.Y", "R3.N", "R6.N", "R7.N")
GENES = Path("data/panel").read_text().split()


def read_table(name):
    with Path("results", name + ".tsv").open() as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def check(value, reference, label):
    if not math.isclose(value, float(reference), rel_tol=1e-7, abs_tol=1e-9):
        raise ValueError(f"{label}: calculated {value}, table has {reference}")


def integrate(k, turnover, ttl):
    """Fixed-step classical RK4 in minutes, using the same fluxes as LSODA."""
    dt = 0.01
    state = (5., 0., 0., 0.)

    def slope(y):
        return rates(0, y, k, turnover, ttl, 1)

    def advance(dy, scale):
        return tuple(v + scale * d for v, d in zip(state, dy))

    for step in range(1, 6001):
        a = slope(state)
        b = slope(advance(a, dt / 2))
        c = slope(advance(b, dt / 2))
        d = slope(advance(c, dt))
        state = advance((x + 2*y + 2*z + w for x, y, z, w in zip(a, b, c, d)), dt / 6)
        if min(state) < 0 or abs(sum(state) - 5) > 1e-8:
            raise ValueError(f"Pool constraint failed at step {step}")
        if step in (500, 6000):
            y, det, pd, py = state
            yield dict(ratio=(y + py) / (det + pd + 1e-6), polymerD=pd / (pd + py),
                       bulkD=(det + pd) / 5, polymerMass=(pd + py) / 5)


def audit_model():
    baseline = read_table("model_baseline")
    grid = read_table("sensitivity")
    factors = list(product((.5, 1., 2.), repeat=3))
    if [r["minute"] for r in baseline] != ["5", "60"] or len(grid) != len(factors):
        raise ValueError("Incomplete model results")
    for args, row in zip(factors, grid):
        if tuple(float(row[key]) for key in ("k", "turnover", "TTL")) != args:
            raise ValueError(f"Missing or reordered scenario {args}")
        early, late = integrate(*args)
        if args == (1, 1, 1):
            if abs(early["ratio"] - 10) >= .001:
                raise ValueError("Published five-minute target missed")
            for point, expected in zip((early, late), baseline):
                for key, value in point.items():
                    check(value, expected[key], f"{expected['minute']} min {key}")
        for key in ("polymerD", "bulkD", "polymerMass"):
            check(late[key], row[key], f"{args} {key}")


def audit_summary():
    rows = read_table("expression")
    if [(r["group"], r["gene"]) for r in rows] != list(product(GROUPS, GENES)):
        raise ValueError("Incomplete or reordered expression panel")
    means = {(r["gene"], r["group"]): float(r["CPM"]) for r in rows}
    for r in rows:
        gene, group = r["gene"], r["group"]
        value = means[gene, group]
        if not 0 <= float(r["minCPM"]) <= value <= float(r["maxCPM"]):
            raise ValueError(f"Invalid CPM range for {gene} {group}")
        fc = math.log2((value + .5) / (means[gene, GROUPS[0]] + .5))
        check(fc, r["log2FC"], f"{gene} {group}")
    for path in ("README.md", "reports/scientific-report.md"):
        lines = Path(path).read_text().splitlines()
        for gene in ("Stmn2", "Matcap1"):
            expected = "|" + gene + "|" + "|".join(f"{means[gene, g]:.2f}" for g in GROUPS) + "|"
            if expected not in lines:
                raise ValueError(f"{path} differs from the {gene} results")
    return rows


def replay_counts(rows):
    """Recalculate all panel statistics from GSE157715 with the committed ID map."""
    ids = {r["Ensembl"]: r["gene"] for r in read_table("identifiers")}
    panel, seen = {}, set()
    with gzip.open("build/raw/counts.gz", "rt") as stream:
        reader = csv.reader(stream, delimiter="\t")
        labels = [name.split(".", 1)[1] for name in next(reader)[1:]]
        groups = {g: [i for i, label in enumerate(labels) if label == g] for g in GROUPS}
        if len(labels) != 15 or any(len(indices) != 3 for indices in groups.values()):
            raise ValueError("Unexpected library labels")
        totals = [0] * len(labels)
        ratios = [[] for _ in labels]
        for gene, *fields in reader:
            counts = list(map(int, fields))
            if len(counts) != 15 or min(counts) < 0 or gene in seen:
                raise ValueError(f"Invalid counts for {gene}")
            seen.add(gene)
            if gene in ids:
                panel[ids[gene]] = counts
            totals = [t + x for t, x in zip(totals, counts)]
            if min(counts) > 0:
                gm = math.exp(fmean(map(math.log, counts)))
                for column, x in zip(ratios, counts):
                    column.append(x / gm)
    if len(seen) != 50686 or set(panel) != set(GENES):
        raise ValueError("Incomplete count matrix or gene mapping")
    alternate = [median(column) * fmean(totals) for column in ratios]
    for r in rows:
        counts = panel[r["gene"]]

        def normalized(group, denominators):
            return [counts[i] * 1e6 / denominators[i] for i in groups[group]]

        values = normalized(r["group"], totals)
        for key, fn in (("CPM", fmean), ("minCPM", min), ("maxCPM", max)):
            check(fn(values), r[key], f"{r['gene']} {r['group']} {key}")
        for key, scale in (("log2FC", totals), ("medianRatioFC", alternate)):
            treated = fmean(normalized(r["group"], scale))
            control = fmean(normalized(GROUPS[0], scale))
            check(math.log2((treated + .5) / (control + .5)), r[key], f"{r['gene']} {key}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--counts", action="store_true")
    args = parser.parse_args()
    rows = audit_summary()
    audit_model()
    if args.counts:
        replay_counts(rows)
    print(json.dumps({"scope": "counts" if args.counts else "archive",
                      "expression_rows": len(rows), "scenarios": 27, "integrator": "RK4",
                      "step_minutes": .01, "rtol": 1e-7, "atol": 1e-9}, indent=2))
