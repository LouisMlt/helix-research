"""Render reviewed tables with embedded labels and deterministic IDs."""
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import pandas as pd

mpl.rcParams.update({"svg.hashsalt": "helix", "svg.fonttype": "none",
                     "axes.spines.right": False, "axes.spines.top": False})
rna = pd.read_csv("results/expression.tsv", sep="\t")
sim = pd.read_csv("results/sensitivity.tsv", sep="\t")
fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
colors = ["#006D77", "#B44918", "#564D99"]
for gene, color in zip(["Stmn2", "Matcap1"], colors):
    rows = rna[(rna.gene == gene) & (rna.group != "KP1.N")]
    a.scatter(rows.group, rows.log2FC, label=gene, color=color, s=60)
a.axhline(0, color="grey", lw=.7)
a.set(title="Observed RNA · mouse KP1", ylabel="log₂ fold change vs vehicle",
      xticks=range(4), xticklabels=["Drug", "R3", "R6", "R7"], ylim=(-.4, 6.7))
a.legend(loc="center left", frameon=False)
for (u, block), color in zip(sim[sim.TTL == 1].groupby("turnover"), colors):
    b.plot(block.k, 100*block.polymerD, "o-", color=color, label=f"{u:g}× turnover")
b.set(title="Simulated polymer · 60 minutes", xlabel="Detyrosination rate multiplier",
      ylabel="Detyrosinated polymer (%)", xticks=[.5, 1, 2], ylim=(0, 70))
b.legend(loc="upper left", frameon=False, fontsize=9)
Path("build").mkdir(exist_ok=True)
fig.savefig("build/summary.svg", metadata={"Date": None})
