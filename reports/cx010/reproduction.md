# Reproduce the treatment-history study

Use the audited branch tip in [CHECKPOINT.md](CHECKPOINT.md) or the full commit hash supplied with the report. Commands assume the repository root and a Linux shell. They never write the downloaded data to version control.

```bash
git clone --single-branch -b cx010/treatment-history-and-regrowth https://github.com/LouisMlt/helix-research.git
cd helix-research
git rev-parse HEAD
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r environment/requirements-cx010.txt
python -m unittest discover -s tests
scripts/cx010.sh --input ../helix-cache --fetch
scripts/cx010-note.sh
sha256sum --quiet -c reports/checksums reports/cx00{3,6,7,8,9}/SHA256SUMS reports/cx010/SHA256SUMS
git status --short
```

Use `scripts/cx010.sh --input ../helix-cache` without `--fetch` for offline replay. The 34 files have no extension in this cache. [Inputs](../../src/cx010_data.py) uses the raw URLs and SHA-256 digests in [access.tsv](access.tsv) for 21 GH workbooks and the [inherited ledger](../cx009/access.tsv) for G9–11, X9–11, map and six interval workbooks. Maximum expected body total 8,570,467 bytes. Corrupt cached files or changed content stop the run. The scripts do not need search responses, XML, private data, MATLAB, author-fitted parameters or a GPU. Use a fresh cache path if old keys from another study refer to different content. `curl` is needed for fetching. Use the same software versions for bitwise comparison. Figure rendering can depend on fonts, libraries and Python versions.

The analysis ran under CPython 3.12.14 with NumPy 2.3.5, SciPy 1.17.0, pandas 2.2.3, xlrd 2.0.1, openpyxl 3.1.5, matplotlib 3.10.8 and Pillow 13.0.0. The note uses pdfTeX 1.40.26 (Debian TeX Live 2025/dev), Latin Modern and standard LaTeX packages listed in [note.tex](note.tex). The shell wrappers set single-thread BLAS, a noninteractive renderer and a fixed PDF epoch. No stochastic fit or resampling. Deterministic analytical bounds use HiGHS. Python provided the spreadsheet readers, numerical optimization, plotting and tests together. The LP derivations and independent reductions check the numerical routines. A likelihood-based model selector would need a defensible stochastic model of the measurement and culture errors.

## Replay sequence

[Driver](../../src/cx010.py) overwrites only the new study outputs. For each stage except plotting use `python -m src.cx010_MODULE ../helix-cache`, replacing MODULE with the name below. Replaying a prediction is a numerical check. It cannot restore initial withholding.

| Module | Inputs available in the original sequence | Selected output |
|---|---|---|
| audit | Known AU565 runs | [Normalization variants](../../results/cx010/audit.tsv) |
| forecast → score | Calibration plates, test features through release or day 7, then outcomes through 21 | [Forecasts](../../results/cx010/forecasts.tsv) · [Paired errors](../../results/cx010/paired_errors.tsv) · [Contrasts](../../results/cx010/contrast_scores.tsv) |
| stress | Open R data | [Matched wells](../../results/cx010/matched.tsv) · [Shuffles](../../results/cx010/shuffles.tsv) · [Sensitivity](../../results/cx010/sensitivity.tsv) · [Joint fits](../../results/cx010/joint.tsv) |
| late → late_score | Day 21 features, then days 28 and 33 | [Late forecasts](../../results/cx010/late_forecasts.tsv) · [Scores](../../results/cx010/late_scores.tsv) · [Shape tests](../../results/cx010/shape_scores.tsv) |
| transfer → transfer_score | Two time points in seven further plates, then their weekly endpoint | [Predictions](../../results/cx010/transfer_forecasts.tsv) · [Scores](../../results/cx010/transfer_scores.tsv) · [Re-pairings](../../results/cx010/transfer_control.tsv) |
| profiles | Open primary data | [Pooled yields](../../results/cx010/pools.tsv) · [Composition coordinate](../../results/cx010/profiles.tsv) |
| overlap | Earlier raw interval data and X results | [Same wells, different normalization](../../results/cx010/overlap.tsv) |
| validate | Source workbooks and results | Independent cell-level reductions and a second LP formulation |
| figure | Summary tables only, no argument | [Regrowth](../../results/cx010/regrowth.pdf) · [Forecasts](../../results/cx010/forecasts.pdf) |

Plate identifiers omit GH in numeric tables. Wells use physical coordinates. History strings give chronological gaps in weeks in R/L. X uses the physical header group. `day` and `landmark` are relative to the release proxy. `prediction`, `observed` or `outcome`, `bias` (predicted minus observed), `mae` and full `width` are log₂ units except natural yield columns. `covered` and `sign` are indicators or their means. R/L predict from release, X predicts the next week. R `both` denotes CH and `gate` denotes the one-week rule. L `both` is the updated slope plus regimen. Counts of positives in the transfer table give the complete doubling confusion matrix. Intervals use training errors. Bounds on hidden profiles use deterministic perturbations. Neither is a confidence interval for a biological effect.

## Accounting and integrity

The [HTTP ledger](access.tsv) includes unsuccessful requests, metadata searches and partial or HEAD requests. Sum the body, response header and request counters including failed requests. The acquired numerical files occupy only part of the transfer. Reused 13 inputs total 1,292,899 bytes. Git operations (including the verification clone) and TLS, transport framing and infrastructure overhead are separately unmetered. No new dependency downloads or paid services. CPU is the change in cgroup `usage_usec` from 3,551,667, including trial analyses and replay. See the [checkpoint](CHECKPOINT.md) for the final readings. The study manifest omits itself and the rolling checkpoint. The inherited manifests remain separate.
