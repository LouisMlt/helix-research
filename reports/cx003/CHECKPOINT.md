# CX-003 research checkpoint

Base `e76c94c790623c46cb79bc1fc3994c602c1c2caa` on research. Use only `cx003/compensation-discrimination`. Await scientific review before merge. The draft manuscript and private briefing materials are excluded. This work concerns kinetic predictions, with no new biological outcome analysis.

## Progress

- Read the original model and pinned results. Checked model deposit, empirical table headers and study designs. No useable direct test in the three specified studies.
- Derived the common-rate boundary, a split-disassembly mimic, a sign counterexample and an onset diagnostic. Initial analytical calculations are in `src/compensation.py`. The paper in this directory is a working result until testing and review.
- Examples at twice effective TCP with fixed TTL give the same restored polymer and bulk fractions for joint and split routes. Gross exchange differs by about threefold. An isolated TCP change should distinguish them through the early soluble Tyr response.

## Resume

From the repository root, use `python -c 'from src.compensation import *; print(BASE, LIMIT, compensate("split", 2))'` with the existing requirements. Next generate aggregate tables from the analytic functions, verify independently initialized ODE trajectories, quantify finite time bias, add focused tests, figure, report and minimal README links. Only rerun direct CX-003 checks and checksum checks of old evidence. Avoid repeating existing simulations or RNA analysis. No external data are required for the mathematical work.

To check applicability, restrict scope to Grignard S1 Data and Zenodo 6405774, Matson et al. PMC13779235 and Beccari et al. Zenodo 15346391. All three are near misses. Keep any external originals untracked. Work within 10 MB new transfers, 900 s CPU, one worker, under 2 GB target and zero extra cost. No new infrastructure. Update this checkpoint and push changes only to this feature branch.

## Derivation checkpoint

The main new result is now the all-amplitudes sign test in [sign-rule.md](sign-rule.md). This supersedes focus on a single onset measurement. The early response and final soluble Tyr have opposite signs for split exits. Show the finite-window limitation and test both sides of the lower boundary. Recreate with `from src.compensation import *` and `equilibrium(compensate("joint",2),1.6)`. The upper feasibility threshold and the lower discrimination threshold answer different questions. No claim of global priority or experimental evidence.

## Numerical checkpoint

Six focused tests pass. Reproduce now with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m src.cx003` and `python -m unittest discover -s tests -p test_compensation.py -v`. Eight TSV files are tracked in results/cx003. Eleven equilibrium checks from an independent starting mixture and twelve post-change comparisons pass. The 20% example at initial k = 2 gives +0.036822 and −0.035096 µM at the new steady states. In the split model the first detected return through zero occurs at 13.94 model seconds. Below the guaranteed interval, at k = 1.2, the joint response changes sign with the reduction size. These are model outputs only. Next finish the empirical source inventory, one integrated figure and report, and verify a clean reproduction.

## Applicability checkpoint

The eligibility check is complete. See [measurement-audit.md](measurement-audit.md) and [sources.tsv](sources.tsv) for URLs, sizes, digests, measured units, predeclared comparison and stopping reasons. The Beccari workbook was found and its labels checked. No table met the direct kinetic eligibility rule. No further searches or downloads required.

## Figure checkpoint

The integrated vector figure and a 300 dpi preview are committed. Run `bash scripts/cx003.sh` from the root to rebuild all nine numerical tables and three renderings offline. All seven focused tests passed including the complete sign boundary. The PDF has embedded fonts, and SVG labels are text. Next consolidate the scientific report, source parameters, numerical validation and remaining limitations. Confirm a clean reproduction before review.

## Paired activity checkpoint

Integrated the R007 handoff into [paired-activity.md](paired-activity.md). The common-exit interval and singleton were reproduced with a shared nuisance scale. The new sharp joint interval uses a single basal scale linked by the exchange fold. Eight tests pass. No private source text or draft was added. Next integrate the bounds into the figure, add the LaTeX manuscript source for this analysis, build and inspect the typeset PDF, finish reproducibility notes and verify the remote tip. Do not edit the earlier hypothesis manuscript.

## Figure and R007

Panel E now compares the fixed-assembly singleton, R007 interval and joint scaling interval. Its data come from the paired bounds table. Continue with the typeset report, numerical provenance and a clean reproduction.

## Typeset report

The standalone eight-page [report](analysis.pdf) and [LaTeX source](analysis.tex) are ready. The original paper is unchanged. Use `bash scripts/cx003.sh --tex` to include the PDF build. Complete the numerical provenance notes, content hashes and a clean source reproduction before handing off for scientific review.

## Relative exchange result

An additional analytical result in [plateau.md](plateau.md) resolves the ranking even for same-sign steps and recovers $J/q$ given a calibrated fractional TCP change, starting pools and kinetic shapes. All 12 existing step contrasts passed inverse recovery, nine focused tests passed including derivative checks. Incorporate the result into both report formats and complete the clean reproduction and checksums.
