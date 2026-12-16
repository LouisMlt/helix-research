# Reproducing the CX-009 calculations

The [checkpoint](CHECKPOINT.md) records the order of study locks, sealed predictions and scoring. Replaying a known analysis checks calculations. It cannot restore blinding or provide a new experiment.

## Environment

Run at repository root on Linux. We reused the open-source CX-007 environment. The study's direct numerical stack is CPython 3.12.14, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, openpyxl 3.1.5, Matplotlib 3.10.8 and Pillow 13.0.0. See [base pins](../../environment/requirements.txt), [workbook and rendering pins](../../environment/requirements-cx006.txt) and [full inherited test environment](../../environment/requirements-cx007.txt). Rendering used DejaVu Sans, Latin Modern and pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian). Different font, backend, TeX or numerical library builds can change bytes. A new environment requires normal package installation. None was needed for this investigation.

```bash
git clone --branch cx009/distribution-driven-therapeutic-discovery --single-branch https://github.com/LouisMlt/helix-research.git
cd helix-research
git rev-parse HEAD
python -m venv ../helix-env
. ../helix-env/bin/activate
python -m pip install -r environment/requirements-cx007.txt
sha256sum --quiet -c reports/cx009/SHA256SUMS
scripts/cx009.sh --input ../helix-input --fetch
scripts/cx009-note.sh
python -m unittest discover -s tests
sha256sum --quiet -c reports/checksums reports/cx003/SHA256SUMS reports/cx006/SHA256SUMS reports/cx007/SHA256SUMS reports/cx008/SHA256SUMS reports/cx009/SHA256SUMS
git status --short
```

For an offline replay replace the fetch line with `scripts/cx009.sh --input /path/to/verified-cache`. The [entry point](../../src/cx009.py) checks every selected input before calculation. The external directory is keyed by `key` in the [request ledger](access.tsv), not necessarily the source filename. The exact selection in [cx009_data.py](../../src/cx009_data.py) uses 145 unique keys, 4,963,458 body bytes. The two search rows called `q1` have different track labels and are outside the replay. A missing file with `--fetch` is read by HTTPS curl with a size limit and SHA-256 verification before saving. Existing digest failures stop the program. No live query, repository tip, raw image or nonpublic dataset enters the calculation. The public URLs are immutable Git object references. Search results may change over time and are not dependencies.

To test a rebuild from scratch in a **fresh clone**, after the first checksum check and before replay, run

```bash
mkdir -p build/reference
mv results/cx009 build/reference/results
mv reports/cx009/note.pdf build/reference/note.pdf
```

Then compare with `diff -qr build/reference/results results/cx009` and `cmp build/reference/note.pdf reports/cx009/note.pdf`. The manifest excludes itself and the rolling checkpoint. The earlier manifests and all prior studies are unchanged.

## Lineage, transformations and checks

| Stage | Reproduction units | Selected output |
|---|---|---|
| W, W2, W3 | [Observation windows](../../src/cx009_washout.py), [scoring](../../src/cx009_wscore.py), [bounds](../../src/cx009_late.py), [tests](../../src/cx009_lscore.py), [last week](../../src/cx009_w3.py) | [Calibration](../../results/cx009/wash_training.tsv), [design](../../results/cx009/wash_design.tsv), [plate checks](../../results/cx009/wash_plates.tsv), [plate sensitivity](../../results/cx009/late_scores.tsv) |
| L and S | [Binary template](../../src/cx009_tree.py), [transfer](../../src/cx009_family.py), [scoring](../../src/cx009_ltest.py) | [Training records](../../results/cx009/family_training.tsv), [reserved records](../../results/cx009/family_test.tsv), [empirical laws and model tails](../../results/cx009/family_laws.tsv), [phase counts](../../results/cx009/state_observed.tsv) |
| E | [Landmark-only traversal](../../src/cx009_early.py), [late accounting](../../src/cx009_etest.py) | [Cell risks](../../results/cx009/early_rates.tsv), [condition scores](../../results/cx009/early_wells.tsv), [file omission](../../results/cx009/early_omit.tsv) |
| P, P2 | [Drug map and singles](../../src/cx009_pair.py), [count scores](../../src/cx009_ptest.py), [phase bounds](../../src/cx009_shelter.py), [phase tests](../../src/cx009_shtest.py) | [Singles](../../results/cx009/pair_singles.tsv), [all dual arms](../../results/cx009/pair_observed.tsv), [G1 deficits](../../results/cx009/shelter_test.tsv) |
| Post-score | [Common-future test](../../src/cx009_memory.py), [smoothing and order checks](../../src/cx009_audit.py), [figure source](../../src/cx009_figure.py) | [Per-run memory thresholds](../../results/cx009/memory.tsv), [sensitivity](../../results/cx009/smooth_check.tsv), [vector artwork](../../results/cx009/) |

The study uses time in hours except for W, which reports days from last washout, and L/E, which retain native frame indices. Counts are read once per physical key. Paired CSV files have two time columns. The workbook plate map is authoritative. The source `org` script's grouping 3 mixes single and dual indices. We rely on the explicit map rather than reconstructing dose labels from grouping 3. The four-dose comparison groups 2, 5 and 7 agree with the map. The CYCLE column is read as percent G1 specifically for combination plates, consistent with the authors' `import_combination` routine. The single-drug series in *these* files differ from stand-alone, medium-refreshed movies. GH1907 labels are present, as corrected in the checkpoint. All file versions, licenses where available, article identifiers and exclusions are described in [inventory](inventory.md), the [report](scientific-report.md) and [ledger](access.tsv). No repository license is inferred from article access.

The algebraic and numerical checks in [test_cx009.py](../../tests/test_cx009.py) use SciPy/HiGHS linear programs as an independent implementation of several analytic bounds, constructive moment supports, enumeration, synthetic tree identities and tests on committed denominators. The primary numerical code uses dictionary and array reductions, binary-tree traversal, polynomial roots, ridge regression, constrained least squares and deterministic finite grids. A PEtab Select search would require a likelihood and a common calibrated dynamic model not specified by the empirical coupling, inequalities or conditional means. We did not refit the earlier PEtab models. No randomization is used in forecasting or splitting. A seeded generator is used in a mathematical unit test.

## Combined ledger

The neutral investigator and coordinator used one shared budget. From [access.tsv](access.tsv), the sum of `body`, `headers` and `request` is **10,758,710 bytes** across 231 HTTP attempts including 11 non-successful attempts. The coordinator used 8,539,810 bytes and the independent context 2,218,900. The ledger records oversized or unavailable sources, the timed-out request and rate-limited literature queries. A zero-byte rejected transfer means curl reported zero downloaded body bytes. Network overhead such as TLS, DNS, lower-level retries, broker traffic, and bytes below the reporting interface cannot be measured here. Git transport and GitHub status queries are separate, unmetered repository traffic. Dependency downloads were zero. No GPU, paid API, new allocation or incremental expense. The joint CPU estimate uses a conservative 30 s carry for the earlier interrupted runtime (last observed delta under 8 s) plus the cgroup usage counter since 3,241,401 microseconds on the resumed machine. It includes local tooling and replay, excludes remote hosting and model inference, and is not a process-level measurement of the first runtime. See the [final checkpoint](CHECKPOINT.md) for the observation after replay.
