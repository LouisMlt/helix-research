from decimal import Decimal as D
import unittest

from src.cx004 import classify, extract, SOURCE


class PublishedRule(unittest.TestCase):
    def test_strict_boundaries(self):
        for d, p in [('-0.25', '.001'), ('0.25', '.02'), ('-.9', '.05'), ('-.22', '.04')]:
            self.assertEqual(classify(D(d), D(p)), 'non_hit')
        self.assertEqual(classify(D('-.26'), D('.049')), 'sensitizing')
        self.assertEqual(classify(D('.26'), D('.049')), 'reduced_sensitivity')
        with self.assertRaises(ValueError):
            classify(D('NaN'), D('.001'))

    @unittest.skipUnless(SOURCE.exists(), 'requires the Fu workbook')
    def test_source_rows(self):
        rows = list(extract())
        self.assertEqual(len(rows), 22)
        panel = {(r['background'], r['compound']): r for r in rows if r['role'] != 'check'}
        self.assertEqual(len(panel), 8)
        self.assertEqual([k for k, r in panel.items() if r['published_rule'] != 'non_hit'],
                         [('H838', 'TRILACICLIB')])
        self.assertEqual(panel['H838','PALBOCICLIB']['source_row'], 15)
        self.assertEqual(panel['H1437','PALBOCICLIB']['source_row'], 110)
