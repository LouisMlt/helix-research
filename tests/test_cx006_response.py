"""Independent proofs by example, falsification boundaries and source audits."""
from decimal import Decimal
from fractions import Fraction as F
from itertools import permutations, product
from math import exp, log, sqrt
from statistics import mean
import unittest

import numpy as np
from scipy.optimize import brentq, linprog

from src.cx006_anchors import cross, lower_cross
from src.cx006_axis import costs, signals, solve
from src.cx006_bridge import grouping_limits
from src.cx006_budget import duration, crossover_cycles, yield_cost
from src.cx006_mixture import limits
from src.cx006_stress import read
from src.cx006_transport import classify


class Growth(unittest.TestCase):
    def test_corner_by_enumeration(self):
        for v in ((.425, .701, .742, .425), (.429, .881, .739, .461)):
            for e in (.05, .1):
                minimum = min(cross(*(x+i for x, i in zip(v, offsets)))
                              for offsets in product((-e, e), repeat=4))
                self.assertAlmostEqual(lower_cross(*v, e), minimum)
                self.assertGreater(minimum, 1)
        self.assertAlmostEqual(cross(.5, .25, .6, .36), 1)
        with self.assertRaises(ValueError):
            cross(.5, 1, .6, .4)

    def test_pulse_ratio_is_unresolved(self):
        rows = read("recovery")
        # Manual pixel heights from the same origin. Perturb each separately.
        ratios = [max(0, 1+a)*(108.5+b)/((17.5+c)*(15+d))
                  for a, b, c, d in product((-2, 2), repeat=4)]
        self.assertAlmostEqual(float(rows[2]["low"]), min(ratios))
        self.assertAlmostEqual(float(rows[2]["high"]), max(ratios))
        self.assertLess(float(rows[0]["ratio"]), 1)
        self.assertGreater(max(ratios), 1)

    def test_delay_and_reproductive_output(self):
        for n in (6, 8.72, 12):
            for gap in (0., .1, .47, .56):
                t = 7200.
                n0 = 2**n
                d = brentq(lambda x: log(n0 / 2**(t/(t/n+x))) - gap, 0, 1e4)
                self.assertAlmostEqual(duration(gap, n), d)
                self.assertAlmostEqual(yield_cost(gap, n, d+1), 0)
                if gap:
                    self.assertAlmostEqual(crossover_cycles(gap, d), n)
                    q = yield_cost(gap, n, d/3)
                    self.assertAlmostEqual(log(n0 / (2*(1-q))**(t/(t/n+d/3))), gap)
        with self.assertRaises(ValueError):
            duration(10, 5)

    def test_tilted_renewal_inequality(self):
        for delays in ([40, 4], [4, 40]):
            c = np.array([300., 900.])
            w = np.array([.32, .68])
            rate = brentq(lambda x: 2*w@np.exp(-x*c)-1, 0, .1, xtol=1e-15)
            tilt = 2*w*np.exp(-rate*c)
            for q in (0, .05):
                r = brentq(lambda x: 2*(1-q)*w@np.exp(-x*(c+delays))-1, 0, .1)
                self.assertGreater(-log(1-q), tilt@((rate-r)*c-r*np.array(delays)))


def independent_lp(low, high):
    # Unknowns c_i and f_g(x_i). Explicit original restrictions, no difference recursion.
    n, m = low.shape
    dim = n+n*m
    rows, rhs = [], []
    for i, g in np.ndindex(n, m):
        j = n+i*m+g
        row = np.zeros(dim)
        row[[i, j]] = 1
        if np.isfinite(high[i, g]):
            rows.append(row)
            rhs.append(high[i, g])
        rows.append(-row)
        rhs.append(-low[i, g])
        if i:
            row = np.zeros(dim)
            row[j-m], row[j] = 1, -1
            rows.append(row)
            rhs.append(0)
    answer = linprog(np.zeros(dim), A_ub=rows, b_ub=rhs, bounds=(0, None), method="highs")
    if answer.status not in (0, 2):
        raise AssertionError(answer.message)
    return answer.success


