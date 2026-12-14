"""CENP-E addition. Brute-force PEtab Select with an exact affine backend."""
from pathlib import Path
import shutil

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import norm

from .cx008_data import ROOT, books, cancer, check, save, table

SPACE = ("any", "two", "three", "one_loss", "two_loss", "early", "joint", "direct")
MODEL = ROOT / "models/cx008"
BUILD = ROOT / "build/cx008/selection"


def burden(block, top=None):
    f = block.counts.mean(axis=2)
    k = np.arange(1, f.shape[1]+1)
    if top is not None:
        k[-1] = top
    m = {key: f[:, t:].sum(axis=1) for t, key in enumerate(SPACE[:3])}
    m["one_loss"] = f @ (1-2.**(-k))
    m["two_loss"] = f @ (1-(1+k)*2.**(-k))
    m["early"] = block.early.mean(axis=1)
    m["joint"] = m["early"] * m["any"]
    return m


def inputs(block, i, top=None):
    d0 = block.death[i].mean()
    q = {name: max(0., m[i+1]-m[i])/(1-m[i]) if m[i] < 1 else 0.
         for name, m in burden(block, top).items()}
    q["direct"] = 1.
    return d0, q


def conditions(blocks):
    for j, b in enumerate(blocks):
        for i in ([0, 2] if j == 0 else [2]):
            base, q = inputs(b, i)
            yield dict(conditionId="id_"+b.name+("_veh" if i == 0 else "_drug"), base=base,
                       **{"q_"+k: q[k] for k in SPACE})


def prepare(blocks):
    BUILD.mkdir(parents=True, exist_ok=True)
    for path in MODEL.iterdir():
        if path.is_file():
            shutil.copyfile(path, BUILD/path.name)
    rows = list(conditions(blocks))
    save(BUILD/"conditions.tsv", rows)
    # Static event endpoint at algebraic t=0. Physical follow-up is block-specific.
    save(BUILD/"measurements.tsv", (dict(observableId="death",
         simulationConditionId=rows[n]["conditionId"], time=0, measurement=y)
         for n, i in enumerate([1, 3]) for y in blocks[0].death[i]))


def design(prob, name):
    import sympy as sp
    obs = prob.observable_df.loc["death"]
    check((obs.observableTransformation, obs.noiseDistribution, obs.noiseFormula) ==
          ("lin", "normal", "noise_sd"), "Unsupported observation")
    par = prob.parameter_df
    check(list(par[par.estimate == 1].index) == ["theta"], "Free parameters")
    fixed = par.loc[par.estimate == 0, "nominalValue"].astype(float).to_dict()
    check(all(fixed["use_"+k] == int(name == k) for k in SPACE), "Model mapping")
    expr = sp.sympify(obs.observableFormula).subs(fixed)
    theta = sp.Symbol("theta")
    rows = {}
    for key, row in prob.condition_df.iterrows():
        eq = expr.subs(row.to_dict())
        x = sp.diff(eq, theta)
        check(not x.free_symbols, "Non-affine")
        rows[key] = (float(eq.subs(theta, 0)), float(x))
    df = prob.measurement_df
    check((df.observableId == "death").all() and (df.time == 0).all() and
          list(df.simulationConditionId) == [k for k in list(rows)[:2] for _ in range(3)],
          "Calibration mask")
    b, x = np.array([rows[key] for key in df.simulationConditionId]).T
    bounds = par.loc["theta", ["lowerBound", "upperBound"]].to_numpy(float)
    return rows, b, x, df.measurement.to_numpy(float), bounds, fixed["noise_sd"]


def fit_direct(block, name, top=None):
    base, q = zip(*(inputs(block, i, top) for i in [0, 2]))
    x = (1-np.array(base))*np.array([v[name] for v in q])
    diff = block.death[[1, 3]].mean(1)-base
    check(x@x > 0, name + " unidentifiable")
    return np.clip((diff@x)/(x@x), 0, 1)


def baselines(block):
    v, g, d = block.death[:3].mean(axis=1)
    return {"unchanged": d, "additive": np.clip(d+g-v, 0, 1),
            "multiplicative": np.clip(1-(1-d)*(1-g)/(1-v), 0, 1)}


def select(blocks):
    import libsbml
    import petab.v1 as petab
    import petab_select as ps
    prepare(blocks)
    check(libsbml.readSBMLFromFile(str(BUILD/"endpoint.xml")).getNumErrors() == 0, "SBML")
    problem = ps.Problem.from_yaml(BUILD/"select.yaml")
    step = ps.ui.start_iteration(problem=problem)
    candidates = step[ps.UNCALIBRATED_MODELS]
    fits, predictions = [], []
    for model in candidates:
        name = model.model_subspace_id
        prob = model.to_petab()[ps.PETAB_PROBLEM]
        check(not petab.lint_problem(prob), "PEtab lint")
        rows, b, x, y, bounds, sd = design(prob, name)
        check(x@x > 0, "Identifiability")
        unconstrained = (x @ (y-b))/(x@x)
        theta = np.clip(unconstrained, *bounds)
        check(abs(theta-fit_direct(blocks[0], name)) < 1e-8, name)
        opt = minimize_scalar(lambda t: -norm.logpdf(y, loc=b+t*x, scale=sd).sum(),
                              bounds=bounds, method="bounded", options={"xatol": 1e-11})
        nll = len(b)*np.log(sd*np.sqrt(2*np.pi)) + np.sum((y-b-theta*x)**2)/(2*sd**2)
        check(opt.success and abs(opt.x-theta) < 1e-6 and abs(opt.fun-nll) < 1e-5, name)
        model.set_estimated_parameters({"theta": float(theta)})
        model.set_criterion(ps.Criterion.NLLH, float(nll))
        fits.append(dict(model=name, theta=theta, unbounded=unconstrained, curvature=x@x/sd**2,
                         boundary=int(theta in bounds), free=1, n=6, NLLH=nll,
                         alt_gap=abs(opt.x-theta), hash=str(model.hash)))
        for block in blocks[1:]:
            b0, slope = rows["id_"+block.name+"_drug"]
            predictions.append(dict(block=block.name, model=name, baseline=b0,
                                    prediction=b0+slope*theta))
    final = ps.ui.end_iteration(problem, step[ps.CANDIDATE_SPACE], candidates)
    check({m.model_subspace_id for m in final[ps.MODELS]} == set(SPACE) and len(fits) == 8,
          "Incomplete enumeration")
    for block in blocks[1:]:
        for key, p in baselines(block).items():
            predictions.append(dict(block=block.name, model=key,
                                    baseline=block.death[2].mean(), prediction=p))
    table("select_inputs", conditions(blocks))
    table("select_fit", fits)
    table("combination_predictions", predictions)


if __name__ == "__main__":
    import sys
    select(cancer(*books(Path(sys.argv[1]))))
