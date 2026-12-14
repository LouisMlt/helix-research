"""Read the published Mueller 5D color key and challenge static mixture explanations."""
import argparse
import csv
import hashlib
from itertools import combinations, product
from math import sqrt
from pathlib import Path
import subprocess

import numpy as np
from PIL import Image

from .cx006_data import DEFAULT, check, table

# Printed labels, in descending order along both axes. Values in micromolar.
DOSES = (50, 25, 12.5, 6.25, 3.125, 1.563, .781, .391, .195, .098, .049, .024, .012, .006)
FIGURES = ("kp5.jpg", "mufig")


def load_figure(name, directory, fetch):
    ledger = "access.tsv" if name == "mufig" else "additional-access.tsv"
    with (Path("reports/cx006") / ledger).open() as stream:
        r = next(r for r in csv.DictReader(stream, delimiter="\t") if r["key"] == name)
    dest = directory / name
    if not dest.exists() and fetch:
        data = subprocess.check_output(["curl", "-fsSL", "--proto", "=https",
                                        "--proto-redir", "=https", "--max-time", "90",
                                        "--max-filesize", r["body"], r["url"]])
        check(hashlib.sha256(data).hexdigest() == r["sha256"], name)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
    check(hashlib.sha256(dest.read_bytes()).hexdigest() == r["sha256"], name)
    with Image.open(dest) as img:
        return np.asarray(img.convert("RGB"), dtype=float)


def colors(img, size=7, dx=0, dy=0, use_mean=False, metric="euclidean", ticks=(424, 284)):
    """Median patch -> nearest key color. Gray is censored at zero, never set to zero."""
    check(size in (5, 7, 9), "Patch width")
    # Grid edges at x=487,690 and y=261,464. Use 0-based pixel centers.
    ctr = np.rint((np.arange(14)+.5)*203/14).astype(int)
    delta = np.arange(size) - size//2
    x = 487 + dx + ctr[:, None] + delta
    y = 261 + dy + ctr[:, None] + delta
    patch = img[y[:, None, :, None], x[None, :, None, :], :]
    summary = np.mean if use_mean else np.median
    c = summary(patch, axis=(2, 3))
    rows = np.arange(272, 419)
    palette = summary(img[rows, 705:711], axis=1)
    # Gray and colored interiors form two well-separated clusters.
    spread = np.ptp(c, axis=2)
    check(not np.any((spread > 30) & (spread < 60)), "Color ambiguity")
    delta = c[:, :, None, :] - palette[None, None, :, :]
    if metric == "euclidean":
        cost = (delta**2).sum(axis=-1)
    elif metric == "absolute":
        cost = np.abs(delta).sum(axis=-1)
    elif metric == "green":
        cost = np.abs(delta[..., 1])
    else:
        raise ValueError(metric)
    row = rows[cost.argmin(axis=-1)]
    # Ticks at y=284,319,354,389 are 40,30,20,10. Zero extrapolates to 424.
    score = 40*(ticks[0]-row)/(ticks[0]-ticks[1])
    return np.where(spread > 45, score, np.nan), row, c


def sensitivity(img):
    main, row, rgb = colors(img)
    trials = []
    for w, (dx, dy), use_mean, metric, ticks in product(
            (5, 7, 9), ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)),
            (False, True), ("euclidean", "absolute", "green"),
            ((424, 284), (420, 284), (424, 283), (424, 285))):
        score = colors(img, w, dx, dy, use_mean, metric, ticks)[0]
        check(np.array_equal(np.isnan(main), np.isnan(score)), "Gray classification changed")
        trials.append(score)
    # Numeric zeros are never assigned to censored cells.
    return main, np.min(trials, axis=0), np.max(trials, axis=0), row, rgb, len(trials)


