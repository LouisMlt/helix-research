"""Steady manifolds and local response for CX-003. Time in minutes, pools in µM."""
from dataclasses import dataclass
from math import isfinite

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

from .model import PARAMS as C, rates

T = 5.0
P_RATE = C['kp1']
if P_RATE != C['kp2']:
    raise ValueError("The reference requires equal linear assembly rates")


def shapes(X, Z, d=0.):
    """Probe the four existing flux laws one process at a time."""
    state = (0., d, Z, X)
    gy, gd, _, _ = rates(0, state, 0, 1, 0, 0)
    L = rates(0, state, 1, 0, 0, 0)[2]
    H = rates(0, state, 0, 0, 1, 0)[0]
    return gy, gd, L, H


def soluble(q, v=1.):
    if not 0 <= q < v*C["Vm2"]:
        raise ValueError("Invalid TTL flux")
    return C["Km2"] * q / (v*C["Vm2"] - q)


@dataclass(frozen=True)
class State:
    route: str
    k: float
    X: float
    Z: float
    d: float
    a: float = 1.
    uY: float = 1.
    uD: float = 1.
    v: float = 1.

    @property
    def pools(self):
        return np.array([T-self.X-self.Z-self.d, self.d, self.Z, self.X])

    @property
    def J(self):
        return self.a * P_RATE * (T-self.X-self.Z)

    def observables(self):
        y, d, Z, X = self.pools
        P = X + Z
        return dict(route=self.route, k=self.k, a=self.a, uY=self.uY, uD=self.uD, v=self.v,
                    y_uM=y, d_uM=d, Z_uM=Z, X_uM=X, P_uM=P, m=P/T, f=Z/P, b=(Z+d)/T,
                    q_uM_min=self.k * shapes(X, Z)[2], J_uM_min=self.J, tau_min=P/self.J)

    def rhs(self, t, state, k=None):
        """For split disassembly adjust just the Z -> d flux."""
        out = list(rates(t, state, self.k if k is None else k, self.uY, self.v, self.a))
        if self.uD != self.uY:
            diff = (self.uD-self.uY) * rates(t, state, 0, 1, 0, 0)[1]
            out[1] += diff
            out[2] -= diff
        return out

    def initial_response(self):
        # Differential loss rates from the two MM exit fluxes (per min).
        return np.array([u*C['km'+i]*C['mc'+i]/(C['mc'+i]+pool)**2
                         for u, i, pool in ((self.uY, '2', self.X), (self.uD, '1', self.Z))])


def reference():
    """Scalar mass root with all multipliers one, independent of rounded tables."""
    def from_q(q):
        X = q / C["k1"]
        d = soluble(q)
        gd = P_RATE*d + q
        if gd >= C['km1']:
            return None
        Z = C['mc1'] * gd / (C['km1']-gd)
        y = (shapes(X, Z)[0]+q) / P_RATE
        return y, d, Z, X

    def error(q):
        parts = from_q(q)
        return sum(parts)-T if parts else float('inf')

    q = brentq(error, 0., min(C['km1'], shapes(0, 0, T)[3]), xtol=2e-15)
    _, d, Z, X = from_q(q)
    return State('reference', 1., X, Z, d)


BASE = reference()
Y0, D0, Z0, X0 = BASE.pools
S0 = Y0 + D0
GY, GD, L0, _ = shapes(X0, Z0)
THETA = GD/(GY+GD)
D_STAR = S0 * THETA
F0 = Z0/(X0+Z0)


def split_limit():
    # The Y efflux reaches zero before soluble Y runs out.
    d = brentq(lambda z: P_RATE*(S0-z)-shapes(X0, Z0, z)[3], 0, S0, xtol=2e-15)
    return shapes(X0, Z0, d)[3]/L0


LIMIT = dict(joint=shapes(X0, Z0, D_STAR)[3]/L0, enzyme=GD/L0,
             split=split_limit(), disassembly=float('inf'))


def disassembly(k):
    """At fixed f, solve the single mass equation for polymer concentration."""
    def residual(P):
        if P == 0:
            return 1.  # only the positive sign is needed at this endpoint
        gy, gd, L, _ = shapes((1-F0)*P, F0*P)
        q = k*L
        if q >= C["Vm2"]:
            return -np.inf
        return (T-P)*gd/(gy+gd) - soluble(q) - q/P_RATE
    P = brentq(residual, 0., T, xtol=2e-15)
    X, Z = (1-F0)*P, F0*P
    gy, gd, L, _ = shapes(X, Z)
    u = P_RATE*(T-P)/(gy+gd)
    return State('disassembly', k, X, Z, soluble(k*L), uY=u, uD=u)


