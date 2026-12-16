"""Condition transfer using only the early subtree in the new coded plate."""
from collections import defaultdict
from itertools import product
import numpy as np
from .cx009_data import Cache, check, table
from .cx009_tree import record, count

MODELS = ["persist", "hazard", "growth", "pool", "hist", "iid", "mean", "shared", "phase", "maxdep"]
KEY = ["run", "well", "field", "id"]
STATES = list(product(range(3), range(2)))


def census(sheet, i, node=1, depth=0):
    # Traverse only divisions observed by the landmark. Future event values
    # are used only as inequalities, with no check based on the completed tree.
    j = 1+3*depth
    t, d, b = sheet[i][j:j+3]
    check(t is not None, "missing early cell")
    if d is not None and d <= 96:
        return {}
    if b is None or b > 96:
        return {node:(min(2, depth), int(t <= 96 and t != d))}
    check(depth < 4, "truncated branch")
    offset = 2**(2-depth)
    l = census(sheet, i-int(np.ceil(offset)), 2*node, depth+1)
    r = census(sheet, i+int(offset), 2*node+1, depth+1)
    return {**l, **r}


def fails(tree, node):
    _, d, b = tree[node]
    if d is not None:
        return d <= 180
    return b <= 180 and fails(tree, 2*node) and fails(tree, 2*node+1)


def cohort(cache, training=False, score=False):
    for k, s in sorted(cache.entries.items()):
        name = s["url"].split("/")[-1]
        if not (name.startswith("AU00") and name.endswith(".xlsx")):
            continue
        batch, well, field, *_ = name[:-5].split("_")
        if not batch.endswith("01" if training else "02"):
            continue
        sheet = list(cache.book(k).values)
        end = sheet[1][sheet[0].index("exp_time")]
        check(end > 180, "censoring")
        for i, row in enumerate(sheet):
            if row[0] is None or row[1] is None:
                continue
            meta = dict(run=int(batch[4]), well=well, field=k, id=int(row[0]))
            cells = census(sheet, i)
            tree = record(sheet, i, end) if training or score else None
            if tree:
                check(count(tree, 96)["n"] == len(cells), "landmark count")
                check(all(fails(tree, a) for a in cells) == (count(tree, 180)["n"] == 0),
                      "complete family loss")
            yield meta, cells, tree


def estimate(cache):
    groups = defaultdict(list)
    for m, cells, tree in cohort(cache, training=True):
        lost = fails(tree, 1)
        groups["pool"].append(lost)
        groups[f"n{min(4,len(cells))}"].append(lost)
        for node, (d, s) in cells.items():
            value = fails(tree, node)
            groups["iid"].append(value)
            groups[f"g{d}s{s}"].append(value)
    q = {k:(sum(y)+.5)/(len(y)+1) for k,y in groups.items()}
    table("early_rates", [dict(group=k, n=len(groups[k]), events=sum(groups[k]), risk=q[k])
                          for k in sorted(q)])
    return q


def predict(cache):
    q = estimate(cache)
    groups = defaultdict(list)
    for m, cells, _ in cohort(cache):
        groups[m["run"],m["well"]].append((m,cells))
    rows = []
    for group in groups.values():
        sizes = np.array([len(cells) for m,cells in group])
        z = np.mean(sizes == 0)
        growth = np.exp(-sizes.mean()**(180/96))
        # Allocate the aggregate Poisson prediction among unresolved families
        # only when feasible. Otherwise lower-bound by known complete losses.
        for m,cells in group:
            n = len(cells)
            if not n:
                r = dict.fromkeys(MODELS,1.)
            else:
                pr = [q[f"g{d}s{s}"] for d,s in cells.values()]
                r = dict(persist=0., hazard=1-(1-z)**(180/96-1), growth=max(0.,(growth-z)/(1-z)),
                         pool=q["pool"], hist=q[f"n{min(4,n)}"], iid=q["iid"]**n,
                         mean=q["iid"]**sizes[sizes > 0].mean(), shared=q["iid"],
                         phase=np.prod(pr), maxdep=min(pr))
            rows.append(dict(**m, alive=int(n > 0), **r, unconditional_growth=growth,
                             raw_pool=q["pool"]))
    table("early_predictions",rows)


if __name__ == "__main__":
    import sys
    predict(Cache(sys.argv[1]))
