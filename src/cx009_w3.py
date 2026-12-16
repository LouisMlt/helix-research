"""Further temporal forecasts. Never read a week-five endpoint without --score."""
import numpy as np
import pandas as pd
from .cx009_data import read, table, Cache, check
from .cx009_late import samples, CAP, KEY, MODELS, projection


def populations(cache, offset, reveal):
    g = {}
    for m, v, _ in samples(cache, reveal, offset):
        g.setdefault(tuple(m[k] for k in KEY[:3]), []).append(v)
    for ids, a in sorted(g.items()):
        check(len(a) == 12, "replicate count")
        yield dict(zip(KEY[:3], ids)), np.array(a)


def predict(cache):
    late = pd.DataFrame(read("late_schedules"))
    for offset in [0, 7]:
        rows = []
        for m, v in populations(cache, offset, False):
            out = projection(v.mean(axis=0))
            preds = [projection(x) for x in v]
            r = dict(**m)
            for k in MODELS[:5]:
                r[k] = out[k]
                r["by_"+k] = np.log2(np.mean([2**p[k] for p in preds]))
            train = late[late.plate != m["plate"]]
            correction = np.median(train.obs.astype(float)-train.single.astype(float))
            r["adjusted"] = np.clip(out["recent"]+correction, 0, CAP)
            if not offset:
                cross = [projection(np.array([0., a, b]))["recent"] for a in v[:, 1] for b in v[:, 2]]
                r["unlinked"] = np.log2(np.mean(np.exp2(cross)))
            rows.append(r)
        table("w3_predictions" if offset else "late_exploratory", rows)


def score(cache):
    result = []
    for offset in [0, 7]:
        u = pd.DataFrame(read("w3_predictions" if offset else "late_exploratory"))
        models = u.columns[3:]
        obs = [dict(**m, measured=min(CAP, np.log2(1+v[:, -1].mean())))
               for m, v in populations(cache, offset, True)]
        u["gap"] = u.gap.astype(int)
        v = u.merge(pd.DataFrame(obs), validate="one_to_one")
        check(len(v) == len(u) == (4 if offset else 17), "eligible schedules")
        if offset:
            table("w3_schedules", v.to_dict("records"))
        for k in models:
            diff = (v[k].astype(float)-v.measured)
            for line, w in diff.groupby(v.line):
                result.append(dict(day=28+offset, line=line, model=k, mae=w.abs().mean(),
                                   bias=w.mean(), n=len(w)))
            result.append(dict(day=28+offset, line="all", model=k, n=len(v),
                               mae=diff.abs().groupby(v.line).mean().mean(),
                               bias=diff.groupby(v.line).mean().mean()))
    table("w3_scores", result)


if __name__ == "__main__":
    import sys
    (score if "--score" in sys.argv else predict)(Cache(sys.argv[1]))
