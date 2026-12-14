"""Whole-condition predictions and stress tests. No PEtab fitting on the test set."""
import argparse
from itertools import product, permutations
from pathlib import Path
import numpy as np
from .cx007_data import ARMS, CACHE, drivers, experiments, require, result, rho, table


def rms(x):
    return float(np.sqrt(np.mean(np.asarray(x)**2)))


def arm_data(data):
    return np.array([data[tuple(k.split("_"))] for k in ARMS])


def test_scores(y, x, raw=False):
    """Refit a single gain on two training arms only."""
    z = y-1 if raw else np.log(y)
    train = np.array([a.mean() for a in z[:2]])
    gain = np.clip(train@x[:2]/(x[:2]@x[:2]), 0, 4) if x[0] else 0
    delta = gain*x[2:4]-np.mean(z[2:4], axis=1)
    return rms(delta)


def sensitivities(y):
    scenarios = [("base", "fixed", y, rho(), False), ("linear", "refit", y, rho(), True)]
    for name, start in [("train_loo", 0), ("test_loo", 2)]:
        for i, j in product(range(3), repeat=2):
            # Repeat the retained pair twice to preserve equal arm weights.
            # Only means enter the score.
            z = np.repeat(y, 4, axis=1)
            for k, omit in enumerate([i, j], start):
                z[k] = np.repeat(np.delete(y[k], omit), 6)
            scenarios.append((name, f"{i+1}_{j+1}", z, rho(), False))
    for signs in product("lh", repeat=5):
        factors = np.array([.8 if s == "l" else 1.2 for s in signs])
        scenarios.append(("FRET_corners", "".join(signs), y, rho()*factors, False))
    details = []
    for mode, label, z, r, raw in scenarios:
        score = {k: test_scores(z, x, raw) for k, x in drivers(r).items()}
        best = min(score.values())
        for k, v in score.items():
            details.append(dict(scenario=mode, variant=label, model=k, score=v,
                                gap=v-best, lowest=int(v-best < 1e-10)))
    table("stress_scores", details)
    groups = []
    for mode in dict.fromkeys(r["scenario"] for r in details):
        for key in drivers(rho()):
            t = [d for d in details if d["model"] == key and d["scenario"] == mode]
            groups.append(dict(scenario=mode, model=key, n=len(t), lowest=sum(d["lowest"] for d in t),
                               min_score=min(d["score"] for d in t), max_score=max(d["score"] for d in t),
                               max_gap=max(d["gap"] for d in t)))
    table("stress_summary", groups)


def score(data):
    y = arm_data(data)
    checks = []
    for (g, d), vals in data.items():
        check = {"line": g, "arm": d, "n": len(vals), "mean": np.mean(vals), "min": min(vals),
                 "max": max(vals), "mean_log": np.mean(np.log(vals)) if min(vals) > 0 else "NA"}
        checks.append(check)
    table("observed_arms", checks)
    held = np.log(y)
    forecasts = result("predictions")
    scored = []
    for key in drivers(rho()):
        selected = [r for r in forecasts if r["model"] == key]
        require(tuple(r["arm"] for r in selected) == ARMS, "Incomplete predictions")
        forecast = np.array([float(r["log_fold"]) for r in selected])
        delta = forecast - held.mean(axis=1)
        primary = rms(delta[2:4])
        require(abs(primary-test_scores(y, drivers(rho())[key])) < 1e-8, "Forecast changed")
        scored.append(dict(model=key, WT_log_error=delta[2], KO_log_error=delta[3],
                           contrast_error=delta[2]-delta[3], primary=primary,
                           run_rmse=rms(forecast[2:4, None]-held[2:4]), D_rmse=rms(delta[4:])))
    best = min(r["primary"] for r in scored)
    for r in scored:
        for pct in (5, 10, 20):
            r[f"close_{pct}"] = int(r["primary"]-best <= np.log1p(pct/100))
    table("held_out", sorted(scored, key=lambda x:x["primary"]))
    transfer, markers = [], []
    for line in ("WT", "Swiss", "U2OS"):
        n, p, d = (np.log(data[line, drug]) for drug in "NPD")
        if line != "WT":
            for key, x in drivers(rho()).items():
                gain = max(0., n.mean())
                transfer.append(dict(line=line, model=key, P_log_pred=gain*x[2], P_log_obs=p.mean(),
                                     P_error=gain*x[2]-p.mean(), D_error=gain*x[4]-d.mean()))
        v, pm, dm = (data[line, "M"+k] for k in "VPD")
        for a, b, label in ((pm, dm, "P_D"), (pm, v, "P_V"), (dm, v, "D_V")):
            require(min(a) > 0 and min(b) > 0, "Use linear contrast only for nonpositive data")
            ratios = a[:, None]/b[None, :]
            diffs = [np.mean(np.log(a)-np.log(perm)) for perm in permutations(b)]
            require(np.ptp(diffs) < 1e-12, "Pairing affected mean")
            markers.append(dict(line=line, pMLC_comparison=label, log_mean_difference=diffs[0],
                                geometric_ratio=np.exp(diffs[0]), min_ratio=ratios.min(),
                                max_ratio=ratios.max(), pairings=len(diffs)))
    table("other_backgrounds", transfer)
    table("myosin", markers)
    pairings = []
    for genotype in ("WT", "KO"):
        for treatment, ref in [("P","D"), ("P","N")]:
            a, b = [np.log(data[genotype, k]) for k in (treatment, ref)]
            possible = [a-perm for perm in permutations(b)]
            sd = [x.std(ddof=1) for x in possible]
            pairings.append(dict(genotype=genotype, contrast=treatment+"_"+ref,
                                 log_mean_difference=a.mean()-b.mean(), min_sd=min(sd), max_sd=max(sd),
                                 min_change=np.min(possible), max_change=np.max(possible)))
    table("pairing", pairings)
    sensitivities(y)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", type=Path, default=CACHE)
    ap.add_argument("--fetch", action="store_true")
    args = ap.parse_args()
    score(experiments(args.input, args.fetch))
