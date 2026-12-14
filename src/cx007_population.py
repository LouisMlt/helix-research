"""Explore the effect of applying a common law before population averaging."""
import argparse
from io import BytesIO
from pathlib import Path
import numpy as np
from openpyxl import load_workbook
from scipy.optimize import linprog

from .cx007_data import CACHE, experiments, require, result, source, table


def cell_inputs(folder, fetch):
    wb = load_workbook(BytesIO(source("g16", folder, fetch)), read_only=True, data_only=True)
    names = {"DMSO": "V", "Nocodazole": "N", "Taxol": "P", "Discodermolide": "D",
             "1 µM Taxol": "1", "5 µM Taxol": "5", "10 µM Taxol": "P"}
    blocks = {}
    for g, tab in zip("WKL", ("Fig 1a", "Fig 1c", "Fig 1e")):
        data = list(wb[tab].values)
        ix = [i for i in range(2, len(data[1])) if data[1][i]]+[len(data[1])]
        times = np.array([r[1] for r in data[2:]])
        for i, j in zip(ix, ix[1:]):
            if data[1][i] not in names:
                continue
            block = np.array([r[i:j] for r in data[2:]], float)
            v = block[(times >= 4) & (times <= 30)]-block[times < 0].mean(axis=0)
            require(np.isfinite(v).all(), "Missing post or pre frame")
            blocks[g+names[data[1][i]]] = v
    wb.close()
    return blocks


def basis(blocks, concave):
    # Constant plus nonnegative increments, or ramps flattening at each distinct knot.
    grid = np.unique(np.concatenate(list(blocks.values())))
    knots = (grid-grid[0])[1:]
    design = {}
    for k, x in blocks.items():
        z = (x-grid[0])[:, None]
        a = np.minimum(z/knots, 1.) if concave else z >= knots
        design[k] = np.r_[1., a.mean(axis=0)]
    return design


def extremum(mat, observed, arms, target, sign):
    rows = []
    for arm in arms:
        y = observed["KO" if arm[0] == "K" else "WT", arm[1]]
        veh = mat[arm[0]+"V"]
        rows.extend([mat[arm]-y.max()*veh, y.min()*veh-mat[arm]])
    coef = np.array(rows)
    obj = sign*mat[target]
    eq = mat[target[0]+"V"][None, :]
    fit = linprog(obj, A_ub=coef, b_ub=np.zeros(len(rows)), A_eq=eq, b_eq=[1.],
                  method="highs-ds", options={"primal_feasibility_tolerance": 1e-9,
                                              "dual_feasibility_tolerance": 1e-9})
    if fit.status == 2:
        return dict(status="infeasible", fold="NA", residual="NA", duality_gap="NA")
    require(fit.success, fit.message)
    primal = max(0., -fit.x.min(), np.max(coef@fit.x), abs((eq@fit.x)[0]-1))
    w, c = fit.ineqlin.marginals, fit.eqlin.marginals[0]
    dual = max(0., w.max(), (w@coef+c*eq[0]-obj).max())
    require(max(primal, dual, abs(fit.fun-c)) < 1e-7, "LP certificate")
    # A finite extremizer may be flat at zero on another vehicle. Its limit
    # is attainable by mixing with a feasible map positive on every vehicle.
    den = min(mat[k+"V"]@fit.x for k in set([i[0] for i in arms]+[target[0]]))
    if den < 1e-10:
        positive = linprog(np.zeros_like(obj), A_ub=coef, b_ub=np.zeros(len(rows)),
                           bounds=[(1, None)]+[(0, None)]*(len(obj)-1), method="highs-ds")
        require(positive.success, "No positive denominator witness")
    return dict(status="limit" if den < 1e-10 else "attained", fold=sign*fit.fun,
                residual=max(primal, dual), duality_gap=abs(fit.fun-c))


def run(folder, fetch):
    obs = experiments(folder, fetch)
    v = cell_inputs(folder, fetch)
    out = []
    scale = float(result("dose_bounds")[0]["alignment"])
    for win, times in (("4_30", slice(None)), ("4_14", slice(6)), ("16_30", slice(6, None))):
        for clip in [True, False]:
            for mult in [1., scale]:
                vals = {}
                for arm, x in v.items():
                    z = x[times].mean(axis=0)-v[arm[0]+"V"][times].mean()
                    vals[arm] = (np.maximum(z, 0) if clip else z)*(mult if arm[0] == "L" else 1)
                for shape in ["concave", "monotone"]:
                    mat = basis(vals, shape == "concave")
                    for arms, target in [(["WP"], "KP"), (["WP", "KP"], "L1"),
                                         (["WP", "KP", "WN", "KN", "WD"], "L1"),
                                         (["WP", "KP", "WN", "KN", "WD", "LP"], "L1")]:
                        if shape == "concave" and target != "KP":
                            continue
                        for sign in [1, -1]:
                            out.append(dict(minutes=win, clipped=int(clip), alignment=mult, shape=shape,
                                            given=",".join(arms), target=target,
                                            direction="min" if sign == 1 else "max",
                                            **extremum(mat, obs, arms, target, sign)))
    table("population", out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=CACHE)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    run(args.input, args.fetch)
