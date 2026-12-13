"""Molecular consequences of sequential tail processing. All examples are conditional."""
from math import exp, expm1, sqrt
from itertools import product

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

# Approximate visual bar heights, not counts. Used only in hypothetical timing examples.
PROFILES = np.array([[36, 45, 17, 2, 0], [20, 31, 37, 10, 2]], float) / 100
N = np.arange(1, 6)


def kernel(a, b, t):
    """Integral of exp(-a*u-b*(t-u)), including coincident rates."""
    d = abs(a-b)
    return t*exp(-a*t) if d == 0 else exp(-min(a, b)*t)*(-expm1(-d*t))/d


def advance(state, a, b, t):
    """Propagate a mass vector (Y, D, C) through a constant hazard segment."""
    if min(*state, a, b, t) < 0:
        raise ValueError("Negative duration, rate or initial mass")
    y, d, c = state
    active = a*kernel(a, b, t)
    # Both terms can be tiny. Compute new C by convolution for short exposures.
    if max(a, b)*t < .001:
        new_c = quad(lambda u: a*exp(-a*u)*(-expm1(-b*(t-u))), 0, t)[0]
    else:
        new_c = max(0., -expm1(-a*t)-active)
    return np.array([y*exp(-a*t), d*exp(-b*t) + y*active,
                     c + d*(-expm1(-b*t)) + y*new_c])


def reverse_effect(first, second, y=1.):
    """C after first then second, minus C in reverse order."""
    a, b, t = first
    u, v, s = second
    return y*(a*v-u*b)*kernel(a, b, t)*kernel(u, v, s)


def uniform_c(x, rho=1.):
    """Mean C at exposure uniform on [0,x]. rho = b/a. Analytic plus small-x series."""
    if x < 0 or rho <= 0:
        raise ValueError("Expected x >= 0 and b/a > 0")
    if x == 0:
        return 0.
    if max(1., rho)*x < .1:
        # General bivariate series from the integrated simplex probability.
        term, total, geom = rho*x*x/6., 0., 1.
        for j in range(13):
            total += term*geom
            geom = 1. + rho*geom
            term *= -x/(j+4.)
        return total
    if rho == 1.:
        return 1. - (2. - (2.+x)*exp(-x))/x
    if abs(rho-1.) < 1e-5:
        return quad(lambda u: advance((1., 0., 0.), 1., rho, x*u)[2], 0, 1)[0]
    avg1 = -expm1(-x)/x
    avg2 = -expm1(-rho*x)/(rho*x)
    return 1. - (rho*avg1-avg2)/(rho-1.)


def segmented_c(x, lengths, rho=1.):
    """Uniform births, full resets, positive interval lengths sum to one window."""
    if min(lengths) <= 0 or abs(sum(lengths)-1) > 1e-10:
        raise ValueError("Bad window partition")
    return sum(t*uniform_c(t*x, rho) for t in lengths)


def equal_intervals(x, rho):
    # Each row is a mixture over the number of segments, with equal durations within a film.
    return PROFILES @ np.array([uniform_c(x/n, rho) for n in N])


def interaction(x, rho, r):
    change = equal_intervals(r*x, rho) - equal_intervals(x, rho)
    return change[1]-change[0]


def crossover(rho, r):
    # This brackets a root, not a proof of uniqueness for other profiles.
    return brentq(interaction, 1e-3, 1e4, args=(rho, r), xtol=1e-12)


def examples(r):
    # All outputs of this function are illustrative model predictions.
    rows = []
    for rho, x in product((.1, .3, 1., 3., 10.), (.01, .1, 1., 5., 10., 50., 100.)):
        lo, hi = equal_intervals(x, rho), equal_intervals(x*r, rho)
        rows.append(dict(status="synthetic", b_over_a=rho, r=r, aT=x,
                         low_0=lo[0], low_2=lo[1], high_0=hi[0], high_2=hi[1],
                         interaction=(hi-lo)[1]-(hi-lo)[0]))
    return rows


def bounds(r):
    return [dict(status="conditional", profile_uM=u, mean_segments=p@N, binding_ratio=r,
                 relative_factor_needed=(p@N)/r, min_cubic=p@(1./N**2),
                 low_limit_floor=r*r*(p@(1./N**2)), slow_limit_threshold=1/sqrt(p@(1./N**2)))
            for p, u in zip(PROFILES, (0, 2))]


def stress_examples():
    rows = []
    for name, first, second in (
            ("common", (1., .4, .6), (3., 1.2, .8)),
            ("first_only", (1., .4, .6), (3., .4, .8)),
            ("second_only", (1., .4, .6), (1., 1.2, .8))):
        y = (1., 0., 0.)
        direct = advance(advance(y, *first), *second)
        reverse = advance(advance(y, *second), *first)
        rows.append(dict(status="synthetic", case=name,
                         a1=first[0], b1=first[1], t1=first[2],
                         a2=second[0], b2=second[1], t2=second[2],
                         C_12=direct[2], C_21=reverse[2], difference=direct[2]-reverse[2],
                         analytic=reverse_effect(first, second)))
    return rows
