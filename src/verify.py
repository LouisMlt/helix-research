"""Generate fresh evidence in build/ and compare it to reviewed tables."""
import json
import re
import sys
import zipfile
from pathlib import Path

import pandas as pd

from .kinetics import simulate, sweep
from .model import PARAMS
from .proteomics import screen
from .transcriptomics import analyze

RAW = Path("build/raw")
OUT = Path("build/results")


def write(name, frame):
    frame.to_csv(OUT / name, sep="\t", index=False, float_format="%.10g")


def compare(expected, actual):
    pd.testing.assert_frame_equal(expected, actual, check_exact=False,
                                  rtol=1e-7, atol=1e-9, check_dtype=False)


def generate(full):
    OUT.mkdir(exist_ok=True, parents=True)
    baseline = simulate()
    assert abs(baseline.ratio.iloc[0] - 10) < .001
    write("model_baseline.tsv", baseline)
    if full:
        with zipfile.ZipFile(RAW / "models.zip") as archive:
            model = archive.read("models/ode_xpp/model_cdt_p_ode.xpp").decode()
        assert PARAMS == {k: float(v) for k, v in re.findall(r"par (\w+) = ([.0-9]+)", model)}
        expression, identifiers = analyze(RAW)
        write("expression.tsv", expression)
        write("identifiers.tsv", identifiers)
        write("supplements.tsv", screen(RAW))
        grid = sweep()
        assert len(grid) == 729
        grid.to_csv("build/sweep.tsv", sep="\t", index=False)
        subset = grid.query("share == 1 and other == 1 and assembly == 1")
        write("sensitivity.tsv", subset[["k", "turnover", "TTL", "polymerD", "bulkD", "polymerMass"]])
    else:
        subset = pd.read_csv("results/sensitivity.tsv", sep="\t")
        for i, row in subset.iterrows():
            values = simulate(row.k, row.turnover, row.TTL).iloc[-1]
            subset.loc[i, values.index[2:]] = values.iloc[2:].values
        write("sensitivity.tsv", subset)


if __name__ == "__main__":
    full = "--full" in sys.argv
    generate(full)
    names = ["model_baseline.tsv", "sensitivity.tsv"]
    if full:
        names += ["expression.tsv", "identifiers.tsv", "supplements.tsv"]
    for name in names:
        compare(pd.read_csv(Path("results") / name, sep="\t"),
                pd.read_csv(OUT / name, sep="\t"))
    print(json.dumps({"verified": names, "full": full, "rtol": 1e-7, "atol": 1e-9}, indent=2))
