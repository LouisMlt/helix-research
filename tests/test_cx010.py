"""Offline formula, leakage and frozen-result checks."""
import math
import unittest

import numpy as np
import pandas as pd

from src.cx010_data import read
from src.cx010_reader import at, metadata, TEST, STOP
from src.cx010_forecast import TRAIN, ridge
from src.cx010_stress import necessary, match
from src.cx010_profiles import interval
from src.cx010_late import fixed, envelope
from src.cx010_transfer_score import swaps


class Regrowth(unittest.TestCase):
    def test_calendar_and_metadata(self):
        self.assertAlmostEqual(STOP[1830],66+55/60)
        self.assertFalse(set(TEST)&set(TRAIN))
        label="2/1 Int (1) 4K cells / well Dox 75 nM (G11)"
        r=metadata(1830,label)
        self.assertEqual((r["last"],r["seed"],r["number"]),(1,4,2))
        self.assertAlmostEqual(r["short"],.5+.125)
        self.assertEqual(metadata(1830,label.replace("G11","G10").replace("2/1","UT Ctrl"))["ever"],0)

    def test_timing(self):
        t=np.array([0,5,6,7,9,10,12,13,16])
        x=np.array([20,99,66,2,4,99,6,10000,5000])
        self.assertEqual(at(t,x,12),5)
        self.assertEqual(at(t,x,25),5000)
        self.assertTrue(math.isnan(at(t,x,29)))
        x[7:]=0
        self.assertEqual(at(t,x,12),5)

    def test_ridge(self):
        t=pd.DataFrame({"value":[1,2,3],"constant":1})
        v=pd.DataFrame({"value":[2,4],"constant":[99,99]})
        pred=ridge(t,v,np.arange(3),np.ones(3)/3,["value","constant"],1)
        np.testing.assert_allclose(pred,[1,2])

    def test_joint(self):
        matrix=np.array([[1,0],[0,1],[1,1]])
        y=np.array([1,1,3])
        self.assertAlmostEqual(necessary(matrix,y),np.log2(1.5)/4,places=7)
        for i in range(3):
            self.assertLess(necessary(np.delete(matrix,i,0),np.delete(y,i)),1e-7)
        self.assertAlmostEqual(necessary([[2],[4]],[2,16]),.5)

    def test_zero(self):
        self.assertTrue(math.isinf(necessary([[0]],[1])))
        self.assertTrue(math.isinf(necessary([[1],[1]],[0,1])))
        self.assertEqual(necessary([[1,0],[0,1]],[0,1]),0)
        self.assertEqual(necessary([[1,0],[0,1]],[0,0]),0)
        with self.assertRaises(ValueError):
            necessary([[1]],[-2])

    def test_profile(self):
        x=np.array([[20,10],[40,10],[80,10]])
        y=x@np.array([.3,1.4])
        np.testing.assert_allclose(interval(x,y,0),[.3,.3])
        np.testing.assert_allclose(interval(x*4,y/7,0),[.3,.3])
        np.testing.assert_allclose(interval(np.ones((4,2)),np.ones(4),0),[0,1])
        self.assertTrue(np.isnan(interval(x,[5,6,50],.1)).all())
        with self.assertRaises(ValueError):
            interval(x,[0,1,2],0)

    def test_bounds(self):
        self.assertTrue(np.isnan(envelope(1,9)).all())
        self.assertEqual(envelope(1,8),(64,64))
        rng=np.random.default_rng(10)
        for _ in range(100):
            n=rng.uniform(1,70,5)
            r=rng.uniform(.25,8,5)
            x,y,z=np.array([n.sum(),n@r,n@(r*r)])*2**rng.uniform(-.1,.1,3)
            lo,hi=envelope(x,y,.1)
            self.assertTrue(lo<=z<=hi)

    def test_projection(self):
        data=pd.DataFrame({"current":[999,49999,999],"speed":[1/3,1/3,-1/7]})
        a=fixed(data,7)
        np.testing.assert_allclose(a["mixture"],[7/3,7/3,-1])
        self.assertLess(a["limited"][0],7/3)
        self.assertAlmostEqual(a["limited"][1],0)
        self.assertAlmostEqual(a["limited"][2],-1)

    def test_matching(self):
        i,j=match([1.,1.1,2.4],[.88,1.04,3.8])
        self.assertEqual(len(set(j)),2)
        self.assertEqual(len(i),2)
        u=pd.DataFrame(dict(plate=1,block=["A","A","B"],well=["A1","A2","C1"],
                            prediction=[1,3,200],level=[1,1.1,1],observed=[1,3,200],mae=0,low=True))
        a=swaps(u)
        self.assertEqual(len(a),4)
        self.assertTrue((a.swapped==2).all())

    def test_complete_predictions(self):
        for prefix,total in [("",9072),("late_",2892),("transfer_",2304)]:
            p=read(prefix+"forecasts")
            self.assertEqual(len(p),total)
            self.assertTrue((p.lower<=p.prediction).all() and (p.prediction<=p.upper).all())
            self.assertFalse(p.duplicated([k for k in ["plate","well","day","landmark","model"] if k in p]).any())
        s=read("scores")
        np.testing.assert_allclose(s.mae,s.mae_start,atol=2e-8)
        f=read("late_observed").query("focus & day==28")
        self.assertEqual(set(f.col),{5,7,9,11})
        self.assertEqual(len(f),24)
        self.assertEqual(f.doubled.sum(),10)
        self.assertEqual(read("shuffles").shape[0],48)

    def test_aggregate_scores(self):
        g=read("transfer_scores").query("scope=='all' & model=='direct'")
        self.assertEqual(g.n.sum(),384)
        self.assertEqual((g.tp+g.fn).sum(),139)
        e=read("transfer_errors").query("model=='direct'").groupby("plate").mae.mean()
        np.testing.assert_allclose(e,g.sort_values("plate").mae)
        a=read("audit")
        np.testing.assert_allclose(a.common,a.raw)
        b=a.query("run==11 and hour==48")
        self.assertLess(b.loc[b.method=="separate","adjusted"].item(),1)
        self.assertGreater(b.loc[b.method=="together","raw"].item(),1)
