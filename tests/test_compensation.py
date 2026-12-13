"""CX-003 tests use only the analytic branches and new challenges."""
import unittest

import numpy as np

from src.compensation import (BASE, C, D0, F0, GY, K_SEPARATE, LIMIT, P_RATE,
                              T, X_ZERO, Y0, compensate, counterexample, equilibrium, gamma,
                              onset, verify_ode)
from src.cx003 import crossing, step_check


class Compensation(unittest.TestCase):
    def test_return_to_reference(self):
        for name in LIMIT:
            s = compensate(name, 1)
            np.testing.assert_allclose(s.pools, BASE.pools, atol=1e-12, rtol=0)
            np.testing.assert_allclose([s.a, s.uY, s.uD, s.v], 1, atol=1e-12, rtol=0)

    def test_boundaries(self):
        for name, end in LIMIT.items():
            with self.assertRaises(ValueError):
                compensate(name, 0)
            if np.isfinite(end):
                for k in [end, end+.001]:
                    with self.assertRaises(ValueError):
                        compensate(name, k)
                left = compensate(name, end*(1-1e-6))
                self.assertGreater(min(*left.pools, left.uY, left.uD), 0)
                if name == 'split':
                    self.assertLess(left.uY, .00001)
                else:
                    self.assertGreater(max(left.a, left.v), 1e4)
        with self.assertRaises(ValueError):
            compensate("enzyme", 2)

    def test_distinct_routes(self):
        for k in (1.1, 1.2, 2, 3.4):
            j, s, u = (compensate(name, k) for name in ('joint', 'split', 'disassembly'))
            for z in (j, s, u):
                self.assertAlmostEqual(z.observables()['f'], F0, places=12)
                np.testing.assert_allclose(z.rhs(0, z.pools), 0., atol=1e-11)
            np.testing.assert_allclose(j.pools, s.pools, atol=1e-12)
            self.assertGreater(j.J/BASE.J, k*Y0/j.pools[0])
            self.assertAlmostEqual(s.J, BASE.J)
            self.assertTrue(s.uY < 1 < k < s.uD)
            self.assertLess(u.observables()['P_uM'], BASE.observables()['P_uM'])
            self.assertLess(u.observables()['b'], BASE.observables()['b'])
        e = compensate('enzyme', 1.2)
        self.assertTrue(e.v > e.k and e.d < D0)
        self.assertAlmostEqual(e.J, BASE.J)

    def test_sign_threshold_and_secants(self):
        self.assertLess(gamma(BASE), 1.)
        w = C['Vm2']*C['Km2']/(C['Km2']+D0)**2
        self.assertGreater((P_RATE+w)*(C['Km2']+D0)-2*GY, 0)
        self.assertTrue(1 < K_SEPARATE < LIMIT['joint'] < LIMIT['split'])
        s = compensate("joint", K_SEPARATE)
        self.assertAlmostEqual(gamma(s, equilibrium(s, 0)), 1., places=12)
        self.assertAlmostEqual(s.observables()['b'], (X_ZERO-s.X)/T, places=12)
        self.assertAlmostEqual(equilibrium(s, 0)[0], s.pools[0], places=12)
        for route, sign in (('joint', 1), ('split', -1)):
            for k in (K_SEPARATE, 2., 3.4):
                s = compensate(route, k)
                last = gamma(s)
                for remaining in (.999, .8, .1, .001):
                    end = equilibrium(s, k*remaining)
                    self.assertTrue(gamma(s, end) < last)
                    self.assertGreater(sign*(end[0]-s.pools[0]), 0)
                    last = gamma(s, end)
                    Y = s.initial_response()[0]*(C['mc2']+s.X)/(C['mc2']+end[3])
                    dq = C["k1"]*k*(remaining*end[3]-s.X)
                    self.assertAlmostEqual((s.a*P_RATE+Y)*(end[0]-s.pools[0]),
                                           (1-last)*dq, places=10)
        low = compensate("joint", 1.2)
        self.assertTrue(equilibrium(low, .96)[0] > low.pools[0] > equilibrium(low, .12)[0])

    def test_ode_and_onset(self):
        for name in ('split', 'joint'):
            s = compensate(name, 2.)
            self.assertLess(verify_ode(s)['final_error_uM'], 1e-8)
            self.assertLess(step_check(s, .2)['error_uM'], 1e-8)
            for step in (-.2, .1):
                obs, dev = onset(s, [.001, .01], step)
                np.testing.assert_allclose(obs[:, 0], s.initial_response(), rtol=.0002)
                self.assertLess(dev[0, 0]*step, 0)
        event = crossing()
        self.assertTrue(0 < event['split_peak_s'] < event['split_crossing_s'] < 20)

    def test_counterexample(self):
        rows = [counterexample(k) for k in (1., 2.)]
        self.assertLess(rows[0]['b'], rows[1]['b'])
        for r in rows:
            x, d, y, k, u = (r[key] for key in ['X_uM', 'd_uM', 'y_uM', 'k', 'u'])
            self.assertAlmostEqual(2*x+d+y, 4.5)
            self.assertAlmostEqual(y-u*x/(1+x), .4*k*x)
            self.assertAlmostEqual(4*u*x/(1+x)-d, d/(2.4+d))
            self.assertAlmostEqual(d/(2.4+d), .4*k*x)

    def test_amplitude_boundary(self):
        from src.cx003 import sign_boundary
        rows = list(sign_boundary())
        self.assertEqual((rows[0]['reduction'], rows[-1]['reduction']), (0., 1.))
        for row in rows:
            s = compensate('joint', row['k'])
            final = equilibrium(s, row['k_final'])
            self.assertAlmostEqual(gamma(s, final), 1., places=10)
            self.assertAlmostEqual(s.pools[0], final[0], places=10)
            split = compensate('split', row['k'])
            if row['reduction'] > 0.:
                self.assertLess(equilibrium(split, row['k_final'])[0], split.pools[0])

    def test_exchange_order_and_recovery(self):
        from src.plateau import infer_exchange, plateau
        half = C['mc2'], C['mc1'], C['Km2']
        for k, rho in [(1.2, .1), (2., .8)]:
            j, s = (compensate(name, k) for name in ('joint', 'split'))
            yj, ys = (equilibrium(st, k*rho)[0] for st in (j, s))
            self.assertLess(ys, yj)
            self.assertEqual(yj > j.pools[0], k == 2.)
            for st, after in ((j, yj), (s, ys)):
                got = infer_exchange(st.pools, half, rho, after)
                eta = sum(st.pools[:2])/got
                _, slope = plateau(st.pools, half, rho, eta, with_slope=True)
                def value(t):
                    return plateau(st.pools, half, rho, t)
                diff = (value(eta+1e-5) - value(eta-1e-5))/2e-5
                self.assertLess(slope, 0)
                self.assertAlmostEqual(slope, diff, places=8)
                self.assertAlmostEqual(got, st.J/st.observables()['q_uM_min'], places=10)
        # Different shapes and concentrations, independent of the CDTP calibration.
        pools, half = (.9, 1.6, 1., 1.), (1., 1., 2.4)
        low, middle, high = (plateau(pools, half, .75, t) for t in (.9, .4, 0.))
        self.assertLess(low, middle)
        self.assertLess(middle, high)
        self.assertAlmostEqual(infer_exchange(pools, half, .75, middle), 2.5/.4, places=10)
        for endpoint in (low, high):
            with self.assertRaises(ValueError):
                infer_exchange(pools, half, .75, endpoint)
        for rho in [0., 1., 1.5]:
            with self.assertRaises(ValueError):
                plateau(pools, half, rho, .4)

    def test_paired_interval(self):
        from src.paired_bounds import paired_examples, paired_K, saturation
        same, exit_pair, joint = list(paired_examples())
        self.assertEqual((same['lower_K'], same['upper_K']), (1., 1.))
        # R007 central arithmetic is used as a rounded cross-check only.
        self.assertAlmostEqual(exit_pair['lower_K'], 1.9931149688, places=7)
        self.assertAlmostEqual(exit_pair['upper_K'], 2.1045235371, places=7)
        for row in (exit_pair, joint):
            self.assertAlmostEqual(row['reconstructed_K'], 2., places=11)
            c, g = row['C0_uM'], row['a_fold']
            m0, m1 = row["M0_uM"], row["M1_uM"]
            for m, ci in [(m0, c), (m1, c/g)]:
                sigma = saturation(m, ci)
                self.assertAlmostEqual(m, ci*sigma+C['Km2']*sigma/(1-sigma), places=11)
            pair = [paired_K(m0, m1, row['X0_over_X1'], x, g)
                    for x in (1e-10, c, 1e10)]
            self.assertAlmostEqual(min(pair), row['lower_K'], places=7)
            self.assertAlmostEqual(max(pair), row['upper_K'], places=7)
            self.assertTrue(row['lower_K'] < pair[1] < row['upper_K'])
        self.assertAlmostEqual(joint['upper_K'], joint['a_fold'], places=12)
        # Incorrectly imposing unchanged assembly on restored pools forces K=1.
        self.assertEqual(paired_K(m0, m1, 1, c), 1.)
