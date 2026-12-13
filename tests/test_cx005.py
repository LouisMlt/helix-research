import unittest
from fractions import Fraction as F
import csv
from pathlib import Path

import numpy as np
from src.cx005 import ALIASES, OUT, normalize
from src.cx005_witness import effects, response


class Evidence(unittest.TestCase):
    def test_equivalent_on_shared_inputs(self):
        for s,m in [(0,0),(1,0),(1,1)]:
            self.assertEqual(response('A',s,m),response('B',s,m))
        self.assertNotEqual(response('A',0,1),response('B',0,1))
        self.assertEqual(effects('A'),((4,4),(F(-1,5),F(-1,5))))
        self.assertEqual(effects('B'),((0,0),(0,0)))

    def test_guide_matching(self):
        for k in ['STMN2', 'KIAA0895L_AAVS1', 'AAVS1_MATCAP1_R2', 'SCG10', 'STMN2_MATCAP']:
            self.assertIsNotNone(ALIASES.search(k))
        for k in ['SMN2', 'STMN1', 'STMN20', 'MATCAP2', 'KIAA0895']:
            self.assertIsNone(ALIASES.search(k))

    def test_depth_and_permutation(self):
        x = np.array([[1,3,7],[3,7,15],[9,19,39]])
        y,_ = normalize(x)
        np.testing.assert_allclose(y[:,2]-y[:,1],0,atol=1e-13)
        x[0,2] += 5
        a,_ = normalize(x)
        b,_ = normalize(x[:,[0,2,1]])
        np.testing.assert_allclose(a[:,2]-a[:,1],b[:,1]-b[:,2],atol=1e-13)
        self.assertGreater(a[0,2]-a[0,1],0)

    def test_effect_summaries(self):
        def read(name):
            with (OUT / (name+'.tsv')).open() as f:
                return list(csv.DictReader(f, delimiter='\t'))
        rows = read('guide_effects')
        summary = {k['label']: k for k in read('du145')}
        self.assertEqual(len(rows),12)
        for label in ('STMN2','KIAA0895L'):
            matches = [r for r in rows if r['label']==label]
            self.assertEqual([r['library_half'] for r in matches],list('AAABBB'))
            vals = [float(r['drug_vs_vehicle']) for r in matches]
            self.assertAlmostEqual(np.median(vals),float(summary[label]['median_drug_vs_vehicle']))
            self.assertEqual(sum(v<0 for v in vals),int(summary[label]['negative']))
        self.assertEqual(int(summary['non_targeting']['n']),1000)
        self.assertEqual(sum(int(r['either_target']) for r in read('coverage')),0)

    def test_matcap_experimental_units(self):
        with (OUT / 'matcap.tsv').open() as f:
            rows = list(csv.DictReader(f, delimiter='\t'))
        by_panel = {p: [r for r in rows if r['panel'] == p] for p in ('2i', '6b', '6f')}
        self.assertEqual(len(rows), 10)
        for p, unit, sizes in [('2i', 'microtubule', [15]*4),
                               ('6b', 'experiment_percent', [3]*3),
                               ('6f', 'cell', [15, 18, 16])]:
            self.assertEqual({r['unit'] for r in by_panel[p]}, {unit})
            self.assertEqual([int(r['n']) for r in by_panel[p]], sizes)
        # Compare with the report. The U2OS denominator is experiments per group.
        self.assertEqual([r['group'] for r in by_panel['6b']],
                         ['GFP-MATCAPWT', 'GFP-MATCAPΔIDR', 'GFP-MATCAP8A'])
        np.testing.assert_allclose([float(r['mean']) for r in by_panel['6b']],
                                   [23.9, 48, 37.9])
        np.testing.assert_allclose([float(r['sd']) for r in by_panel['6b']],
                                   [3.483, 3.996, 3.119], atol=0.0005)
        self.assertEqual([r['group'] for r in by_panel['2i']],
                         ['CENP-E', 'MATCAPWT', 'MATCAPΔIDR', 'MATCAPE281Q'])
        np.testing.assert_allclose([float(r['mean']) for r in by_panel['2i']],
                                   [0.408, 0.969, 0.471, 2.555], atol=0.0005)
