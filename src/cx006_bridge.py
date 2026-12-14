"""Independent checks of mitotic timing, spindle size and a taxane-sensitive lattice signal."""
import argparse
import csv
import hashlib
from io import BytesIO
from pathlib import Path
import struct
import subprocess
from zipfile import ZipFile
import zlib

import numpy as np
from openpyxl import load_workbook

from .cx006_data import DEFAULT, check, table

LEDGER = Path("reports/cx006/additional-access.tsv")
TIMING_COLS = (4, 8, 6, 9)  # Tyr-GFP tubulin groups, control first within each pair
LABELS = ("control", "MATCAP_RNAi", "VASH_KO", "both")
CAPTION = (57, 68, 72, 102)
RUNS = (16, 16, 20, 25)


def raw(key, root, fetch):
    with LEDGER.open() as f:
        r = next(r for r in csv.DictReader(f, delimiter="\t") if r["key"] == key)
    path = root/key
    if not path.exists() and fetch:
        args = ["curl", "-fsSL", "--proto", "=https", "--proto-redir", "=https",
                "--max-time", "90", "--max-filesize", r["body"]]
        if r["method"] != "GET":
            args += ["--range", r["method"]]
        data = subprocess.check_output(args + [r["url"]])
        check(hashlib.sha256(data).hexdigest() == r["sha256"], key)
        root.mkdir(exist_ok=True, parents=True)
        path.write_bytes(data)
    data = path.read_bytes()
    check(hashlib.sha256(data).hexdigest() == r["sha256"], key)
    return data


def girao_book(directory, member):
    name = "SOURCE_DATA FILE_all_other_figs.xlsx"
    with ZipFile(BytesIO(directory)) as z:
        info = z.getinfo(name)
        check(info.header_offset+58201257-len(directory) == 47943993, "Wrong start")
    n, m = struct.unpack_from("<HH", member, 26)
    check(member[30:30+n].decode() == name and member.startswith(b"PK\x03\x04"), name)
    data = zlib.decompress(member[30+n+m:], -15)
    check(len(data) == info.file_size and zlib.crc32(data) == info.CRC, "CRC mismatch")
    return load_workbook(BytesIO(data), read_only=True, data_only=True)


def values(ws, column, first):
    seq = [r[0] for r in ws.iter_rows(min_row=first, min_col=column, max_col=column,
                                      values_only=True) if r[0] is not None]
    check(seq and all(isinstance(v, (int, float)) for v in seq), ws.title)
    return np.asarray(seq, float)


def grouping_limits(obs, m):
    """Sharp equal-experiment mean bounds, unknown partitions into m nonempty groups."""
    a = np.sort(obs)
    check(1 <= m <= len(a), "Invalid group count")
    width = len(a)-m+1
    return ((a[:m-1].sum()+a[m-1:].mean())/m,
            (a[width:].sum()+a[:width].mean())/m)


def interaction(means):
    wt, knockdown, deleted, double = means
    base = knockdown-wt
    loss = double-deleted
    return dict(control_effect=base, VASH_KO_effect=loss, interaction=loss-base)


def timing(book):
    stats, contrasts, bounds = [], [], []
    for label, tab in (("metaphase", "Fig 2 - NEB-Metaphase"),
                       ("anaphase", "Fig 2 - NEB-Anaphase"),
                       ("spindle", "Sup Fig 2 - Spindle Length")):
        ws = book[tab]
        length = label == "spindle"
        cols = [i-int(length) for i in TIMING_COLS]
        check(all(ws.cell(2, i).value == "MATCAP RNAi" for i in cols[1::2]), tab)
        check(all("VASH" in ws.cell(3, i).value for i in cols[2:]), "Background")
        xs = [values(ws, i, 4) for i in cols]
        for j, x in enumerate(xs):
            stats.append(dict(endpoint=label, unit="um" if length else "min",
                              group=LABELS[j], column=chr(64+cols[j]),
                              n=len(x), caption_n="NA" if length else CAPTION[j],
                              experiments="NA" if length else RUNS[j], mean=x.mean(),
                              median=np.median(x), sd_pooled=x.std(ddof=1),
                              minimum=x.min(), maximum=x.max()))
        for summary in (["mean", "median"] if length else
                        ["mean", "median", "30", "60", "90", "120"]):
            if summary == "median":
                means = [np.median(x) for x in xs]
            elif summary == "mean":
                means = [x.mean() for x in xs]
            else:
                means = [np.minimum(x, float(summary)).mean() for x in xs]
            contrasts.append(dict(endpoint=label, summary=summary, **interaction(means)))
        if not length:
            # Envelope 1. Minimal reconciliation to caption n with values bounded by 0-122.
            # Envelope 2. Arbitrary assignments of the observed cells to all stated runs.
            correction, equal_run = [], []
            for x, target, runs in zip(xs, CAPTION, RUNS, strict=True):
                if len(x) <= target:
                    correction.append((x.sum()/target, (x.sum()+122*(target-len(x)))/target))
                else:
                    a = np.sort(x)
                    correction.append((a[:target].mean(), a[-target:].mean()))
                equal_run.append(grouping_limits(x, runs))
            for kind, envelope in [("caption_0_122", correction), ("unknown_clusters", equal_run)]:
                # Coefficients of the interaction are (+1,-1,-1,+1).
                low, high = np.asarray(envelope).T
                bounds.append(dict(endpoint=label, scenario=kind,
                                   control_effect_low=low[1]-high[0],
                                   control_effect_high=high[1]-low[0],
                                   KO_effect_low=low[3]-high[2],
                                   KO_effect_high=high[3]-low[2],
                                   interaction_low=low[3]-high[2]-high[1]+low[0],
                                   interaction_high=high[3]-low[2]-low[1]+high[0]))
    table("mitotic_summary", stats)
    table("mitotic_interaction", contrasts)
    table("mitotic_limits", bounds)


