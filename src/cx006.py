"""Implement the preregistered shape and binding comparisons. No fitted rate constants."""
import argparse
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_trapezoid

from .cx006_data import DEFAULT, TIMES, check, measurements, sources, table


def overlap(traces):
    # Compare entire baseline-subtracted series, allowing only spreadsheet rounding.
    rows = []
    for name1, name2 in combinations(traces, 2):
        x, y = traces[name1], traces[name2]
        error = np.max(np.abs(x[:, None] - y[None, :]), axis=2)
        rows.append(dict(first=name1, second=name2, n_first=len(x), n_second=len(y),
                         exact_pairs=int((error < 1e-8).sum()),
                         within_0_0011_pairs=int((error <= .0011).sum())))
    table("overlap", rows)


def bins(x, width):
    check(width % 5 == 0 and 600 % width == 0, "Invalid bin width")
    return np.asarray(x)[1:].reshape(-1, width // 5).mean(axis=1)


def normalized(x, width):
    b = bins(x, width)
    check(b[-1] > 0, "Nonpositive scale")
    return b / b[-1]


def rms(residual):
    return float(np.sqrt(np.mean(np.square(residual))))


def comparisons(traces):
    m = {key: x.mean(axis=0) for key, x in traces.items()}
    d, c = m["dual_D"], m["dual_C"]
    gap = m["primed"] - m["intact"]
    integral = cumulative_trapezoid(d, TIMES, initial=0)
    # The single-Fab MATCAP C comparison overlaps with intact. It is not a new test.
    tests = [("gap_from_D", gap, d), ("gap_from_C", gap, c),
             ("gap_linear", gap, TIMES), ("constant_second", c, integral),
             ("D2_from_D3", m["D_mat"], d), ("C2_from_C3", m["C_mat"], c),
             ("C4_from_C3", m["intact"], c)]
    rows, detail = [], []
    for name, obs, pred in tests:
        for width in (100, 50, 5):
            x, y = normalized(obs, width), normalized(pred, width)
            score = rms((x-y)[:-1])
            rows.append(dict(comparison=name, bin_s=width, scored=len(x)-1,
                             rmse=score, pass_010=int(score <= .10),
                             pass_015=int(score <= .15), pass_020=int(score <= .20)))
            if name.startswith("gap_"):
                for j, (v, w) in enumerate(zip(x, y, strict=True)):
                    detail.append(dict(comparison=name, bin_s=width, end_s=width*(j+1),
                                       observed_scaled=v, predicted_scaled=w, residual=v-w))
    table("scores", rows)
    table("shape", detail)
    table("gap", [dict(end_s=100*(j+1), intact=bins(m["intact"], 100)[j],
                       primed=bins(m["primed"], 100)[j], excess=bins(gap, 100)[j],
                       dual_D=bins(d, 100)[j], dual_C=bins(c, 100)[j])
                  for j in range(6)])
    table("gap_checks", [dict(
        post_100_positive=int((gap[TIMES > 100] > 0).sum()),
        post_100_frames=int((TIMES > 100).sum()),
        minimum=gap[TIMES > 100].min(),
        minimum_time_s=TIMES[TIMES > 100][np.argmin(gap[TIMES > 100])],
        final_bin_ratio=bins(m["primed"], 100)[-1]/bins(m["intact"], 100)[-1],
        gain_to_erase=bins(m["intact"], 100)[-1]/bins(m["primed"], 100)[-1])])


def curvature(r, y):
    """Minimum common log-radius for each separate constraint, holding r fixed."""
    check(0 < r[0] < r[1] < r[2] and min(y) > 0, "Invalid ratios")
    h = (r[1]-r[0])/(r[2]-r[0])
    z = np.log(y/r)
    middle = z[1] - ((1-h)*z[0] + h*z[2])
    inc = max(0., *(z[j]-z[i] for i, j in combinations(range(3), 2)))
    return dict(order=inc/2, convex=max(0., middle)/2,
                linear=np.ptp(z)/2, invariant=np.ptp(np.log(y))/2)


def lattice(ep):
    y = np.array([a.mean() for a in ep["6C"]])
    y /= y[0]
    bind = np.array([a.mean() for a in ep["5D"]])
    result, checks = [], []
    for version, r in [("workbook", bind/bind[0]), ("article", np.array([1., 2.1, 3.4]))]:
        for label, x, p in zip(("GDP", "Taxol", "GMPCPP"), r, y, strict=True):
            result.append(dict(version=version, state=label, binding=x, D=p,
                               D_per_binding_proxy=p/x, linear_fold_error=x/p,
                               invariant_fold_error=p))
        for test, eps in curvature(r, y).items():
            checks.append(dict(version=version, constraint=test, min_log_radius=eps,
                               required_factor=np.exp(eps),
                               **{f"pass_{p}": int(eps <= np.log1p(p/100))
                                  for p in (0, 5, 10, 20)}))
    table("lattice", result)
    table("lattice_checks", checks)


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--input", type=Path, default=DEFAULT)
    args = parser.parse_args()
    ep, tr = measurements(args.input, sources(args.input, args.fetch))
    overlap(tr)
    comparisons(tr)
    lattice(ep)
    return tr


if __name__ == "__main__":
    run()
