"""Independent identities and regression checks from public, aggregate results."""
import unittest
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from scipy.optimize import minimize_scalar, linprog

from src.cx007_data import ARMS, drivers, rho, rows, result, MODEL
from src.cx007_pool import free, gap, steady, landmarks, pulse
from src.cx007_stages import rates, early, clock, TIMES
from src.cx007_turnover import intervals, distance, feasible, lag, lag_curve


def values(row):
    return np.array([float(row[k]) for k in ("m", "v", "w")])


class Signals(unittest.TestCase):
    def test_inherited_correction(self):
        x = np.array([.1, 1.9])
        self.assertAlmostEqual(np.mean(1-(1+x)*np.exp(-x)), .2854649222074014)

    def test_space(self):
        self.assertEqual(len(rows(MODEL/"space.tsv")), 8)
        self.assertFalse((MODEL/"measurements.tsv").exists())
        self.assertEqual({r["model"] for r in result("training")}, set(drivers(rho())))
        self.assertTrue(all(int(r["n"]) == 6 and not int(r["boundary"]) for r in result("training")))
        self.assertEqual(len(result("predictions")), 8*len(ARMS))

    def test_reserved_scores_from_arm_means(self):
        measured = {(s["line"], s["arm"]): float(s["mean_log"]) for s in result("observed_arms")}
        obs = np.array([measured[tuple(k.split("_"))] for k in ARMS])
        fits = {s["model"]: s for s in result("training")}
        for rec in result("held_out"):
            k = rec["model"]
            x = drivers(rho())[k]
            b = np.linalg.lstsq(x[:2, None], obs[:2], rcond=None)[0][0]
            self.assertAlmostEqual(float(fits[k]["gain"]), b, places=8)
            self.assertAlmostEqual(float(rec["primary"]), np.linalg.norm((b*x-obs)[2:4])/np.sqrt(2),
                                   places=8)
        self.assertEqual({r["model"] for r in result("held_out") if int(r["close_10"])},
                         {"gate", "switch", "bulk"})

    def test_negative_controls(self):
        leads = {(z["scenario"], z["model"]): int(z["lowest"]) for z in result("stress_summary")}
        self.assertEqual(leads["train_loo", "switch"], 3)
        self.assertEqual(leads["FRET_corners", "gate"], 16)
        p = [s for s in result("myosin") if s["pMLC_comparison"] == "P_D"]
        self.assertEqual(len(p), 3)
        self.assertTrue(all(float(r["min_ratio"]) > 1 for r in p))

    def test_positive_filter_via_linear_program(self):
        z = [r for r in result("traces") if r["primary_window"] == "1"]
        x = np.array([[float(r[k]) for k in ("WT", "KO", "dose1")] for r in z])
        q = linprog(x[:, 1], A_eq=x[:, 0][None, :], b_eq=[1])
        self.assertTrue(q.success)
        self.assertAlmostEqual(q.fun, float(result("filter_bounds")[0]["q"]), places=8)
        mult = float(result("dose_bounds")[0]["alignment"])
        self.assertTrue((x[:, 2]*mult < x[:, 1]).all())
        self.assertGreater(q.fun*2/3, float(result("filter_bounds")[0]["B"]))

    def test_cell_cone_via_slope_constraints(self):
        # Independent parameterization by response levels at each knot.
        from src.cx007_population import basis, extremum
        x = {"WV": np.array([0.]), "KV": np.array([0., .1]),
             "WP": np.array([.3, .6]), "KP": np.array([.1, .2])}
        base = np.array([0., .1, .2, .3, .6])
        d = np.diff(np.eye(5), axis=0)/np.diff(base)[:, None]
        u = np.eye(5)
        coef = np.vstack((-d, np.diff(d, axis=0), u[3]+u[4]-4*u[0], 3*u[0]-u[3]-u[4]))
        sol = linprog((u[1]+u[2])/2, A_ub=coef, b_ub=np.zeros(len(coef)),
                      A_eq=[(u[0]+u[1])/2], b_eq=[1])
        fit = extremum(basis(x, True), {("WT", "P"): np.array([1.5, 2.])}, ["WP"], "KP", 1)
        self.assertAlmostEqual(sol.fun, fit["fold"])
        data = result("population")
        self.assertEqual(len(data), 120)
        self.assertEqual(sum(r["status"] == "infeasible" for r in data), 2)
        self.assertGreater(min(float(r["fold"]) for r in data if r["shape"] == "concave"), 1.217)


