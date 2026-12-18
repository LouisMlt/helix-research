"""Independent finite checks. No external files required beyond committed reductions."""
import math
from itertools import product, combinations, combinations_with_replacement
import unittest
import numpy as np
from src.cx011_bound import depth,audit_mask
from src.cx011_data import read
from src.cx011_margin import fiber,values,random_pair
from src.cx011_siblings import stats,envelope
from src.cx011_mixtures import objective,TRAIN
from src.cx011_trial import spectrum,singles,limits


class Verification(unittest.TestCase):
    def test_forests(self):
        for m,n in product(range(1,4),range(7)):
            bins=np.array(list(product(range(m),repeat=n)),int).reshape(-1,n) if n else np.empty((1,0),int)
            mask=bins[:,:,None]==np.arange(m)
            success=(mask.sum(1)>=2).sum(1)
            for g in combinations_with_replacement(range(4),n):
                possible=success[((mask*(8>>np.array(g,dtype=int))[None,:,None]).sum(1)<=8).all(1)]
                self.assertEqual(depth(g,m),(possible.min(),possible.max()) if len(possible) else None)

    def test_margins(self):
        for n in range(10):
            x=[u for u in product(range(n+1),repeat=4) if sum(u)==n]
            self.assertEqual(limits(n),(min(map(singles,x)),max(map(singles,x))))
            for a,b in product(range(n+1),repeat=2):
                v=[u for u in x if sum(u[2:])==a and u[1]+u[3]==b]
                self.assertEqual(set(fiber(((n,a,b),))),set(v))
        g=((3,2,1),(4,2,2))
        u=[]
        for a,b in product(combinations(range(3),1),combinations(range(4),2)):
            y=[0]*4
            for (n,i,_),chosen in zip(g,[a,b]):
                for j in range(n):
                    y[2*(j<i)+(j in chosen)]+=1
            u.append(tuple(y))
        self.assertEqual(set(u),set(fiber(g)))
        self.assertAlmostEqual(random_pair(g),np.mean([values(a)[0] for a in u]))

    def test_joint(self):
        z=[set(map(stats,fiber(((n,a,b),)))) for n,a,b in [(4,2,2),(5,2,3),(7,3,3)]]
        a=np.array([np.sum(v,axis=0) for v in product(*z)])
        b=np.column_stack([a[:,0],a[:,1]/a[:,0],a[:,2]/16])
        np.testing.assert_allclose(envelope(z,16),np.array([b.min(0),b.max(0)]).T)
        w=np.array([0,5,1,1,2,4,0,1,3])
        for h in range(w.sum()+1):
            k=audit_mask(w*0,w,h)
            self.assertLessEqual(w[~k].sum(),h)
            if k.any():
                self.assertTrue(all(w[list(ix)].sum()<w.sum()-h for ix in combinations(range(len(w)),k.sum()-1)))

    def test_three(self):
        p=np.array([[.7,.1,.2],[.1,.6,.3],[.2,.2,.6],[.3,.5,.2],[.4,.4,.2]])
        f=np.array([[0,1],[1,.1],[.5,.9]])
        a=np.c_[np.ones(5),p@f]
        y=p@[.2,.4,.9]
        self.assertEqual(np.linalg.matrix_rank(a),3)
        w=np.linalg.solve(a[:3].T,a[3:].T)
        np.testing.assert_allclose(w.T@y[:3],y[3:])
        y[-1]+=.05
        self.assertEqual(np.linalg.matrix_rank(np.c_[a,y]),4)

    def test_loss(self):
        v=np.array([[1,2,3,0]])
        q=.65
        p,b=spectrum(v,"cell",q)
        s=np.zeros(5)
        for mask in product([0,1],repeat=6):
            i=sum(mask)
            k=singles((mask[0],sum(mask[1:3]),sum(mask[3:])))
            s[k]+=q**i*(1-q)**(6-i)
        np.testing.assert_allclose(p,s)
        self.assertAlmostEqual(b,(1-q)**6)
        np.testing.assert_allclose(spectrum(v,"selective",q)[0],[0,1,0,0,0])

    def test_witness(self):
        z=read("witness")
        a=z[["F","S"]].values/z.M.to_numpy()[:,None]
        # Independent dual in release-normalized coordinates.
        u=a[[0,14,21]]*np.array([-1,1,-1])[:,None]
        mu=np.linalg.solve(np.vstack([u.T,np.ones(3)]),[0,0,1])
        self.assertTrue((mu>0).all())
        d=mu@[1,-1,1]
        self.assertAlmostEqual(.25*math.log2((1+d)/(1-d)),abs(z.middle_log_shift).max())
        y=a*2.**(-2*z.middle_log_shift.to_numpy()[:,None])
        v=np.linalg.lstsq(y,np.ones(22),rcond=None)[0]
        self.assertTrue((v>0).all())
        np.testing.assert_allclose(y@v,1,atol=1e-8)

    def test_hill_gradient(self):
        d=np.random.default_rng(59).uniform(50,150,(4,TRAIN.sum(),14))
        d[2,1,2]=np.nan
        f=objective(d)
        x=np.array([3,.65,1,2,1,.9,.2,1,.25])
        a=np.array([(f(x+dx)[0]-f(x-dx)[0])/2e-6 for dx in np.eye(9)*1e-6])
        np.testing.assert_allclose(f(x)[1],a,rtol=1e-5,atol=1e-5)

    def test_scored(self):
        x=read("sealed_test")
        self.assertTrue(x.inside.all() and len(x)==37 and x.reviews.sum()==25)
        self.assertTrue((x.high-x.low<=.050000001).all())
        a=read("family_scores").query("source=='OCI'").groupby("model").sum(numeric_only=True)
        self.assertEqual(a.loc["depth","miss"],7)
        self.assertEqual(a.loc["by_gen","reviews"],12)
        self.assertEqual(a.loc["pooled","reviews"],31)
        self.assertTrue(read("movie_fates").query("age=='middle' and rule=='primary'").two.eq(17).all())
        s=read("mixture_scores").groupby("model").error.mean()
        self.assertEqual(s.idxmin(),"nearest")
        f=read("mixture_fit")
        self.assertTrue((f.success & (f.near>=4)).all())
        k=read("selective_loss")
        self.assertTrue((k.minimum<=k.observed).all())
        self.assertEqual((k.third>k.third_max).sum(),4)
        self.assertEqual(read("singleton_reads").query(
            "source=='OCI' and method=='by_gen' and width_goal==0").reads.sum(),46)

    def test_scoring_sensitivity(self):
        from src.cx011_sensitivity import excess,maximum
        a=np.array([[0,1,2,7],[1,1,8,2]])
        f=excess(a)
        grid=np.linspace(0,.35,5001)
        self.assertAlmostEqual(maximum(f,.35),max(f(grid)),places=6)
        for q in [.78,.90,1]:
            u,_=spectrum(a,"cell",q)
            self.assertAlmostEqual(f(1-q),u@np.arange(5)-(a==1).sum()/len(a))
        self.assertLess(read("capture_sensitivity").query("tolerance==.05").worst.max(),.037)
        self.assertEqual(read("recovery_score").iloc[0].inadmissible,1)
        self.assertEqual(read("crosswalk").candidate.notna().sum(),3)

    def test_auxiliary(self):
        z=read("auxiliary").query("method=='by_gen'")
        self.assertEqual((z.cells.sum(),z.auxiliary.sum()),(1544,392))
        self.assertEqual((z.reviews.sum(),z.exact_single_reads.sum()),(12,46))
        self.assertTrue(z.multi.between(z.multi_low,z.multi_high).all())
        for _,q in z.groupby("experiment"):
            if len(q)==2:
                p,j=[q[q.arm==arm].iloc[0] for arm in ("PBS","JQ-1")]
                self.assertLess(j.multi_high,p.multi_low)
                self.assertGreater(j.single,p.single)
