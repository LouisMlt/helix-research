"""Read targeted Yue et al. source workbooks without acquiring the image archives."""
from __future__ import annotations

import csv
import hashlib
import io
import struct
import subprocess
import zipfile
import zlib
from pathlib import Path

import numpy as np

OUT = Path("results/cx006")
DEFAULT = Path("build/raw/cx006")
RECORDS = Path("reports/cx006/access.tsv")
KEYS = ("tail2", "tail3", "tail4", "tail5", "tail6",
        "2D", "2I", "3D", "4C", "4E", "4H", "5D", "5F")
# Two small members are already inside the directory suffixes.
SOURCE = {"5B": "tail5", "5H": "5F", "6C": "tail6"}
TIMES = np.arange(0, 601, 5)
TRACES = {"3D": ("dual_D", "dual_C"), "4H": ("intact", "primed"),
          "2D": ("D_vash", "D_mat", "D_control"),
          "2I": ("C_vash", "C_mat", "C_control")}


def check(condition, why):
    if not condition:
        raise ValueError(why)


def table(name, rows):
    OUT.mkdir(exist_ok=True, parents=True)
    with (OUT / (name + ".tsv")).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], delimiter="\t",
                                lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: format(v, ".10g") if isinstance(v, (float, np.floating))
                             else v for k, v in row.items()})


def sources(folder, fetch):
    with RECORDS.open() as stream:
        records = {r["key"]: r for r in csv.DictReader(stream, delimiter="\t")}
    folder.mkdir(exist_ok=True, parents=True)
    for key in KEYS:
        r = records[key]
        path = folder / key
        if not path.exists() and fetch:
            data = subprocess.check_output(
                ["curl", "-fsSL", "--proto", "=https", "--proto-redir", "=https",
                 "--max-time", "90", "--max-filesize", r["body"], "--range",
                 r["method"], r["url"]])
            check(hashlib.sha256(data).hexdigest() == r["sha256"], "Changed range " + key)
            path.write_bytes(data)
        check(path.exists(), f"Missing {key}. See reports/cx006/reproduction.md")
        check(hashlib.sha256(path.read_bytes()).hexdigest() == r["sha256"],
              "Digest mismatch " + key)
    return records


def book(folder, records, panel):
    from openpyxl import load_workbook
    # zipfile reports offsets relative to the beginning of the truncated suffix.
    directory = "tail" + panel[0]
    with zipfile.ZipFile(folder / directory) as z:
        matches = [r for r in z.infolist() if f"/{panel}/" in r.filename and
                   r.filename.endswith(".xlsx") and not r.filename.startswith("__")]
    check(len(matches) == 1, "Ambiguous source workbook")
    member = matches[0]
    key = SOURCE.get(panel, panel)
    offset = member.header_offset if key == directory else 0
    if panel == "5H":  # 5F and 5H are adjacent local records in a single byte range
        with zipfile.ZipFile(folder / directory) as z:
            anchor, = [r for r in z.infolist() if "/5F/" in r.filename and
                       r.filename.startswith("source") and r.filename.endswith(".xlsx")]
        offset = member.header_offset - anchor.header_offset
    raw = (folder / key).read_bytes()[offset:]
    check(records[key]["url"] == records[directory]["url"] and raw[:4] == b"PK\x03\x04",
          "ZIP header mismatch")
    n, m = struct.unpack_from("<HH", raw, 26)
    check(raw[30:30+n].decode() == member.filename, "ZIP filename mismatch")
    data = zlib.decompress(raw[30+n+m:30+n+m+member.compress_size], -15)
    check(len(data) == member.file_size and zlib.crc32(data) == member.CRC,
          "ZIP CRC mismatch")
    return load_workbook(io.BytesIO(data), read_only=True, data_only=True)


def measurements(folder, records):
    endpoints, summary = {}, []
    for panel in ("4C", "4E", "5B", "5D", "5F", "5H", "6C"):
        data = book(folder, records, panel).active
        endpoints[panel] = []
        for col in zip(*data.values):
            x = np.array([v for v in col[1:] if v is not None], float)
            check(np.isfinite(x).all() and len(x) > 1, "Bad endpoint")
            endpoints[panel].append(x)
            summary.append(dict(panel=panel, label=" ".join(col[0].split()),
                                unit="events/min/nM/um" if panel in ("4C", "5B") else "a.u.",
                                n_MT=len(x), mean=x.mean(), sd_MT=x.std(ddof=1),
                                median=np.median(x)))
    table("endpoints", summary)
    traces, summary = {}, []
    for panel, keys in TRACES.items():
        wb = book(folder, records, panel)
        for key, sheet in zip(keys, wb, strict=True):
            raw = np.array(list(sheet.values)[2:], float)
            check(np.array_equal(raw[:, 0], TIMES), "Unexpected time grid")
            x = raw[:, 2 if panel.startswith("2") else 1:].T
            x = x[~np.isnan(x).all(axis=1)]
            check(np.isfinite(x).all(), "Incomplete trace")
            check(panel.startswith("2") or np.all(x[:, 0] == 0), "Nonzero change at start")
            x = x - x[:, :1]
            traces[key] = x
            end = x[:, TIMES > 500].mean(axis=1)
            summary.append(dict(panel=panel, sheet=sheet.title, signal=key, n_MT=len(x),
                                mean_505_600=end.mean(), sd_MT_505_600=end.std(ddof=1)))
    table("traces", summary)
    return endpoints, traces
