"""Recalculate CX-003 without giving the generator its expected outputs."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
from xml.etree import ElementTree

import numpy as np
import pandas as pd
from PIL import Image

REFERENCE = Path("results/cx003")
BUILD = Path("build")
RTOL, ATOL = 1e-7, 1e-9


def compare_tables(expected, actual):
    """Match all rows and columns. Solver effort can differ across platforms."""
    first = pd.read_csv(expected, sep="\t")
    second = pd.read_csv(actual, sep="\t")
    for frame in (first, second):
        if frame.empty or frame.isna().any().any():
            raise ValueError(f"{expected.name} has missing values")
        if not np.isfinite(frame.select_dtypes(include="number")).all().all():
            raise ValueError(f"{expected.name} has non-finite quantities")
        if expected.name == "ode_checks.tsv":
            effort = frame.pop("nfev")
            if not ((effort > 0) & (effort % 1 == 0)).all():
                raise ValueError("Invalid function evaluation count")
    pd.testing.assert_frame_equal(first, second, check_exact=False, check_dtype=False,
                                  rtol=RTOL, atol=ATOL)


def check_images(reference, replay):
    """Check the rendered figure as well as file integrity of the committed originals."""
    def labels(folder):
        root = ElementTree.parse(folder / "compensation.svg")
        return ["".join(el.itertext()) for el in root.findall(".//{*}text")]

    text = labels(reference)
    if not set("ABCDE").issubset(text) or text != labels(replay):
        raise ValueError("Changed SVG panel labels or text")
    pdf = (replay / "compensation.pdf").read_bytes()
    if not (pdf.startswith(b"%PDF-") and pdf.rstrip().endswith(b"%%EOF")):
        raise ValueError("Incomplete PDF")
    def pixels(folder):
        with Image.open(folder / "compensation.png") as im:
            return np.array(im.convert("RGB"), dtype=np.int16)

    a, b = pixels(reference), pixels(replay)
    if a.shape != b.shape:
        raise ValueError("Changed figure dimensions")
    error = float(np.mean(np.abs(a-b)))
    if error > 0.1:
        raise ValueError(f"PNG mean absolute channel difference {error:.6g} exceeds 0.1/255")
    return error


def main():
    BUILD.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=BUILD) as folder:
        root = Path(folder)
        for directory in ("src", "tests", "scripts"):
            shutil.copytree(directory, root / directory, ignore=shutil.ignore_patterns("__pycache__"))
        # Only the CX-002 reference files read by the offline runner are staged.
        manifest = Path("reports/checksums")
        for item in [manifest, *(Path(r.split()[1]) for r in manifest.read_text().splitlines())]:
            (root / item).parent.mkdir(exist_ok=True, parents=True)
            shutil.copyfile(item, root / item)
        subprocess.run(["bash", "scripts/cx003.sh"], cwd=root, check=True)
        fresh = root / REFERENCE
        tables = sorted(p.name for p in REFERENCE.glob("*.tsv"))
        if len(tables) != 10 or tables != sorted(p.name for p in fresh.glob("*.tsv")):
            raise ValueError("Unexpected CX-003 table inventory")
        for name in tables:
            compare_tables(REFERENCE / name, fresh / name)
        difference = check_images(REFERENCE, fresh)
        figures = sorted(p.name for p in fresh.glob("compensation.*"))
        report = {"tables": tables, "rtol": RTOL, "atol": ATOL, "figures": figures,
                  "png_mean_absolute_difference": difference,
                  "generated_sha256": {name: hashlib.sha256((fresh/name).read_bytes()).hexdigest()
                                       for name in tables + figures}}
        (BUILD / "cx003-verification.json").write_text(json.dumps(report, indent=2) + "\n")
        print(f"CX-003 verified {len(tables)} tables and {len(figures)} figure formats")


if __name__ == "__main__":
    main()
