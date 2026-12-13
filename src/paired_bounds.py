"""Pairwise activity bounds for fixed TTL. One unknown basal scale per pair."""
from math import hypot, isclose, sqrt

from .compensation import BASE, C, P_RATE, T, compensate, shapes


def M(state):
    gy, gd, _, _ = shapes(state.X, state.Z)
    return (T - state.X - state.Z)*gd/(gy+gd)


def saturation(m, scale):
    """R007 Eq. 4. scale is vV/(ap), m is the concentration M, both in µM."""
    if min(m, scale) <= 0:
        raise ValueError("Both M and the shared scale must be positive")
    h = C["Km2"]
    disc = hypot(scale+h-m, 2*sqrt(h*m))
    return 2*m/(scale+h+m+disc)


def paired_K(m0, m1, x_ratio, scale, assembly_fold=1.):
    if assembly_fold <= 0 or x_ratio <= 0:
        raise ValueError("Both ratios must be positive")
    return x_ratio*saturation(m1, scale/assembly_fold)/saturation(m0, scale)


def fixed_bounds(m0, m1, x_ratio):
    """R007 Eq. 6, shared assembly and TTL, closure of the activity ratio set."""
    h = C['Km2']
    large = x_ratio*m1/m0
    small = large*(h+m0)/(h+m1)
    return min(small, large), max(small, large)


def paired_examples():
    joint = compensate('joint', 2.)
    for label, s, fold in [('fixed_equal', BASE, 1.),
                           ('fixed_exit', compensate('disassembly', 2.), 1.),
                           ('joint', joint, joint.J/BASE.J)]:
        m0, m1 = M(BASE), M(s)
        x_ratio = BASE.X/s.X
        c0 = C['Vm2']/P_RATE
        if label == 'joint':
            if not (m0 == m1 and x_ratio == 1. and fold > 1):
                raise ValueError("Joint bound requires equal T, P, f and increased exchange")
            lo, hi = 1., fold
        else:
            lo, hi = fixed_bounds(m0, m1, x_ratio)
        estimated = paired_K(m0, m1, x_ratio, c0, fold)
        if not isclose(estimated, s.k, abs_tol=1e-11):
            raise ArithmeticError("Paired reconstruction failed")
        yield dict(pair=label, M0_uM=m0, M1_uM=m1, X0_over_X1=x_ratio,
                   a_fold=fold, C0_uM=c0, C1_uM=c0/fold, U_fold=s.uY/s.a,
                   lower_K=lo, upper_K=hi, endpoints="equal" if hi == lo else "open",
                   reconstructed_K=estimated)
