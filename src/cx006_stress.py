"""Post-evaluation diagnostics and synthetic, dimensionless consequences of the model."""
import csv
from math import exp
from itertools import product

import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.optimize import brentq

from .cx006 import bins, normalized, rms
from .cx006_data import OUT, TIMES, table
from .cx006_model import (N, PROFILES, advance, bounds, crossover, examples,
                          stress_examples, uniform_c)


def read(name):
    with (OUT / (name + ".tsv")).open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def sensitivity(tr):
    d, c, u, p = [tr[key] for key in ("dual_D", "dual_C", "intact", "primed")]
    ref = d.mean(axis=0)
    y, q = u.mean(axis=0), p.mean(axis=0)
    pred = normalized(ref, 100)[:-1]
    rows = []
    for scale in (.85, .90, .95, .975, 1., 1.025, 1.05, 1.10, 1.15):
        gap = scale*q-y
        rows.append(dict(status="sensitivity", primed_gain=scale,
                         excess_final=bins(gap, 100)[-1],
                         min_excess_after_first=bins(gap, 100)[1:].min(),
                         rmse=rms(normalized(gap, 100)[:-1]-pred)))
    table("gain_sensitivity", rows)
    # Influence diagnostics only. Tracks cannot be used as independent experiments.
    influence = []
    for key, col in (("dual_D", d), ("intact", u), ("primed", p)):
        errors = []
        for x in col:
            leave = (col.sum(axis=0)-x)/(len(col)-1)
            g = (leave if key == "primed" else q)-(leave if key == "intact" else y)
            h = leave if key == "dual_D" else ref
            errors.append(rms((normalized(g, 100)-normalized(h, 100))[:-1]))
        influence.append(dict(omitted_from=key, n=len(col), minimum=min(errors),
                              maximum=max(errors), over_015=sum(x>.15 for x in errors)))
    table("influence", influence)
    rows = []
    for name, curve in (("D", ref), ("C", c.mean(axis=0)), ("ramp", TIMES)):
        obs = q-y
        # Same final 100 s scale as the primary, now applied to single frames.
        residual = obs/bins(obs, 100)[-1] - curve/bins(curve, 100)[-1]
        rows.append(dict(status="exploratory", curve=name,
                         rmse_5_to_500=rms(residual[(TIMES>0) & (TIMES<=500)]),
                         rmse_5_to_600=rms(residual[TIMES>0])))
    table("frame_sensitivity", rows)


def robustness(r):
    # Allow up to 2 percentage points per bar, preserving total mass.
    # This is an assumed visual-error box, not uncertainty about biological sampling.
    out = []
    for level, p in zip((0, 2), PROFILES):
        for weight, key in ((N, "segments"), (1/N**2, "cubic")):
            # Linear optimum on a box with a fixed sum: fill cheapest coordinates first.
            def optimize(sign):
                t = np.maximum(0., p-.02)
                for j in np.argsort(sign*weight):
                    t[j] += min(p[j]+.02-t[j], 1.-t.sum())
                return t@weight
            out.append(dict(status="sensitivity", profile_uM=level, functional=key,
                            lower=optimize(1), upper=optimize(-1)))
    table("bar_sensitivity", out)
    roots = [dict(status="synthetic", r=scale, b_over_a=rho,
                  aT_at_bracketed_zero=crossover(rho, scale))
             for scale, rho in product((1.5, 2., r), (.1, .3, 1., 3., 10.))]
    table("synthetic_crossings", roots)
    # Compare exposure distributions for exponential vs fixed and mixed residence.
    out = []
    for rho, x in product((.1, 1., 10.), (.1, 1., 10.)):
        def f(t):
            return advance((1., 0., 0.), 1., rho, t)[2]
        out.append(dict(status="synthetic", b_over_a=rho, mean_aT=x,
                        deterministic=f(x), exponential=x/(x+1)*rho*x/(rho*x+1),
                        gamma_shape2=quad(lambda u: 4*u*exp(-2*u)*f(x*u), 0, np.inf)[0],
                        two_point=.5*(f(.1*x)+f(1.9*x))))
    table("synthetic_residence", out)


def numerical_checks():
    # Matrix exponential is independent of the closed-form propagator.
    rows = []
    for a, b in ((1., .01), (1., 1.), (1., 1.+1e-8), (1., 10.)):
        largest, mass = 0., 0.
        for t in (1e-5, .03, .4, 3., 20., 100.):
            generator = np.array([[-a, 0, 0], [a, -b, 0], [0, b, 0]])
            state = advance((1., 0., 0.), a, b, t)
            largest = max(largest, abs(state-expm(t*generator)[:, 0]).max())
            mass = max(mass, abs(state.sum()-1))
        rows.append(dict(b_over_a=b/a, max_expm_error=largest, max_mass_error=mass,
                         integration_error=abs(uniform_c(3., b/a)-
                         quad(lambda u: advance((1., 0., 0.), a, b, 3*u)[2], 0, 1)[0])))
    table("numerical_checks", rows)


def alternative_flux(pool, sites, kd):
    """Free concentration after passive two-dimer capture, illustrative lumped equilibrium."""
    if min(pool, sites) < 0 or kd <= 0:
        raise ValueError("Invalid pool, binding capacity or half-saturation")
    def balance(f):
        return f + 2*sites*f*f/(kd*kd+f*f) - pool
    return brentq(balance, 0., pool)


def partitions(r):
    # A reset at the end of the window can consume a count with almost no lost exposure.
    from .cx006_model import segmented_c
    early, late = [], []
    for short in (None, .02):
        w = [np.full(n, 1/n) if short is None else
             np.array([1-(n-1)*short] + [short]*(n-1)) for n in N]
        for j, p in enumerate(PROFILES):
            label = "even" if short is None else "clustered"
            early.append(dict(status="synthetic", profile_uM=2*j, schedule=label,
                              mean_segments=p@N, cubic=p@np.array([sum(v**3) for v in w])))
            for x in (.1, 1., 5., 1000.):
                increase = [segmented_c(x*r, v)-segmented_c(x, v) for v in w]
                late.append(dict(status="synthetic", profile_uM=2*j, schedule=label,
                                 aT=x, C_increment=p@np.array(increase)))
    table("synthetic_partition", early)
    table("synthetic_increments", late)
    # Free pool = total minus polymer minus sequestered dimers. Same polymer draw in both arms.
    rows = []
    for sites, kd in product((0., 2.), (1., 5., 20.)):
        f0 = alternative_flux(10., sites, kd)
        f1 = alternative_flux(7., sites, kd)
        rows.append(dict(status="synthetic", sites=sites, half_saturation=kd, initial_pool=10,
                         withdrawal=3, free_before=f0, free_after=f1, free_loss=f0-f1,
                         fractional_loss=1-f1/f0))
    table("synthetic_buffer", rows)


def main():
    # Measured 5F WT intensity ratio only parameterizes a conditional illustration.
    levels = [float(v["mean"]) for v in read("endpoints") if v["panel"] == "5F"]
    r = levels[0]/levels[1]
    table("exposure_bounds", bounds(r))
    table("synthetic_interaction", examples(r))
    table("synthetic_order", stress_examples())
    partitions(r)
    robustness(r)
    numerical_checks()


if __name__ == "__main__":
    main()
