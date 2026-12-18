# Reproducing CX-011

[Main report](scientific-report.md) · [Methods paper](manuscript.pdf) · [Source and citation audit](inventory.md) · [Checkpoints](CHECKPOINT.md)

Use the scientific branch. No edits to previous results or the base branch are required. The opening base is `0e645c5de9fbde28970934e39adceccc33066de3`. For an immutable run, check out the commit quoted with your download. Results and code for the measurement and detection analyses are already present at `f5a90e61463a160d1e2363ba451182ab80ae8475`.

```bash
git clone --single-branch -b cx011/testing-shared-recovery-profiles https://github.com/LouisMlt/helix-research.git
cd helix-research
git rev-parse HEAD
sha256sum --quiet -c reports/cx011/SHA256SUMS
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r environment/requirements-cx011.txt
python -m unittest discover -s tests -p test_cx011.py
```

The manifest accompanies the final report, after computational freeze. The isolated ten-check suite uses committed tables and synthetic inputs only. Python 3.12.14 on Linux x86-64, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, Matplotlib 3.10.8, Pillow 13.0.0, openpyxl 3.1.5 and xlrd 2.0.1. The Python stack permits both binary Excel formats and MATLAB inputs, analytic derivatives, HiGHS and reproducible vector graphics. Shell controls execution and TeX typesets the paper. No original proprietary runtime required.

## Fetch and replay

```bash
scripts/cx011.sh --input ../helix-inputs --fetch
scripts/cx011-paper.sh
python -m unittest discover -s tests
sha256sum --quiet -c reports/cx011/SHA256SUMS
git status --short
```

Use `curl` with HTTPS. Omit `--fetch` for offline use with all seven files below. The path is external. A missing file with fetching enabled is retrieved from its ledger URL and checked before it is saved. Every cache read rechecks its SHA-256. A changed input stops execution. Preserve third-party rights. No primary files or third-party programs are redistributed. The two compiled PDFs require pdfLaTeX with Latin Modern, booktabs, microtype, fancyhdr, hyperref and standard graphics packages. Tested with pdfTeX 1.40.26 (TeX Live 2025/dev Debian). Output hashes can vary across fonts, optimizers and libraries. Inspect any numerical or label changes before accepting an alternative build. L-BFGS-B fits are local. Roundoff may change convergence paths across BLAS versions.

