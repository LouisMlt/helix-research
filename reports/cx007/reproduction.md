# Reproducing the model comparison and deductions

Run from the root of a clean checkout of `cx007/mechanistic-model-discovery`. See the [checkpoint](CHECKPOINT.md) for the frozen history. Raw data and downloaded articles are intentionally absent. [Five replay inputs and four source references](sources.tsv) give public links, body sizes and SHA-256. Only the first five are needed to regenerate the new results (3,059,450 bytes, excluding headers). Keep these exact bytes under their short keys for offline use. The prior [RhoA summary](../../results/cx006/rho_signal.tsv) and [mouse readings](../../results/cx006/mouse_readings.tsv) are committed inputs, with [previous reproduction details](../cx006/reproduction.md).

## Commands

```bash
git clone --branch cx007/mechanistic-model-discovery --single-branch https://github.com/LouisMlt/helix-research.git
cd helix-research
python3.12 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r environment/requirements-cx007.txt
python3 -m pip check
bash scripts/cx007.sh --fetch
bash scripts/cx007-note.sh
python3 -m unittest discover -s tests -v
for sums in reports/checksums reports/cx003/SHA256SUMS reports/cx006/SHA256SUMS reports/cx007/SHA256SUMS
do
    sha256sum --quiet -c "$sums"
done
```

An offline rerun replaces the fetch line with `bash scripts/cx007.sh --input /path/to/cache`. The cache filenames are `m17`, `m20`, `g16`, `d3.jpg` and `control.jpg`. With no flags the path is `build/raw/cx007`. Requires curl for downloads. The loader rejects source drift. The manually read coordinates remain an explicit human input. Replay verifies image hashes, checks ink near chase markers and repeats the conversion. It cannot remove ambiguity in identifying a cap or replicate. No image editing or access to nonpublic source material is required.

Reference runtime was Linux x86-64, CPython 3.12.14 with locally installed packages over existing scientific libraries, pdfTeX 1.40.26 (TeX Live 2025/dev Debian). Use standard LaTeX packages including lmodern, amsmath, booktabs, fancyhdr, microtype, hyperref and graphics. [Python versions](../../environment/requirements-cx007.txt) include the previous scientific stack. PEtab Select 0.4.0, PEtab 0.8.2, python-libsbml 5.22.0, SymPy 1.14.0, SciPy 1.17.0, NumPy 2.3.5, pandas 2.2.3, Matplotlib 3.10.8. Some packages require tiny source builds. No GPU, AMICI build or commercial software. The toolchain follows the task. PEtab represents the common molecular calibration. SciPy supplies numerical cross-checks, HiGHS dual simplex and integration. Algebra and scalar interval inversion avoid fitting high-dimensional kinetics to plot means. Python connects these packages to the Excel reader. LaTeX handles the research note.

## Which files do what?

1. [Data layer](../../src/cx007_data.py) reads Meiring Fig. 2c,d N/P/D experiment averages from columns M–O (first data rows 5/4), Extended Data 2c,d from L–N (row 4). Blot panels 2h, ED2i,j use B3:D6. Fig. 1 uses row 2 condition blocks, times in column B and traces to the right. Live cells are pooled with equal cell weights using four negative-time baseline frames, not experiment-weighted as in the plotted summaries. Only complete windows enter. [Provenance](evidence.tsv) · [new requests](access.tsv) · [previous source ledger for g16](../cx006/additional-access.tsv).
2. [Model definitions](../../models/cx007) contain PEtab problem YAML v1, SBML with constant inputs, six condition overrides, observable, parameters and bounds, plus PEtab Select YAML v1 and an eight-subspace TSV. The [adapter](../../src/cx007_select.py) copies the definitions and materializes `measurements.tsv` for the six training means under `build/cx007/selection`. Run `python3 -m src.cx007_select --fetch` for this stage alone. No reserved arm enters that file. PEtab's optional visualization-table warning is expected. The first development run failed on a missing-value interpretation of the ID null before fitting. The space uses `no_signal` for this row. [Fit status](../../results/cx007/fit_status.tsv) covers calibration failures in the final run.
3. [Scores](../../src/cx007_score.py) use the saved predictions, with [filter](../../src/cx007_filter.py) and [population](../../src/cx007_population.py) analyses added after scoring. [Turnover](../../src/cx007_turnover.py) uses the graphical data in [Fig. 3](fig3.tsv), [Fig. 1](fig1.tsv) and [four-hour inhibitor markers](inhibitors.tsv). The [stage](../../src/cx007_stages.py) and [pool](../../src/cx007_pool.py) modules use only committed summaries. The [figure renderer](../../src/cx007_figure.py) writes PNG, SVG and PDF. No test score uses the exploratory fits.
4. [Tests](../../tests/test_cx007.py) include alternative slope constraints, direct matrix exponentials, finite-pool integration, moment extremizers, direct grid profiling, and reconstruction of held-out scores. The raw-free test suite does not execute PEtab Select. Run the full script for that.

