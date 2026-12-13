"""CX-005: targeted public screen contrasts and published MATCAP source data."""
import argparse
import csv
import gzip
import hashlib
import io
import re
import struct
import subprocess
import tarfile
import zipfile
import zlib
from pathlib import Path

import numpy as np

OUT = Path("results/cx005")
DEFAULT = Path("build/raw/cx005")
KEYS = ('prbook','prtail','para2','para3','dulib','duc','ctail','c2','c6')
GENES = ('STMN2', 'KIAA0895L')
ALIASES = re.compile(r'(^|_)(STMN2|SCG10|SCGN10|MATCAP1|MATCAP|KIAA0895L|TMCP1|MACA1)(_|$)',re.I)


def check(test, note):
    if not test:
        raise ValueError(note)


def sources(folder, fetch):
    with open('reports/cx005/access.tsv') as f:
        ledger = {r['key']: r for r in csv.DictReader(f, delimiter='\t')}
    folder.mkdir(exist_ok=True, parents=True)
    for name in KEYS:
        r = ledger[name]
        path = folder / name
        if not path.exists() and fetch:
            cmd = ['curl','-fsSL','--proto','=https','--proto-redir','=https',
                   '--max-time','90','--max-filesize',r['body']]
            if r['method'] != 'GET':
                cmd += ['--range', r['method']]
            body = subprocess.check_output(cmd + [r['url']])
            check(hashlib.sha256(body).hexdigest() == r['sha256'], f'Changed source {name}')
            path.write_bytes(body)
        check(path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == r['sha256'],
              f'Missing or changed file {name}. See reports/cx005/reproduction.md.')


def write(name, rows):
    with (OUT / (name+'.tsv')).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=rows[0], delimiter='\t', lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow({k: format(x,'.10g') if isinstance(x,float) else x for k,x in row.items()})


def coverage(folder):
    from openpyxl import load_workbook
    archive = io.BytesIO((folder/'prbook').read_bytes()+(folder/'prtail').read_bytes())
    with zipfile.ZipFile(archive) as z:
        data = z.read('Supplementary Tables.xlsx')
    wb = load_workbook(io.BytesIO(data), read_only=True)
    sheet = wb['Table S1 - sgRNA Library']
    epic = [g for g, in sheet.iter_rows(min_row=4, min_col=2, max_col=2, values_only=True)]
    check(epic.count('PRMT1') == 10 and epic.count('SMN2') == 10, 'H2171 label check')
    datasets = [('H2171','EpiC annotation',epic)]
    for name in ('para2','para3'):
        with (folder/name).open() as f:
            rows = csv.reader(f)
            header = next(rows)
            check('LU99' in ','.join(header) and 'SW1573' in ','.join(header), 'Paralog label check')
            labels = [r[0] for r in rows]
        datasets.append(('LU99 and SW1573',name,labels))
    summary = []
    for context,name,labels in datasets:
        hits = [x for x in labels if ALIASES.search(x)]
        check(not hits, 'Unexpected target. Reassess coverage.')
        summary.append(dict(context=context,source=name,records=len(labels),
                            unique_labels=len(set(labels)),either_target=len(hits)))
    write('coverage',summary)


def normalize(counts):
    """Add one count before geometric means. Use one size factor per sample."""
    adjusted = np.asarray(counts, dtype=float) + 1
    check(adjusted.ndim == 2 and adjusted.shape[1] == 3 and
          np.isfinite(adjusted).all() and (adjusted >= 1).all(), 'Bad counts')
    geo = np.exp(np.mean(np.log(adjusted),axis=1))
    scale = np.median(adjusted/geo[:,None],axis=0)
    return np.log2(adjusted/scale), scale


