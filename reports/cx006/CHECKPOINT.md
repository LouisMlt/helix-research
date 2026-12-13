# CX-006 · Molecular constraints on compensation

**Provisional, 13 December 2026.** The current research base is 5e578bfa293893bd4817f3987ea4cb9c7e06225e. The dedicated branch was absent at remote inspection. CX-005 remains separate at fd444c1e66f5d650150632cf8c47412bc999433a. Assignment digest 4451ef64a74c858e4c17851a178638c487a77ec4b8020fd452170ee6dd0234ed.

**Question.** Which explanations for STMN2-dependent resistance or collateral taxane response survive independent molecular measurements? Seek a quantitative prediction at the level supported by the evidence. Treat Mueller's two known outcomes as separate retrospective constraints. Preserve the distinctions between enzyme recruitment and catalysis, between catastrophe and subunit residence, and between a molecular shift and a survival benefit.

**Resume.** Inspect the primary binding, modification and STMN2 sources and record experimental units. Separate calibration from checks and push the model and scoring rules before fitting. No fitting or new scientific transfers yet. Keep raw source files outside Git. Limits are 50 MB of new source transfer and 900 CPU seconds. Record new progress and check the remote ref at each stage.

## Provisional evidence boundary

Recovered the Yue et al. source workbooks by digest-tracked archive ranges. Figs. 4C,E and 5B,D,F,H binding values are open. Inspected only sheet names, header text and dimensions for Figs. 2D,I, 3D, 4H and 6C. Their qualitative conclusions are published and known. Numeric product curves remain unopened for model evaluation. An initial paper-to-workbook discrepancy in 5D needs documenting. The Matson preprint and its three-page supplement provide plots, without event-level tables. The Fowler October revision PDF is accessible and says deposition is in progress. This supersedes the earlier access limitation for the main text. The new source ledger totals 19,500,469 measured bytes. Reused cached sources were checked against previous branch hashes.

Next freeze the predictions, models and scoring before inspecting the product measurements. Keep separate the grouped pre-cleavage contrast, the effect of lattice state and the unmeasured transport to KP1-R6.

## Frozen evaluation boundary

The protocol fixes the common exposure hypothesis, proportional gap, time-bin scoring, curvature inequality, stress tests and comparators. No numerical product values inspected or fitted yet. Use Fig. 3D for the reference shapes. Reserve Fig. 4H and 6C for the main numerical checks and Fig. 2 for channel checks. Treat potential trace reuse explicitly. No threshold or prediction will be tuned to the held-out results.

## Provisional numerical results after freeze fa2643734b0f3db20da7a883f5f7a68ab807b9f9

Run `python3 -m src.cx006 --fetch` with environment/requirements-cx006.txt or `--input DIRECTORY` for the verified ranges. The Fig. 3D ΔY shape predicted the normalized independent-panel Fig. 4H excess with 0.0818 RMSE at 100 s bins, versus 0.2183 for a downstream yield change and 0.1688 for a ramp. This preference persists at 50 s and reverses at 5 s with single-frame normalization. The excess is positive at 99 of 100 frames after 100 s. All 24 untreated Fig. 4H traces occur among the 37 Fig. 2I MATCAP traces after baseline subtraction. These panels cannot be counted twice. The linear occupancy proxy needs a 1.432-fold symmetric tolerance across conditions. The curvature check narrowly fails on deposited binding means (factor 1.009) and passes on the printed ratios. No statistical rejection is inferred.

Next derive the exact scope of these tests and the time-order discriminator, check stability against measurement gain and incomplete cleavage, audit the STMN2 transport argument, create figures and verify the full evidence from a clean archive. Subsequent extensions are exploratory.

## Provisional deductions and stress tests

The frozen results are unchanged. See derivations.md for the prediction about reversing the exposure order. A further exploratory bound uses actual renewal intervals without converting counts into a dissociation rate. It predicts under stated conditions that the STMN2 difference in ΔC2 response switches sign between low and high exposure. The approximate Matson bars are illustrative inputs only. The Fig. 4H shape match is sensitive to group-specific gain and to one of the intact traces. Run `bash scripts/cx006.sh --input DIRECTORY` or `--fetch` with a fresh allowance. Next verify by independent computations, plot the real observations separately from illustrative consequences and complete the report.

## Provisional checks and MATCAP-independent buffer

Added the passive soluble-tubulin competitor. It predicts that a fixed draw into polymer cannot amplify the absolute free-tubulin drop, yet the fractional depletion can increase. Uneven reset timing can reverse the low-exposure ordering inferred from evenly spaced events. Eleven targeted tests pass including the matrix exponential, exact rational age envelopes, arbitrary initial mixtures, effect bounds, counts, prior score reconstruction and overlap. Run the same driver. No new external transfers.

## Provisional figures

The source-data figure distinguishes time bins, observed fluorescence, held-out score and binding readouts. The second figure is entirely synthetic or analytical and labels the activity multiplier as an assumption. Both PDFs were rendered for visual inspection. The driver now recreates PDF, SVG and PNG formats. The report, short mathematical note, reproduction instructions and archive validation remain to be recorded.

## Provisional report and attribution

The report records the measured molecular response, scoring and limitations, prior findings, and the directional test based on reversing exposure history. The remaining sections are the STMN2 application, competing mechanisms and reproducibility. Both original figures and all numerical tables are recoverable at a91474f9d476583fbe22178135e6db86bb585762.

## Report synthesis

The report now includes the finite-window proof, the STMN2 application and the competing passive-binding hypothesis. The observed protein and cellular effects do not calibrate a survival response. All numerical results are unchanged. Remaining deliverables are the editable short note, source replay guide and integrity verification of the full branch.

## Quantitative research note

The five-page mathematical note, LaTeX source and reproducible compilation script are available alongside the full report. The title is “Two cuts on a tubulin tail”. The two figures use original vector rendering. Use bash scripts/cx006-note.sh to rebuild after the numerical replay. Source and documentation verification remain.

## Provisional release audit

Reproduction guide and integrity manifest added. A fresh copy of the remote branch will be verified using the digest-checked range cache. Tests and document rendering are local. This feature branch does not trigger the research push workflow.
