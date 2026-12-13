"""Generate the CX-003 summaries. Run from the project root using scripts/cx003.sh."""
import csv
from math import isfinite
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

from .paired_bounds import paired_examples
from .plateau import infer_exchange, plateau
from .compensation import (BASE, C, D0, D_STAR, GY, K_SEPARATE, LIMIT, P_RATE, T,
                           THETA, X_ZERO, compensate, counterexample, equilibrium,
                           gamma, onset, verify_ode)

OUT = Path("results/cx003")


def write(name, rows):
    rows = list(rows)
    with (OUT / (name + ".tsv")).open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: format(x, '.12g') if isinstance(x, (float, np.floating)) else x
                             for k, x in row.items()})


def route_curves():
    # Parameterize the exact solutions. Add resolution near the two vertical asymptotes.
    for name in ('joint', 'enzyme', 'disassembly'):
        end = LIMIT[name]
        if isfinite(end):
            grid = np.r_[np.linspace(1., end, 76, endpoint=False),
                         end - (end-1)*np.geomspace(.01, .0001, 21)]
        else:
            grid = np.linspace(1., 3.6, 81)
        for k in np.unique(np.r_[grid, [x for x in (1.2, 2.) if x < end]]):
            yield compensate(name, k).observables()


def challenge(s, fraction):
    """Fixed multipliers except for effective k. Last row at 100% is the limit."""
    new_k = s.k*(1-fraction)
    end = equilibrium(s, new_k)
    y, d, z, x = end
    return dict(route=s.route, k=s.k, reduction=fraction, after_k=new_k,
                after_y_uM=y, after_d_uM=d, after_Z_uM=z, after_X_uM=x,
                delta_y_uM=y-s.pools[0], Gamma=gamma(s, end))


def step_check(s, fraction):
    """Independent initial state from the matched family, then one abrupt k change."""
    end = equilibrium(s, s.k*(1-fraction))

    def rhs(t, state):
        return s.rhs(t, state, k=s.k*(1-fraction))

    sol = solve_ivp(rhs, (0., 60.), s.pools, method='Radau', rtol=2e-10, atol=2e-12)
    if not sol.success or sol.y.min() < 0:
        raise ArithmeticError(sol.message)
    err = max(abs(sol.y[:, -1]-end))
    mass = max(abs(sol.y.sum(axis=0)-T))
    if max(err, mass) > 1e-8:
        raise ArithmeticError((err, mass))
    half = C["mc2"], C["mc1"], C["Km2"]
    recovered = infer_exchange(s.pools, half, 1-fraction, sol.y[0, -1])
    target = s.J / s.observables()["q_uM_min"]
    eta = sum(s.pools[:2])/recovered
    _, slope = plateau(s.pools, half, 1-fraction, eta, with_slope=True)
    if abs(recovered/target - 1.) > 1e-8 or not slope < 0:
        raise ArithmeticError((recovered, target))
    return dict(route=s.route, k=s.k, reduction=fraction, error_uM=err, mass_error_uM=mass,
                J_over_q=target, inferred_J_over_q=recovered,
                relative_error=abs(recovered/target - 1.), d_log_ratio_per_uM=-1/(eta*slope),
                lower_y_uM=plateau(s.pools, half, 1-fraction, s.pools[0]),
                upper_y_uM=plateau(s.pools, half, 1-fraction, 0.),
                analytical_dy_uM=end[0]-s.pools[0], numerical_dy_uM=sol.y[0, -1]-s.pools[0])


def transients():
    seconds = np.r_[.01, .1, np.arange(.25, 30.25, .25), np.arange(31., 121.)]
    for s in (BASE, compensate('joint', 2.), compensate('split', 2.)):
        slopes, dev = onset(s, seconds)
        for j, t in enumerate(seconds):
            dy, dd, dz, dx, area = dev[:, j]
            yield dict(route=s.route, k=s.k, reduction=.2, time_s=t,
                       delta_y_uM=dy, delta_d_uM=dd, delta_Z_uM=dz, delta_X_uM=dx,
                       delta_bulk_uM=dd+dz, area_uM_min=area,
                       apparent_Y_per_min=slopes[0, j], apparent_D_per_min=slopes[1, j])