def compensate(route, k):
    """All routes restore polymer composition. Only disassembly may change P."""
    if not isfinite(k) or not 0 < k < LIMIT[route]:
        raise ValueError(f"{route} has no finite interior solution at k={k}")
    if route == 'disassembly':
        return disassembly(k)
    q = k*L0
    if route == 'enzyme':
        d = (GD-q)/P_RATE
        return State(route, k, X0, Z0, d, v=q/shapes(X0, Z0, d)[3])
    d = soluble(q)
    if route == 'split':
        return State(route, k, X0, Z0, d, uY=(P_RATE*(S0-d)-q)/GY,
                     uD=(P_RATE*d+q)/GD)
    J = q/(THETA-d/S0)
    return State(route, k, X0, Z0, d, a=J/(P_RATE*S0), uY=J/(GY+GD), uD=J/(GY+GD))


def verify_ode(s):
    """Integrate from the same off-equilibrium interior mixture for all targets."""
    start = [2.8, .4, .6, 1.2]
    sol = solve_ivp(s.rhs, (0., 90.), start, method='Radau', rtol=2e-10, atol=2e-12)
    if not sol.success or sol.y.min() < 0:
        raise ArithmeticError(sol.message)
    last = sol.y[:, -1]
    result = dict(route=s.route, k=s.k, nfev=sol.nfev,
                  algebra_uM_min=max(abs(np.array(s.rhs(0, s.pools)))),
                  final_error_uM=max(abs(last-s.pools)),
                  mass_error_uM=max(abs(sol.y.sum(axis=0)-T)),
                  final_rate_uM_min=max(abs(np.array(s.rhs(90, last)))))
    if max(list(result.values())[3:]) > 1e-8:
        raise ArithmeticError(result)
    return result


def onset(s, seconds, fractional_step=-.2):
    """Integrate deviations and area of bulk D change for a pure effective k step."""
    k_new = s.k*(1+fractional_step)
    x0 = s.pools

    def rhs(t, deviations):
        return [*s.rhs(t, x0 + deviations[:4], k=k_new), deviations[1]+deviations[2]]

    sol = solve_ivp(rhs, (0., seconds[-1]/60.), np.zeros(5), t_eval=np.asarray(seconds)/60.,
                    method='DOP853', rtol=2e-12, atol=1e-16, max_step=.001)
    if not sol.success:
        raise ArithmeticError(sol.message)
    dy, dd, dz, dx, area = sol.y
    return np.array([-dy/area, dd/area]), sol.y


def counterexample(k):
    """Positive alternative MM constants in report section 3. Fixed f = 1/2."""
    def error(x):
        q = .4*k*x
        if q >= 1:
            return -np.inf
        return .8*(4.5-2*x) - q - 2.4*q/(1-q)
    x = brentq(error, 0., 2.25)
    q = .4*k*x
    d = 2.4*q/(1-q)
    u = (4.5-2*x)*(1+x)/(5*x)
    return dict(k=k, X_uM=x, Z_uM=x, y_uM=4.5-2*x-d, d_uM=d, u=u,
                P_uM=2*x, f=.5, b=(x+d)/4.5)


def equilibrium(s, k_after):
    """Fixed controls after a k change. Parameterize the equilibrium by X."""
    if not isfinite(k_after) or k_after < 0:
        raise ValueError("Invalid post-change k")
    A = s.a*P_RATE

    def residual(X, return_state=False):
        q = k_after*shapes(X, 0.)[2]
        if q >= s.v*C["Vm2"]:
            return np.inf
        d = soluble(q, s.v)
        g = (A*d + q)/s.uD
        if g >= C["km1"]:
            return np.inf
        Z = C["mc1"]*g/(C["km1"]-g)
        y = (s.uY*shapes(X, Z)[0]+q)/A
        if return_state:
            return np.array([y, d, Z, X])
        return X+Z+y+d-T

    root = brentq(residual, 0., T, xtol=2e-15)
    return residual(root, True)


def gamma(s, final=None):
    """Dimensionless secant criterion. Equal start/end gives the tangent."""
    _, d, Z, X = s.pools if final is None else final
    Y, D = s.initial_response()
    Y *= (C['mc2']+s.X)/(C['mc2']+X)
    D *= (C['mc1']+s.Z)/(C['mc1']+Z)
    W = s.v*C['Vm2']*C['Km2']/((C['Km2']+s.d)*(C['Km2']+d))
    return Y/W + Y/D*(1 + s.a*P_RATE/W)


X_ZERO = equilibrium(BASE, 0.)[3]
K_SEPARATE = shapes(0., 0., X_ZERO-X0-Z0)[3]/L0
