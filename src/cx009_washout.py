"""Post-washout forecast issuing. The count reader masks every test well separately."""
from datetime import datetime, timedelta
from itertools import product
from pathlib import Path
import re
import numpy as np
from scipy.optimize import nnls

from .cx009_data import Cache, check, table

LINES = ("BT474", "MCF7", "MDA-MB-231")
REPEAT = dict(zip(LINES, [0, 2, 2]))
CAP = np.log2(30001)
DOSE = dict(zip(LINES, [35, 75, 200]))
# Date and time of serial washout from logs, with 24 h added where only start given.
SERIAL = {
    "GH1950": ["2019-12-"+s for s in ["17 12:00", "18 12:05", "19 12:30", "20 12:15", "21 12:00"]],
    "GH1915": ["2019-"+s for s in ["05-23 13:10", "05-26 13:10", "05-29 13:20",
                                    "06-01 13:15", "06-04 13:20"]],
    "GH2003": ["2020-"+s for s in ["01-29 13:55", "02-01 12:00", "02-04 13:20",
                                    "02-07 13:30", "02-10 20:40"]]}
SUFFIXES = ["Drug_Concentration", "Serial_Treatment",
            "Inter-Treatment_Interval_pt1", "Inter-Treatment_Interval_pt2"]
SIMPLE = ("persist", "linear", "recent", "serial", "level")
RIDGE = ("level", "increment", "slope", "bend")
MODELS = SIMPLE + ("increment", "slope", "bend", "mixture")
RATES = (.03, .07, .15, .30, .60, 1.)


def timing(cache, line, plate, role, group):
    if role == "serial":
        return datetime.fromisoformat(SERIAL[plate][group-1])
    if role == "test" and group == 18:
        check(plate == "GH1920", "Only one unannotated gap")
        return datetime(2019, 7, 23, 13)
    cond = str(group)+"Int" if role == "test" else str(DOSE[line])+"nM"
    meta = cache.book(plate+"_"+cond+"_conditions.xlsx")
    return meta["B6"].value + timedelta(days=1)


def sheets(cache):
    for line, suffix in product(LINES, SUFFIXES):
        key = line+"_"+suffix+".xlsx"
        a = list(cache.book(key).values)
        plate = a[0][0].split()[1]
        h = next(i for i, r in enumerate(a) if r[1] == "Elapsed")
        start = a[h+1][0]
        times = np.asarray([r[1] for r in a[h+1:]], float)
        check(np.all(np.diff(times) > 0) and times[0] == 0, plate+" time")
        role = ("test" if suffix.startswith("Inter") else
                "serial" if suffix.startswith("Serial") else "dose")
        dates = {}
        for j, label in enumerate(a[h][2:], 2):
            if role == "test" and "Int" not in label:
                continue  # STC and one-pulse references
            if role == "dose":
                dose = re.search(r"Dox ([\d.]+) nM", label)
                group = float(dose.group(1)) if dose else 0.
            else:
                group = int(label.split()[0])
            if group not in dates:
                dates[group] = timing(cache, line, plate, role, group)
            well = re.search(r"\(([A-H]\d+)\)", label)[1]
            wash = (dates[group]-start).total_seconds()/3600
            yield dict(line=line, plate=plate, role=role, group=group, well=well,
                       wash=wash), times-wash, [r[j] for r in a[h+1:]]


def reduce_wells(cache, reveal=False, shift=0, panels=None):
    records = []
    for meta, hours, counts in (sheets(cache) if panels is None else panels):
        t = (hours-shift)/24
        stop = 21 if reveal or meta["role"] != "test" else 7
        # Apply the forecast horizon before any count-based transformation.
        keep = (t >= 0) & (t <= stop)
        u = t[keep]
        c = np.array([v for v, use in zip(counts, keep) if use], float)
        check(np.all(c[np.isfinite(c)] >= 0), "negative count")
        rec = meta.copy()
        for day in (1, 4, 7, 14, 21):
            if day > stop:
                continue
            ok = np.isfinite(c) & (u <= day)
            x = c[ok & (u > day-.5)]
            if not len(x):
                x = c[ok & (u >= day-1)][-1:]
            rec[day] = min(CAP, np.log2(1+np.median(x))) if len(x) else np.nan
            w = c[ok]
            rec["drop"+str(day)] = int(np.any(w[1:] < .5*w[:-1]))
        records.append(rec)
    return records


