"""Replay the three frozen predictions before scoring, then reproduce explored limits."""
import argparse
from pathlib import Path
from itertools import product
import numpy as np

from . import (cx008_inherit, cx008_select, cx008_score, cx008_transport,
               cx008_bounds, cx008_challenge, cx008_figure)
from .cx008_data import ROOT, books, audit, cancer, read, table, numeric


def omissions(blocks):
    """Adversarial leave-one-row sensitivity of test inputs and outcomes, no implied pairing."""
    rows = []
    for b in blocks[1:]:
        n = b.death.shape[-1]
        for k in ("two", "one_loss"):
            theta = cx008_select.fit_direct(blocks[0], k)
            vals = []
            for group in product(range(n), repeat=4):
                i, j, l, u = group
                m0, m1 = [cx008_select.burden(b.omit(idx))[k][arm] for arm, idx in [(2, i), (3, j)]]
                d, y = b.omit(l).death[2].mean(), b.omit(u).death[3].mean()
                v = cx008_challenge.transfer(d, m0, m1, theta)
                vals.append(100*(v-y))
            rows.append(dict(block=b.name, model=k, choices=n**4, min_error_pp=min(vals),
                             max_error_pp=max(vals)))
    table("test_omissions", rows)


def extra_audit(z, c, s):
    # Number of populated time-to-event entries. Never used to pad the DNA sample.
    events = list(z["Figure 2H"].values)[2:]
    timerecs = sum(sum(x is not None for x in r[2:6]) for r in events)
    old = numeric(s["Figure 3-D"], "A5:P5").reshape(4, 4)
    new = numeric(z["Figure 2C"], "B3:E5").T
    # Compare complete three-element summaries against every subset of earlier movies.
    gaps = [min(abs(np.sort(v)-np.sort(np.delete(u, j))).max() for j in range(4))
            for u, v in zip(old, new)]
    table("coverage", [dict(scored=sum(int(r["n"]) for r in read("daughter_audit")),
            time_entries=timerecs, min_max_gap_3D_vs_2C=min(gaps),
            identical_triplets=sum(d < 1e-8 for d in gaps))])


def run(folder, fetch):
    z, c, s = books(folder, fetch, ("Z", "C", "cinpm"))
    audit(z, c)
    train = cancer(z, c)
    cx008_inherit.forecast(z)
    cx008_select.select(train)
    cx008_transport.freeze(train[0], s)
    cx008_score.score_a(z)
    cx008_score.score_b(z, c)
    cx008_transport.evaluate(train[0], s)
    cx008_bounds.run(z, c, s)
    cx008_challenge.run(z, c, s)
    omissions(cancer(z, c, True)+[cx008_transport.shorter(s, True)[0]])
    extra_audit(z, c, s)
    cx008_figure.render()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", type=Path, default=ROOT/"build/raw/cx008")
    ap.add_argument("--fetch", action="store_true")
    args = ap.parse_args()
    run(args.input, args.fetch)
