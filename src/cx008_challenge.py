"""Post-score falsification and a matched-mean discriminator."""
from itertools import product
import numpy as np
from scipy.optimize import linprog

from .cx008_data import books, check, cancer, numeric, table
from .cx008_select import burden, fit_direct, inputs
from .cx008_transport import shorter, PRIMARY, fit_rival, rival


def transfer(x, m0, m1, t):
    return x+(1-x)*t*max(m1-m0, 0.)/(1-m0)


def tilt(p, r):
    return p*r/(1+(r-1)*p)


def sensitivity(blocks):
    train = blocks[0]
    rows = []
    for r in [.5, 2/3, 1., 1.5, 2.]:
        u = tilt(burden(train)["two"], r)
        a = train.death.mean(1)
        slope = (1-a[::2])*np.diff(u)[::2]/(1-u[::2])
        t = np.clip(slope@np.diff(a)[::2]/(slope@slope), 0, 1)
        for b in blocks[1:]:
            m0, m1 = burden(b)["two"][2:]
            d, y = b.death.mean(1)[2:]
            p = transfer(d, tilt(m0, r), tilt(m1, r), t)
            rows.append(dict(block=b.name, relative_yield=r, theta=t, prediction=p,
                             error_pp=100*(p-y)))
    table("daughter_tilt", rows)
    # Frechet extrema on the two marginals of the joint model.
    rows = []
    for b in blocks:
        g, k = b.early.mean(1), burden(b)["any"]
        lo, hi = np.maximum(0, g+k-1), np.minimum(g, k)
        d, y = b.death.mean(1)[2:]
        rows.append(dict(block=b.name, observed=y, independent=transfer(d, g[2]*k[2], g[3]*k[3], 1),
                         minimum=transfer(d, hi[2], lo[3], 1), maximum=transfer(d, lo[2], hi[3], 1)))
    table("dependence", rows)


def challenge(blocks):
    rows = []
    for b, k in product(blocks, PRIMARY):
        for i in [0, 2]:
            d, y = b.death.mean(1)[i:i+2]
            m0, m1 = burden(b)[k][i:i+2]
            t = fit_direct(blocks[0], k)
            p = transfer(d, m0, m1, t)
            rows.append(dict(block=b.name, model=k, background="vehicle" if not i else "drug",
                       observed=y, fitted=p, error_pp=100*(p-y),
                       implied_theta=(y-d)/(1-d)*(1-m0)/(m1-m0),
                       excess_above_new_hits=(y-d)-(m1-m0)))
    table("background", rows)
    rows = []
    for k, law in product(PRIMARY, ["extra", "separable"]):
        a = fit_rival(blocks[0], k, law)
        for b in blocks[1:]:
            d1, ok = rival(b, 2, k, law, a)
            rows.append(dict(model=k, law=law, block=b.name, coefficient=a, pred=d1,
                        error_pp=100*(d1-b.death[3].mean()), feasible=int(ok)))
    table("rivals", rows)


def monotone(blocks, include_vehicle, common, tolerance=None):
    """Minimum uniform death error. Arbitrary monotone count-specific risks.

    K >= 3 collapsed in every study. Common model shares risk increments across
    backgrounds with independent intercepts. The flexible case shares nothing
    across inhibitor contrasts but keeps the two arms on the same response curve.
    """
    pairs = [(b, i) for b in blocks for i in ([0, 2] if include_vehicle else [2])]
    n = len(pairs)
    k = 3 if common else 3*n
    length = n+k+1
    A, B = [], []
    for j, (b, i) in enumerate(pairs):
        start = n if common else n+3*j
        row = np.zeros(length)
        row[j] = 1
        row[start:start+3] = 1
        A.append(row)
        B.append(1.)
        m = burden(b)
        for arm in [i, i+1]:
            for sign in (-1, 1):
                row = np.zeros(length)
                row[j] = sign
                row[start:start+3] = sign*np.array([m[l][arm] for l in ["any", "two", "three"]])
                row[-1] = -1
                A.append(row)
                B.append(sign*b.death[arm].mean())
    obj = np.zeros(length)
    obj[-1] = 1
    if tolerance is not None:
        check(common, "A shared curvature is required")
        bounds = [(0., 1.)]*(length-1)+[(0., tolerance)]
        obj[:] = 0
        obj[n:n+2] = [-1., 1.]
        row = dict(vehicle=int(include_vehicle), tolerance_pp=tolerance*100)
        for tag, sign in [("min", 1), ("max", -1)]:
            sol = linprog(sign*obj, A_ub=A, b_ub=B, bounds=bounds, method="highs-ds")
            check(sol.success, "No feasible profile")
            row[tag+"_pp"] = 25*sign*sol.fun
            for i in range(3):
                row[tag+"_jump"+str(i+1)] = sol.x[n+i]
        return row
    fits = [linprog(obj, A_ub=A, b_ub=B, bounds=(0, 1), method=method)
            for method in ["highs-ipm", "highs-ds"]]
    check(all(f.success for f in fits) and abs(fits[0].fun-fits[1].fun) < 1e-8, "LP")
    x = fits[0].x
    return dict(blocks=len(blocks), vehicle=int(include_vehicle), shared=int(common),
                minimum_error_pp=100*x[-1], jump1=x[n] if common else "NA",
                jump2=x[n+1] if common else "NA", jump3=x[n+2] if common else "NA")


