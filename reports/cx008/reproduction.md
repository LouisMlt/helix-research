# Reproducing the phenotype forecasts

Use the repository root, CPython 3.12.14 and the inherited [Python pins](../../environment/requirements-cx007.txt) including the two nested requirements files. The reference environment is Linux x86-64, NumPy 2.3.5, SciPy 1.17.0, pandas 2.2.3, openpyxl 3.1.5, SymPy 1.14.0, Matplotlib 3.10.8, PEtab Select 0.4.0, PEtab 0.8.2 and python-libsbml 5.22.0. Use curl and pdfTeX 1.40.26 (TeX Live 2025/dev Debian) with lmodern, amsmath, amssymb, booktabs, graphicx, tabularx, xcolor, microtype, fancyhdr, geometry and hyperref for the note. Different numerical libraries, TeX versions and fonts can change bytes. No GPU or compiled ODE model is needed.

```bash
git clone --branch cx008/phenotype-model-discovery --single-branch https://github.com/LouisMlt/helix-research.git
cd helix-research
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r environment/requirements-cx007.txt
python -m pip check
bash scripts/cx008.sh --fetch
bash scripts/cx008-note.sh
python -m unittest discover -s tests -v
sha256sum --quiet -c reports/checksums reports/cx003/SHA256SUMS reports/cx006/SHA256SUMS reports/cx007/SHA256SUMS reports/cx008/SHA256SUMS
git status --short
```

An offline replay replaces the fetch line with `bash scripts/cx008.sh --input /path/to/cache`. The three files must have the short names below without extensions. Fetch uses an ignored `build/raw/cx008` by default. [Source loader](../../src/cx008_data.py) uses the [ledger](access.tsv) for URLs, exact byte limits and SHA-256, rejects drift and never executes macros. Obtain the exact public version if a mirror changes. The source workbooks remain outside version control.

| Key | Version and file | Bytes | SHA-256 |
|---|---|---:|---|
| [Z](https://pmc-oa-opendata.s3.amazonaws.com/PMC10602348.1/pbio.3002339.s006.xlsx) | PMC10602348.1, Zhou S1 Data | 249960 | `c4c88526cb119a17199734f93504254209da365c49b7089881b6d79794dca3ee` |
| [C](https://www.ebi.ac.uk/biostudies/files/S-EPMC11326998/NIHMS2001498-supplement-14.xlsx) | S-EPMC11326998, Tucker source data 14 | 85069 | `f99a2e68c25f16a282a69706644a8b5687e0184c3fc1de72b19667ba11adff4e` |
| [cinpm](https://www.ebi.ac.uk/biostudies/files/S-EPMC8612166/NIHMS1745774-supplement-Data_File_S1.xlsx) | S-EPMC8612166, Scribano Data File S1 | 171721 | `40302e33316253413c9fafb1f9b81b7a09a469ff6b1a90b4661e4c9faa086f21` |

Total replay input size is 506,750 bytes. Zhou is published under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The two PMC author manuscripts carry text-mining and fair-use notices. No open redistribution license is assumed for their supplements. This repository distributes original work and summary statistics. No third-party artwork, experimental workbooks, patient data or single-daughter records are packaged.

## Source map

* **Z**. Sheet names start with `Figure `. 4A A5:AJ67 contains three groups of twelve columns in order vehicle, induction, paclitaxel, both, vinorelbine, both. Each pair is live then dead. Nonblank DNA entries are divided by 100. In the first forecasting pass only the sorted union of each reserved pair enters the model. 2E B4:M9 contains four successive history percentages within each of three groups. 2C B3:G5 is the reported death audit. 2G B4:M5 is a within-history check. Count the populated C:F fields in 2H from row 3 for coverage only. Cal51 uses 6C B4:E6, 6E B4:M7 (replicate-major, counts 1/2/3/4+) and 6F B3:E5. 6D B16:M17 and 6G B3:E5 supply history and early-focusing checks.
* **C**. Use 6B B3:E5, 6D B3:J6, 6E B3:E5 and 6H A2:D5, 6L B2:M5, 6M A2:D5. Count blocks are category-major with 1, 2, ≥3 across three or four replicates. The final column of 6E and 6M is the sealed outcome. 6K A2:D5 is a sensitivity input. 6I B2:M5 gives an audit of daughter counts. Follow the Methods concentrations in nmol/L, with the compound spelling caveat in the report.
* **cinpm**. `Figure 6K` B4:M6 has categories in rows and replicates nested in arm columns. Compare `Figure 6J` B3:M6 misaligned plus both. `Figure 6M` B3:M3 gives early poles. `Figure 6O` B4:E6 gives death, last column sealed. Compare `Figure 3-D` A5:P5 to Zhou 2C only for reuse. All percentages become fractions before analysis. No other worksheets contribute.
* [Access history](access.tsv) includes all search terms, unsuccessful requests and size-limited attempts. Keys `div`, `cenpe`, `cin.xml` identify article versions for protocol and Methods. `tuck6` was consulted only to check labels. `mis`, `worr`, `screen`, `markov`, `extinct` and `escape` are literature checks. [Inventory](inventory.md) records the source decision before numerical access.

## Implementation and verification

1. [Replay driver](../../src/cx008.py) invokes [masking and reductions](../../src/cx008_data.py), [inheritance models](../../src/cx008_inherit.py) and [PEtab Select](../../src/cx008_select.py). For the latter, [static SBML and PEtab specifications](../../models/cx008) are copied to `build/cx008/selection`, where the actual calibration measurements and condition inputs are materialized. Time zero indexes an algebraic endpoint. It does not assert an immediate death. Eight subspaces change the exposure rule. The analytical backend reads each materialized expression, verifies the switches, bounds, split and noise, differentiates the observation with SymPy and compares its fit with a SciPy bounded search. An optional visualization-table warning is expected. An initial invalid condition ID was corrected before the forecasts were locked.
2. [Scoring](../../src/cx008_score.py) reconstructs the fixed forecasts, checks them against the tables and compares with the reserved means. [Follow-up](../../src/cx008_transport.py) uses only Zhou to estimate coefficients. Replay generates all forecasts before scoring. The historic order is in the [checkpoint](CHECKPOINT.md). Running again cannot make these observations unseen. For a strict comparison to historic files, use `git diff 5812290 HEAD -- results/cx008/inheritance_predictions.tsv`, `git diff d98d83b HEAD -- results/cx008/combination_predictions.tsv` and `git diff 4a6e736 HEAD -- results/cx008/short_predictions.tsv`.
3. [Geometry](../../src/cx008_bounds.py) and [mechanistic challenges](../../src/cx008_challenge.py) are post-score. HiGHS dual simplex and interior point methods cross-check minimax fits. The analytical bound, greedy solution and independent probability constructions are detailed in [geometry.md](geometry.md) and [discriminator.md](discriminator.md). [Plots](../../src/cx008_figure.py) read aggregate outputs and use editable vector paths. For rendering alone run `python -m src.cx008_figure`.
4. [Twelve new tests](../../tests/test_cx008.py) work without source files. They include independent aggregate predictions, sharpness and random checks, tilt identities, simultaneous feasibility of extremal LP witnesses and equal-burden contrasts. Tests alone do not re-execute source extraction or model selection. [Results directory](../../results/cx008) uses tab-separated fractions unless labelled in percentage points, counts or loss units. Blank fields and NA mark unavailable or inapplicable values. The manifest excludes itself and the rolling checkpoint.
5. [Resource and verification status](CHECKPOINT.md) distinguishes local checks and GitHub workflow status. Git operations are outside the scientific HTTP meter. No chargeable service, GPU, external contact or additional package installation was used.
