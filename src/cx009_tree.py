"""Read hand-linked AU565 families by native file prefix and template position."""
from collections import Counter
import numpy as np
import pandas as pd
from .cx009_data import check

ARMS = ["control", "B6", "C5", "D5", "C3", "C4", "D3"]
TIMES = (144, 180)


def record(sheet, center, end):
    # The binary template has offsets +/-4, +/-2, +/-1 and finally -1 or 0.
    tree = {}
    for depth in range(5):
        h = 2**(4-depth)
        for k in range(2**depth):
            i = center-8+k*h+h//2
            j = 1+3*depth
            t, d, b = sheet[i][j:j+3]
            if t is None:
                check(d is None and b is None, "partial")
                continue
            check((d is None) != (b is None), "event")
            term = b if d is None else d
            node = k+2**depth
            check(node == 1 or node//2 in tree, "ancestry")
            start = 1 if node == 1 else tree[node//2][2]
            check(start is not None and start <= t <= term <= end, "order")
            tree[node] = (t, d, b)
    for k, (_, d, b) in tree.items():
        div = d is None and b < end
        check((2*k in tree) == (2*k+1 in tree), "half_pair")
        check((2*k in tree) == div or b == end, "censor")
    return tree


def count(tree, frame):
    def alive(node):
        t, d, b = tree[node]
        if d is not None:
            return int(d > frame)
        if b > frame:
            return 1
        return alive(2*node)+alive(2*node+1)
    t, d, b = tree[1]
    div = b is not None and b <= frame
    deads = sum(d is not None and d <= frame for _, d, _ in tree.values())
    births = sum(b is not None and b <= frame for _, _, b in tree.values())
    n = alive(1)
    check(n == 1+births-deads and 0 <= n <= 16, "accounting")
    return dict(frame=frame, n=n, sg=int(t == 1), lost=int(d is not None and d <= frame),
                dt=b if div else 0, x=alive(2) if div else -1, y=alive(3) if div else -1,
                deaths=deads, divisions=births)


def load(cache, runs):
    audit, records = [], []
    for key, src in sorted(cache.entries.items()):
        name = src["url"].split("/")[-1]
        if not name.startswith("AU00") or not name.endswith(".xlsx"):
            continue
        batch, well, field, *_ = name[:-5].split("_")
        run = int(batch[4])
        if not batch.endswith("01"):
            continue
        if run not in runs:
            continue
        arm = "control" if well in ("A5", "A3") else well
        check(arm in ARMS and batch.endswith("01"), "conditions")
        s = list(cache.book(key).values)
        end = s[1][s[0].index("exp_time")]
        check(end > max(TIMES) and s[0][1:16] == ("Transition", "Death", "Division")*5,
              "header")
        q = Counter()
        for i, row in enumerate(s):
            if row[0] is None:
                continue
            check(i % 18 == 9, "template spacing")
            if row[1] is None:
                q["empty"] += 1
                continue
            try:
                tree = record(s, i, end)
                a = [count(tree, t) for t in TIMES]
            except ValueError as e:
                q[str(e)] += 1
                continue
            q["valid"] += 1
            q["cells"] += len(tree)
            for r in a:
                records.append(dict(run=run, arm=arm, well=well, field=well+"_"+field, **r))
        audit.append(dict(run=run, source=key, arm=arm, frames=end, valid=q["valid"],
                          cells=q["cells"], empty=q["empty"],
                          errors=",".join(f"{k}={q[k]}" for k in sorted(q.keys()-{"valid","empty","cells"})) or "none"))
    return pd.DataFrame(records), audit