class SharedPath(unittest.TestCase):
    def test_all_orders_against_linear_programs(self):
        group = ("R6", "D1", "D2")
        orders = list(permutations(("P", "E", "P_end", "E_end")))
        results = [r for r in read("axis_orders") if r["conditions"] == "4" and r["scale"] == "log_day"]
        self.assertEqual(len(results), 24)
        for order in orders:
            e = float(next(r for r in results if r["order"] == "<".join(order))["min_reading_change"])
            v = signals(group, order)
            for diff in (-1e-4, 1e-4):
                intervals = costs(v, order, "log_day", e+diff)
                self.assertEqual(independent_lp(*intervals), diff > 0)
                self.assertEqual(solve(*intervals) is not None, diff > 0)

    def test_lower_dose_missing_arm_and_all_scales(self):
        rows = read("low_dose_orders")
        self.assertEqual(len(rows), 18)
        for row in rows:
            order = tuple(row["order"].split("<"))
            v = signals(("R6", "D1", "D2"), order)
            idx = order.index("P_low")
            self.assertEqual((v[0][idx, 2], v[1][idx, 2]), (0, 1))
            for delta in (-.0001, .0001):
                e = float(row["min_allowance"])+delta
                interval = costs(v, order, row["scale"], e)
                self.assertEqual(independent_lp(*interval), delta > 0)
        self.assertEqual(sum(int(r["fits_010"]) for r in rows if r["scale"] == "log_day"), 0)

    def test_three_condition_contrast_and_excursions(self):
        row = read("low_dose_certificate")[2]
        self.assertEqual(row["anchor_error"], "0.1")
        # Directly from pixel coordinates and time horizons.
        early = log(.9/(60/105+.1))/4
        gap = log((90.5/122.5-.1)/(56.5/122.5+.1))/5
        later = -log(92.5/105-.1)/4
        self.assertAlmostEqual(early+gap-later, float(row["low_before_E_before_P"]))
        ratios = [r for r in read("low_dose_excursion") if r["anchor_error"] == r["low_error"] == "0.1"]
        self.assertEqual(len(ratios), 2)
        for r in ratios:
            d = float(r["min_upward_change"])
            self.assertGreater(d, 0)
            self.assertAlmostEqual((float(r["upper_R"])+d)/(float(r["lower_D"])-d),
                                   float(r["required_ratio"]))

    def test_sharp_anchor_thresholds_by_direct_roots(self):
        r, d, p, k = .7387755102, .4612244898, .4285714286, .880952381
        for direction, func in (("E<P", lambda e: ((r-e)/(d+e))**.8*(k-e)-1),
                                ("P<E", lambda e: ((k-e)/(p+e))**1.25*(r-e)-1)):
            row = next(r for r in read("axis_orders") if r["group"] == "R6+D1+D2"
                       and r["order"] == direction and r["scale"] == "log_day")
            self.assertAlmostEqual(brentq(func, 0, .12), float(row["min_reading_change"]))

    def test_witness_and_reversal(self):
        data = read("synthetic_axis_witness")
        for gene in ("R6", "D1", "D2"):
            prev = 0
            for row in (r for r in data if r["group"] == gene):
                f = float(row["shared_path_per_day"])
                self.assertGreaterEqual(f, prev)
                prev = f
                n = 5 if row["condition"].startswith("E") else 4
                v = exp(-n*(f+float(row["common_per_day"])))
                lo, hi = signals((gene,), (row["condition"],))
                self.assertTrue(lo.item()-.065-1e-9 <= v <= hi.item()+.065+1e-9)
        expected = [(.7387755102-.1)/(d+.1) for d in (.425, .4612244898)]
        got = [float(r["min_fold"])**1.25 for r in read("axis_reversal")
               if r["titration"] == "P" and r["allowance"] == "0.1"]
        np.testing.assert_allclose(got, expected)