def design(train, b):
    # Synthetic interventions redistribute a fixed additional count a per mother.
    d = b.death[2].mean()
    laws = ("two", "one_loss", "any", "three")
    risks = {k: [] for k in laws}
    for a in np.linspace(0, .6, 31):
        check(a <= 1-burden(b)["any"][2], "Insufficient zero-count supply")
        for k, fs, fp in zip(laws, [0, .5, 1, 0], [1, .75, 1, 0]):
            t = fit_direct(train, k)
            m = burden(b)[k][2]
            single = transfer(d, m, m+a*fs, t)
            double = transfer(d, m, m+a*fp/2, t)
            risks[k].append(dict(model=k, load=a, single=single, double=double,
                                  contrast_pp=100*(double-single)))
    table("discriminator", [row for data in risks.values() for row in data])
    rows = []
    for j, top, k in product([-1, 0, 1, 2], [None, 4, 5, 6], PRIMARY):
        t = fit_direct(train if j == -1 else train.omit(j), k, top)
        fs, fp = (0., 1.) if k == "two" else (.5, .75)
        m = burden(b, top)[k][2]
        s = transfer(d, m, m+.5*fs, t)
        p = transfer(d, m, m+.25*fp, t)
        rows.append(dict(model=k, omitted=j+1, top=top or "original",
                         single=s, double=p, contrast_pp=100*(p-s)))
    table("discriminator_stress", rows)


def audit(z, c, s, blocks):
    rows = []
    for i, b in enumerate(blocks):
        for h in range(i):
            a = blocks[h]
            for arm in [0, 1, 2, 3]:
                for field in ("death", "early"):
                    x, y = [np.sort(getattr(u, field)[arm]) for u in (a, b)]
                    if len(x) == len(y):
                        rows.append(dict(first=a.name, second=b.name, arm=arm, field=field,
                                         max_gap=max(abs(x-y)), identical=int(np.array_equal(x, y))))
    table("reuse", rows)
    # Totals of 1,2,3+ daughter histograms, excluding them from point estimation.
    tot = numeric(c["6I"], "B2:M5").reshape(4, 3, 4).sum(1)
    table("yield_audit", [dict(arm=i, minimum=x.min(), maximum=x.max(),
                               outside_2pp=int((abs(x-1)>.020001).sum()))
                          for i, x in enumerate(tot)])
    # Early binary fit implies one common risk for the last three history classes.
    g = numeric(z["Figure 2G"], "B4:M5").reshape(2, 3, 4)
    table("within_history", [dict(arm=a, bipolar=v[0], early_focus=v[1],
                                  late_focus=v[2], persistent=v[3])
                             for a, v in zip(["pac_Plk4", "vin_Plk4"], g.mean(1))])


def run(z, c, s):
    blocks = cancer(z, c, True)+[shorter(s, True)[0]]
    audit(z, c, s, blocks)
    sensitivity(blocks)
    challenge(blocks)
    table("monotone", (monotone(blocks[:n], v, common)
          for n, v, common in product([3, 4], [False, True], [True, False])))
    table("curvature", (monotone(blocks, v, True, t)
          for v, t in product([False, True], [.025, .03, .05])))
    design(blocks[0], blocks[1])


if __name__ == "__main__":
    from pathlib import Path
    import sys
    run(*books(Path(sys.argv[1]), keys=("Z", "C", "cinpm")))
