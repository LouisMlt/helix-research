"""Score within-schedule, then across schedules per line, then equally across lines."""
from itertools import product
from pathlib import Path
import numpy as np
import pandas as pd

from .cx009_data import read, table, Cache, check
from .cx009_washout import LINES, MODELS, REPEAT, fit, sheets, reduce_wells

KEY = ["line", "plate", "gap", "well", "day"]
GROUPS = KEY[:3]


def joined(pred, wells):
    p = pd.DataFrame(pred)
    for k in ["day", "gap"]+list(MODELS):
        p[k] = p[k].astype(float)
    obs = pd.DataFrame([dict(line=r["line"], plate=r["plate"], gap=r["group"],
                        day=d, well=r["well"], early=r[7], observed=r[d], drop=r["drop"+str(d)])
                        for r in wells if r["role"] == "test" for d in [14, 21]])
    v = p.merge(obs, on=KEY, validate="one_to_one")
    check(len(v) == len(p), "Forecasts must match outcomes")
    return v


def schedule_scores(v, day):
    a = v[(v.day == day) & v.observed.notna()].copy()
    a["event"] = (a.observed-a.early >= 1).astype(float)
    rows = []
    for k in MODELS:
        e = a[k]-a.observed
        calls = (a[k]-a.early >= 1).astype(float)
        u = a.assign(predicted=a[k], signed=e, mae=e.abs(), hit=calls, error=abs(calls-a.event))
        z = u.groupby(GROUPS)[["observed", "early", "predicted", "signed", "mae",
                               "event", "hit", "error", "drop"]].mean()
        z["well_fraction_error"] = abs(z.hit-z.event)
        z["mean_call_error"] = abs((z.predicted-z.early >= 1).astype(float)-z.event)
        z["n"] = u.groupby(GROUPS).size()
        z["model"] = k
        z["day"] = day
        rows.append(z.reset_index())
    return pd.concat(rows, ignore_index=True)


def summarize(t, label):
    fields = ["mae", "signed", "event", "error", "well_fraction_error", "mean_call_error"]
    z = t.groupby(["day", "model", "line"])[fields].mean()
    agg = z.groupby(["day", "model"]).mean().reset_index()
    agg["case"] = label
    return agg


def evaluation(cache):
    panels = list(sheets(cache))
    wells = reduce_wells(cache, True, panels=panels)
    v = joined(read("wash_predictions"), wells)
    t = pd.concat([schedule_scores(v, day) for day in [14, 21]], ignore_index=True)
    table("wash_schedules", t.to_dict("records"))
    z = t.groupby(["day", "line", "model"])[["mae", "signed", "event", "error"]].mean()
    table("wash_lines", z.reset_index().to_dict("records"))
    table("wash_plates", t.groupby(["day", "line", "plate", "model"])[
        ["mae", "signed", "event", "error"]].mean().reset_index().to_dict("records"))
    cov = v.assign(missing=v.observed.isna(), high=v.observed >= np.log2(30001)-1e-8)
    table("wash_coverage", cov.groupby(["line", "plate", "day"]).agg(
        n=("well", "size"), missing=("missing", "sum"), large_drops=("drop", "sum"),
        at_cap=("high", "sum")).reset_index().to_dict("records"))
    series = [summarize(t, "primary"), summarize(t[t.gap != t.line.map(REPEAT)], "new_gap")]
    for plate in sorted(t.plate.unique()):
        series.append(summarize(t[t.plate != plate], "omit_"+plate))
    series.append(summarize(pd.concat([schedule_scores(v[v["drop"] == 0], d)
                                      for d in [14, 21]]), "no_large_drop"))
    for shift, scale in [(4, .1), (-4, .1), (0, .01), (0, 1.)]:
        records = reduce_wells(cache, True, shift, panels)
        preds = [u for line, d in product(LINES, [14, 21])
                 for u in fit(records, line, d, scale)[0]]
        q = joined(preds, records)
        series.append(summarize(pd.concat([schedule_scores(q, d) for d in [14, 21]]),
                                f"time{shift}" if shift else f"ridge{scale}"))
    table("wash_scores", pd.concat(series).to_dict("records"))


if __name__ == "__main__":
    import sys
    evaluation(Cache(Path(sys.argv[1])))
