"""Alias screen of published supplement rows. No peptide coverage inference."""
import io
import re
import xml.etree.ElementTree as ET
import zipfile

import pandas as pd


def screen(raw):
    human = pd.read_csv(raw / "human", sep="\t").set_index("Entry")
    sequence = human.loc["Q68EN5", "Sequence"]
    assert all(sequence[i-1] == "R" for i in (74, 99, 104))
    pattern = re.compile("matcap|Q68EN5|MACA1|tmcp1|kiaa0895l|4931428f04rik", re.I)
    results = []
    with zipfile.ZipFile(raw / "tables.zip") as tables:
        for n in range(3, 7):
            with zipfile.ZipFile(io.BytesIO(tables.read(f"Table_{n}.DOCX"))) as doc:
                root = ET.fromstring(doc.read("word/document.xml"))
            rows = root.findall(".//{*}tr")[1:]
            matches = sum(bool(pattern.search("".join(row.itertext()))) for row in rows)
            results.append((n, len(rows), matches))
    return pd.DataFrame(results, columns=["table", "rows", "alias_matches"])
