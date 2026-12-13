"""Four tubulin pools from Grignard's CDTP model, Zenodo 6405774."""
import itertools
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp

PARAMS = json.loads(Path("data/cdtp.json").read_text())


def rates(time, state, tcp, turnover, ttl, assembly):
    """Net fluxes in µM/min. Polymerase and depolymerase scales are shared."""
    y, d, poly_d, poly_y = state
    p = PARAMS
    fy = assembly * p["kp2"] * y - turnover * p["km2"] * poly_y / (p["mc2"] + poly_y)
    fd = assembly * p["kp1"] * d - turnover * p["km1"] * poly_d / (p["mc1"] + poly_d)
    remove = tcp * p["k1"] * poly_y
    restore = ttl * p["Vm2"] * d / (p["Km2"] + d)
    return np.array([restore - fy, -fd - restore, fd + remove, fy - remove])


def simulate(tcp=1, turnover=1, ttl=1, assembly=1):
    args = tcp, turnover, ttl, assembly
    sol = solve_ivp(rates, (0, 60), [5, 0, 0, 0], args=args, method="LSODA",
                    rtol=1e-10, atol=1e-12, t_eval=[5, 60])
    if not sol.success or sol.y.min() < 0:
        raise ArithmeticError("Invalid trajectory")
    np.testing.assert_allclose(sol.y.sum(axis=0), 5, atol=1e-8, rtol=0)
    np.testing.assert_allclose(rates(60, sol.y[:, -1], *args), 0, atol=1e-7)
    y, d, pdety, pty = sol.y
    return pd.DataFrame({
        "minute": sol.t,
        "ratio": (y + pty) / (d + pdety + 1e-6),
        "polymerD": pdety / (pty + pdety),
        "bulkD": (d + pdety) / 5,
        "polymerMass": (pty + pdety) / 5,
    })


def sweep():
    rows = []
    factors = (.5, 1, 2)
    for share, mat, other, u, v, h in itertools.product((0, .5, 1), *[factors]*5):
        k = share * mat + (1 - share) * other
        end = simulate(k, u, v, h).iloc[-1]
        rows.append([share, mat, other, u, v, h, k, *end.iloc[2:]])
    columns = "share MATCAP other turnover TTL assembly k polymerD bulkD polymerMass"
    return pd.DataFrame(rows, columns=columns.split())
