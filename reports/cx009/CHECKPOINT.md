# CX-009 · Population fate and conditional vulnerability

15 December 2026 UTC. Base [8accade](https://github.com/LouisMlt/helix-research/commit/8accadef63c8d682ce32078822197c269c992f58) verified at GitHub. No CX-009 head existed. Assignment SHA-256 `cb88feb3f4495468563dc53b15a1f84ae52e94556603f37d1d906e23d8c68799`. Appendix A matches the previous standalone report. The 307 inherited digest checks passed. No edits to previous research.

## Opening protocol

What predicts the distribution of productive descendants or sustained outgrowth after a perturbation? The previous study predicts recorded death using combination measurements. Neither those fractions nor an anaphase error are reproductive outputs. All earlier evidence is prior knowledge.

The coordinating investigation will look for linked lineages, counts over multiple generations, colony outgrowth or selection with informative denominators. A fresh no-history investigator has received only the [neutral brief](independent/brief.md) and resource and isolation instructions. The filesystem is shared. The independent investigator is restricted by instruction to a neutral directory and has no access to the prior conversation through its prompt. Preserve the initial candidate set remotely before comparison. No numerical test outcomes to be opened before study-specific locks and forecast pushes.

Combined budget 50,000,000 scientific HTTP bytes and 900 CPU seconds. Cgroup opening counter 4,151,667 µs. Initial HTTP allocations 15 MB for the independent investigation and 29 MB for the coordinator, 6 MB held in reserve. The independent allocation includes 150 CPU seconds. No GPU, paid services or additional spending. The common request ledger includes failed transfers. Dependencies and Git tracked separately.

## Resume

```bash
git clone --single-branch --branch cx009/distribution-driven-therapeutic-discovery https://github.com/LouisMlt/helix-research.git
cd helix-research
git rev-parse HEAD
git ls-remote origin refs/heads/cx009/distribution-driven-therapeutic-discovery
sha256sum --quiet -c reports/checksums reports/cx003/SHA256SUMS reports/cx006/SHA256SUMS reports/cx007/SHA256SUMS reports/cx008/SHA256SUMS
```

Read this log in order. Next preserve the independent lock, choose data on measurement quality and seal the comparisons. Unfinished findings are provisional.

## Independent lock · 07:35:35 UTC

Opening checkpoint verified at `1ab1855`. The independent investigator chose doxorubicin washout in three breast lines, with count-trajectory alternatives. [Original candidate lock](independent/candidate-lock.md), SHA-256 `c8456ff03669400d6dd34bb0d40c0cb2f0e29110f6d856b10111926eb7e41bf5`, collected before revealing any previous science or numerical test outcomes. The neutral brief was the only scientific prompt. A separate context and directory were used on a shared machine, without OS-enforced separation. Ledger rows tagged independent belong to this investigator.

The coordinating search independently located multi-generation AU565 tracking and combination nuclear counts. No reserved numerical outcomes inspected. Next preserve the source inventory and design, then calibrate and seal before scoring.

## Evidence and W design · 16 December

The independent lock at `0b5f0e5` was verified before comparison. After a runtime interruption the coordinator recovered the original lock and workbooks and verified the remote head again. No additional unblinded investigator was substituted. [Inventory](inventory.md) and [implementation choices](washout-lock.md) specify data and scoring. No late interval counts inspected. First cgroup last observed 11.64 s since machine start against a 4.15 s baseline. After restart use a conservative 30 s carry plus the new cgroup counter from 3,241,401 µs. No dependency downloads. Next fit W and lock predictions, then evaluate AU565 independently.

## W numerical lock

[Protocol](washout-lock.md) verified at `022de07`. Correction before scoring. The GH1907 interval labels are present at the **beginning** of each header. An initial truncated display missed them. They agree with the pre-dose mapping and the reader uses the labels. No change of groups. Run `python -m src.cx009_washout /path/to/cache`. The [design](../../results/cx009/wash_design.tsv) contains 360 calibration and 300 reserved wells in 25 two-pulse groups. [All 5,400 forecasts](../../results/cx009/wash_predictions.tsv) were issued without late interval counts. These are predictions, not redistributed raw records. [Training](../../results/cx009/wash_training.tsv) records coefficient choices. Code checks input hashes against the ledger. Transfers 9,110,889 bytes combined. CPU including restart allowance below 50 seconds. Next evaluate the sealed predictions and push scores.

## W outcome comparison

Forecasts verified at `3e1e91b` before scoring. Run `python -m src.cx009_wscore /path/to/cache`. [Scores](../../results/cx009/wash_scores.tsv) show day-14 MAE 0.360 log2 for simple linear growth vs 0.384 with curvature and 0.599 with a static two-rate mixture. No prespecified material gain. Day-21 prediction is substantially harder. No outcomes beyond day 21 have been opened. [Coverage](../../results/cx009/wash_coverage.tsv) accounts for all wells. Next investigate survivor composition and family output in AU565 and seek an exact restriction on delayed regrowth.

## W2 temporal challenge

`286d56d` verified remotely. [Additional lock](late-lock.md) fixes a temporal test at day 28 on the remaining sufficiently long schedules after seeing W through day 21. Next seal those point and bound predictions. The longer follow-up does not provide new experimental units.

## W2 forecasts

Lock `955fddc` verified. Run `python -m src.cx009_late /path/to/cache`. [Day-28 predictions](../../results/cx009/late_predictions.tsv) on 204 eligible wells include bounds for an arbitrary static mixture and eight point forecasts. [Mean population forecasts](../../results/cx009/late_population.tsv) cover all 17 eligible schedules. No day-28 count outcome inspected. Next score and test compatibility.

## W2 score and follow-up lock

`ec32671` verified before scoring. `python -m src.cx009_lscore /path/to/cache`. [Scores](../../results/cx009/late_scores.tsv) favor a recent trend over the specified half-rate mixture, with no material individual-well gain for a mechanistic model. Keeping wells separate improved error on **schedule means** by 0.154 log2 over extrapolating pooled growth, with positive improvement on each plate omission. [Limits](../../results/cx009/late_bounds.tsv) show 29 of 170 low-artifact trajectories require a change greater than 0.1 log2 in at least one reading for static composition. [Last temporal check](w3-lock.md) fixes a direct challenge against a bias correction. Next push those forecasts and the lineage study design.

## W3 forecasts and L study lock

`c24667d` verified. `python -m src.cx009_w3 /path/to/cache` generates [last-week forecasts](../../results/cx009/w3_predictions.tsv) using observations through day 28 only. [Lineage protocol](lineage-lock.md) fixes a separate held-out biological run. Next score W3 with `--score` and develop L on AU006/007 only.

## W3 results and S state-specific hypothesis

`6d9a6ef` verified. W3 recent trend MAE 0.375 versus pooled 0.766 and bias-adjusted 0.692. MDA-MB-231 dominates the gain. At day 28 even breaking time links improved calibration, undermining any unique selection interpretation. [Temporal scores](../../results/cx009/w3_scores.tsv). L reader checked on AU006/007 only. [State lock](state-lock.md) fixes a new, training-selected crossover and a second mechanistic falsifier for the same unopened AU008 run. Next compute and push actual forecasts for both L and S.

## L and S quantitative forecasts

`594559d` verified remotely. AU008 remains unopened. Run `python -m src.cx009_family /path/to/cache`. [Family predictions](../../results/cx009/family_predictions.tsv), [count laws](../../results/cx009/family_laws.tsv), [crossings](../../results/cx009/family_crossings.tsv) and [phase estimates](../../results/cx009/state_predictions.tsv). No pooled cross-drug reversal recurs in both training runs at frame 180. D5 and C4 marginal complete-loss forecasts nearly coincide (19.67%, 19.59%). Phase-specific loss predicts a 32.11 pp interaction. The D3 root-only null cannot match the low mean if every divided family retains at least one member. Use a one-shifted Poisson with rate floored at zero among root survivors. Include maximally matched and oppositely matched sister quantiles as the two extremal coupling forecasts, in addition to the predeclared matched-mean tests. RPS uses count bins 0–255 (negligible analytical tails). Next score the entire AU008 block.

## L and S result

`74707aa` verified before scoring AU008. `python -m src.cx009_ltest /path/to/cache`. [Scores](../../results/cx009/family_scores.tsv) favor a root-only transfer for complete loss, despite its mechanistic omission of whole-family deaths after division. The phase contrast reverses to −11.05 pp and stays negative under field omission. D3 also fails both component expectations. [Within-run diagnostic](../../results/cx009/family_dependence.tsv) finds the paired-minus-split zero fraction at C4 is much more stable than absolute mortality. This descriptive dependence does not rescue the failed tests. Next challenge this structure in other coded lineages and evaluate drug combinations from single-agent data.

## Independent tests after L

`037da09` verified. [P](pair-lock.md) fixes the single-drug to combination comparison. [E](extension-lock.md) specifies a time-resolved family forecast for additional coded interventions. AU00x02 files are not included in L. No pair or AU00x02 endpoints inspected. Next extract the permitted input features and seal forecasts.

## P forecasts and signed ranking

`85661eb` verified. `python -m src.cx009_pair /path/to/cache` reads only vehicle and single-agent columns. [192 forecast rows](../../results/cx009/pair_predictions.tsv) for nine models. [Ranking hypothesis](rank-lock.md) fixes a vehicle-independent contrast chosen from those predictions before any dual-drug endpoint. E workbooks and headers retrieved, no E late outcomes. Joint HTTP 9,810,676 bytes. Next score P and obtain E numerical lock.

## P result and orthogonal observation

`0f20f30` verified. `python -m src.cx009_ptest /path/to/cache`. AU009 plate 2 D1 has 1 at baseline followed by 192 zeros, agreeing with the authors' omission. Invalid by protocol. The 95 assessable combinations gave MAE 0.301 for fixed half stress vs 0.413 for occupancy. The [signed test](../../results/cx009/pair_rank.tsv) shows high-dose protection, but no blocker rank reversal. Gross et al. already discuss antagonism and early G1 enrichment. The [next test](shelter-lock.md) uses the as-yet-unseen dual-drug CYCLE fractions to ask whether even maximal retention in G1 can explain the excess population. Next seal those bounds and E forecasts.

## P2 bounds sealed

`19089a9` verified. `python -m src.cx009_shelter /path/to/cache`. [Conditional forecasts](../../results/cx009/shelter_predictions.tsv) require mean G1 fractions around 86% at 30 nM gemcitabine for both blockers. No combination phase values used. Fields `access_lo` and `access_hi` are feasible mean-access bounds only when $x\le R\le1$. Next score against paired-plate CYCLE.

## P2 result

`c50bcd1` verified. `python -m src.cx009_shtest /path/to/cache`. [Measured phase test](../../results/cx009/shelter_test.tsv) falls more than 10 pp below the sharp bound in 11/11 prespecified assessable 96 h wells (mean gap 32.5 pp). Thus persistent G1 retention with the common exposed-response ceiling cannot account for the response as measured. Under that ceiling the gap bounds escape from terminal G1. If the ceiling itself is relaxed the number is not an escaping fraction. Next quantify the post-exposure consequence using both measured phase yields, resolve E and audit literature.

## E forecasts

`d382eb1` verified. `python -m src.cx009_early /path/to/cache`. [Forecasts](../../results/cx009/early_predictions.tsv) for 650 tracked families in 26 additional coded workbooks with 11 run–well combinations. The reader stops at frame 96, including known losses. Pooled training attrition and Poisson zero risk are also reported without enforcing known deaths as `raw_pool` and `unconditional_growth`. The adjusted Poisson benchmark respects known losses. Only conditional models have interpretable individual forecasts. No AU00x02 late outcomes inspected. Next score at frame 180.

## E results

`b4ca33d` verified. `python -m src.cx009_etest /path/to/cache`. [Scores](../../results/cx009/early_scores.tsv) favor a constant family attrition hazard for aggregate loss (6.77 pp MAE). The phase-specific shared-risk extreme has the best individual Brier score but aggregate MAE 7.17 pp. [Direct sister diagnostic](../../results/cx009/early_observed.tsv) is positive in 10 of 11 coded arms and zero in one. No therapeutic attribution to these codes. All numerical test blocks are now open. Further work exploratory or conditional.

## Conditional follow-up

`0272930` verified. New [derivations](demonstrations.md) and `python -m src.cx009_memory /path/to/cache`. [Phase-resolved yields](../../results/cx009/memory.tsv) show both G1 and non-G1 above gemcitabine alone in 11/11 high-dose wells. With palbociclib and 30 nM gemcitabine, even the smaller ratios are 2.57–3.42. A reversal after drug removal requires a large within-phase competence difference or failure of another assumption. No colony outcome is observed. Next finish evidence audit, figures, report and independent replay.

## Source and ordering checks

`aa27633` verified. `python -m src.cx009_audit /path/to/cache`. [Alternate smoothing](../../results/cx009/smooth_check.tsv) uses a 41-frame cubic fit and no cross-plate correction. It preserves the high-dose phase gaps. [Within-plate order](../../results/cx009/wash_order.tsv) shows 7 of 43 schedule pairs reverse rank between days 7 and 14. Joint transfer ledger now 10,758,710 bytes, including targeted prior-art searches. No additional downloads required for replay with verified cache.

## Figures

`1d618f5` verified. `python -m src.cx009_figure` draws the [mechanism and phase constraints](../../results/cx009/shelter.pdf) and [washout and family comparisons](../../results/cx009/transfer.pdf). Vector PDFs, editable SVGs and PNGs supplied. Next verify analytic edge cases and prepare the report, note and clean replay.

## Analytical verification

`296c3d3` verified. Twelve additional tests compare analytic bounds to linear programs, check moment extremizers, counting, early censoring, sister coupling, missing-well behavior and key denominators. All 90 tests passed locally. Replay entry point `scripts/cx009.sh --input /path/to/cache`. Use `--fetch` only if missing pinned inputs are required. Next write and typeset the note, document sources, and verify an independent checkout.

## Research note

`b8fe36d` verified remotely. Four-page [PDF](note.pdf) and [LaTeX source](note.tex) built with `scripts/cx009-note.sh`, figures included. Next complete the standalone report, include all rankings, record digests and verify from a fresh clone.

## Report draft and provenance

`56e4314` verified. [Reproduction and ledger](reproduction.md) and [report draft](scientific-report.md) include P and P2, the experimental discriminator and chronology. Next finish W, L, S and E comparisons, literature and limitations, then create the manifest and verify the clean replay.

## Complete scientific draft for replay

`bf9228d` verified. The [scientific report](scientific-report.md) now includes all tests, evidence ledger, prior art and clinical limits. All 103 CX-009 checksums and 307 earlier checksums pass locally. Next use the [fresh-checkout procedure](reproduction.md), compare every rebuilt artifact and confirm the remote branch.

## Verified release checkpoint · 16 December 2026 UTC

Scientific replay at [46e65d58c959203f6a647ece6a2006f581bdf27e](https://github.com/LouisMlt/helix-research/commit/46e65d58c959203f6a647ece6a2006f581bdf27e) from an independent GitHub clone with the committed results and PDF moved aside. All 145 selected inputs passed their hashes. Rebuilt 54 TSVs, two PDF figures, two SVGs, two PNGs and the four-page note byte for byte, 90 tests passed and 410 digest checks passed. The note SHA-256 is `87c141e2dfb6c95ab0c23511c81ffa629f43d3e7d7d407d157d2b6bbd52d6d19`. Only documentation and its manifest changed after replay, including rounding the W slope error to 0.387. The eight pre-existing GitHub heads still matched the opening snapshot. No merge or change to the default branch. The repository's push verification is scoped to `research`. Local checks do not imply a GitHub Actions run.

Scientific traffic 10,758,710 of 50,000,000 bytes, including unsuccessful requests. The two context allocations are reconciled in the [single ledger](access.tsv). At the post-replay reading, 30 s restart allowance plus (137,769,525 − 3,241,401) µs gives approximately 165 CPU seconds of 900. This includes local verification and predates final packaging and Git operations. Git and network overhead unmetered as detailed in [reproduction](reproduction.md). Zero dependency downloads, €0 incremental spend and no GPU.

**Resume.** Clone and compare the exact branch head using the opening commands, then use [reproduction](reproduction.md). The [report](scientific-report.md), [note](note.pdf), [proofs](demonstrations.md) and [numerical tables](../../results/cx009/) are complete. All analyzed test blocks have been opened. Do not call them unseen again. The main open question is whether per-cell reproductive competence after combination washout falls enough within a phase to reverse the observed count ordering. Differential clonogenic growth, matched nonmalignant controls, drug-specific pharmacodynamics and the cause of the phase deficit remain unknown. No clinical or integration decision is made here.