def matrix(records, day=7):
    return np.array([[r[t] for t in (1, 4, 7, 14, 21) if t <= day] for r in records])


def regress(A, y, w, B, k, penalty):
    def features(v):
        a, b, c = v.T
        return np.column_stack((c, (c-a)/6, (c-2*b+a)/3))[:, :k]
    F, G = features(A), features(B)
    m = w @ F
    sd = np.sqrt(w @ (F-m)**2)
    check(sd.min() > 0, "Training variation")
    X, Z = (F-m)/sd, (G-m)/sd
    beta = np.linalg.solve((X.T*w)@X+penalty*np.eye(k), X.T@(w*(y-w@y)))
    return w@y+Z@beta, beta


def mixture(U, day, d, r):
    # All rows are [x1,x4,x7]. Project back onto early raw counts.
    design = np.exp(np.outer(np.array([1., 4., 7.])-7, [-d, r]))
    target = np.exp((day-7)*np.array([-d, r]))
    weights = np.array([nnls(design, x)[0] for x in np.exp2(U)-1])
    return np.minimum(CAP, np.log2(1+weights@target))


def fit(records, line, day, penalty=.1):
    train = [r for r in records if r["line"] == line and r["role"] != "test"
             and all(np.isfinite(r[t]) for t in (1, 4, 7, day))]
    test = [r for r in records if r["line"] == line and r["role"] == "test"
            and all(np.isfinite(r[t]) for t in (1, 4, 7))]
    n = len(train)
    U = matrix(train+test)
    x1, x4, x7 = U.T
    y = np.array([r[day] for r in train])
    g = np.array([str(r["group"])+r["plate"] for r in train])
    w = np.array([1/np.count_nonzero(g == v) for v in g])
    w /= w.sum()
    delta = y-x7[:n]
    serial = [r[day]-r[7] for r in train if r["role"] == "serial" and r["group"] == 2]
    p = dict(persist=x7, linear=x7+(day-7)*(x7-x1)/6, recent=x7+(day-7)*(x7-x4)/3,
             serial=x7+np.median(serial))
    pars = {}
    for model, k in zip(RIDGE, (1, 1, 2, 3)):
        level = model == "level"
        v, beta = regress(U[:n], y if level else delta, w, U, k, penalty)
        p[model] = v if level else v+x7
        pars[model] = ",".join(f"{z:.8g}" for z in beta)
    grid = []
    for d, r in product(RATES, repeat=2):
        v = mixture(U[:n], day, d, r)
        grid.append((float(w@abs(v-y)), d, r))
    _, d, r = min(grid)
    pars["mixture"] = f"{d},{r}"
    p["mixture"] = mixture(U, day, d, r)
    forecasts, fits = [], []
    for model in MODELS:
        v = np.clip(p[model], 0, CAP)
        check(np.isfinite(v).all(), model)
        fits.append(dict(line=line, day=day, model=model, wells=n, loss=w@abs(v[:n]-y),
                         coefficients=pars.get(model, "NA")))
        forecasts.append(v[n:])
    return [dict(line=line, plate=a["plate"], gap=a["group"], well=a["well"], day=day,
                 **dict(zip(MODELS, v))) for a, v in zip(test, np.array(forecasts).T)], fits


def forecast(cache):
    records = reduce_wells(cache)
    pred, fits, design = [], [], []
    for line, day in product(LINES, [14, 21]):
        p, f = fit(records, line, day)
        pred.extend(p)
        fits.extend(f)
    for plate, group in sorted(set((r["plate"], r["group"]) for r in records)):
        u = [r for r in records if r["plate"] == plate and r["group"] == group]
        a = u[0]
        design.append(dict(line=a["line"], role=a["role"], plate=plate, group=group,
                      wash_h=a["wash"], wells=len(u), early_complete=np.isfinite(matrix(u)).all(1).sum()))
    table("wash_design", design)
    table("wash_training", fits)
    table("wash_predictions", pred)


if __name__ == "__main__":
    import sys
    forecast(Cache(Path(sys.argv[1])))
