# Reproducing the CX-005 evidence

[Scientific report](scientific-report.md) · [Integrity manifest](SHA256SUMS) · [Acquisition ledger](access.tsv)

## Verify a fresh copy

The report, numerical summaries and original graphics are included. Source workbooks, guide files and other third-party inputs stay outside Git. To check the committed evidence with no scientific downloads, run the following in a fresh directory.

```bash
git clone --branch cx005/causal-identification --single-branch https://github.com/LouisMlt/helix-research.git
cd helix-research
git rev-parse HEAD
sha256sum -c reports/cx005/SHA256SUMS
```

## Rebuild the results

The analysis used 64-bit Linux, Python 3.12.14, NumPy 2.3.5, openpyxl 3.1.5, Matplotlib 3.10.8, Bash and curl. The [environment file](../../environment/requirements-cx005.txt) extends the existing scientific environment by recording the workbook reader. The analysis uses no GPU, paid API or external compute service. No packages were installed for this investigation.

For a new environment only, the following commands separate environment preparation from evidence acquisition. Network access is required for installations and for the first retrieval of missing inputs. Check the applicable transfer allowance before starting a new download.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r environment/requirements-cx005.txt
bash scripts/cx005.sh --fetch
sha256sum -c reports/cx005/SHA256SUMS
```

With the environment already available and the nine named cache entries on disk, omit `--fetch`. The default cache is `build/raw/cx005`. A separate cache can be used as follows.

```bash
bash scripts/cx005.sh --input /path/to/cache
sha256sum -c reports/cx005/SHA256SUMS
```

The script first checks every input against its SHA-256. It aborts on an unexpected response, including a changed range or an HTML landing page. It then writes the five measured-data summaries, writes a separate synthetic proof table, runs five tests and draws the figure without synthetic values. Files in `results/cx005` are regenerated in place. The pinned software and local fonts affect byte-level graphics checks. A checksum difference should be investigated even if the image appears similar.

## Input and output map

Each cache file has the exact name in the first column below, without an extension. Exact addresses, byte ranges and digests appear in [access.tsv](access.tsv). The nine successful responses needed for a fresh numerical replay total **17,393,044 body bytes**. The first-pass investigation also examined articles, metadata, figures and supplements. Those additional sources are unnecessary for numerical replay.

| Cache keys | Selection and validation | Output |
|---|---|---|
| `prbook`, `prtail` | H2171 supplemental ZIP ranges. Read the gene labels in Table S1 from the embedded workbook. Check PRMT1 and SMN2 counts. | [Coverage](../../results/cx005/coverage.tsv) |
| `para2`, `para3` | AACR Paralog CSVs. Check both cell-line headers and each single or compound label for whole gene tokens. | [Coverage](../../results/cx005/coverage.tsv) |
| `dulib`, `duc` | GEO annotation and three compressed guide-count tables inside a TAR. Require matching unique IDs, labels and condition headers. No raw sequencing reads. | [Normalization](../../results/cx005/normalization.tsv), [target and control summaries](../../results/cx005/du145.tsv), [candidate guide effects](../../results/cx005/guide_effects.tsv) |
| `ctail`, `c2`, `c6` | Central directory and two ZIP entries from the Nature Communications source data. Check member names, uncompressed lengths and CRCs. Read worksheets `Fig. 2i`, `Fig. 6b` and `Fg. 6f`. | [Means, SDs and experimental units](../../results/cx005/matcap.tsv) |
| None | [Finite countermodels](../../src/cx005_witness.py) evaluated using exact rational arithmetic | [Synthetic illustration only](../../results/cx005/synthetic_countermodels.tsv) |

The per-guide table uses stable order within each label after sorting the deposited identifiers. The columns give differences of normalized log abundances, library half and sensitivity to depth normalization. Source counts remain in the local archive. SD uses the sample denominator $n-1$. The row counts in the coverage audit include controls and composite labels. The plotting code uses the same normalized contrasts as the tables. The [tests](../../tests/test_cx005.py) check alias boundaries, normalization and sample order, candidate/control coverage, MATCAP summaries and units, and the counterexample.

## Scope of replay and resources

The ledger covers public-source access on 13 December 2026. A method of `GET` denotes a complete request. Numeric intervals are inclusive HTTP byte ranges and a leading minus denotes a suffix. The `cached_` prefix identifies six previously acquired Mueller records excluded from new transfers. HTTP 200 by itself does not verify a file type. A zero status or nonzero curl exit can indicate an incomplete request. The digest column identifies the recorded response body where available. Hashes of ranges cover the bytes actually acquired. Dynamic search records and HTML may change. The article-level interpretations and visually estimated bar heights in the report are manually reviewed evidence, separate from the reproducible tables.

Measured new response bodies totaled 41,365,947 bytes including unsuccessful transfers. Response headers and measured request bytes added 68,061 and 13,752 respectively, giving **41,447,760 bytes** against a decimal 50 MB source budget. Git traffic and network protocol overhead were not metered. The ledger totals can be checked with

```bash
awk -F '\t' 'NR>1 && $3 !~ /^cached_/ {b+=$6; h+=$7; q+=$8} END {print b,h,q,b+h+q}' reports/cx005/access.tsv
```

A timed offline extraction, proof, test and graphics replay used 4.05 CPU seconds with a peak child resident set of 125,916 KiB before the final experimental-unit test was added. Cumulative compute is estimated at under three CPU minutes against a 15 CPU minute allowance. A continuous CPU meter was unavailable. The investigation reused the available scientific environment and limited numerical libraries to one thread. The clean archive check is recorded in the [checkpoint](CHECKPOINT.md).