def limits(score):
    """Sharp lower bounds at a specified Bliss score in percentage points."""
    s = score/100
    check(0 <= s < 1, "Bliss score outside model range")
    r = sqrt(s)
    q = max(0., 2*r - 1)
    # With all normalized outputs in [0,1] and absolute reading error e <= 1/3,
    # the largest apparent fractional score under the null is ((1+3e)/2)**2.
    return dict(score=score, min_mean_product_gap=q,
                min_peak_single_cap=max(1., 2*r), min_range_product=4*s,
                min_concave_half_signal=max(.5, r),
                min_saturation_k=q/(1-r), min_uniform_readout_error=q/3)


def rectangle(low, high, require_gray=False):
    """Strongest certified 2x2 witness, considering both diagonal orientations.

    For a positive triple a,b,c the fourth entry would be b*c/a. Its upper
    bound must reach this value even when gray. Increase the common allowance
    until this necessary inequality first becomes attainable.
    """
    best = None
    for i, j in combinations(range(14), 2):
        for k, l in combinations(range(14), 2):
            for m, n in ((k, l), (l, k)):
                # Prove a*d > b*c. At most one of b,c can be censored.
                a, d = low[i, m], low[j, n]
                b, c = high[i, n], high[j, m]
                if not np.isfinite(a+d) or (np.isnan(b) and np.isnan(c)):
                    continue
                if require_gray and not (np.isnan(b) or np.isnan(c)):
                    continue
                b0, c0 = (0 if np.isnan(v) else v for v in (b, c))
                # One of the off-diagonal entries must remain positive.
                # Otherwise two negative entries could have positive product.
                floor = max(0. if np.isnan(v) else v for v in (low[i, n], low[j, m]))
                err = min(a, d, floor, (a*d-b0*c0)/(a+b0+c0+d))
                if best is None or err > best["sup_allowance_points"]:
                    best = dict(row_a=i+1, row_b=j+1, col_a=m+1, col_b=n+1,
                                a_lower=a, d_lower=d, b_upper=b0, c_upper=c0,
                                b_gray=int(np.isnan(b)), c_gray=int(np.isnan(c)),
                                sup_allowance_points=err)
    return best


def analyze(img):
    main, lo, hi, row, rgb, n = sensitivity(img)
    records = []
    for (i, j), val in np.ndenumerate(main):
        positive = np.isfinite(val)
        records.append(dict(row=i+1, col=j+1, paclitaxel_uM=DOSES[i], EPZ_uM=DOSES[j],
                            rgb=",".join(str(int(v)) for v in rgb[i, j]),
                            key_y=int(row[i, j]) if positive else "NA",
                            display="color" if positive else "gray",
                            points=val if positive else "NA",
                            low=lo[i, j] if positive else "NA",
                            high=hi[i, j] if positive else "NA",
                            over_25=int(val > 25), robust_over_25=int(lo[i, j]-5 > 25)))
    table("bliss_cells", records)
    i, j = np.unravel_index(np.nanargmax(main), main.shape)
    table("bliss_summary", [dict(variants=n, colored=np.isfinite(main).sum(),
                                 over_25=(main > 25).sum(), central_minus_5_over_25=(main > 30).sum(),
                                 min_minus_5_over_25=(lo > 30).sum(), peak_row=i+1, peak_col=j+1,
                                 paclitaxel_uM=DOSES[i], EPZ_uM=DOSES[j], peak=main[i, j],
                                 low=lo[i, j], high=hi[i, j])])
    table("bliss_limits", [dict(assumption=label, **limits(s)) for label, s in (
        ("nearest", main[i, j]), ("min_minus_5", lo[i, j]-5),
        ("cap_at_40_then_minus_5", min(lo[i, j], 40)-5),
        ("min_minus_10", lo[i, j]-10))])
    table("bliss_rank", [dict(search=kind, **rectangle(lo, hi, gray))
                         for kind, gray in (("all", False), ("one_gray", True))])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    analyze(load_figure("kp5.jpg", args.input, args.fetch))
