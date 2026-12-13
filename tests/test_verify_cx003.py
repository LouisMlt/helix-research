"""The replay check must fail when an output or figure label changes."""
from pathlib import Path
import tempfile
import unittest

from src.verify_cx003 import REFERENCE, check_images, compare_tables


class ReplayTests(unittest.TestCase):
    def test_reject_changed_response(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = REFERENCE / "step_checks.tsv"
            file = Path(tmp) / source.name
            rows = source.read_text().splitlines()
            fields = rows[1].split("\t")
            fields[rows[0].split("\t").index("analytical_dy_uM")] = "0.5"
            rows[1] = "\t".join(fields)
            file.write_text("\n".join(rows) + "\n")
            with self.assertRaises(AssertionError):
                compare_tables(source, file)

    def test_reject_changed_panel(self):
        with tempfile.TemporaryDirectory() as tmp:
            name = "compensation.svg"
            svg = (REFERENCE / name).read_text()
            (Path(tmp) / name).write_text(svg.replace("Soluble Tyr", "Soluble Detyr"))
            with self.assertRaisesRegex(ValueError, "SVG"):
                check_images(REFERENCE, Path(tmp))
