"""Mechanistic feasibility checks from observed contrasts, with explicit transport scenarios."""
import argparse
import csv
from itertools import product
from math import expm1, log, log2, sqrt
from pathlib import Path

import numpy as np

from .cx006_bridge import raw
from .cx006_data import DEFAULT, OUT, check, table
from .cx006_mixture import load_figure

T = 5*24*60  # minutes
LOG2 = log(2)


def read(path):
    with path.open() as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def duration(gap, n):
    """Minimum constant additional minutes per cycle at a given log-output gap."""
    check(0 <= gap < n*LOG2, "Infeasible positive growth")
    return (T/n)*gap/(n*LOG2-gap)


def delay_gap(delta, n):
    return n*LOG2*delta/(T/n+delta)


def yield_cost(gap, n, delta):
    """Lower bound on the fractional loss of productive daughters per generation."""
    return max(0., -expm1(-(gap*(T/n+delta)/T-n*LOG2*delta/T)))


def crossover_cycles(gap, delay):
    # Solve gap = n*ln(2)*delay/(T/n + delay)
    return (gap+sqrt(gap**2+4*LOG2*gap*T/delay))/(2*LOG2)


def growth_budget(root, fetch):
    fig = load_figure("kp2.jpg", root, fetch)
    # Fig. 2G reference tick y=598 (0) and y=528 (400), day 5 at x=706.
    for y in (513, 524):
        patch = fig[y-2:y+3, 704:710]
        check(np.max(patch[..., 0]-patch[..., 1]) > 75, "CellTrace mark")
    proxy = log2(400*(598-524)/(598-528))
    delay = next(float(r["control_effect"]) for r in read(OUT/"mitotic_interaction.tsv")
                 if r["endpoint"] == "anaphase" and r["summary"] == "mean")
    viab = {(r["version"], r["group"]): float(r["value"])
            for r in read(OUT/"mouse_readings.tsv") if r["role"] == "E"}
    rows, sensitivity = [], []
    for side, clone in (("left", "D1"), ("right", "D2")):
        for error, n in product((0., .05, .10), (6, 8, proxy, 9, 10, 12)):
            gap = log((viab[side, "R6"]-error)/(viab[side, clone]+error))
            remaining = gap-delay_gap(delay, n)
            rows.append(dict(clone=clone, error=error,
                             scale="dilution" if n == proxy else "scenario",
                             n=n, cycle_min=T/n, gap=gap, required_min=duration(gap, n),
                             delay_needed_over_reference=duration(gap, n)/delay,
                             required_cycles_if_reference=crossover_cycles(gap, delay),
                             yield_cost_if_reference=yield_cost(gap, n, delay),
                             yield_cost_if_zero=yield_cost(gap, n, 0),
                             nuisance_fold_to_close=np.exp(remaining)))
            if n == proxy:
                for extra in (0, delay, 15, 30, 60, 90):
                    sensitivity.append(dict(clone=clone, error=error, n=n, delay=extra,
                                            explained_log_gap=delay_gap(extra, n),
                                            yield_cost=yield_cost(gap, n, extra)))
    table("cycle_limits", rows)
    table("cycle_sensitivity", sensitivity)


def epistasis(root, fetch):
    inputs = read(Path("reports/cx006/bridge-readings.tsv"))
    images = {k: load_figure(k, root, fetch) for k in sorted({r["key"] for r in inputs})}
    d, rows, out = {}, [], []
    for r in inputs:
        if r["point_label_nM"] == "NA":
            x, y = int(r["x"]), float(r["y"])
            zero, top, scale = (int(r[k]) for k in ("y0", "ytop", "top_nM"))
            z = images[r["key"]][int(y)-2:int(y)+3, x-10:x+11, :]
            check((z.mean(axis=2) < 120).sum() > 10, "Missing bar")
            if r["arm"] in {"TTL", "MCAK", "TTL_CENPE", "MCAK_CENPE", "both"}:
                # The fill begins just under the mean. Do not select the upper SD cap.
                fill = images[r["key"]][int(y)+1:int(y)+5, x-9:x+10]
                check((np.ptp(fill, axis=2) > 55).sum() >= 10, "Mean versus SD cap")
            midpoint = scale*(zero-y)/(zero-top)
        else:
            midpoint = float(r["point_label_nM"])
        d[r["panel"], r["arm"]] = midpoint
        rows.append(dict(system=r["system"], panel=r["panel"], arm=r["arm"], n=r["reported_n"],
                         readout="printed" if r["point_label_nM"] != "NA" else "digitized",
                         taxol_IC50_nM=midpoint))
    for panel, label, keys in (
            ("6F", "TTL_MCAK", ("both", "ctrl50", "ctrl50", "ctrl100", "TTL", "MCAK")),
            ("6I", "TTL_CENPE", ("TTL_CENPE", "vehicle", "TTL", "CENPE")),
            ("6I", "MCAK_CENPE", ("MCAK_CENPE", "vehicle", "MCAK", "CENPE"))):
        values = np.array([d[panel, k] for k in keys])
        for eps in (0., .10, .20):
            split = len(values)//2
            top, bottom = values[:split], values[split:]
            lower = np.prod(top-eps)/np.prod(bottom+eps)
            upper = np.prod(top+eps)/np.prod(bottom-eps)
            out.append(dict(panel=panel, pair=label, error_nM=eps,
                            central=np.prod(top)/np.prod(bottom), low=lower, high=upper))
    table("taxane_interventions", rows)
    table("taxane_midpoint_interactions", out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--fetch", action="store_true")
    ap.add_argument("--input", type=Path, default=DEFAULT)
    args = ap.parse_args()
    growth_budget(args.input, args.fetch)
    epistasis(args.input, args.fetch)
