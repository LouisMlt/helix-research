import itertools
import unittest
import numpy as np
from scipy.stats import binom
from src.cx012_forecast import read
from src.cx012_lineage import hill, matrix, tilt, envelope
from src.cx012_study import grouping, delay_upper
from src.cx012_exchange import noise, outputs, blocks
from src.cx012_decision import extrema
from src.cx012_pulse import law


class Inheritance(unittest.TestCase):
    def test_exact_tilt(self):
        for p in [.9,.95]:
            u,c=tilt(p)
            t=np.arange(41)
            ratio=np.exp((t[None,:]-t[:,None])*u+t[:,None]*c)
            np.testing.assert_allclose(matrix(40,p)*ratio,matrix(40,1.),atol=2e-14)
            z=np.linspace(0,200,40001)
            self.assertLessEqual(max(hill(z,50)*np.exp(-c*z)),envelope(50,1,c)+1e-12)

    def test_carry(self):
        self.assertLess(delay_upper(.9,12)[1],.78)
        a=read('carry').query("h==6 and cargo==4 and p==0.9 and T==12")
        self.assertGreater(a.lower.iloc[0],5.62)

    def test_conserved_observations(self):
        for a,b in [(1.,4.),(.5,7.5),(1.,2.)]:
            beta=.25
            c=beta*(a-b)/2
            d=4.
            l=1.02*abs(c)
            def observe(q):
                v=[(s,c+sign*w) for s,w in zip((-a,b),q) for sign in (-1,1)]
                return [sorted(abs(x) for x in t) for t in zip(*[
                    (s,t,beta*s+t) for s,t in v])]+[sum(s*t for s,t in v)]
            for x,y in zip(observe([d,l]),observe([l,d])):
                np.testing.assert_allclose(x,y)
            for u in [.025,.05,.1]:
                def value(q):
                    return sum(np.exp(u*o*s)*(2-np.exp(-.2*(10+o*(beta*s+c+sign*w))))
                               for s,w in zip((-a,b),q) for sign,o in itertools.product([-1,1],repeat=2))
                diff=value([d,l])-value([l,d])
                if u==.05:
                    self.assertAlmostEqual(diff,0.,12)
                else:
                    self.assertGreater(diff*(u-.05),0.)

    def test_multinomial(self):
        p=.915
        n=8
        i,j,l,P,c,d,e=grouping(n,p)
        for k in range(n+1):
            t=i==k
            a=np.bincount(np.r_[j[t],l[t]].astype(int),np.tile(P[t]/2,2))
            np.testing.assert_allclose(a[:2*k+1],binom.pmf(np.arange(len(a)),2*k,p/2),atol=2e-15)
        # enumerate labelled copies independently
        for mode in ('all','rank','cov'):
            Q,R=law(p,n,mode)
            self.assertTrue((R>=-1e-14).all())
            self.assertTrue((Q>=R-1e-14).all())
            if mode=="all":
                v=np.zeros(n+1)
                for x in itertools.product((0,1,2),repeat=6):
                    a,b=x.count(1),x.count(2)
                    v[a]+=(p/2)**(a+b)*(1-p)**x.count(0)*((a>b)+.5*(a==b))
                np.testing.assert_allclose(R[3],v,atol=1.e-14)

    def test_acute_and_family(self):
        a,b=noise(150,.915,h=12,r=.75,limit=.24)[0][:2]
        np.testing.assert_allclose(a[:76].sum(1),b[:76].sum(1),atol=1e-12)
        for A,key in [(a,"small"),(b,"large")]:
            v=outputs(A,60,24,50,12)
            y=read("families").query("placement==@key")
            np.testing.assert_allclose(y["mean"],v,rtol=2.e-10)
            self.assertTrue((y.any_active<=y["mean"]).all())
            self.assertTrue((np.diff(y.any_active)<=0).all())

    def test_unlimited(self):
        n=180
        a,b=noise(n,.915,h=12,r=.75,limit=.24)[0][:2]
        d=read("witness")
        w=d.growth_w.to_numpy()
        v=d.decline_v.to_numpy()
        x=np.arange(n+1)
        u,c=tilt(.915)
        z=np.exp(u*x)
        self.assertTrue(np.all(v>=1))
        self.assertTrue(np.all(a@(z*w)>=1.011*z*w))
        tail=1.9*np.exp(-c*x)*binom.sf(n,2*x,.5)
        self.assertLess(np.max(((b@(z*v))/z+tail)/v),.994)
        self.assertLess(1.9*np.exp(-c*(n+1))*(1+binom.pmf(x,2*n+2,.5)@(v-1)),.512)

    def test_policy_envelope(self):
        a,b=extrema(90,.91)
        for M in noise(90,.91,h=12,r=.75,limit=.24)[0][:3]:
            v=outputs(M,60,24,50,12)
            self.assertTrue(np.all((v>=a-1e-12)&(v<=b+1.e-12)))
        d=read("decision").query("T==12").set_index("p")
        self.assertLess(d.loc[.905,"most"]+d.loc[.905,"tail"],1)
        self.assertLess(d.loc[.91,"least"],1)
        self.assertGreater(d.loc[.91,"most"],1)
        self.assertGreater(d.loc[.915,"least"],1)

    def test_locks(self):
        a=read("score").query("clone=='equal'")
        self.assertTrue((a.wins==4).all() and len(a)==3)
        self.assertFalse(read("detachment").eligible.any())
        self.assertAlmostEqual(read("response").relative.min(),.45541488407)

    def test_gain_change(self):
        a=read('timing').set_index('new_gain')
        np.testing.assert_allclose(a.difference,a.prediction,atol=2e-10)
        self.assertGreater(a.loc[.125,'difference'],0.)
        self.assertLess(a.loc[.5,'difference'],0.)
        self.assertEqual(a.loc[.75,'per_group_80'],181)
