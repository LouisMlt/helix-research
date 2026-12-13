import unittest
from unittest.mock import patch

from src.audit import audit_summary, check, integrate, read_table


class AuditTests(unittest.TestCase):
    def test_reference_trajectory(self):
        for result, row in zip(integrate(1, 1, 1), read_table("model_baseline"), strict=True):
            for name in result:
                check(result[name], row[name], name)

    def test_reject_incomplete_panel(self):
        with patch("src.audit.read_table", return_value=read_table("expression")[:-1]):
            with self.assertRaisesRegex(ValueError, "Incomplete"):
                audit_summary()

    def test_reject_changed_effect(self):
        rows = read_table("expression")
        rows[-1]["log2FC"] = "0.91"
        with patch("src.audit.read_table", return_value=rows):
            with self.assertRaisesRegex(ValueError, "calculated"):
                audit_summary()
