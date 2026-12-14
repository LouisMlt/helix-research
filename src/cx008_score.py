"""Score immutable intervention forecasts. Preserve movie structure throughout."""
from dataclasses import replace
from pathlib import Path
import numpy as np

from .cx008_data import (ARMS, BLOCKS, books, cancer, check, daughters, numeric,
                         read, spindle, table)
from .cx008_inherit import LAWS, STAGES, estimate, loss
from .cx008_select import SPACE, fit_direct, inputs


def compare(name, preds, observed, bases, additional):
    rows = []
    errors = {key: 100*(np.array(v)-observed) for key, v in preds.items()}
    maes = {key: np.mean(abs(e)) for key, e in errors.items()}
    best = min(maes[k] for k in bases)
    for k, err in errors.items():
        margin = best-maes[k]
        maximum = max(abs(err))
        flag = ("challenge" if maximum > 10 else
                "useful" if maximum <= 5 and margin >= 2 else "unresolved")
        rows.append(dict(model=k, first_pp=err[0], second_pp=err[1], MAE_pp=maes[k],
                         advantage_pp=margin, decision=flag, **additional.get(k, {})))
    table(name+"_scores", sorted(rows, key=lambda a: a["MAE_pp"]))


def score_a(z):
    data = list(daughters(z, reveal=True))
    raw = spindle(z)
    p, _, coef = estimate(data, raw)
    test = data[-6:]
    audit = numeric(z["Figure 2C"], "B3:G5").T
    y = np.array([d.mean() for a, j, x, d in data]).reshape(6, 3)
    table("daughter_audit", (dict(arm=ARMS[i], n=sum(len(d) for a, _, _, d in data if a == i),
                                  deaths=sum(int(d.sum()) for a, _, _, d in data if a == i),
                                  mean=r.mean(), low=r.min(), high=r.max(),
                                  reported=audit[i].mean(), max_gap=abs(r-audit[i]).max())
                             for i, r in enumerate(y)))
    sealed = read("inheritance_predictions")
    forecast, extra = {}, {}
    obs = y.mean(axis=1)[-2:]
    for key, q in p.items():
        records = [r for r in sealed if r["model"] == key]
        check([r["arm"] for r in records] == list(ARMS[-2:]), "A mask")
        forecast[key] = np.array([float(r["mean"]) for r in records])
        check(np.allclose([v.mean() for v in q],
                          [float(r[f"movie{i}"]) for r in records for i in [1, 2, 3]],
                          rtol=0, atol=1e-9), "Unsealed A predictions")
        nll = []
        for v, (_, _, x, d) in zip(q, test):
            if key in LAWS:
                nll.append(loss(key, x, d, coef[key]).mean())
            else:
                # A hard zero predicts no deaths. Do not silently clip for scoring.
                from scipy.special import xlogy
                nll.append((-xlogy(d, v)-xlogy(1-d, 1-v)).mean())
        extra[key] = dict(induction_error_pp=100*np.diff(forecast[key]-obs)[0],
                          log_loss=np.mean(nll),
                          MAE_2C_pp=100*np.mean(abs(forecast[key]-audit[-2:].mean(1))))
    compare("inheritance", forecast, obs, ["constant", "copy_vehicle", "copy_pac"], extra)
    rows = []
    for case, kw in [(f"omit{i+1}", dict(omit=i)) for i in range(3)] + [
            ("scale095", dict(scale=.95)), ("scale105", dict(scale=1.05)),
            ("equal_mother", dict(mult=2)), ("four", dict(mult=4)),
            ("omit_bad", dict(drop_bad=True))]:
        for k, v in estimate(data, raw, **kw)[0].items():
            if k.startswith("copy") or (case.startswith("scale") and k not in LAWS):
                continue
            if ("mult" in kw or "drop_bad" in kw) and k not in STAGES:
                continue
            a = np.array([r.mean() for r in v]).reshape(2, 3).mean(1)
            rows.append(dict(case=case, model=k, first=a[0], second=a[1],
                             MAE_pp=100*abs(a-obs).mean(), worst_pp=100*max(abs(a-obs))))
    table("inheritance_stress", rows)


def predict(block, theta, law, top=None):
    base, q = inputs(block, 2, top)
    return base+(1-base)*theta*q[law]


def score_b(z, c):
    blocks = cancer(z, c, reveal=True)
    table("combination_outcomes", (dict(block=b.name, movies=len(b.death[3]),
          observed=b.death[3].mean(), low=b.death[3].min(), high=b.death[3].max(),
          increment=b.death[3].mean()-b.death[2].mean(),
          min_increment=b.death[3].min()-b.death[2].max(),
          max_increment=b.death[3].max()-b.death[2].min()) for b in blocks))
    forecast = {}
    for r in read("combination_predictions"):
        forecast.setdefault(r["model"], {})[r["block"]] = float(r["prediction"])
    pred = {k: [v[j] for j in BLOCKS[1:]] for k, v in forecast.items()}
    obs = np.array([b.death[3].mean() for b in blocks[1:]])
    compare("combination", pred, obs, ["unchanged", "direct", "additive", "multiplicative"], {})
    reported = numeric(c["6K"], "A2:D5").T
    tail = blocks[2]
    adjusted = tail.counts * (reported/tail.counts.sum(1))[:, None, :]
    rows = []
    for case, train, test, top in [
            ("original", blocks[0], blocks[1:], None),
            ("6K", blocks[0], [blocks[1], replace(tail, counts=adjusted)], None),
            ("top4", blocks[0], blocks[1:], 4),
            ("top5", blocks[0], blocks[1:], 5),
            ("top6", blocks[0], blocks[1:], 6),
            *((f"omit{j+1}", blocks[0].omit(j), blocks[1:], None) for j in range(3))]:
        for key in SPACE:
            t = fit_direct(train, key, top)
            a = np.array([predict(b, t, key, top) for b in test])
            if case == "original":
                check(np.allclose(a, pred[key], rtol=0, atol=1e-8), key)
            rows.append(dict(case=case, model=key, theta=t, first=a[0], second=a[1],
                             MAE_pp=100*abs(a-obs).mean(), worst_pp=100*max(abs(a-obs))))
    table("combination_stress", rows)


if __name__ == "__main__":
    import sys
    z, c = books(Path(sys.argv[1]))
    score_a(z)
    score_b(z, c)
