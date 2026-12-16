"""Fourth-week prediction scoring and exact minimal log-convexity repairs."""
from itertools import combinations
import numpy as np
import pandas as pd
from .cx009_data import read, table, Cache, check
from .cx009_late import samples, MODELS, KEY, CAP


def repair(y):
    """Minimum uniform perturbation to a convex sequence on equally spaced knots."""
    return max([0.] + [(y[j]-((k-j)*y[i]+(j-i)*y[k])/(k-i))/2
                       for i, j, k in combinations(range(len(y)), 3)])


def observed(cache):
    for ids, v, flag in samples(cache, True):
        # Keep raw counts until the predeclared cap. Bound tests use original scale.
        check(min(v) > 0, "nonpositive reading")
        yield dict(**ids, count=v[-1], high=v[-1] >= 30000, any_high=max(v) >= 30000,
                   flagged=flag, obs=min(CAP, np.log2(1+v[-1])), d=repair(np.log2(v)),
                   last=repair(np.log2(v[1:])), prev=repair(np.log2(v[:3])))


def metric(x, keys, label):
    e = x[keys].sub(x.obs, axis=0)
    def reduce(z):
        return z.groupby([x.line, x.plate, x.gap]).mean().groupby("line").mean()
    a, b = reduce(e.abs()), reduce(e)
    for line in list(a.index)+["all"]:
        for k in keys:
            yield dict(case=label, line=line, model=k, n=len(x if line == "all" else x[x.line == line]),
                       mae=a[k].mean() if line == "all" else a.loc[line, k],
                       signed=b[k].mean() if line == "all" else b.loc[line, k])


def evaluate(cache):
    def get(key):
        return pd.DataFrame(read(key)).replace("NA", np.nan).apply(
            lambda z: z if z.name in ["line", "plate", "well"] else z.astype(float))
    p = get("late_predictions")
    t = p.merge(pd.DataFrame(observed(cache)), on=KEY, validate="one_to_one")
    check(len(t) == len(p) == 204, "well keys")
    t["under"] = np.log2(1+t["count"]) < t.lower - 1e-8
    t["under_cap"] = t.obs < t.lower.clip(upper=CAP) - 1e-8
    s = t.groupby(KEY[:3])["count"].mean().reset_index()
    u = get("late_population").merge(s, on=KEY[:3], validate="one_to_one")
    check(len(u) == 17, "schedule keys")
    u["obs"] = np.minimum(CAP, np.log2(1+u["count"]))
    u["gain"] = abs(u.single-u.obs)-abs(u.distributed-u.obs)
    table("late_schedules", u.drop(columns="count").to_dict("records"))
    scores, stats = [], []
    for case, w in [("primary", t), ("no_drop", t[~t.flagged]), ("no_cap", t[~t.high]),
                    ("clean", t[~t.flagged & ~t.any_high]), ("valid50", t[t.valid50 == 1])]:
        scores.extend(metric(w, MODELS, case))
        for line in ["all"]+sorted(w.line.unique()):
            q = w if line == "all" else w[w.line == line]
            r = dict(case=case, line=line, n=len(q), drops=q.flagged.sum(), caps=q.high.sum(),
                     mix50=q.valid50.sum(), lower_fail=q.under.sum(), capped_fail=q.under_cap.sum())
            for k in ["prev", "last", "d"]:
                r[k+"_median"] = q[k].median()
                for v in [0, .1, .25]:
                    r[k+"_gt"+str(v)] = (q[k] > v+1e-10).sum()
            for B in [4, 8, 16]:
                hi = q["upper"+str(B)]
                r["feasible"+str(B)] = hi.notna().sum()
                r["inside"+str(B)] = ((np.log2(1+q["count"]) <= hi+1e-8) & ~q.under).sum()
            stats.append(r)
    for case in ["primary"]+sorted(u.plate.unique()):
        scores.extend(metric(u[u.plate != case], ["single", "distributed"], case))
    table("late_scores", scores)
    table("late_bounds", stats)


if __name__ == "__main__":
    import sys
    evaluate(Cache(sys.argv[1]))
