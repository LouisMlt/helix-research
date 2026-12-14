"""Shape restrictions for linear readout of nonnegative loss processes."""
from argparse import ArgumentParser
from io import BytesIO
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.optimize import brentq

from .cx007_data import CACHE, DOC, require, rows, source, table

TIMES = np.array([1., 2., 4.])


def intervals(m, v):
    """Sharp closure at 4 h, given admissible 1 h and 2 h."""
    if m == 0 or m == 1:
        return m, m
    r = (m-v)/(1-m)
    return v**3/m**2, v-(m-v)*r*(1+r)


def box(low, high):
    """Attainable w for rectangular uncertainty on m,v. None if impossible."""
    a, b = max(0., low[0], low[1]), min(1., high[0], np.sqrt(max(0., high[1])))
    if a > b or high[1] < 0:
        return None
    m1 = np.clip(np.sqrt(max(0., low[1])), a, b)
    m2 = np.clip(high[1], a, b)
    return (intervals(m1, max(m1*m1, low[1]))[0],
            intervals(m2, min(m2, high[1]))[1])


def feasible(y, e, one=False):
    if one:
        lo = np.maximum(0., y-e)**(1/TIMES)
        hi = np.maximum(0., y+e)**(1/TIMES)
        return bool(lo.max() <= min(1., hi.min()))
    pair = box(y-e, y+e)
    return pair is not None and pair[0] <= (y+e)[2] and pair[1] >= (y-e)[2]


def distance(y, one=False):
    if feasible(y, 0, one):
        return 0.
    lo, hi = 0., 1.
    for _ in range(55):
        mid = (lo+hi)/2
        if feasible(y, mid, one):
            hi = mid
        else:
            lo = mid
    return hi


def lag(y):
    """Exact interpolation only, with clearance starting in the first hour."""
    m, v, w = y
    if not (1 > m > v > w >= 0):
        return None
    x = (np.sqrt(1+4*(v-w)/(m-v))-1)/2
    if not 0 < x < 1:
        return None
    p, rate = (v-x*m)/(1-x), -np.log(x)
    delay = np.log((m-p)/((1-p)*x))/rate
    if p < 0 or not 0 <= delay < 1:
        return None
    return p, rate, delay


def lag_curve(t, p, rate, delay):
    return p+(1-p)*np.exp(-rate*np.maximum(t-delay, 0))


def acceleration(y):
    m, v, w = y
    if not (1 > m > v > w):
        return "NA"
    r = (m-v)/(1-m)

    def excess(c):
        return (m-v)*(r*np.exp(-c)+r*r*np.exp(-3*c))-(v-w)
    return brentq(excess, 0, 100) if excess(0) > 0 else 0.


def readings(key, coords, folder, fetch):
    pixels = np.asarray(Image.open(BytesIO(source(key, folder, fetch))).convert("L"))
    for row in rows(DOC / coords):
        values, sd = [], []
        for hour in ("1", "2", "4"):
            x, y = [float(row[c+hour]) for c in ("x", "y")]
            i, j = round(y), round(x)
            require(pixels[i-2:i+3, j-2:j+3].min() < 190, "No ink at marker")
            scale = float(row["px_per_unit"])
            values.append(1+(float(row["y_one"])-y)/scale)
            sd.append((float(row["bottom"+hour])-float(row["top"+hour]))/(2*scale))
        yield row["panel"], row["condition"], int(row["n"]), np.array(values), np.array(sd)


def score(data):
    out, delays = [], []
    for panel, arm, n, y, e in data:
        m, v, w = y
        lo, hi = intervals(m, v) if m*m <= v <= m <= 1 else ("NA", "NA")
        out.append(dict(panel=panel, condition=arm, n=n, m=m, v=v, w=w, sd1=e[0], sd2=e[1],
                        sd4=e[2], lower=lo, upper=hi, excess=w-hi if hi != "NA" else "NA",
                        exp_distance=distance(y, True), family_distance=distance(y),
                        feasible_01=int(feasible(y, .01)), feasible_02=int(feasible(y, .02)),
                        feasible_05=int(feasible(y, .05)), feasible_SD=int(feasible(y, e)),
                        loss_acceleration=acceleration(y)))
        fit = lag(y)
        if fit is not None:
            require(np.allclose(lag_curve(TIMES, *fit), y, atol=1e-10, rtol=0), "Lag reconstruction")
            delays.append(dict(panel=panel, condition=arm, floor=fit[0], rate_per_h=fit[1],
                               delay_h=fit[2], at_half_hour=lag_curve(.5, *fit),
                               at_3h=lag_curve(3, *fit)))
    return out, delays


def controls(base, folder, fetch):
    chases = list(readings("control.jpg", "fig1.tsv", folder, fetch))
    scored, _ = score(chases)
    table("control_shape", scored)
    comparisons = []
    for test, orig in (("1B", "3A"), ("1E", "3C")):
        y = next(z[3] for z in chases if z[0] == test)
        x = next(z[3] for z in base if z[0] == orig and z[1] == "CHX")
        for model, pred in ((orig, x), ("two_hours", 2**(-TIMES/2))):
            comparisons.append(dict(target=test, model=model, abs1=abs(pred[0]-y[0]),
                                    abs2=abs(pred[1]-y[1]), abs4=abs(pred[2]-y[2]),
                                    rmse=np.mean((pred-y)**2)**.5))
    table("control_transfer", comparisons)
    # Opened with the controls. Exploratory counterfactual bound, no likelihood.
    from itertools import combinations
    out, pairs = [], []
    for panel in ("1G", "1I"):
        ticks = next(z for z in rows(DOC/"fig1.tsv") if z["panel"] == panel)
        r = next(z for z in scored if z["panel"] == panel)
        c, ec = r["w"], r["sd4"]
        drugs = {}
        for rec in rows(DOC/"inhibitors.tsv"):
            if rec["panel"] == panel:
                scale = float(ticks["px_per_unit"])
                y = 1+(float(ticks["y_one"])-float(rec["y4"]))/scale
                e = (float(rec["bottom4"])-float(rec["top4"]))/(2*scale)
                drugs[rec["condition"]] = y, e
                out.append(dict(panel=panel, drug=rec["condition"], time_h=4, chx=c, relative=y,
                                sd=e, difference=y-c, outside_unit=max(0, y-1)))
        for (u, (a, ea)), (v, (b, eb)) in combinations(drugs.items(), 2):
            def bound(i, j, h):
                if a-i > 1 or b-j > 1:
                    return "NA"
                return max(0., a-i+b-j-1-c-h)
            pairs.append(dict(panel=panel, first=u, second=v, central=bound(0, 0, 0),
                              allowance05=bound(.05, .05, .05), allowance10=bound(.1, .1, .1),
                              SD_box=bound(ea, eb, ec), min_allowance=max(a-1, b-1, 0., (a+b-1-c)/3)))
    table("inhibitors", out)
    table("shared_loss", pairs)



if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--input", type=Path, default=CACHE)
    args = parser.parse_args()
    base = list(readings("d3.jpg", "fig3.tsv", args.input, args.fetch))
    scores, examples = score(base)
    table("turnover", scores)
    table("lag_examples", examples)
    controls(base, args.input, args.fetch)
