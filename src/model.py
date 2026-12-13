"""Shared CDTP fluxes for LSODA and the independent integrator."""
import json
from pathlib import Path

PARAMS = json.loads(Path("data/cdtp.json").read_text())


def rates(time, state, tcp, turnover, ttl, assembly):
    """Net fluxes in µM/min. Each assembly or disassembly scale applies to both pools."""
    y, d, poly_d, poly_y = state
    p = PARAMS
    fy = assembly * p["kp2"] * y - turnover * p["km2"] * poly_y / (p["mc2"] + poly_y)
    fd = assembly * p["kp1"] * d - turnover * p["km1"] * poly_d / (p["mc1"] + poly_d)
    remove = tcp * p["k1"] * poly_y
    restore = ttl * p["Vm2"] * d / (p["Km2"] + d)
    return restore - fy, -fd - restore, fd + remove, fy - remove
