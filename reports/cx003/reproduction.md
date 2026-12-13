# Reproducing the CX-003 calculation

The computation is offline. Use the root of a Helix checkout or source archive with the scientific environment already active. The first command includes the optional typeset report. Omit `--tex` if TeX is unavailable. The second checks the reference files against the hashes from the original environment.

```bash
bash scripts/cx003.sh --tex
sha256sum -c reports/cx003/SHA256SUMS
```

The script checks the earlier reference manifest, runs the nine new tests and writes the ten small tables and one figure in three formats under [results/cx003](../../results/cx003). With `--tex` it also compiles [analysis.tex](analysis.tex) twice and writes [analysis.pdf](analysis.pdf). The source can be typeset separately with `compensation.pdf` beside it. PDF and SVG dates are suppressed and the SVG identifier seed is fixed. Exact output hashes can depend on the platform, numerical libraries, TeX distribution and fonts. Check the numerical tolerances below before interpreting a hash difference. The archived table values carry up to 12 significant digits for reuse, without corresponding biological precision.

## Environment and inputs

- Python 3.12.14 on Linux. NumPy 2.3.5, SciPy 1.17.0, pandas 2.2.3 and Matplotlib 3.10.8 as in [requirements](../../environment/requirements.txt). The numerical implementation reuses the established Python flux laws. Bash and GNU coreutils handle the offline checks. The analytic proofs use ordinary calculus and conservation. No symbolic or formal verification package was needed. Matplotlib uses its bundled DejaVu Sans. The article uses pdfTeX 1.40.26 (TeX Live 2025/dev/Debian), Latin Modern and standard LaTeX packages. The separate workbook label inspection used openpyxl 3.1.5.
- Scientific baseline [Helix e76c94c790623c46cb79bc1fc3994c602c1c2caa](https://github.com/LouisMlt/helix-research/tree/e76c94c790623c46cb79bc1fc3994c602c1c2caa). Checked [rate equations](../../src/model.py), [constants](../../data/cdtp.json), [original solver interface](../../src/kinetics.py), [reference](../../results/model_baseline.tsv) and [sensitivity results](../../results/sensitivity.tsv) against the earlier analysis. The only reference outcome read by the new calculations is the 60-minute baseline row, for comparison after solving the mass equation. The original source is [Grignard et al.](https://doi.org/10.1371/journal.pcbi.1010236) and [Zenodo 6405774](https://doi.org/10.5281/zenodo.6405774). The model deposit, article, measurements and access gaps are documented in the [file audit](measurement-audit.md) and [HTTP ledger](sources.tsv). No measurements are required to run this model.
- The supplied R009 quantitative report, R005 causal and novelty audit, R006 functional data search, R003 hypothesis report, R005 falsification report, v0.3 manuscript, assignment and presentation addendum were read. All eight supplied checksums passed. The separate R007 quantitative audit is the source of the fixed-assembly paired bound, the uniqueness result for common-exit compensation and the drift correction. See [notation and extension](paired-activity.md). The input bundle SHA-256 is `70febb55fdebd9862dd56178fcb00912e054da6d0e2136dedda189d5dc7df74a` and the R007 handoff SHA-256 is `0eb5718ea3c68655139a1747fb880d5e94e32be755f7b44c3f61d615ce73459e`. Private source materials, the frozen manuscript and external raw inputs are excluded from this distribution. No scientific input required for the mathematical calculation was missing.

## Units and numerical method

`src/compensation.py` uses state order $(y,d,Z,X)$ in $\mu\mathrm M$, time in minutes and $T=5\,\mu\mathrm M$. The JSON keys `kp1` and `kp2` give $p=0.975\,\mathrm{min}^{-1}$, `k1` gives $\lambda=1\,\mathrm{min}^{-1}$. Pairs `km2,mc2`, `km1,mc1` and `Vm2,Km2` give maximal rate and half-saturation constant for $G_Y,G_D,H$ respectively, in $\mu\mathrm M/\mathrm{min}$ and $\mu\mathrm M$. The two subunit exits can be split by adjusting only the paired $Z\to d$ terms of the common model. All multipliers are dimensionless. The constructed bulk counterexample has its own constants specified in the report.

The baseline solves the total concentration equation in $q$ by bracketing. The new post-change calculation instead brackets $X$ on $[0,T]$. Both use Brent's method with absolute root tolerance $2\times10^{-15}$. Endpoints requiring an inverse above saturation are excluded using the residual sign. The joint, enzyme and split branches use explicit balances. Only the common-exit-only route needs a new mass root for each $k$. The sign boundary solves $\Gamma=1$ in fractional decrease, with tangent and complete-loss limits supplied analytically. Auxiliary event and boundary roots use SciPy's default Brent tolerances. Plotted curves sample these exact families. No search for optimal parameters was performed.

The ODE integrations evaluate the same flux equations. They check algebra and numerical consistency using different solution methods. They provide no independent biological validation.

- For 11 equilibrium checks, Radau integrates from $(2.8,0.4,0.6,1.2)$ to 90 model minutes. Checks include the reference, the feasible examples at $k=1.2,2$ and $99\%$ of each finite upper limit. For 12 post-change checks, Radau runs for 60 model minutes from each matched starting state on the two branches with $k=1.2,k_{\rm sep},2$ and reductions of $20\%$ and $90\%$. Relative and absolute tolerances are $2\times10^{-10}$ and $2\times10^{-12}$. Concentration, mass and stationary rate errors are screened at $10^{-8}$ in their respective units. The archived baseline fractions agree within $10^{-10}$ absolute.
- Maximum final concentration differences were $8.44\times10^{-15}$ and $2.45\times10^{-15}\,\mu\mathrm M$ respectively (rounded up). Maximum total drift was below $1.60\times10^{-14}\,\mu\mathrm M$ and the largest algebraic rate residual was below $2.53\times10^{-13}\,\mu\mathrm M/\mathrm{min}$. The normalized plateau inverse recovered $J/q$ from each integrated final $y$ with relative error below $5\times10^{-14}$. The rejection tolerance is $10^{-8}$ relative. Central finite differences of the plateau provide a separate derivative check. These discrepancies describe floating-point agreement only.
- Timing uses DOP853 on deviations with relative tolerance $2\times10^{-12}$, absolute tolerance $10^{-16}$ and maximum step $0.001$ min. Output time is in seconds. A dense interpolant locates the illustrated small early maximum and subsequent zero. With $B=d+Z$, the recorded area is $\int_0^t[B(s)-B(0)]\,ds$ in $\mu\mathrm M\,\mathrm{min}$. Ratios $-\Delta y/\mathrm{area}$ and $\Delta d/\mathrm{area}$ tend to the exit slopes only as time tends to zero after the pure step. They are model diagnostics.

## Table guide

|File stem|Contents|
|---|---|
|`matched`|Initial pools and controls, composition, mass, bulk Detyr, gross exchange, modification flux, residence time, exit derivatives and tangent criterion.|
|`routes`|All three exact restoration curves in Fig. 1B. Finite endpoints are approached from below.|
|`limits`|Feasibility and sign boundaries, $N(d_0)$, diagnostic slopes and split timing events.|
|`sign_boundary`|Zero-response curve in Fig. 1C. Fractional reductions of zero and one are limits.|
|`timecourse`|Finite changes, integrated bulk change and apparent slopes including both curves of Fig. 1D.|
|`paired_bounds`|Linked-scale reconstructions and admissible ratios in Fig. 1E, with endpoint type.|
|`responses`|Full late response curves for the two illustrated mechanisms and lower-$k$ joint counterexample.|
|`bulk_counterexample`|Both stationary solutions under the alternate positive kinetic constants.|
|`ode_checks`|Equilibrium residuals, numerical discrepancies and mass conservation.|
|`step_checks`|Post-change algebra and integration, true and inferred $J/q$, inverse sensitivity per $\mu\mathrm M$ and attainable plateau limits.|

[Table generator](../../src/cx003.py) · [Stationary calculations](../../src/compensation.py) · [Pair bounds](../../src/paired_bounds.py) · [Plateau inverse](../../src/plateau.py) · [Figure](../../src/compensation_figure.py) · [Tests](../../tests/test_compensation.py)

## Scope of verification and resources

The nine CX-003 tests cover reference recovery, physical boundaries, route separation, the sign theorem, integration and onset, the bulk counterexample, the zero curve, relative exchange and paired activity. The nine original manifest entries passed `sha256sum -c reports/checksums`. Two original lightweight tests also passed.

```bash
PYTHONPATH=tests python3 -m unittest -v test_analysis.Checks.test_flux_conservation test_analysis.Checks.test_reject_drift
```

The earlier simulation grid, RK4 archive replay, RNA calculations, supplement mining, production verification workflows and full reproduction were intentionally skipped. The existing model source, previous analyses, reference tables and manifests were preserved. No new assay outcomes were analyzed.

A complete local run including tests, figure and two TeX passes used 7.63 CPU seconds with maximum child RSS about 124 MiB on this host. One numerical worker, no GPU, no installations, no paid services. Cumulative computation including development, source inspection and repeated checks is estimated below three CPU minutes of the 15-minute allowance. An exact whole-session CPU and peak-memory trace was unavailable. The source ledger totals 1,646,843 new response body bytes plus 11,167 response header bytes, counting failed transfers where measurable. No new download was needed after the handoff. The additional download allowance was 10 MB for the whole investigation. Protocol overhead and Git traffic are unmetered. The supplied files and previously cached sources were local.
