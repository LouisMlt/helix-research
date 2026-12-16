"""Reserved AU008 scoring. Descriptive mechanism and composition checks in all runs."""
from itertools import product
import numpy as np
import pandas as pd
from .cx009_data import read, table, Cache, check
from .cx009_tree import ARMS, TIMES, load
from .cx009_family import (TRAIN, PAIRS, SUP, hist, contrast, measures, survival,
                           transfer, dist, crossings)


def rps(h, g):
    f = np.cumsum(h)
    return np.mean(np.square(f-(SUP[None, :] >= np.asarray(g)[:, None])).sum(axis=1))


def deletions(t):
    yield "none", t
    for field in sorted(t.field.unique()):
        yield field, t[t.field != field]


def summaries(t):
    rows, sensitivity = [], []
    for frame, (train, runs) in product(TIMES, TRAIN.items()):
        u = t[t.frame == frame]
        p, _ = transfer(u, runs)
        test = u[u.run == 8]
        for (arm, model), h in p.items():
            n = test[test.arm == arm].n
            truth = measures(hist(n))
            prediction = measures(h)
            rows.append(dict(frame=frame, train=train, arm=arm, model=model, roots=len(n),
                             rps=rps(h, n), **{k: prediction[k]-truth[k] for k in prediction}))
        if train != "both" or frame != 180:
            continue
        for field, a in deletions(test):
            if a.arm.nunique() != len(ARMS):
                continue
            for model in sorted({m for _, m in p}):
                signed = [p[k, model][0]-a[a.arm == k].n.eq(0).mean() for k in ARMS]
                sensitivity.append(dict(omit=field, model=model, mae=np.mean(np.abs(signed)),
                                        signed=np.mean(signed)))
    f = pd.DataFrame(rows)
    table("family_errors", rows)
    table("family_omit", sensitivity)
    agg = []
    for group, w in [("all", f), ("treated", f[f.arm != "control"])]:
        for (frame, train, model), a in w.groupby(["frame", "train", "model"]):
            agg.append(dict(frame=frame, train=train, group=group, model=model, bias=a.zero.mean(),
                            **a[["zero", "four", "mean", "p10", "rps"]].abs().mean().to_dict()))
    table("family_scores", agg)


def empirical(t):
    obs, splits, phase, pairs, delta, mix, checks = [], [], [], [], [], [], []
    for (frame, run), a in t.groupby(["frame", "run"]):
        r = dict(frame=frame, run=run)
        p, _ = transfer(a, [run])
        pairs.extend(dict(**r, **x) for x in contrast(p))
        for arm, v in a.groupby("arm"):
            h, lo, hi = dist(v)
            b = v[v.dt > 0]
            m = dict(**r, arm=arm)
            obs.append(dict(**m, founders=len(v), fields=v.field.nunique(),
                            **measures(h["paired"]), direct=v.lost.mean(), divided=len(b),
                            lost_after=b.n.eq(0).sum(), sg=v.sg.mean(),
                            two_zero=b.n.eq(0).mean(), one_zero=(b.x.eq(0) ^ b.y.eq(0)).mean(),
                            daughters_zero=(b.x.eq(0).sum()+b.y.eq(0).sum())/(2*len(b)),
                            lower=lo, upper=hi))
            for model, w in h.items():
                splits.append(dict(**m, model=model, **measures(w), gap=h["paired"][0]-w[0]))
            for sg, g in v.groupby("sg"):
                phase.append(dict(**m, phase=sg, n=len(g), zero_n=g.n.eq(0).sum(),
                                  **measures(hist(g.n)), direct=g.lost.mean(), divisions=(g.dt > 0).sum(),
                                  post=g.n.eq(0).mean()-g.lost.mean()))
        for j, k in PAIRS:
            def law(arm, s):
                return hist(a[(a.arm == arm) & (a.sg == s)].n)
            x, y = [law(j, s)-law(k, s) for s in (0, 1)]
            delta.append(dict(**r, lap=j, gem=k, g1=x[0], sg=y[0], interaction=y[0]-x[0],
                              g1_mean=x@SUP, sg_mean=y@SUP, g1_roots=crossings(x, 0*x),
                              sg_roots=crossings(y, 0*y)))
            if (j, k) != ("D5", "C4"):
                continue
            for prob in [.01, .1, .25, .5, .75, 1.]:
                dg, ds = [float(z@((1-prob)**SUP)) for z in [x, y]]
                mix.append(dict(**r, p=prob, g1=dg, sg=ds, equal_mix=(dg+ds)/2,
                                crossing=dg/(dg-ds) if dg*ds < 0 else "none"))
        for field, z in deletions(a[a.arm.isin(["D5", "C4", "D3"])]):
            w = z.assign(zero=z.n.eq(0)).groupby(["arm", "sg"])[["zero", "lost"]].mean()
            if len(w) != 6:
                continue
            dx, dy = [w.zero["D5", s]-w.zero["C4", s] for s in (0, 1)]
            checks.append(dict(**r, omit=field, g1=dx, sg=dy, interaction=dy-dx,
                               root_d3=w.lost["D3", 0]-w.lost["D3", 1],
                               total_d3=w.zero["D3", 1]-w.zero["D3", 0]))
    for k, x in [("family_observed", obs), ("family_dependence", splits), ("family_order", pairs),
                 ("state_observed", phase), ("state_interactions", delta), ("state_mixtures", mix),
                 ("state_omit", checks)]:
        table(k, x)
    return pd.DataFrame(phase)


def state_score(phase):
    u = pd.DataFrame(read("state_predictions"))
    keys = ["frame", "arm", "phase"]
    for k in u.columns.difference(["arm", "train"]):
        u[k] = u[k].astype(float)
    obs = phase[phase.run == 8][keys+["zero", "mean", "direct"]]
    a = u.merge(obs, on=keys, suffixes=("", "_obs"), validate="many_to_one")
    check(len(a) == len(u), "phase transfer")
    rows = []
    for target, v in [("primary", a[a.arm.isin(["D5", "C4"])]), ("all", a)]:
        for (frame, train), z in v.groupby(["frame", "train"]):
            for m in ["zero", "blind", "offset", "ratio", "direct", "mean"]:
                col = m if m in ("direct", "mean") else "zero"
                err = z[m]-z[col+"_obs"]
                rows.append(dict(frame=frame, train=train, target=target, model=m,
                                 mae=err.abs().mean(), signed=err.mean()))
    table("state_scores", rows)


def evaluate(cache):
    t, audit = load(cache, [6, 7, 8])
    table("family_test", [r for r in audit if r["run"] == 8])
    summaries(t)
    state_score(empirical(t))


if __name__ == "__main__":
    import sys
    evaluate(Cache(sys.argv[1]))
