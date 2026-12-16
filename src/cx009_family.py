"""Whole-run transfer of lineage distributions and treatment-by-phase predictions."""
from itertools import product
import numpy as np
from numpy.polynomial import Polynomial
from scipy.stats import poisson, geom

from .cx009_data import check, table, Cache
from .cx009_tree import ARMS, TIMES, load

SUP = np.arange(256)
PAIRS = list(product(ARMS[1:4], ARMS[4:]))
TRAIN = {"both": [6, 7], "6": [6], "7": [7]}


def hist(x):
    return np.bincount(x, minlength=len(SUP))/len(x)


def split(g, width=24, different=False):
    """Replace paired sister subtrees with exchangeable independent draws.
    'different' draws from two distinct mothers if possible, else retains the pair.
    """
    div = g[g.dt > 0]
    h = np.bincount(g[g.dt == 0].n, minlength=len(SUP)).astype(float)
    lo = hi = h[0]
    for _, v in div.groupby((div.dt-1)//width):
        n = len(v)
        px, py = v.x.to_numpy(), v.y.to_numpy()
        m = np.bincount(np.r_[px, py], minlength=9)/(2*n)
        pair = np.convolve(m, m)
        if different:
            if n > 1:
                own = hist(np.r_[2*px, 2*py, px+py, px+py])[:17]
                pair = (n*pair-own)/(n-1)
            else:
                pair = hist(px+py)[:17]
        h[:17] += n*pair
        lo += n*max(0., 2*m[0]-1)
        hi += n*m[0]
    h /= len(g)
    check(abs(h.sum()-1) < 1e-10 and h.min() > -1e-10 and
          abs(h@SUP-g.n.mean()) < 1e-9, "preserve total and mean")
    return h, lo/len(g), hi/len(g)


def survival(h, p):
    return 1-h@(1-p)**SUP.astype(float)


def crossings(a, b):
    # Polynomial in q=1-p. Ignore universal p=0 and mark actual interior roots.
    f = Polynomial((a-b)[:17]).trim(1e-10)
    r = sorted(1-t.real for t in f.roots() if abs(t.imag) < 1e-7 and 1e-7 < t.real < 1-1e-7)
    return ",".join(f"{z:.8f}" for z in r) or "none"


def coupling(g, reverse=False):
    h = np.bincount(g[g.dt == 0].n, minlength=len(SUP)).astype(float)
    div = g[g.dt > 0]
    for _, v in div.groupby((div.dt-1)//24):
        x = np.sort(np.r_[v.x, v.y])
        y = x[::-1] if reverse else x
        h += len(v)*hist(x+y)
    return h/len(g)


def dist(g):
    emp = hist(g.n)
    h, lo, hi = split(g)
    return dict(paired=emp, split=h, matched=coupling(g), opposite=coupling(g, True),
                pooled_time=split(g, 512)[0],
                narrow=split(g, 12)[0], distinct=split(g, different=True)[0]), lo, hi


def transfer(t, runs):
    p, gates = {}, {}
    pool = np.mean([hist(t[t.run == i].n) for i in runs], axis=0)
    for k in ARMS:
        gs = [t[(t.arm == k) & (t.run == i)] for i in runs]
        z = [dist(g) for g in gs]
        laws = {m: np.mean([q[0][m] for q in z], axis=0) for m in z[0][0]}
        mean = laws["paired"]@SUP
        loss = np.mean([g.lost.mean() for g in gs])
        laws["blind"] = pool
        laws["poisson"] = poisson.pmf(SUP, mean)
        laws["geometric"] = geom.pmf(1+SUP, 1/(1+mean))
        # Non-dead roots retain at least one member by assumption of this null.
        laws["root"] = (1-loss)*poisson.pmf(SUP-1, max(0., mean/(1-loss)-1))
        laws["root"][0] = loss
        for model, h in laws.items():
            check(abs(h.sum()-1) < 1e-10, "negligible tail")
            p[k, model] = h
        gates[k] = (np.mean([q[1] for q in z]), np.mean([q[2] for q in z]))
    return p, gates


def measures(h):
    return dict(zero=h[0], four=h[4:].sum(), mean=h@SUP, p10=survival(h, .1))


def contrast(p):
    for j, k in PAIRS:
        for model in ["paired", "split"]:
            a, b = p[j, model], p[k, model]
            yield dict(lap=j, gem=k, model=model, delta_mean=(a-b)@SUP,
                       delta_p10=survival(a, .1)-survival(b, .1),
                       delta_p100=b[0]-a[0], roots=crossings(a, b))


def states(u, runs):
    h, direct, blind = {}, {}, {}
    for k in ARMS:
        gs = [u[(u.run == r) & (u.arm == k)] for r in runs]
        blind[k] = np.mean([g.n.eq(0).mean() for g in gs])
        for s in (0, 1):
            v = [g[g.sg == s] for g in gs]
            h[k, s] = np.mean([hist(a.n) for a in v], axis=0)
            direct[k, s] = np.mean([a.lost.mean() for a in v])
    avg = np.array([np.mean([h[k, s][0] for k in ARMS]) for s in [0, 1]])
    for (k, s), v in h.items():
        b = (h[k, 0][0]+h[k, 1][0])/2
        yield dict(arm=k, phase=s, **measures(v), direct=direct[k, s], blind=blind[k],
                   offset=np.clip(b+avg[s]-avg.mean(), 0, 1),
                   ratio=np.clip(1-(1-b)*(1-avg[s])/(1-avg.mean()), 0, 1))


def forecast(cache):
    t, audit = load(cache, [6, 7])
    table("family_training", audit)
    rows, comparisons, phase, laws = [], [], [], []
    for frame, (train, runs) in product(TIMES, TRAIN.items()):
        a = dict(frame=frame, train=train)
        u = t[t.frame == frame]
        p, gates = transfer(u, runs)
        for (arm, model), h in p.items():
            lo, hi = gates[arm]
            rows.append(dict(**a, arm=arm, model=model, **measures(h), lower=lo, upper=hi))
            # Store analytic tails by law and mean. RPS uses the full reconstruction.
            laws.append(dict(**a, arm=arm, model=model, **{f"n{i}": v for i, v in enumerate(h[:17])},
                             tail=h[17:].sum()))
        comparisons.extend(dict(**a, **v) for v in contrast(p))
        phase.extend(dict(**a, **v) for v in states(u, runs))
    table("family_predictions", rows)
    table("family_laws", laws)
    table("family_crossings", comparisons)
    table("state_predictions", phase)


if __name__ == "__main__":
    import sys
    forecast(Cache(sys.argv[1]))
