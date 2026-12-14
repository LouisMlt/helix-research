# Mechanistic model discovery · completion and recovery

**14 December 2026 · CX-007 · computational investigation complete.** The branch is `cx007/mechanistic-model-discovery`. The [verified scientific commit](https://github.com/LouisMlt/helix-research/commit/18a86b330a1bcd6c6ac1f1f301e52ee05ba1605a) is `18a86b330a1bcd6c6ac1f1f301e52ee05ba1605a`. This closing update changes only the checkpoint. Its own exact commit is available through `git rev-parse HEAD` and the remote comparison below. No merges or changes to the earlier branches.

[Full report](scientific-report.md) · [LaTeX](note.tex) · [PDF](note.pdf) · [Code and source instructions](reproduction.md) · [Scientific manifest](SHA256SUMS) · [Data provenance](sources.tsv) · [Metering](provenance.md)

## Result to carry forward

The early turnover calculation predicts a ten-minute fraction at most 0.8554 under stationary protection and 0.9205–0.9527 under synchronized two-stage removal for induced neurons in the published paclitaxel chase. It is an experimental discriminator conditional on the readout, timing and initial state. No measurement at that time has been inferred. Early technical delays, initial occupancy and changing synthesis can eliminate the distinction. The signal study found no stable leader and the actin response cannot be transported into tumour survival. The growth minimum and undershoot are mathematical predictions. The mouse data do not establish free-pool displacements or a causal mediator. There is no new therapeutic nomination.

The outstanding test is an independently timed, run-linked early retention comparison with matched onset and control information. To test the cancer explanation one needs actual free-pool histories, absolute growth and comparable vehicle signals. Retain the signed cell-distribution counterexample when testing any GEF-H1 gate. Prior observations on this branch must be treated as known in future rounds.

## Independent checkout verification

After pushing `18a86b3`, a new single-branch clone from GitHub had its entire generated `results/cx007` directory and `reports/cx007/note.pdf` moved aside. The commands below rebuilt both using the five hash-checked cached public inputs and the same installed reference environment. The full PEtab Select search and every numerical stage ran. All regenerated tables, figures and the PDF were byte-identical. Git reported a clean checkout. All 17 new and 49 inherited tests passed. SHA-256 checks passed for 9 original, 36 compensation, 109 causality and 81 discovery entries (235 total, some shared files). GitHub returned zero push workflow runs for the scientific commit. No CI success is asserted. Earlier raw analyses, acquisition of a new source cache and a separate environment installation were not repeated.

```bash
git clone --single-branch -b cx007/mechanistic-model-discovery https://github.com/LouisMlt/helix-research.git
cd helix-research
git rev-parse HEAD
git ls-remote --heads origin refs/heads/cx007/mechanistic-model-discovery
# Activate the environment specified in reproduction.md
bash scripts/cx007.sh --fetch
bash scripts/cx007-note.sh
python3 -m unittest discover -s tests -v
sha256sum --quiet -c reports/checksums reports/cx003/SHA256SUMS reports/cx006/SHA256SUMS reports/cx007/SHA256SUMS
git status --short
```

Use `--input /path/to/cache` instead of `--fetch` for offline replay. The SHA-256 of `reports/cx007/SHA256SUMS` is `fd77193f19da44886bc4011c07184026980ab30db9248719ce59643b62c0d870`. The committed report digest is `7d802999611b54a0f6abb616a5f18428c9b2c121cc30daf1d099dec3401df9a0`.

Cgroup usage at the end of replay was 256,327,057 µs against the initial 96,830,628 µs, a difference of 159.50 CPU seconds. Including checkpointing and packaging, reserve a conservative 180 s of the 900 s allocation. Scientific requests totalled 19,330,572 of 50,000,000 bytes including failed retrievals and excluding Git. Pip logs showed about 19.56 MB of distinct software archives including cache hits, with incomplete metadata and build traffic accounting. Additional monetary cost EUR 0, CPU only.

## Chronological research log

The entries below report the status at each earlier push. The completion record above supersedes the earlier next steps.

14 December 2026. Branch `cx007/mechanistic-model-discovery` was absent at remote inspection. The verified parent is [3f4fe2a](https://github.com/LouisMlt/helix-research/commit/3f4fe2a826f3dbb104c13aa89c0f3129951305ef). Assignment SHA-256 `1b47f774164969062b09dae6cd89cfd0f02fac7d974e5bb176b7ddaf05cb10eb`. No change to other branches or prior reports.

## Opening protocol

What can give one selected genotype a treatment-specific disadvantage? Investigate both soluble tubulin and a lattice-dependent signal. Compare reversible buffering, turnover and adaptation with alternative chemistry and an observation model. Prune by physical constraints, seek a molecular contrast with real experiment-level measurements, and check PEtab Select against the actual data structure. No choice of survival curve to reproduce known directions. Freeze the prediction, whole-condition split and scoring before extracting any reserved measurements. Treat previous curves and all previously examined studies as prior knowledge.

All 109 parent manifest checks passed with `sha256sum --quiet -c reports/cx006/SHA256SUMS`. The [inherited correction](inherited.md) leaves that manifest intact. No new numerical measurements opened. Next inspect primary sources, metadata and backend support. Verify the last pushed SHA with `git ls-remote origin refs/heads/cx007/mechanistic-model-discovery`. Run `git rev-parse HEAD` and compare. Initial cgroup CPU reading 96.83 s. New scientific transfer zero. Limits 900 additional CPU seconds, 50 MB of scientific traffic, no GPU or incremental spending.

## Source inventory after verified dcaa3f2

Appendix A matches the superseding downloaded CX-006 report verbatim. See [evidence](evidence.tsv) and [access](access.tsv). Deng Fig. 3A–C and published prose have been seen. The Meiring source workbooks for Fig. 2 and Extended Data 2 have only been inspected for sheet and text labels. Numerical data in these sheets remain reserved. Goal is cross-drug prediction of F-actin from earlier RhoA readouts, alongside a separate test of protein turnover physics. PEtab Select 0.4.0, PEtab 0.8.2 and libSBML 5.22 were installed locally in an isolated environment. The base system lacks all three. No AMICI build. Next lock the exact switches, controls, estimands and loss. Approximately 1.4 MB of source traffic and under 60 CPU seconds so far. The public literature searches include unsuccessful queries.

## Analysis freeze after verified d740d82

[Protocol](protocol.md) fixes the eight models, log-normal working calibration on six independent-within-arm nocodazole experiment means and the error on whole paclitaxel conditions. Numeric workbooks remain unopened past text headers. New Deng control plots still reserved. Next implement PEtab v1 and the PEtab Select custom analytical adapter. Verify this freeze on the remote before extracting any reserved value. Environment probe via Python distribution metadata confirmed PEtab Select 0.4.0. Its top-level module lacks __version__.

## Forecast after verified freeze 7e327da

Nocodazole only, Fig. 2c,d column M. All eight PEtab Select subspaces calibrated with libSBML, PEtab and a custom bounded analytical backend. Four tied models have the same log gain 0.74666. They give very different WT paclitaxel predictions (1, 1.423, 1.688 and 2.110). The KO prediction under the bulk model is 1.247 versus 1 in the gated alternatives. See [sealed predictions](../../results/cx007/predictions.tsv). No numerical actin test or control columns, p-MLC series or Deng control figure have been examined in this round. Next score the reserved blocks after verifying the forecast push. Run `python3 -m src.cx007_select --fetch` with the pinned CX-007 dependencies. Total measured source traffic 4,700,046 bytes and about 56 CPU seconds to here.

Software note. A binary-only resolver found no current wheels for PEtab Select or PEtab. Small Python source packages worked. The first iteration failed before calibration because pandas parsed the literal model ID null as missing. Its ID is now no_signal. The switches and reporting label null are unchanged. No failed calibrations or boundary optima in the successful run.

## Whole-drug evaluation after verified 3d6d147

Run `python3 -m src.cx007_score --fetch` after the PEtab calibration. Paclitaxel log RMSE 0.07052 for gate, 0.09582 switch and 0.14899 bulk. All three are practically close and the leading model changes on leaving out experiments. Nocodazole-calibrated polymer loss alone fails to predict the WT response. p-MLC paclitaxel/discodermolide ratios exceed one across every pairing in all three lines. See [next questions](post-test.md). No holdout data have been fitted. New Deng control figure fetched but unexamined. Cumulative transfer 4,700,046 bytes, under 80 CPU seconds used.

## Exploratory order test after verified 2f947ce

[Derivation](ordering.md) and calculations via `python3 -m src.cx007_filter --fetch`. Shared concavity fails on reported pooled summaries, even with arbitrary positive temporal weighting. Shared steep activation survives. The independent dose series supplies a conditional separating observation. Next read Fig. 3 protein ratios and derive a sharp physical restriction before testing Fig. 1 controls. Source search for closest work continuing, below 5 MB.

## Turnover analysis after verified a7cb96e

Run `python3 -m src.cx007_turnover --fetch`. [Proof and caveats](loss.md). Both PTX arms exceed a common four-hour ceiling at central readings but ±0.02 restores feasibility. Control and mutant tensions limit specificity. All Fig. 3 curves compatible inside approximate SD boxes. Before opening the Fig. 1 numerical controls, supplement the frozen RMSE comparison with the same shape check for each complete Fig. 1 CHX-only trajectory at 1, 2 and 4 h. No test on incomplete interventions. See the [original protocol](protocol.md). New control image still unexamined. Source transfers below 6 MB, under 120 CPU seconds.

## Control transfer after verified d26c3d8

Same turnover command now includes Fig. 1. [Results](controls.md). The reference half-life beats cross-panel transfer in both systems. Three CHX control trajectories themselves challenge instant equilibration, preventing PTX-specific interpretation. Added post-inspection inhibitor overlap bounds. Next derive discriminating predictions for genotype contrasts and explicit dependence on the measurement model. Meter below 12 MB and 140 CPU seconds.

## Staged turnover after verified 6227c79

Run `python3 -m src.cx007_stages` after turnover. [Derivation](stages.md). Early measurements distinguish a synchronized two-step process from a large equilibrium family, even with separate rates and ±0.05 reading allowance. Partial advancement of the initial cohort erases separation. The scientific transfer meter is 18,968,358 bytes including the McShane accepted manuscript. CPU under 150 s since start. Next test an explicit physical mapping to the sign of genotype effects.

## Sign reversal after verified 55c5d4e

Run `python3 -m src.cx007_pool`. [Binding, adaptation and genotype tests](buffer.md). A single quadratic cost on available dimers predicts a unique minimum and a signed memory contrast. A density or signal advantage remains a serious alternative. Mouse data do not locate the minimum. Next complete scientific illustrations, independent tests, prior-art assessment and synthesis, then replay from the remote. CPU used about 100 s.

## Figure set after verified 7a4705c

`python3 -m src.cx007_figure` renders three original multipanel figures as PDF, SVG and PNG under results/cx007. The schematic is interpretive, all synthetic panels labeled. Next test envelope extrema against independent algorithms, verify the numerical implementation and assemble the standalone synthesis. Below 160 CPU seconds, no new sources since the turnover extension.

## Distributional challenge after verified 1331c0a

`python3 -m src.cx007_population --fetch` uses the full empirical RhoA2G distributions after running the filter module. [Linear programs](population.md) show that concavity still fails for these distributions but an unrestricted monotone law with signed inputs can defeat the pooled low-dose test. Updated signaling figure D. No new transfers. Next independent tests and final presentation.

## Runnable analysis after verified c5ef6cb

[Replay](reproduction.md). Full local numerical replay from source files regenerated tables and figures without changes. All 17 new and 49 inherited tests passed. All 154 inherited digest entries matched. Meiring Fig. 1 label check brought new scientific traffic to 19,267,595 bytes. CPU from cgroup under 160 s since baseline. Next finalize numbered report and illustrated LaTeX note, then verify exact head and fresh checkout. No claim of CI execution.

## Report draft after verified 6d25dfc

Sections 1–2 preserve the status of the starting phenotype, early-time predictions and control failures. Source and priority ledger now measures 19,330,572 bytes including failed requests. Continue with the signaling comparison, growth theorem, references and editable note. The PDF links become available with that build. No new experiments or therapeutic assertions.

## Complete synthesis after verified fabab77

The [report](scientific-report.md) now includes the frozen eight-way comparison, the distributional counterexample, the sign theorem, the comparison table and numbered scientific references. Next complete the LaTeX companion, manifest and clean replay. Head link and verification will be reported after the final push.

## LaTeX companion after verified af67c01

Five-page [research note](note.pdf) built with `bash scripts/cx007-note.sh` and inspected visually. No overfull boxes. Includes all three figures, central proofs, calibration and principal failure cases. All new scientific scripts are tested. Next audit manifest, links and numerical files from a new checkout of the remote, then compare branch heads.

## Audit after verified a040150

[Search and source audit](provenance.md) separates primary data, bibliographic evidence and failures. The CX-007 manifest covers the scientific content, including code, tests, figures and the editable research note, excluding the moving checkpoint and manifest itself. Next clone the new remote revision, move generated results aside, replay offline against the verified five source files, compare SHA-256 values and inspect Actions before recording final status.
