# Reproducing the molecular and drug-response analyses

[Scientific report](scientific-report.md) · [Study design](protocol.md) · [Derivations](derivations.md) · [Constraints](constraints.tsv) · [Source access](access.tsv) · [Cache provenance](reuse.tsv) · [Checkpoint](CHECKPOINT.md)

## 1. Inspect the preserved evidence

```bash
git clone --branch cx006/mechanistic-causality --single-branch https://github.com/LouisMlt/helix-research.git
cd helix-research
git rev-parse HEAD
sha256sum -c reports/cx006/SHA256SUMS
```

The manifest covers the scientific report, frozen tests, mathematical demonstrations, ledgers, program files, dependencies, tests, result tables, original figures, LaTeX source and both compiled notes. The moving checkpoint and the manifest itself are excluded. The [frozen protocol](https://github.com/LouisMlt/helix-research/commit/fa2643734b0f3db20da7a883f5f7a68ab807b9f9) predates the numerical product comparisons. Exposure-order consequences are part of the planned analysis. The reset-time theorem, numerical crossing illustration and extra influence analyses are exploratory extensions.

## 2. Run the study

Use Python 3.12.14 with [the pinned dependencies](../../environment/requirements-cx006.txt), Bash and curl. NumPy 2.3.5 and SciPy 1.17.0 support vector summaries, matrix exponentials, quadrature and bracketed roots. The BSD-licensed numerical libraries provide independent checks on the closed forms. MIT-licensed openpyxl 3.1.5 reads the workbook structure without guessing columns from plots. Pillow 13.0.0 (HPND license) decodes published images for fixed-coordinate and color checks. Matplotlib 3.10.8 supplies reproducible vector graphics under its open source license. Python's standard library handles ZIP records, integrity checks, exact rational test cases and the test runner. The existing base environment also records pandas for earlier Helix studies. No installation was necessary here. On a new machine lacking these dependencies, environment setup is separate from the scientific transfers.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r environment/requirements-cx006.txt
```

With the environment ready, the following commands retrieve only the verified scientific ranges missing from `build/raw/cx006`, recalculate the tables, run the targeted tests and regenerate all six figures.

```bash
bash scripts/cx006.sh --fetch
sha256sum -c reports/cx006/SHA256SUMS
```

For offline replay use `bash scripts/cx006.sh` with the populated default cache, or `bash scripts/cx006.sh --input DIRECTORY` with a separate cache containing all 26 files below. The processing code aborts if a file is absent or its SHA-256 changes. A range is a byte interval in the published ZIP. If a server ignores a range, redirects to a landing page or updates an archive, the file-size guard or digest check should fail. Do not silently substitute a new version. Run the checks and the optional PDF build separately as follows.

```bash
python3 -m unittest discover -s tests -p 'test_cx006*.py' -v
python3 -m unittest discover -s tests -v
bash scripts/cx006-note.sh
sha256sum -c reports/cx006/SHA256SUMS
```

The targeted tests can run against the committed summaries without source files. The optional document build compiles both notes with two passes each of pdfLaTeX (pdfTeX 1.40.26, TeX Live 2025/dev, Debian), a fixed source date and the committed figure PDFs. It does not retrieve external data. Differences in fonts, libraries and TeX distributions can affect byte-level comparisons. Inspect mismatches before interpreting a changed checksum as a change of scientific result.

## 3. Inputs and evidence chain

[Yue et al., The EMBO Journal (2026)](https://doi.org/10.1038/s44318-026-00772-6) release source data for each main figure. The [BioStudies record](https://www.ebi.ac.uk/biostudies/studies/S-SCDT-10_1038-S44318-026-00772-6) also lists the workbooks. Cache names are the keys in [access.tsv](access.tsv). The [reader](../../src/cx006_data.py) uses the central directory of each ZIP and validates the member identity, uncompressed length and CRC after checking the response digest. The following entries total 461,375 response-body bytes.

| Keys | Content and purpose |
|---|---|
| `tail2`, `tail3`, `tail4`, `tail5`, `tail6` | Five ZIP suffixes. The Fig. 5B and 6C workbooks fit inside two suffixes. |
| `2D`, `2I` | Single-Fab time series. Center each trace at its first frame. |
| `3D` | Dual-Fab reference curves, separate worksheet per label. |
| `4C`, `4E`, `4H` | Substrate-specific landing and binding, then held-out ΔC2 trajectories. |
| `5D`, `5F` | Conformation-specific binding. The last interval includes the adjacent Fig. 5H workbook. |

Read the panel labels before comparing trajectories. The 5 s grid contains 121 frames. The first is a baseline. Each 100 s bin contains 20 subsequent observations. All nonempty tracks are complete. No blank data columns are imputed. No track identifiers are published as experiment labels. SD in endpoint tables is across microtubules. The overlap check matches all 121 frame values after centering, using a maximum absolute difference below $10^{-8}$ or a separate rounding tolerance of 0.0011. It does not establish independence when no match is found.

- [Primary analysis](../../src/cx006.py) writes binned values, normalized predictions and residuals, score tolerances, repeated-series checks and the conformation comparison.
- [Chemistry](../../src/cx006_model.py) implements the exact propagator and a stable small-exposure series. [Diagnostics](../../src/cx006_stress.py) independently compare it with a matrix exponential and integration. The additional analyses include a nonlinear pool balance and changes in gain, interval timing and event weights.
- [Figures](../../src/cx006_figure.py) use the measured summaries separately from the explicitly synthetic interaction. Tables prefixed `synthetic_` are dimensionless model scenarios. `exposure_bounds.tsv` and `bar_sensitivity.tsv` are conditional results from visual weights. Read the film weights as hypothetical inputs, never as reconstructed biological records.
- [Tests](../../tests/test_cx006.py) check nonnegativity, mass, degenerate rates, partial precleavage, regime reversal, shape constraints, integration, exact age bounds, sharpness, asymptotic behavior, passive sequestration and empirical summaries. There is no likelihood fit or stochastic simulation.

### Drug response and independent molecular interventions

[Design and screen rules](phenotype-protocol.md) · [Bliss protocol](mixture-protocol.md) · [Molecular follow-up](bridge-protocol.md) · [Evidence ledger](phenotype-constraints.tsv) · [Further access records](additional-access.tsv)

The [extension protocol](https://github.com/LouisMlt/helix-research/commit/9aff27ec268489fd0488052600a8fdfc5c5a229d) preceded the human compound comparisons. The mouse directions and human screen design were known. The matrix and intervention rules preceded color matching and quantitative analysis of the new source worksheets, respectively. Timing requirements, the ordered injury model and its dose prediction followed the initial contrasts. None of the follow-up models was tuned on an independent survival dataset. All magnitude checks on data used for model development are exploratory.

The 13 **additional** files needed for offline use are listed below. All downloads go into the selected cache, outside version control. The original access ledger supplies the Fig. 4 source. The further ledger supplies the other five images and six biochemical records. For the last file use the verified workbook derived from the CX-004 ranges. A fresh complete run retrieves 5,415,247 bytes of scientific response bodies including the 461,375 above, before headers and any redirects.

| Cache names | Provenance and purpose |
|---|---|
| `mufig`, `kp2.jpg`, `kp5.jpg` | Mueller et al. Figs. 4, 2 and 5. [Anchor coordinates](plot-readings.tsv) are manual readings. Verify the markers against the original images. [Anchor code](../../src/cx006_anchors.py) checks marks and calibrates the panels. The [heatmap code](../../src/cx006_mixture.py) matches patch colors to the printed key. |
| `ttl6.jpg`, `ttl7.jpg`, `hv3.jpg` | Lopes et al. Figs. 6 and 7 and Wang et al. Fig. 3. [Bar definitions](bridge-readings.tsv) include directly printed midpoints. [Timing and midpoint code](../../src/cx006_budget.py) verifies bar fill below the chosen mean where applicable. |
| `kat`, `ka13` | Girão et al. workbook archive suffix and interval. The [reader](../../src/cx006_bridge.py) verifies member identity, position, expanded length and CRC. |
| `g16`, `g18`, `g19`, `g22` | Meiring et al. Fig. 1, 3, 4 and Extended Data 4 workbooks. Use source experiment means where provided. Keep pooled summaries separate. |
| `S3.xlsx` | Fu et al., Supplementary Material S3.xlsx. The [reader](../../src/cx006_transport.py) verifies the two ZIP ranges and workbook digest against the [prior ledger](https://github.com/LouisMlt/helix-research/blob/183a877ee9e735eaa38b896878430d100121f55a/reports/cx004/access.tsv). It checks both sheet headers, all 574 labeled differences in each, and two directional controls. Only the prespecified comparisons are emitted. |

To replay just the ordered response analysis from committed summaries, run `python3 -m src.cx006_axis`. The [solver](../../src/cx006_axis.py) enumerates two-, three- and four-condition orders and returns an explicit synthetic example. [Independent tests](../../tests/test_cx006_response.py) check each threshold with separate linear programs solved by HiGHS through SciPy. Other tests include exact mixtures, enumeration of small partitions, two-profile determinants, timing and signal controls. [Figure code](../../src/cx006_response_figure.py) uses a convex hull in log-ratio coordinates to hold the R6 numerator in common. Rebuild the four new figures with `python3 -m src.cx006_response_figure`.

A checksum match verifies which source was read. Biological assumptions and manual readings still require review. No raw publisher figures, workbooks or per-cell source material are redistributed.

## 4. Search, resources and limits

The [new-source ledger](access.tsv) records addresses, dates, status, measured bytes and response-body digests. Query keys `p1`–`p5`, `age`, `matdose`, `mod`, `cart` and `kinematic` preserve targeted literature searches. Search ranking and indexing can change. General searches were bounded and some return only a first page. Visual estimates and article-level interpretations in [constraints.tsv](constraints.tsv) require human review. They are separate from reproducible workbook calculations. Unavailable supplements, metadata queries and size-limited attempts are included. A zero-byte body after curl exit 63 indicates a size guard. HTTP success alone does not establish scientific content. The [reuse ledger](reuse.tsv) points to verified items acquired previously, excluded from current source traffic. No raw third-party material is stored on the branch.

The initial ledger totaled 19,500,469 bytes. The follow-up added 5,016,423 response bytes, 35,959 header bytes and 8,180 request bytes where measurable, including unsuccessful attempts. The cumulative total is **24,561,031 bytes** before network-layer overhead against a decimal 50 MB limit. The earlier Fu records were reused from the [prior cache](reuse.tsv). Replays in the original environment used verified local files. Git traffic is separate. The driver fixes numerical threading at one. CPU time is recorded in the [checkpoint](CHECKPOINT.md) using the host cgroup counter for the session and the child-process timer for the offline replay. The budget was 900 CPU seconds. No GPU, paid service, package installation or private data were used.

```bash
awk -F '\t' 'FNR>1 {b+=$6; h+=$7; q+=$8} END {print b,h,q,b+h+q}' reports/cx006/{access,additional-access}.tsv
```