def crossing():
    """Find a crossing and local maximum in the early split response."""
    s = compensate("split", 2.)
    def rhs(t, delta):
        return s.rhs(t, s.pools+delta, k=.8*s.k)
    sol = solve_ivp(rhs, (0., .5), np.zeros(4), dense_output=True, method="DOP853",
                    rtol=2e-12, atol=1e-16, max_step=.001)
    if not sol.success:
        raise ArithmeticError(sol.message)
    peak = brentq(lambda t: rhs(t, sol.sol(t))[0], .001, .2)
    zero = brentq(lambda t: sol.sol(t)[0], peak, .5)
    return dict(split_peak_s=60*peak, split_peak_uM=sol.sol(peak)[0], split_crossing_s=60*zero)


def sign_boundary():
    """Trace Gamma=1, including its tangent and zero-TCP endpoints. No grid search."""
    start = brentq(lambda k: gamma(compensate("joint", k)) - 1., 1., K_SEPARATE)
    for k in np.unique(np.r_[np.linspace(start, K_SEPARATE, 101), 1.2]):
        s = compensate("joint", k)
        if k == start:
            f = 0.
        elif k == K_SEPARATE:
            f = 1.
        else:
            f = brentq(lambda z: gamma(s, equilibrium(s, k*(1-z))) - 1., 0., 1.)
        yield dict(k=k, reduction=f, k_final=k*(1-f))


def main():
    OUT.mkdir(exist_ok=True, parents=True)
    reference = BASE.observables()
    with Path("results/model_baseline.tsv").open() as stream:
        row = next(r for r in csv.DictReader(stream, delimiter='\t') if r["minute"] == "60")
    np.testing.assert_allclose([reference[name] for name in ('m', 'f', 'b')],
                               [float(row[key]) for key in ('polymerMass', 'polymerD', 'bulkD')],
                               rtol=0, atol=1e-10)

    vprime = C['Vm2']*C['Km2']/(D0+C['Km2'])**2
    joint, split = (compensate(name, 2.) for name in ('joint', 'split'))
    write("limits", [dict(theta=THETA, d_star_uM=D_STAR, X_zero_uM=X_ZERO,
                          k_joint=LIMIT['joint'], k_split=LIMIT['split'], k_enzyme=LIMIT['enzyme'],
                          k_separate=K_SEPARATE, b_separate=(X_ZERO-BASE.X)/T,
                          b_joint_limit=(D_STAR+BASE.Z)/T,
                          N0_uM_min=(P_RATE+vprime)*(C['Km2']+D0)-2*GY,
                          Gamma0=gamma(BASE), Gamma_joint_zero=gamma(joint, equilibrium(joint, 0)),
                          Gamma_split_tangent=gamma(split), **crossing())])
    states = [BASE] + [compensate(name, k) for k in (1.2, 2.) for name in LIMIT if k < LIMIT[name]]
    write("matched", [dict(**s.observables(), Y_per_min=s.initial_response()[0],
                           D_per_min=s.initial_response()[1], Gamma_tangent=gamma(s)) for s in states])
    near = [compensate(name, .99*cap) for name, cap in LIMIT.items() if isfinite(cap)]
    write("ode_checks", map(verify_ode, states + near))
    write("routes", route_curves())
    write("bulk_counterexample", map(counterexample, (1., 2.)))
    write("responses", (challenge(s, f) for s in (joint, split, compensate('joint', 1.2))
                        for f in np.linspace(0., 1., 101)))
    write("step_checks", (step_check(compensate(name, k), f)
                          for name in ("joint", "split") for k in (1.2, K_SEPARATE, 2.)
                          for f in (.2, .9)))
    write("timecourse", transients())
    write("sign_boundary", sign_boundary())
    write("paired_bounds", paired_examples())


if __name__ == "__main__":
    main()