## Output schema

All tables under [results](../../results/cx007) are UTF-8 TSV with headers. Empty/inapplicable biological quantities are `NA`. Indicators 1 and 0 mean yes and no. Numeric entries use ten significant digits. WP and KP denote HT1080 WT and GEF-H1 KO paclitaxel arms, N nocodazole, D discodermolide and V vehicle. Other contexts are named explicitly. SD means reported dispersion, never a reading allowance.

| Files, omitting .tsv | Row unit and interpretation |
|---|---|
| training, predictions, fit_status | Model fit, model × arm, status. NLLH on fold scale with density Jacobian. nfev totals numerical residual evaluations over starts. |
| observed_arms, held_out, other_backgrounds | Experiment-mean summaries by arm, primary model scores and secondary transfer. M prefixes actin-normalized p-MLC. Errors are forecast minus observation on log scale. |
| pairing, myosin, stress_scores, stress_summary | Ranges over possible within-panel pairings, then model × scenario × variant and summaries. Linear scenario measures fold excess. |
| traces, filter_bounds, dose_bounds, hill_examples | Minute × pooled RhoA2G change, response-scale inequalities, aligned signals and synthetic Hill fits. primary_window flags the main reduction. |
| population | Window, clipping, panel scale, shape restriction, constraints, objective, solver status, extreme fold and numerical certificate residuals. |
| turnover, control_shape, control_transfer, lag_examples | Approximate relative intensities at hours 1, 2 and 4, minimum absolute distance, conditional bounds, held-out errors, example delays and per-hour rates. |
| inhibitors, shared_loss, renewal | Four-hour signals and overlapping protection bounds, followed by two necessary inequalities on stationary cohorts. |
| stages, stage_predictions | Shared-rate set and number of equal stages, rate limits per hour and conditional unobserved half-hour ranges. |
| early_design, design_summary, stage_stress | Independent-arm profiles by minute and allowance, weakest separation across three arms and grid sensitivity to rate ratio and initial occupancy. |
| genotype, upturn | Clone contrast by condition and absolute reading allowance. Endpoints are a distinct, higher concentration. |
| synthetic_landmarks, synthetic_steady, synthetic_memory | Dimensionless examples only. Repeated time 2 is the left and right limit at recovery. The last row per rate ratio checks asymptotic balance. |

Tables and figures are deterministic on the reference stack. Exact file hashes cover the checked-in deliverables. Floating point libraries can change the last digits, optimizer evaluation counts or solver residuals. Compare estimates, folds and scores at absolute tolerance $10^{-7}$, classifications exactly, LP residual and gap below $10^{-7}$, integrated mass imbalance below $10^{-9}$. The independent rate grid uses 0.000101 per hour and 0.00002 in signal. PDF and SVG bytes may depend on font, TeX and rendering versions. The figure sources, measurement definitions and protocol are included for inspection.
