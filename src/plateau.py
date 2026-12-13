"""Stationary response normalized by pre-step flux. No absolute kinetic rates."""
from math import isfinite

from scipy.optimize import brentq


def plateau(pools, half, rho, eta, *, with_slope=False):
    """Return post-step soluble Tyr, including the two limiting exchange cases.

    pools = (y, d, Z, X), half = (h_Y, h_D, h_TTL), rho = k'/k, eta = q/A.
    Concentrations and eta use µM. Optional slope is dy_after/deta.
    """
    y, d, z, x = pools
    hy, hd, h = half
    if not all(isfinite(a) and a > 0 for a in (*pools, *half)):
        raise ValueError("Positive initial pools and half-saturation constants required")
    if not (0 < rho < 1 and 0 <= eta <= y):
        raise ValueError("Invalid step or q/A")
    total = sum(pools)

    def state(r):
        # r = q'/q. Invert the TTL and Detyr exit saturation ratios.
        xp = x*r/rho
        dp = h*r*d/(h+(1-r)*d)
        ratio = (dp+r*eta)/(d+eta)
        zp = hd*ratio*z/(hd+(1-ratio)*z)
        yp = (y-eta)*(xp/(hy+xp))*((hy+x)/x) + r*eta
        return yp, dp, zp, xp

    root = brentq(lambda r: sum(state(r))-total, rho, 1., xtol=2e-15)
    yp, dp, zp, xp = state(root)
    if not with_slope:
        return yp
    # Analytic slope along the implicit total-mass constraint.
    dy_dt = root - xp*(hy+x)/((hy+xp)*x)
    dz_dt = (hd+zp)**2/hd * z/(hd+z) * (root*d-dp)/(d+eta)**2
    dx_dr = x/rho
    dd_dr = (h+dp)**2/h * d/(h+d)
    dz_dr = (hd+zp)**2/hd * z/(hd+z) * (dd_dr+eta)/(d+eta)
    dy_dr = (y-eta)*hy/(hy+xp)**2 * (hy+x)/x * dx_dr + eta
    other_dr = dx_dr + dd_dr + dz_dr
    return yp, (dy_dt*other_dr - dz_dt*dy_dr)/(dy_dr + other_dr)


def infer_exchange(pools, half, rho, after_y):
    """Infer J/q from one exact plateau within the strict attainable range."""
    y, d, _, _ = pools
    low = plateau(pools, half, rho, y)
    high = plateau(pools, half, rho, 0.)
    if not low < after_y < high:
        raise ValueError("Plateau outside the resolvable open interval")
    eta = brentq(lambda t: plateau(pools, half, rho, t)-after_y, 0., y, xtol=2e-15)
    if not 0 < eta < y:
        raise ArithmeticError("Unresolved boundary")
    return (y+d)/eta