class Turnover(unittest.TestCase):
    def test_extremizers_and_random_mixtures(self):
        rng = np.random.default_rng(42)
        for _ in range(100):
            x = rng.random(8)
            p = rng.dirichlet(np.ones(8))
            m, v, w = [p@x**i for i in [1, 2, 4]]
            low, high = intervals(m, v)
            self.assertTrue(low <= w <= high)
            r = (m-v)/(1-m)
            self.assertAlmostEqual(high, 1-(1-m)*(1+r+r*r+r**3))
            self.assertAlmostEqual(low, (v/m)**4*m*m/v)

    def test_box_distances_and_time_zero(self):
        self.assertEqual(intervals(0., 0.), (0, 0))
        self.assertEqual(intervals(1., 1.), (1, 1))
        for r in result("turnover")+result("control_shape"):
            y = values(r)
            e = distance(y)
            self.assertTrue(feasible(y, e+1e-8))
            if e > 0:
                self.assertFalse(feasible(y, e-1e-8))
            direct = minimize_scalar(lambda x: max(abs(y-x**TIMES)), method="bounded",
                                     bounds=(0, 1), options={"xatol": 1e-13})
            self.assertAlmostEqual(direct.fun, distance(y, True), places=6)
            self.assertLessEqual(e, direct.fun+1e-8)

    def test_finite_pool_ode(self):
        for u, s, r in [(2., .9, .1), (10., .1, 0.), (.5, 3., .2)]:
            def ode(t, y):
                return -y+(1-r)*(u-free(u, y[0]))/2
            y = solve_ivp(ode, [0, 4], [s], t_eval=TIMES, rtol=1e-10, atol=1e-12).y[0]/s
            self.assertTrue(feasible(y, 1e-8))

    def test_interpolation_only(self):
        for z in result("turnover"):
            y = values(z)
            if (params := lag(y)) is not None:
                np.testing.assert_allclose(lag_curve(TIMES, *params), y, atol=1e-9)

    def test_stage_kinetics_matrix_exponential(self):
        for r in (.25, 1., 4.):
            for ready in (0., .25, .75):
                q = np.array([[-r, 0.], [r, -1.]])
                for x in (.12, 1., 3.):
                    self.assertAlmostEqual(1-clock(x, r, ready),
                                           sum(expm(q*x)@[1-ready, ready]))

    def test_exact_profiles_against_direct_grid(self):
        y = np.array([values(s) for s in result("turnover") if s["condition"] == "PTX"])
        interval = rates(y, .05, 2)
        k = np.linspace(1., 4., 30001)
        x = TIMES*k[:, None, None]
        f = 1-(1+x)*np.exp(-x)
        lo, hi = np.max((1-y-.05)/f, axis=2), np.minimum(1., np.min((1-y+.05)/f, axis=2))
        good = np.all(lo <= hi, axis=1)
        np.testing.assert_allclose(k[good][[0, -1]], interval, atol=.000101)
        f10 = (1-(1+k[good]/6)*np.exp(-k[good]/6))[:, None]
        ans = early(y, .05, 2, interval, 1/6)
        np.testing.assert_allclose(ans[0], (1-hi[good]*f10).min(axis=0), atol=.00002)
        np.testing.assert_allclose(ans[1], (1-lo[good]*f10).max(axis=0), atol=.00002)

    def test_early_interpretation(self):
        rec = [r for r in result("early_design") if r["minute"] == "10" and r["allowance"] == "0.05"]
        self.assertEqual(len(rec), 3)
        self.assertGreater(min(float(r["separation"]) for r in rec), .023)
        self.assertTrue(all(float(r["separation"]) < 0 for r in result("stage_stress")
                            if r["first_over_second"] == "1" and r["ready"] == "0.5"))

    def test_controls_and_overflow(self):
        for target in ("1B", "1E"):
            x, y = [float(r["rmse"]) for r in result("control_transfer") if r["target"] == target]
            self.assertLess(y, x)
        self.assertEqual(sum(r["central"] == "NA" for r in result("shared_loss")), 3)


class Availability(unittest.TestCase):
    def test_minimum_and_growth_sign(self):
        for p, r, opt in [(.75, .2, 1.), (.1, 0., .3), (2., 1., 2.)]:
            f, u, z, v = landmarks(p, r, opt)
            def g(x):
                return gap(x, steady(x, p, r)[0], opt)
            self.assertAlmostEqual(minimize_scalar(g, method="bounded", bounds=(0., v)).x, u, places=5)
            self.assertLess(g(u), 0)
            self.assertAlmostEqual(g(v), 0)
            self.assertGreater(g(2*v), 0)

    def test_integral_and_recovery(self):
        for r in (0., .2, 1.):
            z = pulse(.75, r)
            self.assertLess(max(abs(v["balance"]) for v in z), 1e-9)
            self.assertAlmostEqual(z[-1]["area_A"]+r*z[-1]["area_C"], 0, places=8)
            if r < 1:
                self.assertLess(next(v["delta_A"] for v in z if v["U"] == 2), 0)
            else:
                self.assertAlmostEqual(z[0]["S"], z[40]["S"])

    def test_signal_ambiguity(self):
        self.assertTrue(all(float(r["allowance_no_upturn"]) < .015 for r in result("upturn")))
        self.assertTrue(all(float(r["min_vehicle_advantage"]) > 1.14 for r in result("genotype")
                            if r["condition"] == "P"))
        self.assertTrue(all(Path(f"results/cx007/{name}.{ext}").stat().st_size > 10000
                            for name in ("signaling", "buffer", "turnover") for ext in ("svg", "png", "pdf")))
