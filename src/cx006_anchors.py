"""Interval checks on plot readings. Pixel error is not sampling uncertainty."""
import argparse
import csv
from math import log
from pathlib import Path

import numpy as np

from .cx006_data import DEFAULT, check, table
from .cx006_mixture import load_figure

FILE = Path("reports/cx006/plot-readings.tsv")


def measures(images):
    rows = []
    with FILE.open() as f:
        for r in csv.DictReader(f, delimiter="\t"):
            x, y, zero, unit = (float(r[k]) for k in ("x", "y", "y_zero", "y_unit"))
            img = images[r["figure"]]
            region = img[round(y)-2:round(y)+3, int(x)-2:int(x)+3]
            check(region.shape == (5, 5, 3) and np.min(region) < 200, "Missing mark")
            if r["role"] == "P_low":
                for pos in ("upper_y", "lower_y"):
                    y0 = int(r[pos])
                    stripe = img[y0-1:y0+2, int(x)-1:int(x)+2]
                    channel = 0 if r["group"] == "R6" else 2
                    check((stripe[..., channel]-stripe[..., 2-channel]).max() > 40,
                          "Missing low-dose cap")
            mult = (40000 if r["role"] == "count" else 1)/(zero-unit)
            sd = (float(r["lower_y"])-float(r["upper_y"]))*mult/2 if r["upper_y"] != "NA" else "NA"
            rows.append(dict(panel=r["panel"], version=r["version"], group=r["group"],
                             role=r["role"], value=(zero-y)*mult, visible_half_span=sd))
    return rows


def burden(v):
    check(0 < v < 1, "Log-burden requires a strictly inhibitory reading")
    return -log(v)


def cross(rp, dp, re, de):
    return (burden(rp)/burden(dp))/(burden(re)/burden(de))


def lower_cross(rp, dp, re, de, eps):
    """Minimum at the monotone corner of independent absolute error intervals."""
    return cross(rp+eps, dp-eps, re-eps, de+eps)


def summarize(rows):
    by_key = {(r["version"], r["group"], r["role"]): r for r in rows}
    out, endpoint = [], []
    for side, clone in (("left", "D1"), ("right", "D2")):
        r = [by_key[side, g, drug] for drug in ("P", "E") for g in ("R6", clone)]
        values = [i["value"] for i in r]
        for scenario in ("central", "0.05", "0.10", "visible_span"):
            e = [i["visible_half_span"] for i in r] if scenario == "visible_span" else [
                0 if scenario == "central" else float(scenario)]*4
            rp, dp, re, de = [v+sign*d for v, d, sign in zip(values, e, (1, -1, -1, 1), strict=True)]
            kmin = cross(rp, dp, re, de)
            out.append(dict(clone=clone, scenario=scenario, P_difference_D_minus_R=dp-rp,
                            E_difference_R_minus_D=re-de,
                            lower_P_burden_ratio=burden(rp)/burden(dp),
                            upper_E_burden_ratio=burden(re)/burden(de),
                            lower_cross=kmin, min_symmetric_factor=max(1., kmin)**.25))
        for drug in ("P_end", "E_end"):
            kp, r6, d = (by_key[side, g, drug]["value"] for g in ("KP1", "R6", clone))
            endpoint.append(dict(clone=clone, role=drug, parent=kp, R6=r6, derivative=d,
                                 derivative_minus_parent=d-kp,
                                 residual_gap_at_005=max(0, abs(d-kp)-.1),
                                 residual_gap_at_010=max(0, abs(d-kp)-.2)))
    return out, endpoint


def recovery(rows):
    # The only factorial comparison with a corresponding control uses continued E.
    ctl, p, e, ep = [next(r["value"] for r in rows if r["group"] == g)
                     for g in ("vehicle_vehicle", "vehicle_P", "E_E", "E_EP")]
    out = []
    for pixels in (0, 1, 2, 3):
        h = pixels*40000/(416.5-263)
        # Allow separate errors in heights, including uncertainty in the baseline.
        out.append(dict(height_error_px=pixels, p_fraction=p/ctl, ep_fraction=ep/e,
                        ratio=ep*ctl/(e*p), low=max(0, ep-h)*(ctl-h)/((e+h)*(p+h)),
                        high=(ep+h)*(ctl+h)/((e-h)*(p-h))))
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    readings = measures({k: load_figure(f, args.input, args.fetch)
                         for k, f in (("4", "mufig"), ("5", "kp5.jpg"))})
    table("mouse_readings", readings)
    scenarios, endpoints = summarize(readings)
    table("growth_limits", scenarios)
    table("mouse_endpoints", endpoints)
    table("recovery", recovery(readings))
