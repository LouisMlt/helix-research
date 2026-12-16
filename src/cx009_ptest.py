"""Score combination outcomes after numerical lock, including same-plate rank."""
import numpy as np
import pandas as pd
from .cx009_data import read, table, Cache, check
from .cx009_pair import layout, plate, growth, MODELS, KEYS, TIMES, RUNS


def joined(cache):
    m = layout(cache)
    rows = []
    for run in RUNS:
        for i, series in plate(cache, run, pairs=True).items():
            pl, well, a, b = m[i]
            for h in TIMES:
                if (run, pl, well) == (9, 2, "D1"):
                    check(series[0] == 1 and np.all(series[1:] == 0), "invalid trajectory")
                    value = np.nan
                else:
                    value = growth(series, h)
                rows.append(dict(run=run, hour=h, plate=pl, well=well, absolute=value))
    pred = pd.DataFrame(read("pair_predictions"))
    for k in pred.columns.difference(["pair", "family", "well"]):
        pred[k] = pd.to_numeric(pred[k])
    u = pred.merge(pd.DataFrame(rows), on=KEYS, validate="one_to_one")
    check(len(u) == 192, "all combination wells")
    return u.assign(obs=u.absolute-u.ctrl, extra=u.absolute-u.ctrl-u.strong,
                    delta=u.absolute-u.ctrl-u.bliss, gem_ref=u.absolute-u.ctrl-u.b)


def scores(v, label):
    for k in MODELS:
        w = v.assign(signed=v[k]-v.obs, ae=abs(v[k]-v.obs))
        z = w.groupby("pair")[["signed","ae"]].mean().mean()
        g = w.groupby(["family","pair"])[["signed","ae"]].mean().groupby("family").mean().mean()
        yield dict(hour=int(w.hour.iloc[0]), case=label, model=k, n=len(v),
                   mae=z.ae, bias=z.signed, balanced=g.ae)


def ranks(x):
    for (h, run), a in x.groupby(["hour","run"]):
        t = a.set_index("pair")
        for gem in (5,10,17,30):
            l, p, d = [t.loc[f"{k}_Gem{gem}"] for k in ["Lap100", "Palbo50", "Dox20"]]
            check(l.plate == p.plate == d.plate == 2, "same plate")
            yield dict(hour=h, run=run, gem=gem, G=-l.b, cutoff=(p.a-l.a)/(p.s-l.s),
                       observed=l.obs-p.obs, **{k:l[k]-p[k] for k in MODELS},
                       lap=l.gem_ref, palbo=p.gem_ref, dox=d.gem_ref,
                       lap_pred=l.shelter-l.b, palbo_pred=p.shelter-p.b,
                       lap_absolute=l.absolute, gem_absolute=l.other+l.b)


def evaluate(cache):
    x = joined(cache)
    table("pair_observed", x[KEYS+["pair","family","absolute","obs","extra","delta"]].to_dict("records"))
    table("pair_rank", ranks(x))
    out, summary = [], []
    for h, u in x.dropna(subset=["obs"]).groupby("hour"):
        v = u[(u.run != 9) | (u.plate != 2) | (u.well != "D1")]
        for case, a in [("all", u), ("mixed", u[u.mixed == 1]), ("balanced_complete", v[v.pair != "Lap100_Gem30"]),
                        ("common_vehicle", u.assign(obs=u.absolute-u.other))]:
            out.extend(scores(a, case))
        for k in ("run", "plate", "family"):
            for name, g in u.groupby(k):
                out.extend(scores(g, k+str(name)))
        for (f, name), a in u.groupby(["family","pair"]):
            s = a.extra
            summary.append(dict(hour=h, family=f, pair=name, observed=a.obs.mean(),
                                delta_bliss=a.delta.mean(), delta_strong=s.mean(),
                                smallest=s.min(), largest=s.max(), absolute=a.absolute.mean(),
                                sheltered=(a.shelter-a.strong).mean(), mae=abs(a.shelter-a.obs).mean()))
    table("pair_means", summary)
    table("pair_scores", out)


if __name__ == "__main__":
    import sys
    evaluate(Cache(sys.argv[1]))
