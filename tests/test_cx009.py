"""Independent mathematical and denominator checks, no remote access required."""
import unittest
from itertools import product
import numpy as np
import pandas as pd
from scipy.optimize import linprog
from src.cx009_data import read, OUT, sources
from src.cx009_tree import count
from src.cx009_early import census
from src.cx009_late import limits, decreasing
from src.cx009_lscore import repair
from src.cx009_family import split, crossings, hist, survival, coupling, SUP
from src.cx009_ltest import rps
from src.cx009_shelter import lower, access, minimum_exposed
from src.cx009_memory import dominance, adverse


def data(k):
    return pd.read_csv(OUT/(k+".tsv"),sep="\t")


class Constraints(unittest.TestCase):
    def test_shelter_with_attrition_lp(self):
        # LP variables z = share before shielding, h retained, w exposed contribution.
        for x, r in product([.05,.2,.3,.9],[.1,.3,.85,1.]):
            res = linprog([0,1,0], A_ub=[[-1,1,0],[x,0,1]], b_ub=[0,x],
                          A_eq=[[0,1,1]],b_eq=[r],bounds=(0,1),method="highs")
            self.assertTrue(res.success)
            self.assertAlmostEqual(lower(x,r),res.fun/r)
            self.assertGreaterEqual(lower(x,r)+1e-12,1-x/r)
            if r>x and r<1:
                self.assertAlmostEqual(minimum_exposed(r,lower(x,r)), x)
        with self.assertRaises(ValueError):
            lower(1,.4)

    def test_exposure_bounds(self):
        for x,m in product([.1,.6],[.05,.35,.8]):
            # Independent finite-grid extremization. Both extremizers on grid.
            u = np.linspace(0,1,21)
            for sgn in [-1,1]:
                r = linprog(sgn*x**u,A_eq=[np.ones(21),u],b_eq=[1,m]).fun*sgn
                self.assertAlmostEqual(r,x**m if sgn>0 else 1-m*(1-x))
                low,high = access(x,r)
                self.assertTrue(low-1e-12<=m<=high+1e-12)

    def test_reproductive_order_and_allowance(self):
        for d,f,g in product([.8,2.4],[.3,.55],[.45,.7]):
            lo,hi = sorted(dominance(d,f,g))
            for a,b in [(0,1),(.2,3),(1,0)]:
                q = d*(a*f+b*(1-f))/(a*g+b*(1-g))
                self.assertTrue(lo-1e-10<=q<=hi+1e-10)
            corner = min(min(dominance(d*2**i,f+j,g+k))
                         for i,j,k in product([-.1,.1],[-.05,.05],[-.05,.05]))
            self.assertAlmostEqual(adverse(d,f,g),corner)

    def test_moment_support(self):
        for u,w in [(np.array([.5,2]),[.8,.2]),(np.array([.1,1,3]),[.3,.4,.3])]:
            n = [np.dot(w,u**j) for j in range(4)]
            lo,hi = limits(*n[:3],4)
            self.assertTrue(lo <= n[3] <= hi)
            x,y = n[1:3]
            for a,b,z in [(0,y/x,lo),((4*x-y)/(4-x),4,hi)]:
                p = (x-a)/(b-a)
                self.assertAlmostEqual(y,(1-p)*a*a+p*b*b)
                self.assertAlmostEqual(z,(1-p)*a**3+p*b**3)
            if len(u)==2:
                self.assertAlmostEqual(decreasing(n[:3],.5),n[3])
        self.assertEqual(limits(1,4,16,4),(64.,64.))
        self.assertIsNone(limits(1,2,3,4))
        self.assertIsNone(limits(1,2,9,4))

    def test_chord_distance_lp(self):
        for y in np.random.default_rng(42).normal(size=(16,5)):
            # Discrete second differences nonnegative. Last variable is repair size.
            eye = np.eye(len(y))
            a = np.vstack([np.c_[eye,-np.ones(5)],np.c_[-eye,-np.ones(5)],
                           np.c_[-np.diff(eye,n=2,axis=0),np.zeros(3)]])
            z = linprog([0]*5+[1],A_ub=a,b_ub=np.r_[y,-y,np.zeros(3)],bounds=(None,None))
            self.assertTrue(z.success)
            self.assertAlmostEqual(repair(y),z.fun)
        self.assertAlmostEqual(repair([1,4,1]),1.5)

    def test_weighted_variance(self):
        x,y = np.array([4.,9.,8.]), np.array([1.,8.,19.])
        self.assertAlmostEqual(np.sum(y*y/x)-sum(y)**2/sum(x),
                               np.dot(x,(y/x-np.average(y/x,weights=x))**2))


