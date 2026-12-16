"""Confront the G1 shelter mechanism with actual terminal phase percentages."""
from io import BytesIO
import numpy as np
import pandas as pd
from .cx009_data import read, table, Cache, check
from .cx009_pair import layout, plate, RUNS, window
from .cx009_shelter import lower, minimum_exposed, BASE


def evaluate(cache):
    m = layout(cache)
    singles = {f"{a[0]}{a[1]}": j for j, (_, _, a, b) in m.items() if a[0] and not b[0]}
    p = pd.DataFrame(read("shelter_predictions"))
    for j in p.columns.difference(["agent", "well"]):
        p[j] = pd.to_numeric(p[j])
    out = []
    for run in RUNS:
        total, _ = plate(cache, run)
        total.update(plate(cache, run, pairs=True))
        phase = np.loadtxt(BytesIO(cache.get("X"+str(run))), delimiter=",", skiprows=1).T/100
        for r in p[p.run == run].itertuples():
            j = next(j for j, v in m.items() if v[:2] == (2,r.well))
            f = window(phase[j], r.hour)
            check(0 <= f <= 1, "G1 fraction")
            x, ratio = r.x, r.R
            last = 2*r.hour
            def now(i):
                return total[i][last]/total[i][0]
            ex = now(singles[f"Gem{r.dose}"])/now(1)
            er = now(j)*now(1)/(now(26)*now(singles[r.agent]))
            def conservative():
                if x*2**.1 >= 1:
                    return -f-.05
                return lower(x*2**.1, ratio/2**.1)-f-.05
            out.append(dict(hour=r.hour, run=run, agent=r.agent, dose=r.dose, x=x, R=ratio,
                            observed=f, lower=r.lower, gap=r.lower-f, weak=r.weak-f,
                            stress=conservative(), vehicle=lower(x,r.shifted)-f,
                            last=lower(ex,er)-phase[j,last] if 0 < ex < 1 and er > 0 else np.nan,
                            exposed_min=minimum_exposed(ratio,f)/x,
                            nonG1_fold=r.fold_vs_gem*(1-f)/(1-r.gem_phase),
                            upper_gap=ratio-r.static_upper, lower_gap=r.static_lower-ratio,
                            conservative_upper=ratio/2**.1-(1-r.s*(1-x*2**.1)),
                            shifted_upper=r.shifted-r.static_upper))
    table("shelter_test", out)
    data = pd.DataFrame(out)
    w = p.merge(data[["hour","run","dose","agent","observed"]], validate="one_to_one")
    scores = []
    for h, x in w.groupby("hour"):
        primary = x[(x.dose >= 17) & (x.agent != "Dox20")]
        for case, g in [("primary",primary), ("all",x), ("low",x[(x.dose < 17) & (x.agent != "Dox20")]),
                        *[(f"run{r}",s) for r,s in primary.groupby("run")]]:
            for k in BASE:
                e = g[k].clip(0,1)-g.observed
                scores.append(dict(hour=h, case=case, model=k, n=len(e), mae=e.abs().mean(),
                                   bias=e.mean(), below=(e > .10).sum()))
    table("shelter_scores", scores)


if __name__ == "__main__":
    import sys
    evaluate(Cache(sys.argv[1]))
