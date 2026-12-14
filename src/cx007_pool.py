"""A steady buffer, its memory and an assay alternative. No drug-response fit."""
from itertools import product
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

from .cx007_data import require, rows, table


def h(f, p, r):
    # Units of K and inverse d_A. r=d_C/d_A, p=synthesis/(K d_A).
    return 2*p*f**2/(1+r*f**2)


def free(u, s):
    if u == 0:
        return 0.
    return brentq(lambda f: f+2*s*f*f/(1+f*f)-u, 0, u, xtol=2e-14)


def steady(u, p, r):
    f = brentq(lambda f: f+h(f, p, r)-u, 0, u, xtol=2e-14)
    c = h(f, p, r)/2
    return f, p+(1-r)*c


def gap(u, f, optimum):
    return (u-f)*(u+f-2*optimum)


def landmarks(p, r, optimum):
    f = brentq(lambda x: x+h(x, p, r)+x*(1+r*x*x)/2-optimum, 0, optimum)
    z = brentq(lambda x: 2*x+h(x, p, r)-2*optimum, 0, optimum)
    return (f, f+h(f, p, r), z, z+h(z, p, r))


def pulse(p, r, u0=2., up=.6, duration=2., recovery=36.):
    """Report unbound and bound material separately. Integral is part of ODE."""
    f0, s0 = steady(u0, p, r)
    c0 = (u0-f0)/2
    a0 = s0-c0
    y0 = (s0, 0., 0.)
    rec = []
    for u, tmax, offset in ((up, duration, 0.), (u0, recovery, duration)):
        def rhs(_, y):
            c = (u-free(u, y[0]))/2
            a = y[0]-c
            return [p-a-r*c, a-a0, c-c0]
        sol = solve_ivp(rhs, (0, tmax), y0, t_eval=np.linspace(0, tmax, int(20*tmax)+1),
                        rtol=2e-11, atol=1e-12, method="DOP853")
        require(sol.success, "Pool integration")
        for t, (s, ia, ic) in zip(sol.t, sol.y.T):
            f = free(u, s)
            c = (u-f)/2
            rec.append(dict(r=r, time=offset+t, U=u, F=f, S=s, delta_A=s-c-a0,
                            delta_C=c-c0, area_A=ia, area_C=ic, balance=s-s0+ia+r*ic))
        y0 = sol.y[:, -1]
    require(max(abs(z["balance"]) for z in rec) < 1e-9, "Mass imbalance")
    return rec


def retrospective():
    items = rows("results/cx006/mouse_readings.tsv")
    records, sensitivity = [], []
    for clone, side in (("D1", "left"), ("D2", "right")):
        d = {(x["group"], x["role"]): float(x["value"]) for x in items if x["version"] == side}
        for drug in ("E", "P_low", "P", "P_end"):
            if (clone, drug) not in d:
                continue
            a, b = d["R6", drug], d[clone, drug]
            for e in (0., .05, .1):
                records.append(dict(clone=clone, condition=drug, allowance=e,
                                    ratio=a/b, lower=(a-e)/(b+e), upper=(a+e)/(b-e),
                                    daily_log=np.log(a/b)/(5 if drug == "E" else 4),
                                    min_vehicle_advantage=(b-e)/(a+e)))
        a, b, c, d2 = d["R6", "P"], d[clone, "P"], d["R6", "P_end"], d[clone, "P_end"]
        sensitivity.append(dict(clone=clone, endpoint_over_anchor=(c/d2)/(a/b),
                                allowance_no_upturn=max(0, (c*b-a*d2)/(a+b+c+d2))))
    table("genotype", records)
    table("upturn", sensitivity)


def run():
    retrospective()
    checks, shape, memory = [], [], []
    for p, r, optimum in product((.05, .25, .75, 2.), (0., .05, .2, .5, 1.), (.2, .5, 1., 2.)):
        f, u, z, v = landmarks(p, r, optimum)
        require(0 < f < u < optimum < v and abs(gap(v, z, optimum)) < 1e-10, "Order")
        checks.append(dict(p=p, r=r, optimum=optimum, F_min=f, U_min=u, F_zero=z,
                           U_zero=v, min_gap=gap(u, f, optimum)))
    table("synthetic_landmarks", checks)
    for r in (0., .2, 1.):
        p = .75
        for u in np.linspace(0., 2.6, 261):
            f, s = steady(u, p, r)
            shape.append(dict(p=p, r=r, optimum=1., U=u, F=f, S=s, gap=gap(u, f, 1.)))
        rec = pulse(p, r)
        memory.extend([z for z in rec if z["time"] <= 8 or z["time"] == 38])
    table("synthetic_steady", shape)
    table("synthetic_memory", memory)


if __name__ == "__main__":
    run()
