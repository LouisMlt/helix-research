"""Separately locked 48 h Cal51 intervention. No Tucker outcome used to fit."""
import numpy as np
from scipy.optimize import minimize_scalar

from .cx008_data import Block, books, cancer, check, numeric, read, table
from .cx008_select import SPACE, baselines, burden, fit_direct
from .cx008_score import predict

PRIMARY = ("two", "one_loss")


def shorter(s, reveal=False):
    k = numeric(s["Figure 6K"], "B4:M6").reshape(3, 4, 3).transpose(1, 0, 2)
    p = numeric(s["Figure 6J"], "B3:M6")[[1, 3]].sum(0).reshape(4, 3)
    early = numeric(s["Figure 6M"], "B3:M3").reshape(4, 3)
    death = numeric(s["Figure 6O"], "B4:E6" if reveal else "B4:D6").T
    # The bins sum to substantially less than 100%. Stress the discrepant prevalence.
    total = k.sum(axis=1)
    check(np.all(total <= 1) and np.all(p[total == 0] == 0), "Scribano denominator")
    scale = np.divide(p, total, out=np.zeros_like(total), where=total > 0)
    return (Block("Cal51_48", k, early, death),
            Block("Cal51_48J", k*scale[:, None, :], early, death))


def rival(block, i, name, law, a):
    m0, m1 = burden(block)[name][i:i+2]
    base = block.death[i].mean()
    if law == "extra":
        return min(1., base + a*max(0., m1-m0)), True
    return 1-(1-base)*(1-a*m1)/(1-a*m0), base >= a*m0


def fit_rival(train, name, law):
    def objective(a):
        return sum(((rival(train, i, name, law, a)[0]-train.death[i+1])**2).sum()
                   for i in [0, 2])
    sol = minimize_scalar(objective, bounds=(0, 1), method="bounded",
                          options={"xatol": 1e-12})
    check(sol.success, "Rival calibration")
    return min([0., sol.x, 1.], key=objective)


def forecasts(train, b):
    for name in SPACE:
        t = fit_direct(train, name)
        p = predict(b, t, name)
        yield name, t, p, "NA"
        if name in PRIMARY:
            for law in ["extra", "separable"]:
                a = fit_rival(train, name, law)
                v, ok = rival(b, 2, name, law, a)
                ok = ok and all(rival(train, i, name, law, a)[1] for i in [0, 2])
                yield name+"_"+law, a, v, int(ok) if law == "separable" else "NA"
            d = b.death[2].mean()
            yield name+"_short", t, 1-(1-d)*((1-p)/(1-d))**(2/3), "NA"
    for k, p in baselines(b).items():
        yield k, "NA", p, "NA"


def freeze(train, s):
    b, alt = shorter(s)
    table("short_inputs", (dict(arm=a, k_any=b.counts[i].sum(0).mean(),
          j_any=alt.counts[i].sum(0).mean(),
          max_gap=abs(b.counts[i].sum(0)-alt.counts[i].sum(0)).max(),
          k_two=burden(b)["two"][i], early=b.early[i].mean(),
          death=b.death[i].mean() if i < 3 else "masked")
          for i, a in enumerate(["vehicle", "GSK", "drug", "combo"])))
    table("short_predictions", (dict(input=block.name, model=k, parameter=t,
          prediction=p, feasible_separable=ok) for block in (b, alt)
          for k, t, p, ok in forecasts(train, block)))


def evaluate(train, s):
    b, alt = shorter(s, True)
    y = b.death[3].mean()
    rows = []
    for r in read("short_predictions"):
        block = b if r["input"] == b.name else alt
        k, p = r["model"], float(r["prediction"])
        v = [predict(block, fit_direct(train.omit(j), k), k) for j in range(3)] if k in PRIMARY else [p]
        rows.append(dict(input=block.name, model=k, error_pp=100*(p-y),
                         low_omit=min(v) if k in PRIMARY else "NA",
                         high_omit=max(v) if k in PRIMARY else "NA"))
    table("short_scores", rows)
    table("short_outcome", [dict(block=b.name, mean=y, low=b.death[3].min(),
          high=b.death[3].max(), increment=y-b.death[2].mean())])


if __name__ == "__main__":
    from pathlib import Path
    import sys
    z, c, s = books(Path(sys.argv[1]), keys=("Z", "C", "cinpm"))
    (evaluate if "--score" in sys.argv else freeze)(cancer(z, c)[0], s)
