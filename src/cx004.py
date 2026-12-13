"""Reproduce the targeted published summaries from Fu et al., S2 and S3."""
import argparse
import csv
from decimal import Decimal
import hashlib
import io
from pathlib import Path
import re
import subprocess
from xml.etree import ElementTree as ET
import zipfile

SOURCE = Path('build/raw/S3.xlsx')
DIGEST = '5b64a0486add36e436898d890473a0c326b91593b5aafddb40ea62da6b1052dc'
OUT = Path('results/cx004')
LABELS = {'primary': ['PALBOCICLIB'],
          'class': ['RIBOCICLIB', 'ABEMACICLIB', 'TRILACICLIB'],
          'check': ['TRAMETINIB', 'BINIMETINIB', 'COBIMETINIB', 'SELUMETINIB',
                    'RAPAMYCIN', 'SIROLIMUS', 'LLY-283']}


def require(test, error):
    if not test:
        raise ValueError(error)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def acquire():
    """Fetch just the workbook and ZIP directory. Reject ignored or altered ranges."""
    if SOURCE.exists():
        require(digest(SOURCE.read_bytes()) == DIGEST, "Existing workbook digest mismatch")
        return
    with open('reports/cx004/access.tsv') as f:
        ledger = {r['key']: r for r in csv.DictReader(f, delimiter='\t')}
    chunks = []
    for key in ('table', 'deposit'):
        src = ledger[key]
        payload = subprocess.check_output(['curl', '-fsS', '--max-time', '90', '--max-filesize',
                                           src['body'], '-r', src['method'], src['url']])
        require(digest(payload) == src['sha256'], f'Range changed for {key}')
        chunks.append(payload)
    with zipfile.ZipFile(io.BytesIO(b''.join(chunks))) as archive:
        data = archive.read('Supplementary Material S3.xlsx')
    require(digest(data) == DIGEST, 'Workbook digest mismatch')
    SOURCE.parent.mkdir(exist_ok=True, parents=True)
    SOURCE.write_bytes(data)


def classify(effect, p):
    require(effect.is_finite() and p.is_finite() and 0 <= p <= 1, "Invalid statistics")
    if p < Decimal('.05') and abs(effect) > Decimal('.25'):
        return 'sensitizing' if effect < 0 else 'reduced_sensitivity'
    return 'non_hit'


def key(label):
    return re.sub('[^0-9a-z]', '', label.lower())


def extract(path=SOURCE):
    require(digest(path.read_bytes()) == DIGEST, 'Check Fu S3 version or run --fetch')
    panels = {}
    with zipfile.ZipFile(path) as book:
        strings = [''.join(t.itertext()) for t in ET.fromstring(book.read('xl/sharedStrings.xml'))]
        for n, line in ((2, 'H838'), (3, 'H1437')):
            xml = ET.fromstring(book.read(f'xl/worksheets/sheet{n}.xml'))
            values = {}
            for row in xml.findall('.//{*}row'):
                i = int(row.get('r'))
                cells = {}
                for c in row.findall('{*}c'):
                    v = c.findtext('{*}v')
                    if v is not None:
                        cells[c.get('r')[0]] = strings[int(v)] if c.get('t') == 's' else v
                if i == 1:
                    require(line in cells['A'], 'Sheet mismatch')
                elif i == 2:
                    require([cells[x] for x in 'ABCDE'] ==
                            ['Group1','Group2','difference','p-adjust','Compound'], 'Header mismatch')
                elif cells:
                    require(set(cells) == set('ABCDE'), 'Incomplete row')
                    require((cells['A'], cells['B']) == (f'NCI{line}-MRTXR', f'NCI{line}-DMSO'),
                            'Comparator mismatch')
                    require(cells['E'] not in values, 'Repeated literal compound')
                    values[cells['E']] = (i, cells)
            require(len(values) == 574 and len(set(map(key, values))) == 572, 'Coverage changed')
            aliases = {'palbociclib','pd0332991','pd332991','ibrance','571190302'}
            require([c for c in values if key(c) in aliases] == ['PALBOCICLIB'], 'Ambiguous alias')
            panels[line] = set(values)
            for role, labels in LABELS.items():
                for label in labels:
                    i, row = values[label]
                    hit = classify(Decimal(row['C']), Decimal(row['D']))
                    if role == 'check' and label != 'SIROLIMUS':
                        expected = 'reduced_sensitivity' if label == 'LLY-283' else 'sensitizing'
                        require(hit == expected, 'Control mismatch for ' + label)
                    yield dict(background=line, role=role, compound=label, group1=row['A'],
                               group2=row['B'], difference=row['C'], p_adjust=row['D'],
                               published_rule=hit, sheet=f'S{n}', source_row=i)
    require(panels['H838'] == panels['H1437'], 'Label sets differ')


def export(rows):
    OUT.mkdir(exist_ok=True, parents=True)
    for name, subset in [('cdk46', [r for r in rows if r['role'] != 'check']),
                         ('orientation', [r for r in rows if r['role'] == 'check'])]:
        with (OUT / f'{name}.tsv').open('w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=subset[0], delimiter='\t', lineterminator='\n')
            writer.writeheader()
            writer.writerows(subset)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true', help='retrieve verified workbook if absent')
    if parser.parse_args().fetch:
        acquire()
    export(list(extract()))
