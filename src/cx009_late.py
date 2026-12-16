"""Sharp fourth-week necessary bounds from a static growth-rate distribution."""
from pathlib import Path
import numpy as np
import pandas as pd

from .cx009_data import Cache, check, table
from .cx009_washout import sheets, CAP

KEY = ["line", "plate", "gap", "well"]
MODELS = ["persist", "recent", "long", "logistic", "quadratic", "mix25", "mix50", "mix75"]


def samples(cache, reveal=False, offset=0):
    for meta, hours, counts in sheets(cache):
        if meta["role"] != "test" or hours[-1] < (28+offset)*24:
            continue
        t = hours/24-offset
        mask = (t >= 0) & (t <= (28 if reveal else 21))
        t = t[mask]
        c = np.array([x for x, use in zip(counts, mask) if use], float)
        v = []
        for day in ([7, 14, 21, 28] if reveal else [7, 14, 21]):
            ok = np.isfinite(c) & (t <= day)
            x = c[ok & (t > day-.5)]
            if not len(x):
                x = c[ok & (t >= day-1)][-1:]
            check(len(x) > 0, "missing window")
            v.append(float(np.median(x)))
        w = c[np.isfinite(c)]
        yield dict(line=meta["line"], plate=meta["plate"], gap=meta["group"], well=meta["well"]), \
            np.array(v), bool(np.any(w[1:] < .5*w[:-1]))


def limits(n0, n1, n2, B):
    if n0 <= 0 or n1 <= 0 or n1*n1 > n0*n2 or n2 > B*n1:
        return None
    lo = n2*n2/n1
    den = B*n0-n1
    hi = B*n2-(B*n1-n2)**2/den if den > 0 else lo
    check(hi+1e-6 >= lo, "moment interval")
    return lo, hi


def decreasing(v, a):
    x, y, z = v
    if y <= a*x or x*z < y*y:
        return None
    b = (z-a*y)/(y-a*x)
    if b > 16:
        return None
    return (a+b)*z-a*b*y


def projection(v):
    x, y, z = np.minimum(CAP, np.log2(1+v))
    trend = 2*z-y
    logistic = trend
    if 0 < min(v[1:]) and max(v[1:]) < 30000:
        oy, oz = v[1:]/(30000-v[1:])
        logistic = np.log2(1+30000*oz**2/(oy+oz**2))
    raw = dict(persist=z, recent=trend, long=z+(z-x)/2,
               logistic=logistic, quadratic=3*z-3*y+x)
    for k in (25, 50, 75):
        value = decreasing(v, k/100)
        raw["mix"+str(k)] = np.log2(1+value) if value is not None else trend
    return {k: np.clip(t, 0, CAP) for k, t in raw.items()}


def forecast(cache):
    rows, schedules = [], []
    for meta, v, _ in samples(cache):
        r = dict(**meta, **projection(v))
        for B in (4, 8, 16):
            bounds = limits(*v, B)
            r["upper"+str(B)] = np.log2(1+bounds[1]) if bounds is not None else "NA"
        r["valid50"] = int(decreasing(v, .5) is not None)
        r["lower"] = (np.log2(1+v[2]**2/v[1]) if v[1] > 0 else "NA")
        rows.append(r)
        schedules.append({**meta, **dict(zip(["x", "y", "z"], v)),
                          "pred": 2**r["recent"]-1})
    table("late_predictions", rows)
    agg = []
    for (line, plate, gap), u in pd.DataFrame(schedules).groupby(KEY[:3]):
        mean = u[["x", "y", "z"]].mean().to_numpy()
        agg.append(dict(line=line, plate=plate, gap=gap, single=projection(mean)["recent"],
                        distributed=np.log2(1+u.pred.mean())))
    table("late_population", agg)


if __name__ == "__main__":
    import sys
    forecast(Cache(Path(sys.argv[1])))
