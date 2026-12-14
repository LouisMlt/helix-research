"""Independent aggregate calculations and extremal distributions, no raw files."""
from fractions import Fraction
import unittest

import numpy as np

from src.cx008_data import BLOCKS, read
from src.cx008_inherit import LAWS, risk
from src.cx008_bounds import envelope, fixed
from src.cx008_challenge import tilt


def row(name, **kw):
    return next(r for r in read(name) if all(r[k] == v for k, v in kw.items()))


class Prediction(unittest.TestCase):
    def test_mask_and_sample(self):
        r = read("daughter_inputs")
        self.assertEqual(len(r), 18)
        self.assertEqual(sum(int(a["scored"]) for a in r if a["deaths"] == "masked"), 304)
        self.assertEqual(sum(int(a["scored"]) for a in r), 975)
        self.assertEqual(sum(a["death"] == "masked" for a in read("cancer_inputs")), 2)
        self.assertEqual(read("short_inputs")[-1]["death"], "masked")
        self.assertEqual(len(read("combination_predictions")), 22)
        self.assertEqual(len(read("inheritance_predictions")), 30)

    def test_dna_laws(self):
        r = np.linspace(.1, 2, 200)
        for k in LAWS:
            fit = row("inheritance_fit", model=k)
            p = risk(k, r, [float(fit[name]) for name in ["intercept", "a", "c"]
                            if fit[name] != "NA"])
            self.assertTrue(np.all((0 <= p) & (p <= 1)))
            self.assertLess(float(fit["alt_gap"]), 1.e-8)
        x = np.arange(.05, 1, .05)
        np.testing.assert_allclose(1-risk("disomy", x, [0., 2.]), (1-(1-x)**2)**2)
        np.testing.assert_allclose(risk("absolute2", x, [.1, 2.]),
                                   risk("absolute2", 2-x, [.1, 2.]))

    def test_spindle_prediction(self):
        for k in ("early", "anaphase", "persistent"):
            fit = row("spindle_fit", model=k)
            for arm in ("vin", "vin_Plk4"):
                ps = []
                for a in read("daughter_inputs"):
                    if a["arm"] == arm:
                        u = float(a["persistent"])
                        w = (2*float(a[k])+u)/(2*float(a["mass"])+u)
                        ps.append(w*float(fit["risk_exposed"])+(1-w)*float(fit["risk_other"]))
                self.assertAlmostEqual(np.mean(ps), float(row("inheritance_predictions",
                                                    arm=arm, model=k)["mean"]), places=8)

    def test_direct_calibration(self):
        # Reconstruct the two-threshold fit from the four arm means, no solver.
        data = read("cancer_inputs")[:4]
        q = []
        for a, b in [data[:2], data[2:]]:
            d, m, n = float(a["death"]), float(a["two_up"]), float(b["two_up"])
            q.append(((1-d)*(n-m)/(1-m), float(b["death"])-d))
        theta = sum(x*y for x, y in q)/sum(x*x for x, y in q)
        self.assertAlmostEqual(theta, float(row("select_fit", model="two")["theta"]), 8)
        for k in read("select_fit"):
            self.assertLess(float(k["alt_gap"]), 1e-6)
            self.assertTrue(0 <= float(k["theta"]) <= 1)

    def test_all_primary_scores(self):
        for r in read("combination_scores"):
            k = r["model"]
            err = []
            for block in BLOCKS[1:]:
                p = float(row("combination_predictions", block=block, model=k)["prediction"])
                y = float(row("combination_outcomes", block=block)["observed"])
                err.append(abs(p-y)*100)
            self.assertAlmostEqual(float(r["MAE_pp"]), np.mean(err), places=6)
        for r in read("inheritance_scores"):
            err = []
            for arm in ["vin", "vin_Plk4"]:
                y = float(row("daughter_audit", arm=arm)["mean"])
                p = float(row("inheritance_predictions", arm=arm, model=r["model"])["mean"])
                err.append(abs(p-y)*100)
            self.assertAlmostEqual(float(r["MAE_pp"]), np.mean(err), places=6)

    def test_short(self):
        f = Fraction
        d0 = f(35+26+15, 300)
        k0, k1 = f(12+15+12+5+5, 300), f(25+10+25+40+40+30, 300)
        t = float(row("select_fit", model="two")["theta"])
        p = d0 + (1-d0)*t*(k1-k0)/(1-k0)
        self.assertAlmostEqual(p, float(row("short_predictions", model="two",
                                          input="Cal51_48")["prediction"]), places=8)
        self.assertAlmostEqual(float(read("short_outcome")[0]["mean"]), .5)


