"""Reserved AU00x02 late mortality and condition/field sensitivity."""
import pandas as pd
from .cx009_data import read, table, Cache, check
from .cx009_early import cohort, count, KEY, MODELS
from .cx009_family import split


def evaluate(cache):
    p = pd.DataFrame(read("early_predictions"))
    for j in p.columns.difference(["field","well"]):
        p[j] = pd.to_numeric(p[j])
    obs = [dict(**m, **count(tree,180)) for m, cells, tree in cohort(cache, score=True)]
    t = p.merge(pd.DataFrame(obs), on=KEY, validate="one_to_one")
    check(len(t) == len(obs) == len(p), "all families")
    t["loss"] = t.n.eq(0).astype(float)
    t["prior"] = 1-t.alive
    by = ["run","well"]
    audit = []
    for (run, well), a in t.groupby(by):
        h, lo, hi = split(a)
        audit.append(dict(run=run, well=well, n=len(a), fields=a.field.nunique(),
                          prior=a.prior.sum(), lost=int(a.loss.sum()), post=int(a.loss.sum()-a.prior.sum()),
                          zero=a.loss.mean(), independent=h[0], lower=lo, upper=hi, gain=a.loss.mean()-h[0]))
    table("early_observed", audit)
    scores, records = [], []
    for case, v in [("all",t), ("live",t[t.alive == 1])]:
        for model in MODELS + (["unconditional_growth","raw_pool"] if case == "all" else []):
            z = v.assign(brier=(v[model]-v.loss)**2, predicted=v[model])
            w = z.groupby(by)[["loss","predicted","brier"]].mean().reset_index()
            w["bias"] = w.predicted-w.loss
            w["mae"] = w.bias.abs()
            w["case"], w["model"] = case,model
            records.extend(w.to_dict("records"))
            s = w.groupby("run")[["bias","mae","brier"]].mean()
            for run in list(s.index)+["all"]:
                a = s.mean() if run == "all" else s.loc[run]
                scores.append(dict(case=case, model=model, run=run, **a.to_dict()))
    table("early_wells", records)
    table("early_scores", scores)
    runs = []
    for field in sorted(t.field.unique()):
        u = t[t.field != field]
        for k in MODELS:
            e = (u[k]-u.loss).groupby([u.run,u.well]).mean().abs()
            runs.append(dict(omit=field, model=k, mae=e.groupby("run").mean().mean()))
    table("early_omit", runs)


if __name__ == "__main__":
    import sys
    evaluate(Cache(sys.argv[1]))
