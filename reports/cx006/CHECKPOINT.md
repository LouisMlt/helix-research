# CX-006 · Molecular constraints on STMN2 compensation

**14 December 2026 · Continued investigation in progress.** [Drug response protocol](phenotype-protocol.md) fixed before extracting the new human screen contrasts. The molecular release remains recoverable at `eddb1e4016571dfcd4ccfe455d4a220e6dbb18cd`. Next assess the human taxane and vinca rows, digitize the mouse drug responses and challenge the linkage to mitotic outcomes. The earlier label “resazurin” for Fig. 4E,F requires correction to the mouse dose-curve default RealTime-Glo. No new source transfer yet.

**Molecular analysis.** The dedicated [branch](https://github.com/LouisMlt/helix-research/tree/cx006/mechanistic-causality) remains separate from `research`. The [report](scientific-report.md) and [five-page note](note.pdf) distinguish published observations, the held-out comparison, exploratory mathematical extensions and unresolved tumor hypotheses.

## Findings to preserve

- In the two-step model with a common exposure history, the excess ΔC2 after precleavage tracks the detyrosinated intermediate, $Q-C=(b/a)D$. Using Yue et al. Fig. 3D to predict the normalized Fig. 4H shape gave RMSE 0.0818 in prespecified 100 s bins, versus 0.1688 for a ramp and 0.2183 for a downstream product template. The last bin sets the scale. The advantage survives 50 s bins and disappears at 5 s with last-frame normalization. Gain differences and one influential trajectory matter. The 24 intact Fig. 4H traces also occur in Fig. 2I and count once.
- Under uniform incorporation and complete resets, a common acceleration of both cleavage steps gives a smaller ΔC2 increment at low exposure and a larger one near saturation in the higher-STMN2 group if it has more growth intervals on average and a smaller mean sum of cubed interval fractions. [Derivations](derivations.md) give the proof, a sharp sufficient exposure bound and an order-of-exposure test. The [illustrations](../../results/cx006/residence.pdf) are synthetic. Counts of catastrophes alone leave timing and subunit exit unresolved.
- The Taxol/PelA binding ratio of 3.798 measures association. Conversion to catalytic acceleration and joint dependence on methylation remain unknown. A passive tubulin buffer remains a viable alternative. The available evidence does not establish a MATCAP-mediated rescue of resistant cells or a common explanation for paclitaxel sensitivity.

## Recovery history

The remote branch was absent at the initial check. Its base was the verified default `research` commit `5e578bfa293893bd4817f3987ea4cb9c7e06225e`. CX-005 stayed separate at `fd444c1e66f5d650150632cf8c47412bc999433a`. The [reuse ledger](reuse.tsv) identifies 17 verified records. Assignment SHA-256 is `4451ef64a74c858e4c17851a178638c487a77ec4b8020fd452170ee6dd0234ed`.

| Scientific milestone | Recoverable revision |
|---|---|
| Constraints, models and scoring fixed before opening numerical product data | [fa26437](https://github.com/LouisMlt/helix-research/commit/fa2643734b0f3db20da7a883f5f7a68ab807b9f9) |
| First numerical evaluation | [2fbc1e4](https://github.com/LouisMlt/helix-research/commit/2fbc1e4c070cc59c50582b61aaa3802d33ac1db2) |
| Derivations, competing mechanism, diagnostics and figures | [a91474f](https://github.com/LouisMlt/helix-research/commit/a91474f9d476583fbe22178135e6db86bb585762) |
| Complete scientific files, report, note and integrity manifest used for replay | [e598f1d](https://github.com/LouisMlt/helix-research/commit/e598f1d3c4531a1515d405203203689c22a6009b) |

Preserve the [frozen protocol](protocol.md) and original scores. The renewal analysis and additional influence checks followed the numerical evaluation. Any changed model tested on these same data is exploratory.

## Resume from GitHub

Use the [recorded Python environment](../../environment/requirements-cx006.txt) and [reproduction guide](reproduction.md). From a new working directory run

```bash
git clone --branch cx006/mechanistic-causality --single-branch https://github.com/LouisMlt/helix-research.git
cd helix-research
git rev-parse HEAD
sha256sum -c reports/cx006/SHA256SUMS
bash scripts/cx006.sh --fetch
python3 -m unittest discover -s tests -v
bash scripts/cx006-note.sh
sha256sum -c reports/cx006/SHA256SUMS
git status --short
```

The note build requires pdfLaTeX. With a verified local cache, substitute `bash scripts/cx006.sh --input DIRECTORY` for the fetch. Only 13 verified ZIP intervals totaling 461,375 source-body bytes are needed to reconstruct the quantitative results. Stop on a changed source digest and compare versions. No raw third-party downloads are committed.

**Local verification.** A fresh clone from GitHub at `e598f1d` passed two offline replays, including one after resuming the workspace. All 47 [manifest entries](SHA256SUMS) matched before and after each replay. Both figures and the five-page note rebuilt without tracked differences. All 11 targeted tests and all 30 tests in the full suite including those 11 passed. The two inherited manifests also passed. The moving checkpoint and manifest itself are excluded from the CX-006 manifest. The push workflow in [verify.yml](../../.github/workflows/verify.yml) runs on `research` only. These checks ran locally.

**Resources.** The [source access ledger](access.tsv) accounts for 19,500,469 measured bytes across 49 entries against 50 MB, excluding Git and network-layer overhead. No new scientific transfers occurred on resumption. The first workspace's cgroup CPU counter rose by about 40 s between branch setup and clean replay. The resumed workspace used about 10 s in total through the second replay. These readings include other host activity and are approximate. The two offline replays used 6.02 and 6.18 child CPU seconds respectively, already included in the counters. Peak replay memory was approximately 162,000 KiB. No dependencies were installed. CPU use remained within 900 s, with no GPU or incremental spending.

## Open scientific questions

1. Would calibrated product and intermediate measurements with experiment identifiers reproduce the scaled excess and its predicted invariance to exposure order? A reproducible order effect at matched cumulative action would challenge the common-exposure assumption.
2. Do subunit histories in the relevant resistant state satisfy both renewal inequalities? The [constraint ledger](constraints.tsv) separates plot readings, measured binding and transported assumptions. The existing preprint bars cannot resolve those inequalities.
3. Is there a spatially abnormal catalytic output in the resistant state, and would selective normalization improve both errors and outgrowth preferentially and absolutely after STMN2 loss, with recruitment and PRMT5 suppression preserved? The original mouse results supply directional context only. The numeric supplement remained inaccessible. The taxane phenotype requires a separate causal comparison.

## First human comparison after freeze 9aff27e

The [screen rows](../../results/cx006/human_drugs.tsv) show small positive paclitaxel differences in both H838 and H1437, +0.0313 and +0.0265. No stabilizer or vinca meets the Fu et al. two-part hit rule. Neither line shows uniform separation between taxanes and vincas. Rebuild with `python3 -m src.cx006_transport --fetch` or `--workbook PATH` using the CX-004 supplement. The study cannot establish the low-dose direction or STMN2 status. The [mixture extension](mixture-protocol.md) follows visual inspection of Fig. 5D and precedes numerical color extraction. Next check the displayed Bliss signal against a static mixture and test the drug-response restriction.

## Provisional static mixture test

[Mathematics and image calibration](mixture.md) and [code](../../src/cx006_mixture.py) reproduce the printed KP1 Bliss heatmap. A static bounded product mixture has a sharp 25-point ceiling. Five cells stay above it across 360 display variants plus a five-point allowance. A separate off-peak determinant contradicts a two-profile switch even allowing EPZ-dependent induction. Run `python3 -m src.cx006_mixture --fetch`. Verify with independent examples and preserve the readout nonlinearities and replication caveats. Source ledger is provisional. The growth test, sign comparisons and integrated report remain.

## Provisional growth restriction

[Approximate anchor analysis](growth.md) rejects a shared genotype ordering of division opportunities as the sole source of both reported response directions, even allowing ±0.10 in each reading. The necessary changes in the opportunity ratio are at least 1.84 and 3.32 under a proportional model. Different seeding and missing growth in the two deletion clones matter. The matched pulse readout is too close to the floor to resolve the interaction by digitization. The Fig. 4 assay description is corrected. Rebuild with `python3 -m src.cx006_anchors --fetch`. The molecular manifest refers to the previous report until the integrated release. Next check additional primary molecular interventions and the quantitative signs.

## Molecular intervention follow-up

The [bridge analysis](bridge-protocol.md) specifies tests of mitotic delay and a competing lattice sensor before numerical workbook analysis. Recovered the Girão workbook by a 32,768-byte directory and a 96,887-byte interval. Meiring et al. provide experiment averages alongside cell measurements. No prior fit or change to the original cleavage model.

## First quantitative molecular comparisons after bd42df7

Run `python3 -m src.cx006_bridge --fetch`. In Girão et al. the incremental mean time to anaphase after MATCAP RNAi falls from +6.90 to −0.51 min on the VASH1/2-null background. Time to metaphase and spindle length behave differently. Counts in the worksheets differ from the legend by up to one. Equal weighting across unknown run assignments allows either interaction sign. In Meiring et al., even the closest possible decreases across the experiment averages in separate panels do not overlap for paclitaxel and MATCAP expression. This argues against interchanging tail cleavage and taxane-driven release of the lattice sensor GEF-H1.

**Exploratory growth calculation planned before evaluating its magnitudes.** Given the measured anchor signals and the 6.90 min comparison, calculate the minimum additional time per division required for a pure delay explanation of the day-five EPZ difference. Assume first that the vehicle growth references cancel and growth is asynchronous with constant generation time. Compare 6, 8, 9, 10 and 12 effective divisions over five days with the approximate R6 dilution scale in Mueller Fig. 2G (treated around 420, vehicle around 480). Use the same reading allowances as above. Derive a variable-cycle renewal bound, express any shortfall as the required loss in effective reproductive output per generation, and stress unequal growth references. The U2OS effect is a cross-system comparator only. No delay or loss will be fitted to assert mediation.

## Timing versus productive outgrowth

The [growth calculation](growth.md) now connects the viability gap to necessary extra cycle time and reproductive yield with a variable-time proof. At the CellTrace-derived scale the pure-delay requirement is about 84 and 70 min per cycle, conditional on equivalent control growth and signal. The sensitivity table exposes the effect of unequal references. Rebuild with `python3 -m src.cx006_budget --fetch` after the anchor and molecular calculations. Independent TTL/MCAK and CENP-E midpoint comparisons are also tabulated. Next complete interpretation, verification, figures and the updated report.

**Reading correction.** On magnifying Lopes Fig. 6I the upper error-bar caps for the two CENP-E combination bars had been recorded as means. The revised readings use the tops of the colored bars at rows 1062 and 1038.5. The code now verifies the adjacent fill. Corrected interaction ratios are 0.877 and 1.065. Both span one at ±0.20 nM per reading. Fig. 6F and the timing results are unchanged.

**Exploratory pathway control.** The Meiring Fig. 1 source has complete HT1080 traces in all groups from 4 to 30 min and at −8 to −2 min. Compare these common windows for normalized RhoA2G signal under 10 µM paclitaxel versus DMSO, in wild type and GEF-H1 knockout (1a,c). Show the dose series (1e) separately. Some traces have gaps at 2 or 32 min. Cell pooling lacks experiment identifiers. This is a measurement of signalling at a different dose and timescale from lung-cell outgrowth.

## Signalling and competing molecular routes

The [intervention analysis](bridge.md) records the U2OS timing and GEF-H1 experiments, HT1080 RhoA2G traces, HCT-116 midpoint contrasts and opposite H520 VASH2 direction. The signal persists partially in GEF-H1 knockout. Low-dose transfer, an enzyme-specific cancer mechanism and the mediation question remain open. Next verify the bounds, prepare the figures and integrate the release.

## Quantitative figures

[Mouse responses and combination limits](../../results/cx006/response.pdf) and [independent human interventions](../../results/cx006/transfer.pdf) are generated from the committed summaries by `python3 -m src.cx006_response_figure`. The rank witness is a contrast of Bliss scores in a separate acute assay. The human panels distinguish experiment summaries, cell pooling, screen differences and within-study midpoint shifts. Next audit the mechanism comparison, test the full reconstruction and compile the integrated report.

## Exploratory common mechanism test

The opposite signs alone allow a single harmful process if its effect saturates differently in the clones. After seeing the anchor readings, test a wider class with arbitrary monotone clone response curves, a nonnegative genotype-independent burden per drug condition and one underlying axis shared between drugs. Use negative log signal per day, then repeat with terminal log signal and linear inhibition as sensitivity checks. Calculate exact feasibility under either ordering of the anchors, the minimum symmetric reading change required, and the implied reversal at an intermediate dose under continuous exposure. Include both high endpoints in a secondary analysis. Use a single R6 interval spanning both drawings. This is exploratory model criticism, without new calibration or prospective evaluation.

## Joint response constraint

[Derivation and reversal prediction](axis.md) · [Calculation](../../src/cx006_axis.py). Both orderings of a common monotone injury level fail at ±0.05 per signal, allowing unrelated clone response curves and arbitrary shared inhibition. The minimum uniform signal allowance is 0.06356 for per-day log burden. A synthetic mathematical example fits all four conditions at 0.065. At ±0.10 the surviving order predicts a joint intermediate paclitaxel reversal of at least about 1.17 and 1.11 in the R6 to deletion signal ratios if the common path is continuous. Dose resolution and sampling variation matter. Next cross-check by independent linear programming and integrate the report and figures.

## Independent checks

All 17 new tests passed against the committed summaries. Independent HiGHS linear programs agree with the analytic method below and above the threshold for each of the 24 orders. Root finding, exact finite enumeration, the synthetic witness and assay control checks also pass. The unified driver is now `bash scripts/cx006.sh --fetch` or `bash scripts/cx006.sh --input DIRECTORY` for all 26 cached inputs. Fresh retrieval requires 5,415,247 verified scientific response-body bytes. Rebuild the manifest after the integrated report and verify an independent checkout.

[Joint prediction figure](../../results/cx006/axis.pdf) shows the required and available burdens, the endpoint-scale sensitivities and the two-dimensional reversal. Its polygons are calculated by transforming each extreme reading in log space with a shared R6 numerator. No interpolated doses are presented as measurements.

## Provenance and recovery

The [phenotype evidence ledger](phenotype-constraints.tsv) and [reproduction guide](reproduction.md) now cover all sources and cached filenames. The [reuse ledger](reuse.tsv) includes the three additional CX-004 records. Cumulative new scientific traffic totals 24,561,031 measured bytes. The report, two-note build and final integrity manifest remain to be integrated.

## Integrated report

The [updated scientific report](scientific-report.md) places the conditional reversal and its scale limitations first, then the growth, acute combination, human intervention and original molecular analyses. Figure 1 is exploratory. The earlier held-out numerical comparison remains separate in sections 5–8. The new short LaTeX note and manifest follow.

## Short quantitative note

[New LaTeX source](response-note.tex) and [five-page PDF](response-note.pdf) present the common mechanism prediction, the delay requirement, the mixture constraints and separate human evidence. Both pdfLaTeX builds complete in two passes with unchanged original molecular note. The printed sub-anchor paclitaxel points merit a final resolution check before freezing the complete replay.

## Exploratory check of the implied reversal

The printed sub-anchor points and pixel positions have been inspected. The 1 nM centers suggest a near-unit signal for deletion 1 and about 0.57 for R6. Test the crossing below and above this point separately by bounding the change of each individual response between ordered doses. Below the point, compare the R6 vehicle signal with the deletion 1 signal at 1 nM. Above it, compare R6 at 1 nM with deletion 2 at 10 nM. Avoid relying on deletion readings above one as evidence against the model. Calculate the minimum upward excursion that at least one response would require, stress the reading limits and keep this stronger shape assumption separate from the four-condition fit. This is post hoc model criticism, without a new validation set.

## The lower point materially changes the result

The [six orders](../../results/cx006/low_dose_orders.tsv) all fail for daily log cost with a common ten-point reading allowance after adding the R6 and first deletion signals around 1 nM, leaving deletion 2 free at that dose. Minimum allowance rises to 0.10718. This stronger result does not need continuity or monotone individual dose curves. For low, E, P in increasing injury order the sum of the R6 excess over deletion 1 at low and deletion 2 excess over R6 at E cannot exceed the entire deletion 2 burden at P. It exceeds it by at least 0.0373 per day. Two pairwise tests exclude the other orders. The result is sensitive to endpoint scale and allowance, with alternatives at 0.15 for the low point when anchors stay at 0.10. All 19 new tests pass, including linear programs covering every three-condition order on all three scales. Integrate the stronger test into the lead, note and figure before final replay.

## Integrated three-condition challenge

[Updated six-page note](response-note.pdf) · [Lower-dose figure](../../results/cx006/low_dose.pdf) · [Joint inequalities](axis.md). The explicit three-condition challenge and its alternative scales now appear in the report. The intermediate reversal is a conditional deduction from the two anchors. It was challenged using a third plotted condition, with no independent validation. Next rebuild in a fresh checkout and verify all preserved results.