class Families(unittest.TestCase):
    def test_two_methods_and_terminal_censor(self):
        tree = {1:(1,None,20),2:(50,50,None),3:(60,None,100),
                6:(192,None,192),7:(155,170,None)}
        self.assertEqual([count(tree,h)["n"] for h in [5,20,50,100,170,180]],[1,2,1,2,1,1])
        self.assertEqual(count(tree,180)["x"],0)
        self.assertEqual(count(tree,180)["y"],1)

    def test_no_late_information(self):
        sheet = [[None]*16 for _ in range(18)]
        sheet[9][1:4] = [1,None,30]
        sheet[5][4:7] = [45,None,140]
        sheet[13][4:7] = [165,165,None]
        self.assertEqual(census(sheet,9),{2:(1,1),3:(1,0)})
        sheet[5][4:7] = [45,97,None]
        sheet[13][4:7] = [192,None,192]
        self.assertEqual(census(sheet,9),{2:(1,1),3:(1,0)})

    def test_couplings_and_pgf(self):
        g = pd.DataFrame(dict(n=[0,1,0,2,4],dt=[0,0,18,19,21],x=[-1,-1,0,2,1],y=[-1,-1,0,0,3]))
        h,l,u = split(g)
        self.assertAlmostEqual(h@SUP,g.n.mean())
        self.assertAlmostEqual(l,coupling(g,True)[0])
        self.assertAlmostEqual(u,coupling(g)[0])
        daughters = np.array([0,0,2,0,1,3])
        for p in [0,.2,1.]:
            z = np.mean((1-p)**daughters)
            self.assertAlmostEqual(1-survival(h,p),(1+(1-p)+3*z*z)/5)
            self.assertLessEqual(survival(coupling(g),p),survival(h,p)+1e-10)
        self.assertAlmostEqual(rps(hist([0]),[3]),3.)
        self.assertEqual(crossings(hist([0,2,2]),hist([1])),"0.50000000")

    def test_ledger_and_groups(self):
        self.assertEqual(len(dict(sources())),145)
        for k,n in [("family_training",1149),("family_test",575)]:
            v = data(k)
            self.assertEqual(v.valid.sum(),n)
            self.assertTrue((v.errors=="none").all())
        self.assertEqual(len(read("early_predictions")),650)
        self.assertEqual(data("early_observed").lost.sum(),158)
        self.assertEqual(len(data("wash_predictions")),600)
        self.assertEqual(len(data("late_predictions")),204)
        self.assertEqual(len(data("w3_predictions")),4)

    def test_mean_preservation(self):
        v = data("family_predictions")
        w = v[~v.model.isin(["root","blind"])]
        self.assertTrue((w.groupby(["frame","arm","train"])["mean"].std() < 1e-8).all())
        for k in ["paired","split","opposite","matched"]:
            u = v[v.model==k]
            self.assertTrue(((u.lower<=u.zero+1e-10)&(u.upper>=u.zero-1e-10)).all())

    def test_pair_units_and_missing(self):
        v = data("pair_observed")
        self.assertEqual(v.pair.nunique(),32)
        self.assertTrue((v.groupby("hour").obs.count()==95).all())
        for r in v[v.obs.isna()].itertuples():
            self.assertEqual((r.run,r.plate,r.well,r.pair),(9,2,"D1","Lap100_Gem30"))
        x = data("shelter_test").query("hour==96 and agent!='Dox20' and dose>=17")
        self.assertEqual(len(x),11)
        self.assertTrue((x.gap>.1).all())
        self.assertEqual((x.stress>.1).sum(),10)
        y = data("memory").query("hour==96 and agent!='Dox20' and dose>=17")
        self.assertTrue((y.simultaneous>1).all())
        self.assertEqual((y.adverse>1).sum(),10)
        z = y[y.agent.eq("Palbo50") & y.dose.eq(30)]
        np.testing.assert_allclose(z.low,[2.9466,2.5721,3.4160],atol=.001)


if __name__ == "__main__":
    unittest.main()
