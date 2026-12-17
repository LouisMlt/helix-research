# Treatment history and regrowth · CX-010

17 December 2026 UTC. Assignment SHA-256 `d4e54889a549c59f0f7ffbe09c916ea3cfdbedaefc375513390ec43b07ff8be9`. Verified live [base](https://github.com/LouisMlt/helix-research/tree/1fa121022226329264807bc1cfb9f593d8af4a80). Clean inherited checkout and all 410 checksums passed. No existing CX-010 head. Separate working copy. Preserve the nine prior heads and frozen work.

**Prior knowledge.** Informed follow-up to the [pinned report](../cx009/scientific-report.md). All previous outcomes are open. Known AU565 antagonism, high-dose G1 shortfall, phase-specific excess, conditional 2.57-fold prediction, failed dose rank and lineage tests, unmatched washout schedules and well re-pairing results. The supplied 24–96 h crossing, including the AU011 sensitivity, is already known. The three literature leads in the assignment include known qualitative conclusions on continued blockade, withdrawal and synchronization. No new test endpoints opened. No new investigator.

**Ledger.** Start 3,551,667 µs cgroup usage. Additional allowance 900 CPU seconds, 50,000,000 scientific HTTP bytes, GPU none, €0. [Requests](access.tsv) initially empty. Separate Git transfer unmetered. Reuse earlier verified cache and environment. No new dependencies.

## Recovery

```bash
git clone --branch cx010/treatment-history-and-regrowth --single-branch https://github.com/LouisMlt/helix-research.git
cd helix-research
git rev-parse HEAD
git ls-remote origin refs/heads/cx010/treatment-history-and-regrowth
sha256sum --quiet -c reports/checksums reports/cx003/SHA256SUMS reports/cx006/SHA256SUMS reports/cx007/SHA256SUMS reports/cx008/SHA256SUMS reports/cx009/SHA256SUMS
```

Read successive entries below. Next evaluate candidate records from metadata, audit the inherited crossing and seal the new study before testing.

## Inventory

Opening head `6749878` verified. [Ranked sources](inventory.md) selected on structure and exposure records. No reserved recovery values opened. Joint scientific transfers 11,924,087 bytes including HEAD probes. Next audit AU565 and seal a washout protocol. Keep GH1830 raw and the auxiliary challenge plates unopened beyond their predictors.

`5e46a5c` verified. [Audit](audit.md) complete from earlier files. No fresh outcome scored. Next lock whole-plate forecasts and a within-plate history comparison.

`5bd28ab` verified. [R lock](lock.md) fixes the reserved histories, times, models, thresholds and sensitivity analyses. No test recovery measurements inspected. Next extract training and landmark inputs only through day 7. Preserve forecasts before scoring.

`5fb3143` verified. [Risky contrast](recency-lock.md) chosen on GH1820 training data and header plus permitted early features in held plates. No 14/21-day test outcomes inspected. Day-21 BT474 training reduced to two plates by time coverage. Next seal all numerical forecasts.

## R numerical lock

`adfe2a2` verified before fitting. Run `python -m src.cx010_forecast /path/to/cache`. [Forecasts](../../results/cx010/forecasts.tsv) from 14 rules for 162 wells at two landmarks and two horizons. [Contrasts](../../results/cx010/contrasts.tsv) use base column 11 as the one-week group for GH1830. From release, the training-selected indicator predicts +3.71 log₂ for 2/2 minus 2/1 at day 21. Local trend regression predicts −0.02 and schedule plus trend +0.31. Leave-plate-out widths are descriptive and fragile to missing 1-week support. No test counts past day 7 inspected. Next score from saved forecasts through day 21 only.

## First scores

`1f37a00` verified before day-14/21 scoring. `python -m src.cx010_score /path/to/cache`. [Primary errors](../../results/cx010/scores.tsv) show day-21 MAE 0.905 for CH versus 0.991 for trend. The risky comparison transferred on GH1831 (+3.27 log₂ vs predicted +3.58) but failed on raw GH1830 (−0.16 vs +3.71). An unexpected 3/2 history differs strongly from 4/2 and 2/2. All listed test outcomes through day 21 are open, later follow-up remains sealed. Next audit that contrast for artifacts, quantify predictive limits, and design a late test without inspecting those future counts.

## Diagnostics

`0d658a3` verified. `python -m src.cx010_stress /path/to/cache`. The 3/2–4/2 difference is 2.47 log₂ (2.27 in five matched pairs). The two-class joint restriction fails even inside the three histories with a two-week last interval. Headers correct an overgeneralization in the lock. Column 8 is seeded at 4K while 3 and 6 are 3K. Enforce both seed and last gap, giving 24 permutations. Thirty primary wells exceed training seeding support. Follow-up beyond day 21 still sealed. Plan a distinct temporal challenge. Scientific traffic unchanged. Under 50 CPU seconds consumed so far.

`a9d1319` verified. [L lock](late-lock.md) fixes the new temporal challenge, including a within-column doubling prediction. No counts after test day 21 inspected. Next generate and seal forecasts.

`b906283` verified. `python -m src.cx010_late /path/to/cache`. The slope rule forecasts F9/G9 gains +1.17/+1.15 in the next week, B9/D9 +0.93/+0.82. Direct extrapolation predicts none double, snapshot predicts all four. Day-28 release CH predicts only 0.14 log₂ separation for 3/2 vs 4/2, updated slope predicts 2.74. [Forecasts](../../results/cx010/late_forecasts.tsv) and [bounds](../../results/cx010/envelope.tsv) ready. No test counts past day 21 inspected. Next score late outcomes.

`93e4fe8` verified before late scoring. `python -m src.cx010_late_score /path/to/cache`. Open through day 33. At first evaluation an overly broad 4K filter also included 2/3 (30 wells). Corrected to locked gaps and 24 wells with a count assertion, retaining `all_4K`. No change to forecasts. Limited extrapolation MAE 0.445 and direct 0.460, each 23/24 doubling calls. Regression improved 0.216, below threshold. The four named wells gave three correct calls, G9 grew less than twofold. F9 dropped >50% between two frames after day 28. Next evaluate whether another withheld plate can independently challenge the simple rule. No GH1815 outcome counts seen.

`cf6ff63` verified. New [X protocol](transfer-lock.md). All X outcomes unexamined. Metered transfers now 13,178,122 bytes including six additional tables and three prior-art searches. Next seal X from past measurements only. R and L scores remain unchanged.

`9c63daa` verified. `python -m src.cx010_transfer /path/to/cache`. 384/384 eligible, six rules each. [Pairs](../../results/cx010/transfer_pairs.tsv) include 100 nM prior D8 vs C8 (+0.70 log₂ difference in next week's increment). All seven difference bands include zero. No X outcomes opened. Next score from the committed file.

`b3ded0a` verified. `python -m src.cx010_transfer_score /path/to/cache`. All 384 scored. Direct beats snapshot by 0.213 log₂ on GH1815, below 0.25, and beats both simple comparators in 3/6 transfers. The full-plate zero row at elapsed 662.67 h in GH1815 lies between landmarks. Results open through 748.55 h on GH1815, 870 h on the other six including timestamp and drop checks. Next consolidate matched information and limitations. No new history selections count as locked results.

`74d8a13` verified. New [derivation](demonstrations.md) and `python -m src.cx010_profiles /path/to/cache`. Exploratory mathematical finding from open daily data, conditional coordinate 0.108–0.261 at ±0.10 log₂, strongly sensitive to D5. Earlier bisection scan of triple combinations on weekly points was exploratory too, including a GH1815 screen. No new outcome claims from that search. Literature ledger closed at 13,861,972 scientific bytes. CPU under 150 seconds spent. Next package figures, tests, report and clean replay.

`522d442` verified. Two original vector figures and PNG previews generated with `python -m src.cx010_figure`. Regrowth separates the illustrative mechanism from the measured trajectories. Forecasts includes failures in the seven-plate transfer. Next run numerical checks, assemble the research note and replay.

`add7ec6` verified. [Replay instructions](reproduction.md). All 101 tests passed, including 11 new offline cases. `python -m src.cx010_validate /path/to/cache` independently checked 60 release wells, 384 weekly forecasts and the day-21 coordinate LP at both tolerances. Next complete the note and report, manifest and clean replay.

`d21d754` verified. [Editable LaTeX](note.tex) and [PDF](note.pdf) built with `scripts/cx010-note.sh`. Original vector schematic, measurements and forecast figures embedded. Next archive the full report and manifest, then replay on a fresh remote clone.

`4931ac5` verified. Correction to X after scoring and source cross-check. The normalized files for GH1907/8, 1910/11 and 1919/20 were new here, but the prior interval study used those experiments. Classify them as exploratory, including controls. Only GH1815 is a fresh transfer plate. `python -m src.cx010_overlap /path/to/cache` verifies the crosswalk. Updated note, figure and reproduction, preserving original locks and scores in history. Raw BT474 records materially change doubling frequency. Next finalize report, manifest and clean replay.

`a189db4` verified and replayed from the remote in a separate clone after moving the outputs away. All files identical and 101 tests passed. [Report](scientific-report.md) and [manifest](SHA256SUMS) ready. The note now links to the corrected source and uses the unrounded difference for reporting. Corrections to early checkpoint rounding, L gain 0.215 and GH1815 gain 0.212. Next verify the final artifact set after pulling the report into the clean clone.

## Completion · scientific review pending

[Artifact commit](https://github.com/LouisMlt/helix-research/tree/9f6aea4be90a27d2990b557bc6cb922eb550060b/reports/cx010) verified remotely. The separate clone fast-forwarded to that commit, moved away all 44 result files and the PDF, then ran `scripts/cx010.sh --input ../gate` and `scripts/cx010-note.sh`. Recursive diff and PDF byte comparison passed. All 76 study and 410 inherited checksums passed, as did `python -m unittest discover -s tests` (101 tests), `git diff --check 1fa1210 HEAD` and clean status. Same environment and verified cached public sources. No fresh acquisition required. Only this checkpoint changes after the replay.

**Resource reading.** Through final replay, 200,338,248 minus 3,551,667 µs = 196.79 CPU seconds of 900. HTTP body 13,764,492 bytes, response headers 82,649, requests 14,831. Total 13,861,972 of 50,000,000 bytes. Cache reuse 1,292,899 numerical bytes plus earlier reports and article material. €0, no GPU or dependency downloads. Git transfer and transport overhead separately unmetered. Reserve at least 20 additional CPU seconds for final verification and packaging if accounting across sessions.

**Resume.** Use the opening clone commands, [reproduction](reproduction.md), [report](scientific-report.md) and [derivations](demonstrations.md). All scored records are open. Preserve the exploratory label for the six overlapping plates in the [crosswalk](../../results/cx010/overlap.tsv). Do not treat unused later frames as independent experiments. The lineage coordinate is conditional and untested. The next decisive evidence would be randomized independent repeats with release viability and linked family formation. No integration into research or revision of earlier rounds.
