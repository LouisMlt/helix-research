"""Post-inspection challenge. Profile a common Erlang clock with varying floors."""
import numpy as np
from scipy.special import gammainc, gammaincinv
from scipy.optimize import brentq

from .cx007_data import result, table
from .cx007_turnover import TIMES


def rates(y, e, n):
    """Closed rate interval, or None. One row per arm. See stages.md for proof."""
    lo, hi = np.maximum(0., 1-y-e), np.minimum(1., 1-y+e)
    if np.any(lo > hi) or np.any(hi <= 0):
        return None
    least, most = np.max(gammaincinv(n, lo)/TIMES), np.inf
    for i, t in enumerate(TIMES):
        for j in range(i+1, 3):
            u = TIMES[j]
            lower = max(lo[:, j]/hi[:, i])
            upper = min(hi[:, j]/np.maximum(lo[:, i], 1e-200))
            if upper < 1 or lower > (u/t)**n:
                return None

            def root(c):
                def fn(k):
                    return (u/t)**n-c if k == 0 else gammainc(n, k*u)/gammainc(n, k*t)-c
                return brentq(fn, 0, 100, xtol=2e-14)
            if upper < (u/t)**n:
                least = max(least, root(upper))
            if lower > 1:
                most = min(most, root(lower))
    return (least, most) if least <= most else None


def critical(y, n):
    low, high = 0., .5
    for _ in range(42):
        e = (low+high)/2
        if rates(y, e, n) is None:
            low = e
        else:
            high = e
    return high


def early(y, e, n, interval, t=.5):
    """Exact marginal envelope of signal, 0<t<1 hour."""
    a, b = interval
    assert 0 < t < 1 and a > 0
    low = 1-gammainc(n, t*b)*np.minimum(1, np.min((1-y+e)/gammainc(n, TIMES*b), axis=1))
    high = 1-gammainc(n, t*a)*np.maximum(0, np.max((1-y-e)/gammainc(n, TIMES*a), axis=1))
    return low, high


def clock(x, ratio, ready):
    # First transition rate = ratio * second. 'ready' starts in state two.
    delta = ratio-1
    extra = x if not delta else -np.expm1(-delta*x)/delta
    return -np.expm1(-x)-(1-ready)*np.exp(-x)*extra


def design(data):
    designs, stress = [], []
    labels = ["3A_PTX", "3C_PTX", "3Biii_4D"]
    for arm in labels:
        y = np.array([[float(data[arm][k]) for k in ("m", "v", "w")]])
        sd = np.array([[float(data[arm][k]) for k in ("sd1", "sd2", "sd4")]])
        for e in (.02, .03, .05, sd):
            label = "SD" if isinstance(e, np.ndarray) else str(e)
            band = rates(y, e, 2)
            assert band is not None
            for minute in range(1, 60):
                t = minute/60
                lo, hi = early(y, e, 2, band, t)
                cap = (y+e)[0, 0]**t
                designs.append(dict(arm=arm, allowance=label, minute=minute, slow=band[0],
                                    fast=band[1], stationary_cap=cap, staged_min=lo[0],
                                    staged_max=hi[0], separation=lo[0]-cap))
        # Exploratory numerical sensitivity only. Fixed reading allowance 0.05.
        e = .05
        k = np.geomspace(.05, 40., 24001)
        for ratio in (.25, .5, 1., 2., 4., 10.):
            for ready in (0., .1, .25, .5, .75):
                f = clock(k[:, None]*TIMES, ratio, ready)
                lo = np.max((1-y-e)/f, axis=1)
                hi = np.minimum(1., np.min((1-y+e)/f, axis=1))
                ok = lo <= hi
                s = 1-hi[ok]*clock(k[ok]/6, ratio, ready)
                cap = (y[0, 0]+e)**(1/6)
                stress.append(dict(arm=arm, first_over_second=ratio, ready=ready, n_grid=int(ok.sum()),
                                   min10=min(s) if ok.any() else "NA",
                                   separation=min(s)-cap if ok.any() else "NA"))
    table("early_design", designs)
    table("stage_stress", stress)
    for_minute = [min(z["separation"] for z in designs if z["allowance"] == "0.05" and
                      z["minute"] == m) for m in range(1, 60)]
    table("design_summary", [dict(minute=i, worst_of_three=d,
                               maximum=int(d == max(for_minute))) for i, d in enumerate(for_minute, 1)])



def run():
    data = {r["panel"]+"_"+r["condition"]: r for r in result("turnover")+result("control_shape")}
    renewal = []
    for arm, rec in data.items():
        m, v, w = (float(rec[k]) for k in ("m", "v", "w"))
        early_gap, late_gap = 2*m-1-v, 3*v-2*m-w
        renewal.append(dict(arm=arm, early=early_gap, late=late_gap,
                            necessary_allowance=max(0., early_gap/3, late_gap/6)))
    table("renewal", renewal)
    design(data)
    pairs = ["3A_PTX", "3C_PTX"]
    groups = {"PTX": pairs, "PTX_and_4D": pairs+["3Biii_4D"],
              "all_3A": ["3A_CHX", "3A_PTX", "3A_CA4"],
              "controls": ["3A_CHX", "3C_CHX", "1B_CHX", "1E_CHX", "1G_CHX", "1I_CHX"]}
    out, future = [], []
    for group, arms in groups.items():
        y = np.array([[float(data[i][k]) for k in ("m", "v", "w")] for i in arms])
        sd = np.array([[float(data[i][k]) for k in ("sd1", "sd2", "sd4")] for i in arms])
        for n in range(1, 5):
            min_e = critical(y, n)
            for e in (.01, .02, .03, .05, sd):
                interval = rates(y, e, n)
                label = "SD" if isinstance(e, np.ndarray) else str(e)
                out.append(dict(set=group, stages=n, minimum=min_e, allowance=label,
                           feasible=int(interval is not None),
                           slow=interval[0] if interval else "NA", fast=interval[1] if interval else "NA"))
                if interval is not None:
                    low, high = early(y, e, n, interval)
                    for arm, l, h in zip(arms, low, high):
                        future.append(dict(set=group, stages=n, allowance=label, arm=arm,
                                           minimum_half_hour=l, maximum_half_hour=h))
    table("stages", out)
    table("stage_predictions", future)


if __name__ == "__main__":
    run()
