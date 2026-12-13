import unittest

import numpy as np
import pandas as pd

from src.kinetics import simulate
from src.model import rates
from src.transcriptomics import GROUPS, PANEL, contrasts
from src.verify import compare


class Checks(unittest.TestCase):
    def test_flux_conservation(self):
        for state in np.eye(4) * 5:
            self.assertAlmostEqual(sum(rates(0, state, 2, .5, 1, 2)), 0)

    def test_published_baseline(self):
        self.assertAlmostEqual(simulate().ratio.iloc[0], 10, delta=.001)

    def test_library_depth_cancels(self):
        labels = [f"d{i}.{group}" for group in GROUPS for i in range(3)]
        counts = pd.DataFrame(np.tile(np.arange(1, 16), (20, 1)), index=PANEL, columns=labels)
        np.testing.assert_allclose(contrasts(counts, PANEL).log2FC, 0, atol=1e-12)

    def test_expression(self):
        data = pd.read_csv("results/expression.tsv", sep="\t")
        self.assertEqual(list(zip(data.group, data.gene)), [(g, p) for g in GROUPS for p in PANEL])
        self.assertTrue((data.minCPM <= data.CPM).all() and (data.CPM <= data.maxCPM).all())
        ref = data[data.group == GROUPS[0]].set_index("gene").CPM
        expected = np.log2((data.CPM + .5) / (data.gene.map(ref) + .5))
        np.testing.assert_allclose(data.log2FC, expected, atol=1e-8)

    def test_reject_drift(self):
        with self.assertRaises(AssertionError):
            compare(pd.DataFrame({"value": [1.]}), pd.DataFrame({"value": [1.01]}))
