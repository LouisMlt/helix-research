import csv
from fractions import Fraction
from itertools import product
from math import exp
from pathlib import Path
import unittest

import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm

from src.cx006 import curvature
from src.cx006_model import (N, PROFILES, advance, crossover, equal_intervals, interaction,
                             reverse_effect, segmented_c, uniform_c)
from src.cx006_stress import alternative_flux


def rows(name):
    with (Path("results/cx006") / (name + ".tsv")).open() as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


class TailChemistry(unittest.TestCase):
    def test_mass_and_matrix_solution(self):
        for a, b, t in product((0., .1, 1., 5.), (0., .2, 1., 1.+1e-8), (1e-7, 1., 6.)):
            gen = np.array([[-a, 0, 0], [a, -b, 0], [0, b, 0]])
            for start in ((1., 0., 0.), (.2, .5, .3)):
                y = advance(start, a, b, t)
                self.assertGreaterEqual(y.min(), 0.)
                self.assertAlmostEqual(y.sum(), 1., places=13)
                np.testing.assert_allclose(y, expm(t*gen)@start, atol=1e-8, rtol=0.)
        with self.assertRaises(ValueError):
            advance((1., 0., 0.), 1., -1., 1.)

    def test_history_identity_and_incomplete_priming(self):
        for a, b, t, p in product((.07, 1.), (.01, .07, 2.), (.1, 3., 10.), (.01, .6, 1.)):
            _, d, c = advance((1., 0., 0.), a, b, t)
            cp = advance((1.-p, p, 0.), a, b, t)[2]
            self.assertAlmostEqual(cp-c, p*b/a*d, places=13)

    def test_order_and_equal_rates(self):
        for first, second in product(((1., 1., .3), (2., .1, 1.)),
                                     ((3., 3., .2), (1., 6., 1.), (1., 0., 4.))):
            start = (.3, .7, 0.)
            forward = advance(advance(start, *first), *second)
            backward = advance(advance(start, *second), *first)
            self.assertAlmostEqual(forward[0], backward[0], places=14)
            self.assertAlmostEqual(forward[2]-backward[2],
                                   reverse_effect(first, second, start[0]), places=14)

    def test_mixed_exposure_log_convexity_and_limits(self):
        r = np.array([1., 1.3, 5.])
        for a, b in ((1., 1.), (.1, 10.), (4., .1)):
            y = np.array([sum(advance((1., 0., 0.), a, b, t*k)[1]
                              for t in (.03, 1.2, 4.)) for k in r])
            self.assertEqual(curvature(r, y)["convex"], 0.)
            for t in (.01, .5, 5.):
                c = advance((1., 0., 0.), a, b, t)[2]
                for k, power in ((1., 1), (5., 2)):
                    shifted = advance((1., 0., 0.), 5*a, k*b, t)[2]
                    self.assertLessEqual(shifted, c*5**power+1e-13)
                    self.assertGreaterEqual(shifted+1e-13, c)

    def test_residence_integration(self):
        for rho in (.1, 1., 3.):
            for x in (.0003, .009, .1, 3., 100.):
                num = quad(lambda u: advance((1., 0., 0.), 1., rho, x*u)[2], 0, 1)[0]
                self.assertAlmostEqual(num, uniform_c(x, rho), places=11)
            lam = .7
            integral = quad(lambda t: lam*exp(-lam*t)*advance(
                (1., 0., 0.), 1., rho, t)[2], 0, np.inf)[0]
            self.assertAlmostEqual(integral, rho/(1+lam)/(rho+lam), places=10)


class FiniteWindows(unittest.TestCase):
    def test_exact_survival_envelopes(self):
        for parts in ((15, 5), (1, 3, 5, 11), (10, 10), (1, 1, 1, 1, 16)):
            for i in range(101):
                u = Fraction(i, 100)
                tail = sum(max(0, Fraction(n, 20)-u) for n in parts)
                self.assertLessEqual(tail, 1-u)
                self.assertGreaterEqual(tail, max(0, 1-len(parts)*u))
        for p in PROFILES:
            r = p@N
            for x in (.1, 1., 5., 50., 1000.):
                self.assertGreaterEqual(p@[uniform_c(r*x/n) for n in N],
                                        uniform_c(x)-1e-14)
                self.assertLessEqual(uniform_c(r*x/3), segmented_c(r*x, [.1, .2, .7]))

    def test_sharpness_and_asymptotes(self):
        for p in PROFILES:
            r = p@N-.1
            self.assertLess(p@[uniform_c(r*10000/n) for n in N], uniform_c(10000))
        for rho in (.1, 1., 10.):
            np.testing.assert_allclose(equal_intervals(1e-6, rho)*6/(rho*1e-12),
                                       PROFILES@(1/N**2), rtol=4e-6)
            np.testing.assert_allclose((1-equal_intervals(1e6, rho))*1e6,
                                       (1+1/rho)*(PROFILES@N), rtol=1e-8)
            zero = crossover(rho, 3.8)
            self.assertLess(interaction(zero*.9, rho, 3.8), 0)
            self.assertGreater(interaction(zero*1.1, rho, 3.8), 0)

    def test_passive_capacity_and_fractional_threshold(self):
        for kd, sites in product((.1, 1., 5., 20.), (1., 2., 4.)):
            before, after = [alternative_flux(u, sites, kd) for u in (10., 7.)]
            self.assertLessEqual(before-after, 3.)
            self.assertGreater(before, after)
            self.assertEqual(1-after/before > .3, before*after > kd**2)
            self.assertLessEqual(10.-before, 2*sites)


class Evidence(unittest.TestCase):
    def test_trace_reuse(self):
        shared = [r for r in rows("overlap") if int(r["exact_pairs"])]
        self.assertEqual(len(shared), 1)
        self.assertEqual((shared[0]["first"], shared[0]["second"],
                          shared[0]["exact_pairs"]), ("intact", "C_mat", "24"))

    def test_primary_score_from_published_bins(self):
        data = rows("gap")
        delta = [float(r["primed"])-float(r["intact"]) for r in data]
        d = [float(r["dual_D"]) for r in data]
        score = (sum((a/delta[-1]-b/d[-1])**2 for a, b in zip(delta, d))/5)**.5
        self.assertAlmostEqual(score, .08180153, places=7)
        observed = {(r["comparison"], int(r["bin_s"])): float(r["rmse"])
                    for r in rows("scores")}
        self.assertAlmostEqual(score, observed["gap_from_D", 100], places=7)
        self.assertGreater(observed["gap_from_D", 5], observed["gap_linear", 5])

    def test_lattice_discrepancy(self):
        vals = {(r["version"], r["constraint"]): float(r["required_factor"])
                for r in rows("lattice_checks")}
        self.assertAlmostEqual(vals["workbook", "linear"], 1.43156, places=5)
        self.assertAlmostEqual(vals["workbook", "convex"], 1.00871, places=5)
        self.assertEqual(vals["article", "convex"], 1.)
