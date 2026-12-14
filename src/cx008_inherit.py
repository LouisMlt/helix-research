"""Convex composite-risk calibration and pre-outcome predictions in MCF10A."""
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize, lsq_linear

from .cx008_data import ARMS, check, daughters, spindle, table

LAWS = ("constant", "loss", "gain", "absolute", "loss2", "absolute2",
        "severe", "disomy", "asymmetric", "logistic")
STAGES = ("early", "anaphase", "persistent")


def load_matrix(law, r):
    x, g = np.maximum(1-r, 0), np.maximum(r-1, 0)
    h = {"constant": (), "loss": (x,), "gain": (g,), "absolute": (x+g,),
         "loss2": (x*x,), "absolute2": ((x+g)**2,),
         "severe": ((r <= .8).astype(float),),
         "disomy": (-np.log1p(-np.minimum(x, .999)**2),),
         "asymmetric": (x, g), "logistic": (x,)}[law]
    return np.column_stack((np.ones_like(r), *h))


def risk(law, r, coef):
    u = load_matrix(law, r) @ coef
    return expit(u) if law == "logistic" else -np.expm1(-u)


def loss(law, r, y, coef):
    u = load_matrix(law, r) @ coef
    if law == "logistic":
        return np.logaddexp(0., u) - y*u
    return np.where(y == 1, -np.log(-np.expm1(-u)), u)


def fit(data, law):
    x = np.concatenate([r for _, _, r, _ in data])
    y = np.concatenate([d for _, _, _, d in data])
    w = np.concatenate([np.full(len(r), 1/(len(r)*len(data))) for _, _, r, _ in data])
    X = load_matrix(law, x)
    logistic = law == "logistic"
    k = X.shape[1]
    bounds = [(-12, 12), (0, 200)] if logistic else [
        (-np.log1p(-.0001), -np.log(.0001))] + [(0, 1000)]*(k-1)

    def obj(coef):
        u = X @ coef
        score = expit(u)-y if logistic else 1-y/(-np.expm1(-u))
        return w @ loss(law, x, y, coef), X.T @ (w*score)

    s = np.array([-3., 10.]) if logistic else np.r_[.04, np.repeat(4., k-1)]
    a = minimize(obj, s, jac=True, method="L-BFGS-B", bounds=bounds,
                 options=dict(ftol=1e-15, gtol=1e-11, maxls=80))
    b = minimize(obj, s*.35, jac=True, method="SLSQP", bounds=bounds,
                 options=dict(ftol=1e-13, maxiter=500))
    gap = abs(a.fun-b.fun)
    check(a.success and b.success and gap < 1e-8, (law, a.message, b.message, gap))
    edge = any(min(abs(u-lo), abs(u-hi)) < 1e-7 for u, (lo, hi) in zip(a.x, bounds))
    return a.x, dict(loss=a.fun, free=k, edge=int(edge), alt_gap=gap, nfev=a.nfev)


def mixes(raw, i, mult):
    w = raw*np.array([2., 2., 2., mult])
    p = w[:, :, i:].sum(2)/w.sum(2)
    return np.stack((1-p, p), axis=-1)


def estimate(data, raw, omit=-1, scale=1., mult=3., drop_bad=False):
    train = [(a, j, x, y) for a, j, x, y in data if a < 4 and j != omit]
    test = [(a, j, r*scale) for a, j, r, _ in data if a >= 4]
    predictions, fits, coefs = {}, [], {}
    for law in LAWS:
        c, status = fit(train, law)
        coefs[law] = c
        fits.append(dict(model=law, **status, intercept=c[0], a=c[1] if len(c)>1 else "NA",
                         c=c[2] if len(c)>2 else "NA"))
        predictions[law] = [risk(law, r, c) for a, j, r in test]
    for base, key in [(0, "copy_vehicle"), (2, "copy_pac")]:
        predictions[key] = [np.full_like(r, np.mean([y.mean() for u, _, _, y in train
                                                     if u == a-4+base])) for a, j, r in test]
    for i, stage in enumerate(STAGES, start=1):
        inputs = mixes(raw, i, mult)
        pairs = [(inputs[a, j], y.mean()) for a, j, _, y in train
                 if not drop_bad or abs(raw[a, j].sum()-1) < .001]
        X, y = map(np.array, zip(*pairs))
        sol = lsq_linear(X, y, bounds=(0, 1), tol=1e-13)
        check(sol.success and np.linalg.matrix_rank(X) == 2, stage)
        coefs[stage] = sol.x
        predictions[stage] = [np.full_like(r, inputs[a, j] @ sol.x) for a, j, r in test]
    return predictions, fits, coefs


def forecast(z):
    data, raw = list(daughters(z)), spindle(z)
    predictions, fits, coefs = estimate(data, raw)
    table("inheritance_fit", fits)
    table("spindle_fit", [dict(model=s, risk_other=coefs[s][0], risk_exposed=coefs[s][1])
                          for s in STAGES])
    table("inheritance_predictions", (
        dict(model=m, arm=ARMS[4+t], mean=np.mean(p), movie1=p[0], movie2=p[1], movie3=p[2])
        for m, v in predictions.items() for t in (0, 1)
        for p in [[q.mean() for q in v[t*3:t*3+3]]]))


if __name__ == "__main__":
    from pathlib import Path
    from .cx008_data import books
    import sys
    forecast(next(books(Path(sys.argv[1]))))
