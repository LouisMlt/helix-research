"""Predict entire simultaneous dual-drug wells from separate exposures."""
from io import BytesIO
import numpy as np
from .cx009_data import Cache, check, table

BLOCK = ("Lap", "Palbo")
MODELS = ["bliss", "strong", "half", "midpoint", "shelter", "fixed", "open", "dynamic", "terminal"]
KEYS = ["run", "hour", "plate", "well"]
RUNS = (9, 10, 11)
TIMES = (72, 96)


def layout(cache):
    rows = list(cache.book("map").values)[1:]
    m = {}
    for p, w, da, a, db, b in rows:
        k = 25*(p-1)+6*(ord(w[0])-65)+int(w[1])
        if b in BLOCK and a not in BLOCK:
            a, da, b, db = b, db, a, da
        m[k] = (p, w, (a, da), (b, db))
    check(len(m) == 48 and sum(bool(r[-1][0]) for r in m.values()) == 32, "map size")
    return m


def plate(cache, run, pairs=False):
    m = layout(cache)
    idx = sorted([0, 25]+[j for j, r in m.items() if bool(r[-1][0]) == pairs])
    def columns(tag):
        data = cache.get(tag+str(run))
        header = data.decode("utf-8-sig").splitlines()[0].split(",")
        check(all(header[j] == r[1] for j, r in m.items()), "well keys")
        x = np.loadtxt(BytesIO(data), delimiter=",", skiprows=1, usecols=idx).T
        check(x.shape == (len(idx), 193), "complete series")
        arr = dict(zip(idx, x))
        for j in (0, 25):
            check(np.allclose(arr.pop(j), np.arange(193)/2), "time scale")
        return arr
    total = columns("G")
    if pairs:
        return total
    g1 = columns("X")
    check(all(np.min(x) >= 0 and np.max(x) <= 100 for x in g1.values()), "percentage")
    return total, {j: x/100 for j, x in g1.items()}


def window(x, h):
    return np.median(x[2*h-8:2*h+1]) if h else np.median(x[:3])


def growth(x, h):
    y0, yt = window(x, 0), window(x, h)
    check(min(y0, yt) > 0 and np.isfinite(y0+yt), "positive outcome")
    return np.log2(yt/y0)


def exposure(f, ctrl, start, end):
    return min(1., (1-f[start*2:end*2+1]).mean()/(1-ctrl[start*2:end*2+1]).mean())


def forecast(cache):
    records, inputs = [], []
    m = layout(cache)
    singles = {a: j for j, (_, _, a, b) in m.items() if a[0] and not b[0]}
    for run in RUNS:
        total, frac = plate(cache, run)
        def effect(j, h):
            return growth(total[j], h)-growth(total[1], h)
        for h in TIMES:
            for (drug, dose), i in singles.items():
                inputs.append(dict(run=run, hour=h, drug=drug, dose=dose, effect=effect(i,h),
                                   terminal_g1=window(frac[i], h), vehicle_g1=window(frac[1], h),
                                   exposure=exposure(frac[i], frac[1], 12, h)))
            for j, (pl, well, a, b) in m.items():
                if not b[0]:
                    continue
                i1, i2 = singles[a], singles[b]
                x, y = effect(i1, h), effect(i2, h)
                s = exposure(frac[i1], frac[1], 12, h)
                f, g, ref = [np.clip(window(frac[i], h), .01, .99) for i in [i1, i2, 1]]
                terminal = x+y+np.log2(f*g/ref+(1-f)*(1-g)/(1-ref))
                mixed = a[0] in BLOCK and b[0] not in BLOCK
                strong = min(x, y)
                if mixed:
                    dynamic = x+sum(exposure(frac[i1], frac[1], t-12, t) *
                                    (effect(i2, t)-effect(i2, t-12)) for t in range(12, h+1, 12))
                    shelter, fixed, op = x+s*y, x+.5*y, x+y
                else:
                    dynamic = shelter = fixed = op = strong if a[0] in BLOCK else x+y
                family = "_".join(sorted([a[0], b[0]]))
                records.append(dict(run=run, hour=h, plate=pl, well=well, family=family,
                                    pair=f"{a[0]}{a[1]}_{b[0]}{b[1]}", mixed=int(mixed),
                                    ctrl=growth(total[1+25*(pl-1)], h), other=growth(total[1], h),
                                    a=x, b=y, s=s, bliss=x+y, strong=strong, half=strong+max(x, y)/2,
                                    midpoint=(x+y)/2, shelter=shelter, fixed=fixed, open=op,
                                    dynamic=dynamic, terminal=terminal))
    check(len(records) == 192, "prediction coverage")
    table("pair_singles", inputs)
    table("pair_predictions", records)


if __name__ == "__main__":
    import sys
    forecast(Cache(sys.argv[1]))
