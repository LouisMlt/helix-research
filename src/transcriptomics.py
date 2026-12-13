"""Library-level descriptive contrasts for GSE157715."""
import re
from pathlib import Path

import numpy as np
import pandas as pd

GROUPS = ["KP1.N", "KP1.Y", "R3.N", "R6.N", "R7.N"]
PANEL = Path("data/panel").read_text().split()


def contrasts(counts, ids):
    panel = counts.loc[ids].set_axis(PANEL)
    cpm = panel / counts.sum() * 1e6
    positive = counts[(counts > 0).all(axis=1)]
    geometric = np.exp(np.log(positive).mean(axis=1))
    factors = positive.div(geometric, axis=0).median()
    alternative = panel / factors * 1e6 / counts.sum().mean()

    def mean(frame, group):
        return frame.loc[:, frame.columns.str.endswith("." + group)].mean(axis=1)

    def effect(frame, group):
        return np.log2((mean(frame, group) + .5) / (mean(frame, GROUPS[0]) + .5))

    rows = []
    for group in GROUPS:
        block = cpm.loc[:, cpm.columns.str.endswith("." + group)]
        if block.shape[1] != 3:
            raise ValueError(group)
        rows.append(pd.DataFrame(dict(
            group=group, CPM=mean(cpm, group), minCPM=block.min(axis=1),
            maxCPM=block.max(axis=1), log2FC=effect(cpm, group),
            medianRatioFC=effect(alternative, group))))
    return pd.concat(rows).rename_axis("gene").reset_index()


def analyze(raw):
    counts = pd.read_csv(raw / "counts.gz", sep="\t", index_col=0)
    assert counts.shape == (50686, 15) and counts.index.is_unique
    assert (counts >= 0).all().all() and (counts % 1 == 0).all().all()
    metadata = (raw / "samples").read_text()

    def field(key):
        return re.findall("^!Sample_" + key + " = (.+)", metadata, re.M)

    qc = pd.DataFrame(dict(GSM=field("geo_accession"), title=field("title"),
                           treatment=field("characteristics_ch1")[::2]),
                      index=field("description")).loc[counts.columns]
    assert qc.GSM.is_unique and len(qc) == 15
    assert all(("EPZ015666" in drug) == name.endswith(".Y")
               for name, drug in qc.treatment.items())
    qc["counts"] = counts.sum()
    qc["detected"] = (counts > 0).sum()
    qc.to_csv("build/qc.tsv", sep="\t")
    with (raw / "genes").open() as stream:
        genes = {row[1]: row[5] for row in (line.split("\t") for line in stream)}
    ids = [genes[name] for name in PANEL]
    assert len(set(ids)) == 20
    assert genes["Matcap1"] == "ENSMUSG00000014837" != genes["Matcap2"]
    return contrasts(counts, ids), pd.DataFrame({"gene": PANEL, "Ensembl": ids})