def sensor(books):
    summary, contrasts, purified = [], [], []
    for name, sheet, controls, counts in (
            ("g18", "Fig 3", ("DMSO", "paclitaxel", "discodermolide", "tubacin"), (37, 41, 37, 39)),
            ("g22", "Extended Data Fig 4", ("no_construct", "alphaTAT1", "VASH2_SVBP", "MATCAP"),
             (36, 36, 35, 39))):
        for suffix, readout in (("d", "MT_cytoplasm"), ("e", "GFP_intensity")):
            ws = books[name][sheet+suffix]
            check(ws["G1"].value == "experiment averages", "Experiment heading")
            means = [values(ws, i, 3) for i in range(7, 11)]
            check(all(len(x) == 3 for x in means), "Run count changed")
            for j, label in enumerate(controls):
                x = values(ws, 2+j, 3)
                y = means[j]
                summary.append(dict(sheet=ws.title, endpoint=readout, arm=label, n=len(x),
                                    legend_n=counts[j], runs=len(y), pooled=x.mean(),
                                    exp_mean=y.mean(), exp_min=y.min(), exp_max=y.max()))
                if j == 0:
                    continue
                z = means[0]
                delta = y[:, None]-z[None, :]
                contrasts.append(dict(sheet=ws.title, endpoint=readout, arm=label,
                                      reference=controls[0], change=y.mean()-z.mean(),
                                      ratio=y.mean()/z.mean(), min_change=delta.min(),
                                      max_change=delta.max(), min_ratio=y.min()/z.max(),
                                      max_ratio=y.max()/z.min()))
    for tab in ("Fig 4i", "Fig 4l"):
        ws = books["g19"][tab]
        for j, arm in enumerate(("paclitaxel", "discodermolide")):
            x = values(ws, 2+j, 3)
            y = values(ws, 5+j, 4) if tab == "Fig 4l" else None
            purified.append(dict(sheet=tab, endpoint="expansion_pct" if y is None else "GEF_change_pct",
                               arm=arm, n=len(x), mean=x.mean(), minimum=x.min(), maximum=x.max(),
                               exp_mean="NA" if y is None else y.mean(),
                               exp_min="NA" if y is None else y.min(),
                               exp_max="NA" if y is None else y.max()))
    table("gef_summary", summary)
    table("gef_changes", contrasts)
    table("gef_purified", purified)


def rho(book):
    """Complete common windows. Equal cell weights, with no reconstructed experiment IDs."""
    summary = []
    for tab, genotype in (("Fig 1a", "WT"), ("Fig 1c", "KO"), ("Fig 1e", "WT_dose")):
        items = list(book[tab].values)
        headers = items[1]
        data = np.asarray([r[1:] for r in items[2:]], dtype=float)
        times = data[:, 0]
        pre, post = (times < 0), (times >= 4) & (times <= 30)
        starts = [i for i in range(2, len(headers)) if headers[i] is not None] + [len(headers)]
        for a, b in zip(starts[:-1], starts[1:], strict=True):
            block = data[:, a-1:b-1]
            check(pre.sum() == 4 and post.sum() == 14 and
                  np.isfinite(block[pre | post]).all(), "Incomplete RhoA window")
            response = block[post].mean(axis=0)-block[pre].mean(axis=0)
            if a == 2:
                check(headers[a] == "DMSO", "RhoA control")
                vehicle = response.mean()
            summary.append(dict(sheet=tab, genotype=genotype, stimulus=headers[a],
                                n=b-a, other_missing=np.isnan(block).sum(),
                                mean_change=response.mean(), median_change=np.median(response),
                                minus_vehicle=response.mean()-vehicle))
    table("rho_signal", summary)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--fetch", action="store_true")
    ap.add_argument("--input", type=Path, default=DEFAULT)
    args = ap.parse_args()
    w = girao_book(*(raw(k, args.input, args.fetch) for k in ("kat", "ka13")))
    timing(w)
    w.close()
    books = {k: load_workbook(BytesIO(raw(k, args.input, args.fetch)), read_only=True,
                              data_only=True) for k in ("g18", "g22", "g19", "g16")}
    sensor(books)
    rho(books["g16"])
    for book in books.values():
        book.close()
