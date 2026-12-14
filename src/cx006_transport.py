"""Prespecified compound checks against Fu et al. S2/S3. Reuse the CX-004 source."""
import argparse
import hashlib
from decimal import Decimal
from io import BytesIO
from pathlib import Path
from statistics import median
import subprocess
from zipfile import ZipFile

from openpyxl import load_workbook

from .cx006_data import DEFAULT, check, table

URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC13510389.1/biomolecules-16-01198-s001.zip"
# Same two byte ranges and archive member verified in CX-004 at 183a877.
RANGES = (
    ("23716956-27170183", 3453228, "cc2925634fd5efd8d5466bc880b98c77ad9bb90707d6fe744aebeea6eb6bde05"),
    ("-65536", 65536, "b91108cba0f089d2460268409d01c3dd0d171083061b9bf1bc63a1532b1ff3ea"),
)
DIGEST = "5b64a0486add36e436898d890473a0c326b91593b5aafddb40ea62da6b1052dc"
GROUPS = {
    "taxane": ("PACLITAXEL", "DOCETAXEL", "CABAZITAXEL"),
    "epothilone": ("IXABEPILONE",),
    "vinca": ("VINCRISTINE SULFATE", "VINBLASTINE SULFATE", "VINORELBINE TARTRATE"),
    "kinase": ("ALISERTIB", "BARASERTIB", "DANUSERTIB", "TOZASERTIB"),
    "orientation": ("TRAMETINIB", "LLY-283"),
}


def source(path, fetch):
    if not path.exists() and fetch:
        payload = bytearray()
        for span, n, digest in RANGES:
            data = subprocess.check_output([
                "curl", "-fsSL", "--proto", "=https", "--proto-redir", "=https",
                "--max-time", "90", "--max-filesize", str(n), "-r", span, URL])
            check(len(data) == n and hashlib.sha256(data).hexdigest() == digest, span)
            payload.extend(data)
        with ZipFile(BytesIO(payload)) as archive:
            data = archive.read("Supplementary Material S3.xlsx")
        check(hashlib.sha256(data).hexdigest() == DIGEST, "Member changed")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    check(hashlib.sha256(path.read_bytes()).hexdigest() == DIGEST, "Workbook changed")
    return load_workbook(path, read_only=True, data_only=True)


def classify(d, p):
    check(Decimal(0) <= p <= Decimal(1) and d.is_finite(), "Invalid statistics")
    if p < Decimal(".05") and abs(d) > Decimal(".25"):
        return "sensitizing" if d < 0 else "reduced_sensitivity"
    return "non_hit"


def select(book):
    results, comparisons = [], []
    for line, sheet in (("H838", "Table S2"), ("H1437", "Table S3")):
        it = book[sheet].iter_rows(values_only=True)
        check(line in next(it)[0], sheet)
        check(next(it) == ("Group1", "Group2", "difference", "p-adjust", "Compound"), sheet)
        values = {}
        for i, (a, b, d, p, label) in enumerate(it, 3):
            if label is None:
                continue
            check((a, b) == (f"NCI{line}-MRTXR", f"NCI{line}-DMSO"), "Wrong orientation")
            check(label not in values, "Duplicate label")
            values[label] = i, Decimal(str(d)), Decimal(str(p))
        check(len(values) == 574, "Coverage")
        groups = {}
        for group, labels in GROUPS.items():
            groups[group] = []
            for name in labels:
                row, d, p = values[name]
                groups[group].append(d)
                hit = classify(d, p)
                if group == "orientation":
                    check(hit == ("sensitizing" if name == "TRAMETINIB" else
                                  "reduced_sensitivity"), "Control changed")
                results.append(dict(line=line, sheet=sheet, row=row, group=group, label=name,
                                    difference=d, p_adjust=p, status=hit))
        t, v = groups["taxane"], groups["vinca"]
        comparisons.append(dict(line=line, paclitaxel=t[0], taxane_median=median(t),
                                vinca_median=median(v), taxane_minus_vinca=median(t)-median(v),
                                max_taxane_minus_min_vinca=max(t)-min(v),
                                all_taxanes_lower=int(max(t) < min(v)),
                                negative_taxanes=sum(x < 0 for x in t),
                                negative_vincas=sum(x < 0 for x in v)))
    return results, comparisons


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbook", type=Path)
    parser.add_argument("--input", type=Path, default=DEFAULT)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    wb = source(args.workbook or args.input / "S3.xlsx", args.fetch)
    detail, comparison = select(wb)
    wb.close()
    table("human_drugs", detail)
    table("human_comparison", comparison)
