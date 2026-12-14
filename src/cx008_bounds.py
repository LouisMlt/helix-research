"""Sharp mixture envelopes for unknown, stable daughter ascertainment."""
from itertools import permutations, product
import numpy as np
from scipy.optimize import linprog

from .cx008_data import books, check, cancer, numeric, table
from .cx008_transport import shorter


def odds(p):
    return p/(1-p)


def envelope(p, q, d0, d1):
    """p and q are mother compositions. Unknown positive class yield common between arms."""
    r = np.asarray(q)/np.asarray(p)
    check(np.all(r > 0) and np.all(np.isfinite(r)), "Need common positive support")
    L = r.max()/r.min()
    R = odds(d1)/odds(d0)
    upper = L*d0/(1+(L-1)*d0)
    u = d0+1-d1
    s = min(1., (u+np.sqrt(u*u+4*(1-d1)*(L-1)*d0))/2)
    return dict(odds_span=L, outcome_odds=R, ceiling=upper, shift=max(0., 1-s),
                yield_span=max(1., R/L))


def fixed(p, q, d0):
    """Sharp bound with fixed daughter weights by primal LP and fractional knapsack."""
    order = np.argsort(-q/p)
    remaining, ans = d0, 0.
    for i in order:
        used = min(remaining, p[i])
        ans += used*q[i]/p[i]
        remaining -= used
    lp = linprog(-q, A_eq=[p], b_eq=[d0], bounds=(0, 1), method="highs-ds")
    check(lp.success and abs(lp.fun+ans) < 1e-8, "Knapsack and LP disagree")
    return ans


def history(z, name, mult):
    p = numeric(z["Figure 6D"], "B16:M17").reshape(2, 3, 4)
    if name == "full":
        x = p * np.array([2, 2, 2, mult])
        return (x/x.sum(axis=2, keepdims=True)).mean(1)
    return p.mean(1)


def movie_envelope(b):
    # All arm/row pairings. No assertion that workbook order defines pairing.
    vals = []
    for a0, a1, d0, d1 in product(b.early[2], b.early[3], b.death[2], b.death[3]):
        if 0 < min(a0, a1) and max(a0, a1) < 1:
            vals.append(envelope([a0, 1-a0], [a1, 1-a1], d0, d1)["shift"])
        else:
            vals.append(0.)  # a vanishing class breaks common support
    return min(vals), max(vals)


def unordered(b):
    """Conservative mean and worst-pair lower bounds for every possible row matching."""
    p, q = b.early[2:]
    d, e = b.death[2:]
    n = len(p)
    costs = np.zeros((n, n, n, n))
    for (i, j, k, l) in np.ndindex(costs.shape):
        if 0 < p[i] < 1 and 0 < q[j] < 1:
            costs[i, j, k, l] = envelope([p[i], 1-p[i]], [q[j], 1-q[j]], d[k], e[l])["shift"]
    idx = np.array(list(product(permutations(range(n)), repeat=3)))
    v = costs[np.arange(n), idx[:, 0], idx[:, 1], idx[:, 2]]
    return dict(block=b.name, matchings=len(v), min_mean=v.mean(1).min(),
                min_max=v.max(1).min(), min_high=(v > .05).sum(1).min())


def bounds(blocks, z):
    table("geometry_matching", (unordered(b) for b in blocks))
    rows = []
    for b in blocks:
        d0, d1 = b.death[2:].mean(1)
        for tag, a in [("early", b.early), ("two", b.counts[:, 1:].sum(1)),
                       ("any", b.counts.sum(1))]:
            x = a[2:].mean(1)
            p, q = np.column_stack((x, 1-x))
            lo, hi = movie_envelope(b) if tag == "early" else ("NA", "NA")
            rows.append(dict(block=b.name, partition=tag, d0=d0, d1=d1, p0=x[0], p1=x[1],
                             fixed=fixed(p, q, d0), low_row=lo, high_row=hi,
                             **envelope(p, q, d0, d1)))
    d0, d1 = blocks[0].death[2:].mean(1)
    p, q = history(z, "mothers", None)
    a, b = history(z, "full", 3)
    rows.append(dict(block=blocks[0].name, partition="four", d0=d0, d1=d1, p0="NA", p1="NA",
                     fixed=fixed(a, b, d0), low_row="NA", high_row="NA", **envelope(p, q, d0, d1)))
    table("geometry_limits", rows)
    # Independent risk readout in the early-focusing stratum, not extra replicates.
    e = numeric(z["Figure 6G"], "B3:E5").T
    table("focused", (dict(drug=drug, baseline=k.mean(), combination=l.mean(),
                     minimum_change=l.min()-k.max(), maximum_change=l.max()-k.min())
                     for drug, (k, l) in zip(["pac", "vin"], e.reshape(2, 2, 3))))
    weights = []
    for n in (2, 3, 4, 5):
        a, b = history(z, "full", n)
        weights.append(dict(last=n, upper=fixed(a, b, d0), tv=sum(abs(a-b))/2,
                       focused_contribution=b[1]*e[3].mean()-a[1]*e[2].mean()))
    table("geometry_weights", weights)


def run(z, c, s):
    blocks = cancer(z, c, True)+[shorter(s, True)[0]]
    bounds(blocks, z)


if __name__ == "__main__":
    from pathlib import Path
    import sys
    run(*books(Path(sys.argv[1]), keys=("Z", "C", "cinpm")))