| Local file key | Source and record | Bytes |
|---|---|---:|
| `amldat` | [MultiGen source XLSX](https://pmc-oa-opendata.s3.amazonaws.com/PMC13518962.1/41467_2026_75250_MOESM3_ESM.xlsx) | 2,475,983 |
| `chdata` | [HCT116 XLSX](https://pmc-oa-opendata.s3.amazonaws.com/PMC6299096.1/41467_2018_7788_MOESM5_ESM.xlsx) | 1,446,947 |
| `bfm`, `bfmix` | [PhenoPop pure and mixture MAT files](https://github.com/ocbe-uio/PhenoPop/tree/4193c412b61f1052fca955308fb3f8dc18e79178/Phenopop_inference/data/BaF3-cell_line_data) | 10,353 and 20,108 |
| `GH1820`, `GH1830`, `GH1831` | [Brock Lab XLS workbooks](https://github.com/brocklab/Johnson_Integrated_Modeling/tree/ab4630e91a912ca3407429a0b306e8e85aec7ca1/data) | 170,496, 3,963,392 and 154,112 |

The [new](access.tsv) and [inherited](../cx010/access.tsv) ledgers supply exact hashes and URLs. PMC13518962 displays CC BY-NC-ND, PMC6299096 CC BY. PhenoPop code is MIT. No separate Brock Lab data licence was established. See [rights and exclusions](inventory.md) before reuse. This package claims no additional rights on external records.

## Execution and interpretation

Use `scripts/cx011.sh --help` for resume points and `--start` or `--through` for ordered partial runs. Keep tables required by downstream stages. The default sequential run recreates all numeric and graphical outputs. The paper script uses two passes per document. If resuming at `figures`, verify the tables first. Randomness is fixed locally, with no network calls during fitting. Earlier score files are never predictor inputs. Chronological separation is documented in Git. A public replay after disclosure cannot recreate blindness.

| Stages and source | Stored evidence in [results](../../results/cx011) |
|---|---|
| [anonymous](../../src/cx011_bound.py), [margins](../../src/cx011_margin.py), [review](../../src/cx011_review.py), [score](../../src/cx011_score.py) | `anonymous`, `regions`, `margins`, `margin_plan`, `sealed_groups`, `sealed_test`, `family_scores`, `family_truth`, `comparisons` |
| [movie](../../src/cx011_movie.py), [movie_score](../../src/cx011_movie_score.py) | `movie_inputs`, `movie_qc`, `movie_predictions`, `movie_fates`, `movie_scores` |
| [mixtures](../../src/cx011_mixtures.py), [mixture_score](../../src/cx011_mixture_score.py) | `mixture_predictions`, `mixture_fit`, `mixture_scores` and `dose_audit` |
| [siblings](../../src/cx011_siblings.py), [loss](../../src/cx011_loss.py), [selection](../../src/cx011_selection.py) | `siblings`, `detection`, `permutation`, `loss`, `singletons`, `selective_loss` |
| [plate](../../src/cx011_plate.py), [transfer](../../src/cx011_transfer.py) | `compatibility`, `witness`, `noise`, `scan` and `transfer_stress` |
| [trial](../../src/cx011_trial.py), [masks](../../src/cx011_mask_stress.py) | `singleton_reads`, `trial`, `sizing` and `mask_stress` |
| [recovery](../../src/cx011_calibration.py), [control](../../src/cx011_control.py), [sensitivity](../../src/cx011_sensitivity.py) | `recovery_lock`, `recovery_score`, `crosswalk`, `capture_sensitivity`, `cost` |
| [auxiliary](../../src/cx011_augmented.py) | `auxiliary` covers all OCI cells given a fifth total |
| [figures](../../src/cx011_figure.py) | `families`, `evidence` and `precision` in PDF, SVG and 300 dpi PNG |

All tabular outputs use TSV with a header. Missing values are `NA`. Wells in masked tables use a truncated SHA-256 of the compound block and physical key. Group fields retain workbook identifiers. Scripts consume only per-study endpoints described in the protocols. The sole new downloads were for source discovery and evidence, tracked in the access ledger. Git operations are separate.

## Frozen evidence

| Historical commit | Preserved record |
|---|---|
| [9ff2cd54800be76012544c3797fc361a4395409e](https://github.com/LouisMlt/helix-research/blob/9ff2cd54800be76012544c3797fc361a4395409e/reports/cx011/design.md) | A through C protocols |
| [be6668fbcf7d4704f9e311847a4c328557524e0d](https://github.com/LouisMlt/helix-research/blob/be6668fbcf7d4704f9e311847a4c328557524e0d/results/cx011/regions.tsv) | Failed four-slot plan |
| [cacf0788c4fbe3be9b5fbb4a3c012121cfc200b4](https://github.com/LouisMlt/helix-research/blob/cacf0788c4fbe3be9b5fbb4a3c012121cfc200b4/reports/cx011/partial-lock.md) | Revised information regime |
| [c17f2885ee01ca12273c1e58f0ed6fb57a02bf94](https://github.com/LouisMlt/helix-research/blob/c17f2885ee01ca12273c1e58f0ed6fb57a02bf94/results/cx011/margin_plan.tsv) | Purchases before any joint reading |
| [bc3e412a7a8cb64f09fb388a6e352d4d21fef012](https://github.com/LouisMlt/helix-research/blob/bc3e412a7a8cb64f09fb388a6e352d4d21fef012/results/cx011/sealed_groups.tsv) | All 37 groups after 25 partial disclosures |
| [678bef69e33c7a94393efe96d3585bfe2ce13f6f](https://github.com/LouisMlt/helix-research/blob/678bef69e33c7a94393efe96d3585bfe2ce13f6f/results/cx011/movie_predictions.tsv) | HCT116 conditional forecasts |
| [f2277de85dfc569dd39fe5b05734083f362532c0](https://github.com/LouisMlt/helix-research/blob/f2277de85dfc569dd39fe5b05734083f362532c0/results/cx011/mixture_predictions.tsv) | Withheld mixed-culture dose |
| [b49f8c2fa35eb56f13d360f41415de488dda9f79](https://github.com/LouisMlt/helix-research/blob/b49f8c2fa35eb56f13d360f41415de488dda9f79/results/cx011/recovery_lock.tsv) | Detection controls |

The immutable hashes support chronological inspection. None is a trial registration. Read [iterations](iterations.md) for adaptations and failed tests.