class Restrictions(unittest.TestCase):
    def test_random_stable_yields(self):
        rng = np.random.default_rng(108)
        for _ in range(250):
            p, q = rng.dirichlet(np.ones(5), 2)
            g = np.exp(rng.normal(size=5))
            a, b = rng.random((2, 5))
            base = np.average(a, weights=p*g)
            after = np.average(b, weights=q*g)
            u = envelope(p, q, base, after)
            self.assertLessEqual(np.average(a, weights=q*g), u["ceiling"]+1e-10)
            self.assertLessEqual(u["shift"], max(0., max(b-a))+1e-10)

    def test_sharpness(self):
        for r in read("geometry_limits"):
            if r["partition"] != "early":
                continue
            d0, d1, shift = map(float, [r["d0"], r["d1"], r["shift"]])
            p, q = float(r["p0"]), float(r["p1"])
            if q < p:
                p, q = 1-p, 1-q
            g = d0/(1-shift-d0)*(1-p)/p
            a = np.array([1-shift, 0.])
            self.assertAlmostEqual(np.average(a, weights=[p*g, 1-p]), d0)
            self.assertAlmostEqual(np.average(a+shift, weights=[q*g, 1-q]), d1)
        self.assertAlmostEqual(envelope([.3, .7], [.3, .7], .2, .5)["shift"], .3)
        self.assertAlmostEqual(fixed(np.array([.6, .4]), np.array([.2, .8]), .3), .6)

    def test_profile_witnesses(self):
        # Eliminate every nuisance intercept. Check both endpoints directly.
        for r in read("curvature"):
            data = read("cancer_inputs")+read("short_inputs")
            for side in ["min", "max"]:
                a, b, c = [float(r[side+"_jump"+str(i)]) for i in [1, 2, 3]]
                self.assertAlmostEqual(25*(b-a), float(r[side+"_pp"]), places=6)
                eps = float(r["tolerance_pp"])/100
                for i in range(0, 16, 2):
                    if i % 4 == 0 and not int(r["vehicle"]):
                        continue
                    lo, hi = 0., 1-a-b-c
                    for j in (i, i+1):
                        z = data[j]
                        if j < 12:
                            m = [float(z[k]) for k in ("any_k", "two_up", "three_up")]
                        else:
                            m = [float(z["k_any"]), float(z["k_two"]),
                                 [0., 14/300, 22/300, 110/300][j-12]]
                        d = z["death"]
                        if d == "masked":
                            d = (read("combination_outcomes")[j//4]["observed"] if j < 12
                                 else read("short_outcome")[0]["mean"])
                        center = float(d)-np.dot(m, [a, b, c])
                        lo, hi = max(lo, center-eps), min(hi, center+eps)
                    self.assertLessEqual(lo, hi+1e-8)

    def test_redistribution(self):
        for name, f in {"two": [0, 0, 1], "one_loss": [0, .5, .75],
                        "three": [0, 0, 0], "any": [0, 1, 1]}.items():
            f = np.array(f)
            for r in read("discriminator"):
                if r["model"] != name:
                    continue
                a = float(r["load"])
                v = np.array([1-a, a, 0])
                u = np.array([1-a/2, 0, a/2])
                self.assertAlmostEqual((v-u) @ [0, 1, 2], 0.)
                self.assertEqual(np.sign((u-v)@f), np.sign(float(r["contrast_pp"])))
                self.assertAlmostEqual(100*(float(r["double"])-float(r["single"])),
                                       float(r["contrast_pp"]), places=6)

    def test_yield_transformation(self):
        for w in [.2, .5, 1, 3.5]:
            p, q = .17, .75
            a, b = tilt(p, w), tilt(q, w)
            self.assertAlmostEqual((b-a)/(1-a), w/(1+(w-1)*q)*(q-p)/(1-p))

    def test_assignment(self):
        for i, r in enumerate(read("geometry_matching")):
            self.assertEqual(int(r["matchings"]), (24 if i == 2 else 6)**3)
            self.assertGreaterEqual(float(r["min_max"]), float(r["min_mean"]))
            self.assertEqual(float(r["min_mean"]) > 0, i != 2)
