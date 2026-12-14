"""Sharp restrictions on an ordered common injury process in the R6 derivatives."""
from itertools import permutations
from math import log

import numpy as np

from .cx006_data import check, table
from .cx006_stress import read


def signals(genes, conditions):
    """Use a single interval covering both drawings of R6 for each condition."""
    data = read("mouse_readings")
    lo, hi = np.empty((len(conditions), len(genes))), np.empty((len(conditions), len(genes)))
    for i, d in enumerate(conditions):
        for j, g in enumerate(genes):
            x = [float(r["value"]) for r in data if r["group"] == g and r["role"] == d]
            check(len(x) == (2 if g == "R6" else 1), "Drawings changed")
            lo[i, j], hi[i, j] = min(x), max(x)
    return lo, hi


def costs(viab, conditions, scale, e):
    """Lower and upper costs, indexed by condition then genotype."""
    a, b = viab
    t = np.array([4. if k[0] == "P" else 5. for k in conditions])[:, None]
    lower, upper = np.maximum(0., a-e), np.minimum(1., b+e)
    if scale == "linear":
        return 1-upper, 1-lower
    check(scale in ("log_day", "log"), "Scale")
    with np.errstate(divide="ignore"):
        u, v = -np.log(upper), -np.log(lower)
    return (u/t, v/t) if scale == "log_day" else (u, v)


def solve(low, high):
    """Smallest feasible common offsets for a fixed order, or None.

    At each i, for all j > i and all g we need
    low[i,g]-c[i] <= high[j,g]-c[j]. Increase c[i] only as required.
    """
    check(low.shape == high.shape and (low >= 0).all() and (low <= high).all(), "Intervals")
    c = np.zeros(len(low))
    for i in range(len(low)-2, -1, -1):
        need = np.max(low[i] - high[i+1:] + c[i+1:, None])
        if need > high[i].min() + 1e-13:
            return None
        c[i] = max(need, 0.)
    f = np.maximum.accumulate(np.maximum(low-c[:, None], 0.), axis=0)
    check((c[:, None]+f <= high+1e-11).all(), "Witness outside intervals")
    return c, f


def threshold(v, conditions, scale):
    def feasible(e):
        return solve(*costs(v, conditions, scale, e)) is not None
    if feasible(0):
        return 0.
    lo, hi = 0., 1.
    for _ in range(40):
        mid = (lo+hi)/2
        if feasible(mid):
            hi = mid
        else:
            lo = mid
    return hi


def analyze():
    bounds, orders = [], []
    for group in (("R6", "D1"), ("R6", "D2"), ("R6", "D1", "D2")):
        for conditions in (("P", "E"), ("P", "E", "P_end", "E_end")):
            joint = len(group) == 3
            if len(conditions) > 2 and not joint:
                continue
            a, b = signals(group, conditions)
            if len(conditions) == 2:
                for e in (0., .05, .1):
                    low, high = costs((a, b), conditions, "log_day", e)
                    for i, j in ((1, 0), (0, 1)):
                        # Minimum gap when condition i has the lower injury.
                        anchor = np.argmin(high[i])
                        residual = low[i] - high[i, anchor]
                        k = np.argmax(residual - high[j])
                        bounds.append(dict(group="+".join(group), earlier=conditions[i],
                                           later=conditions[j], allowance=e, reference=group[anchor],
                                           limiting=group[k], min_excess_per_day=residual[k],
                                           max_later_per_day=high[j, k],
                                           shortfall_per_day=residual[k]-high[j, k],
                                           max_later_relative_weight=high[j, k]/residual[k]))
            for perm in permutations(range(len(conditions))):
                order = tuple(conditions[k] for k in perm)
                dose_order = len(perm) == 2 or (order.index("P") < order.index("P_end")
                                                  and order.index("E") < order.index("E_end"))
                for scale in ("log_day", "log", "linear"):
                    v = (a[list(perm)], b[list(perm)])
                    eps = threshold(v, order, scale)
                    orders.append(dict(group="+".join(group), conditions=len(conditions),
                                       order="<".join(order), dose_order=int(dose_order),
                                       scale=scale, min_reading_change=eps,
                                       fits_005=int(eps <= .05), fits_010=int(eps <= .1)))
    table("axis_limits", bounds)
    table("axis_orders", orders)
    # Continuous paths from the same vehicle state must pass the other anchor.
    predictions = []
    for g in ("D1", "D2"):
        a, b = signals(("R6", g), ("P", "E"))
        for e in (0., .05, .1):
            # Lower bounds on the predicted advantage in the opposite titration.
            for i, j, ctrl, other, factor in ((1, 0, 0, 1, 4/5), (0, 1, 1, 0, 5/4)):
                ratio = (a[i, ctrl]-e)/(b[i, other]+e)
                predictions.append(dict(clone=g, allowance=e, titration=("P","E")[j],
                                        required_advantage="R6_over_D" if ctrl == 0 else "D_over_R6",
                                        min_fold=ratio**factor,
                                        min_log_fold=log(ratio)*factor))
    table("axis_reversal", predictions)
    # Constructive feasibility certificate at a slightly wider tolerance.
    # This is a mathematical example, never an estimate of pathway contributions.
    genes = ("R6", "D1", "D2")
    order = ("E", "E_end", "P", "P_end")
    v = signals(genes, order)
    low, high = costs(v, order, "log_day", .065)
    c, _ = solve(low, high)
    # Here even constant common burdens within each drug can be used.
    c[1] = c[0]
    c[3] = c[2]
    f = np.maximum.accumulate(np.maximum(low-c[:, None], 0.), axis=0)
    check((c[:, None]+f <= high+1e-11).all(), "Constant-offset example invalid")
    witness = []
    for i, d in enumerate(order):
        for j, g in enumerate(genes):
            t = 4 if d[0] == "P" else 5
            witness.append(dict(status="synthetic", order=i+1, condition=d, group=g,
                                allowed_error=.065, common_per_day=c[i], shared_path_per_day=f[i, j],
                                signal=np.exp(-t*(c[i]+f[i, j]))))
    table("synthetic_axis_witness", witness)


if __name__ == "__main__":
    analyze()