def du145(folder):
    with gzip.open(folder/'dulib','rt') as f:
        mapping = {g:label for g,_,label in csv.reader(f, delimiter='\t')}
    check(len(mapping)==123411, 'Unexpected annotation')
    files = ['GSM6911751_control_count.txt.gz','GSM6911752_DMSO_count.txt.gz',
             'GSM6911753_EPZ015666_count.txt.gz']
    with tarfile.open(folder/'duc') as tar:
        arms = []
        for fn, condition in zip(files, ('control','DMSO','EPZ015666')):
            raw = gzip.decompress(tar.extractfile(fn).read()).decode()
            rows = csv.reader(io.StringIO(raw), delimiter='\t')
            check(next(rows) == ['sgRNA','Gene',condition], 'Condition mismatch')
            sample = {}
            for gid,label,count in rows:
                check(mapping[gid] == label and gid not in sample, 'Guide mapping')
                sample[gid] = int(count)
            check(len(sample)==119461 and (not arms or sample.keys()==arms[0].keys()), 'Coverage')
            arms.append(sample)
    names = sorted(arms[0])
    counts = np.asarray([[s[g] for s in arms] for g in names])
    y, scale = normalize(counts)
    depth = np.log2((counts+1)/counts.sum(axis=0))
    write('normalization',[dict(sample=f.split('_')[0], total_reads=int(t),size_factor=x,
                                rows=len(names)) for f,t,x in zip(files,counts.sum(axis=0),scale)])
    # Column order: day zero, vehicle, drug. Only the drug/vehicle difference is the test.
    effect = y[:,2]-y[:,1]
    baseline = y[:,1]-y[:,0]
    depth_effect = depth[:,2]-depth[:,1]
    summary, details = [], []
    for label in (*GENES, 'RPA3', 'non_targeting'):
        idx = [i for i,n in enumerate(names) if
               (mapping[n].startswith('NonTargetingControlGuideForHuman_') if label=='non_targeting'
                else mapping[n] == label)]
        check(len(idx)==(1000 if label=='non_targeting' else 6), 'Target coverage')
        x = effect[idx]
        summary.append(dict(label=label, n=len(x),negative=int((x<0).sum()),
                            median_drug_vs_vehicle=np.median(x), minimum=x.min(),maximum=x.max(),
                            q25=np.quantile(x,.25),q75=np.quantile(x,.75),
                            median_depth_scaled=np.median(depth_effect[idx]),
                            median_vehicle_vs_start=np.median(baseline[idx]),
                            median_drug_vs_start=np.median((y[:,2]-y[:,0])[idx]),
                            min_vehicle_count=int(counts[idx,1].min()),
                            zero_drug=int((counts[idx,2]==0).sum())))
        if label in GENES:
            for j,i in enumerate(idx):
                half = names[i].split('_')[0][-1]
                details.append(dict(label=label,library_half=half,within_label_order=j+1,
                                    vehicle_vs_start=baseline[i],drug_vs_vehicle=effect[i],
                                    depth_drug_vs_vehicle=depth_effect[i]))
    write('du145',summary)
    write('guide_effects',details)


def member(folder, key, index):
    from openpyxl import load_workbook
    with zipfile.ZipFile(folder/'ctail') as z:
        record = z.infolist()[index]
    raw = (folder/key).read_bytes()
    check(raw[:4]==b'PK\x03\x04', 'No ZIP member header')
    a,b = struct.unpack_from('<HH',raw,26)
    check(raw[30:30+a].decode()==record.filename,'Unexpected ZIP member')
    data = zlib.decompress(raw[30+a+b:],-15)
    check(len(data)==record.file_size and zlib.crc32(data)==record.CRC,'ZIP CRC mismatch')
    return load_workbook(io.BytesIO(data),read_only=True,data_only=True)


def recruitment(folder):
    wb2 = member(folder,'c2',3)
    wb6 = member(folder,'c6',9)
    series = []
    for panel,sh in [('2i',wb2['Fig. 2i']),('6f',wb6['Fg. 6f'])]:
        for col in zip(*sh.values):
            if col[0] in ('VASH1+SVBP','VASH2+SVBP'):
                continue
            vals = [v for v in col[1:] if v is not None]
            series.append((panel,col[0],vals))
    headers, values = list(wb6['Fig. 6b'].values)
    for j in [1,4,7]:
        series.append(('6b',headers[j],values[j:j+3]))
    write('matcap',[dict(panel=p,group=g,unit={'2i':'microtubule','6f':'cell',
                 '6b':'experiment_percent'}[p], n=len(x),mean=np.mean(x),sd=np.std(x,ddof=1),
                 minimum=min(x),maximum=max(x)) for p,g,x in series])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch',action='store_true')
    parser.add_argument('--input',type=Path,default=DEFAULT)
    args = parser.parse_args()
    OUT.mkdir(parents=True,exist_ok=True)
    sources(args.input,args.fetch)
    coverage(args.input)
    du145(args.input)
    recruitment(args.input)
