"""PEtab Select exhaustive comparison and exact endpoint calibration."""
import argparse
from pathlib import Path
import shutil
import numpy as np
from scipy.optimize import least_squares
from scipy.stats import lognorm
import sympy as sp

from .cx007_data import (ARMS, CACHE, MODEL, SELECT, SWITCHES, drivers,
                         experiments, require, rho, table, write)


def prepare(data, target=SELECT):
    target.mkdir(parents=True, exist_ok=True)
    for spec in MODEL.iterdir():
        if spec.is_file() and spec.suffix in (".tsv", ".xml", ".yaml"):
            shutil.copyfile(spec, target/spec.name)
    write(target/"measurements.tsv",
          (dict(observableId="actin", simulationConditionId=arm, time=3600, measurement=y)
           for arm in ARMS[:2] for y in data[tuple(arm.split("_"))]))


def design(problem):
    """Use actual PEtab condition overrides and materialized model switches."""
    obs = problem.observable_df.loc["actin"]
    require((obs.observableTransformation, obs.noiseDistribution, obs.noiseFormula) ==
            ("log", "normal", "sigma"), "Custom backend only applies to this noise law")
    par = problem.parameter_df
    fixed = {"use_"+s: int(par.at["use_"+s, "nominalValue"]) for s in SWITCHES}
    require(sum(fixed.values()) <= 1, "Overlapping mechanisms")
    expr = sp.sympify(obs.observableFormula)
    gain = sp.Symbol("gain")
    slopes = []
    for arm in ARMS:
        formula = expr.subs({**fixed, **problem.condition_df.loc[arm].to_dict()})
        require(formula.subs(gain, 0) == 1, "Unit baseline")
        d = sp.simplify(sp.diff(formula, gain)/formula)
        require(not d.free_symbols, "Nonlinear signal")
        slopes.append(float(d))
    names = {p for p in par.index if par.at[p, "estimate"] == 1}
    require(names == ({"sigma", "gain"} if sum(fixed.values()) else {"sigma"}), "Free parameters")
    data = problem.measurement_df
    require(list(data.simulationConditionId) == ["WT_N"]*3+["KO_N"]*3 and
            (data.time == 3600).all() and (data.observableId == "actin").all(), "Calibration split")
    return np.array(slopes), data.measurement.to_numpy(float)


def calibrate(x, y, bounds):
    b = np.repeat(x[:2], 3)
    z = np.log(y)
    active = (b@b > 0)
    lo, hi = bounds["gain"]
    g = np.clip(b@z/(b@b), lo, hi) if active else 0.
    sd = np.clip(np.sqrt(np.mean((z-g*b)**2)), *bounds["sigma"])
    nll = -lognorm.logpdf(y, s=sd, scale=np.exp(g*b)).sum()
    check = .5*len(y)*np.log(2*np.pi*sd**2)+z.sum()+.5*np.sum(((z-g*b)/sd)**2)
    require(abs(check-nll) < 1e-8, "Likelihood mismatch")
    delta, nfev = 0., 0
    if active:
        for start in (.02, 2., 3.95):
            sol = least_squares(lambda v: v[0]*b-z, [start], bounds=(lo, hi), gtol=1e-13,
                                ftol=1e-13, xtol=1e-13)
            require(sol.success, "Numerical fit failed")
            delta = max(delta, abs(sol.x[0]-g))
            nfev += sol.nfev
    require(delta < 1e-6, "Independent fit disagrees")
    return g, sd, nll, nfev, (g in (lo, hi) if active else False) or sd in bounds["sigma"]


def run(folder, fetch):
    import petab.v1 as petab
    import petab_select as ps
    import libsbml
    prepare(experiments(folder, fetch, train_only=True))
    sbml = libsbml.readSBMLFromFile(str(SELECT/"endpoint.xml"))
    require(sbml.getNumErrors() == 0, "Invalid XML")
    problem = ps.Problem.from_yaml(SELECT/"select.yaml")
    iteration = ps.ui.start_iteration(problem=problem)
    fits, prediction, failures = [], [], []
    expected = drivers(rho())
    candidates = iteration[ps.UNCALIBRATED_MODELS]
    for m in candidates:
        key = "null" if m.model_subspace_id == "no_signal" else m.model_subspace_id
        try:
            prob = m.to_petab()[ps.PETAB_PROBLEM]
            require(not petab.lint_problem(prob), "PEtab validation")
            x, y = design(prob)
            require(np.allclose(x, expected[key], rtol=0, atol=1e-9), "Switch or FRET input")
            bounds = {k: tuple(prob.parameter_df.loc[k, ["lowerBound", "upperBound"]].astype(float))
                      for k in ("gain", "sigma")}
            g, s, nll, calls, edge = calibrate(x, y, bounds)
            m.set_estimated_parameters({"sigma": s, **({"gain": g} if key != "null" else {})})
            m.set_criterion(ps.Criterion.NLLH, float(nll))
            fits.append(dict(model=key, hash=str(m.hash), gain=g, sigma=s, NLLH=nll,
                             n=6, free=1+int(key != "null"), nfev=calls, boundary=int(edge)))
            for arm, u in zip(ARMS, x):
                prediction.append(dict(model=key, arm=arm, role="train" if arm.endswith("_N")
                                       else "prediction", signal=u, log_fold=g*u, fold=np.exp(g*u)))
        except Exception as exc:
            failures.append(dict(model=key, status=type(exc).__name__, detail=str(exc)))
            raise
        finally:
            table("fit_status", failures or [dict(model="all", status="success", detail="zero failures")])
    final = ps.ui.end_iteration(problem, iteration[ps.CANDIDATE_SPACE], candidates)
    require({"null" if m.model_subspace_id == "no_signal" else m.model_subspace_id for m in final[ps.MODELS]} == set(expected), "Incomplete iteration")
    require(len(fits) == 8, "Unexpected model count")
    table("training", fits)
    table("predictions", prediction)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", type=Path, default=CACHE)
    ap.add_argument("--fetch", action="store_true")
    args = ap.parse_args()
    run(args.input, args.fetch)