class Mixtures(unittest.TestCase):
    def test_sharp_bounded_mixture(self):
        vals = [F(i, 2) for i in range(3)]
        maximum = F(0)
        for a1, a2, b1, b2 in product(vals, repeat=4):
            x, y = (a1+a2)/2, (b1+b2)/2
            # Include within-state dependence up to the union of single losses.
            z = (max(0, a1+b1-1)+max(0, a2+b2-1))/2
            maximum = max(maximum, x*y-z)
        self.assertEqual(maximum, F(1, 4))

    def test_joint_gap_and_concave_bound_attainment(self):
        for s in (.25, .35, .43, .81):
            v = limits(100*s)
            q = v["min_mean_product_gap"]
            self.assertAlmostEqual((q+(1-q)/2)**2, s)
            k = v["min_saturation_k"]
            f = lambda x: (1+k)*x/(1+k*x)
            self.assertAlmostEqual(f(.5)**2, s)
            self.assertAlmostEqual(max(f((1+z)/2)**2-f(z) for z in np.linspace(0, 1, 501)), s)

    def test_additive_readout_distortion(self):
        for s in (.25, .35, .43, .64):
            e = limits(100*s)["min_uniform_readout_error"]
            candidates = [min(1, (1+z)/2+e)**2-max(0, z-e)
                          for z in [e, *np.linspace(0, 1, 101)]]
            self.assertAlmostEqual(max(candidates), s)
            self.assertAlmostEqual(e, (2*sqrt(s)-1)/3)

    def test_arbitrary_two_profile_switch(self):
        b = np.array([[.2, 1.1, .3], [1.5, .1, .4]])
        weights = np.array([[.1, .9], [.9, .1], [.25, .75]])
        output = np.array([.6, .4, 1.3])[:, None]
        s = output*(np.array([.3, .7])@b) - output*(weights@b)
        self.assertEqual(np.linalg.matrix_rank(s), 1)

    def test_display_totals_and_independent_determinant(self):
        data = {(int(r["row"]), int(r["col"])): r for r in read("bliss_cells")}
        self.assertEqual(len(data), 196)
        colors = [r for r in data.values() if r["display"] == "color"]
        self.assertEqual(len(colors), 74)
        self.assertEqual(sum(float(r["low"])-5 > 25 for r in colors), 5)
        self.assertTrue(all(r["points"] == "NA" for r in data.values() if r["display"] == "gray"))
        cells = [data[i, j] for i, j in product((13, 14), (3, 11))]
        def minimal_det(e):
            endpoints = [(float(r["low"])-e, float(r["high"])+e) for r in cells]
            return min(a*d-b*c for a, b, c, d in product(*endpoints))
        self.assertGreater(minimal_det(5), 290)
        self.assertAlmostEqual(brentq(minimal_det, 5, 10),
                               float(read("bliss_rank")[0]["sup_allowance_points"]), places=6)


class HumanEvidence(unittest.TestCase):
    def test_strict_screen_thresholds_and_signs(self):
        for d, p in (("-.25", ".01"), ("-.26", ".05"), (".25", "0")):
            self.assertEqual(classify(Decimal(d), Decimal(p)), "non_hit")
        for line, index in (("H838", "499"), ("H1437", "511")):
            rows = {r["label"]: r for r in read("human_drugs") if r["line"] == line}
            self.assertEqual(len(rows), 13)
            self.assertEqual(rows["PACLITAXEL"]["row"], index)
            self.assertEqual(rows["TRAMETINIB"]["status"], "sensitizing")
            self.assertEqual(rows["LLY-283"]["status"], "reduced_sensitivity")
            self.assertTrue(all(float(r["difference"]) > 0 and r["status"] == "non_hit"
                                for r in rows.values() if r["group"] == "taxane"))

    def test_unknown_run_groupings_by_exhaustion(self):
        obs = [1, 2, 4, 8]
        for m in range(1, 5):
            scores = [mean(mean(x for x, label in zip(obs, tags) if label == run)
                           for run in range(m)) for tags in product(range(m), repeat=4)
                      if len(set(tags)) == m]
            np.testing.assert_allclose(grouping_limits(obs, m), [min(scores), max(scores)])

    def test_timing_contrast_and_run_ambiguity(self):
        w, a, b, ab = [float(r["mean"]) for r in read("mitotic_summary") if r["endpoint"] == "anaphase"]
        self.assertAlmostEqual(ab+w-a-b, -7.408766146, places=6)
        count, runs = [r for r in read("mitotic_limits") if r["endpoint"] == "anaphase"]
        self.assertLess(float(count["interaction_high"]), 0)
        self.assertLess(float(runs["interaction_low"]), 0)
        self.assertGreater(float(runs["interaction_high"]), 0)

    def test_sensor_envelopes_and_downstream_residual(self):
        rows = {r["arm"]: r for r in read("gef_changes") if r["endpoint"] == "MT_cytoplasm"}
        mat, pac = rows["MATCAP"], rows["paclitaxel"]
        self.assertAlmostEqual(float(mat["min_change"])-float(pac["max_change"]), .1549904)
        self.assertLess(float(pac["max_ratio"]), float(mat["min_ratio"]))
        wt, ko = [float(r["minus_vehicle"]) for r in read("rho_signal") if r["stimulus"] == "Taxol"]
        self.assertTrue(0 < ko < wt)

    def test_midpoint_controls_and_bar_locations(self):
        d = {(r["panel"], r["arm"]): float(r["taxol_IC50_nM"]) for r in read("taxane_interventions")}
        self.assertAlmostEqual(d["6I", "TTL_CENPE"], (1117-1062)*8/204)
        self.assertAlmostEqual(d["6I", "MCAK_CENPE"], (1117-1038.5)*8/204)
        ratios = [r for r in read("taxane_midpoint_interactions") if r["error_nM"] == "0.2"]
        self.assertTrue(all(float(r["low"]) < 1 < float(r["high"]) for r in ratios if r["panel"] == "6I"))
        self.assertGreater(d["3A", "VASH2"]/d["3A", "control"], 3.3)
