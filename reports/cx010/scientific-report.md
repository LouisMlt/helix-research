# Can treatment history predict which cancer cultures regrow?

**Helix · CX-010 · 17 December 2026**

[Three-page research note](note.pdf) · [LaTeX](note.tex) · [Mathematical demonstrations](demonstrations.md) · [Reproduction](reproduction.md) · [Results](../../results/cx010/) · [Recovery record](CHECKPOINT.md)

## Answer for a cancer biologist

**The next measurement I would fund is the fraction of cells at drug removal that go on to form sustained families.** Two groups of MCF7 breast cancer cells received the same last two doxorubicin pulses. The first pulse differed by a week. They had similar nuclear counts at removal and both lost over half those counts in the first week. By day 21 one group had **2.30 objects per release object**, the other **0.63**. These are pooled measurements on one plate. The large difference emerged when we opened the data. The release forecasts missed its size.

Knowing the schedule did **not** make recovery reliably predictable. On the primary unseen plate, adding schedule to abundance and recent trend reduced mean absolute error from 0.991 to 0.905 log₂, short of the prespecified 0.25 improvement. The strongest success was narrower. After one previous exposure, a training-derived rule predicted a 3.58 log₂ advantage for two weeks between pulses versus one. A withheld second MCF7 plate gave 3.27. After two previous exposures the rule predicted 3.71 and observed −0.16. There is no basis for recommending a treatment interval.

A later measurement was more useful. From day 21, a simple three-day trend with a density limit forecast the **held-out next week** at 0.445 log₂ error in 24 prespecified wells. A snapshot gave 0.967. On a further new plate, direct extrapolation detected 34 of 41 doublings, but fell short of the required error gain. These experiments track cultures, not individual descendants.

**A simpler explanation survives.** The groups could contain different proportions of two types of cells with shared recovery behavior. This explanation makes a quantitative prediction for a lineage assay below. A repeat with randomized positions that abolishes the count difference would shift priority to plate or preparation effects. A replicated difference with incompatible family yields would rule out that two-type explanation under its assumptions.

![Treatment dates, illustrative cell fates, daily nuclear trajectories and feasible mixture weights](../../results/cx010/regrowth.png)

**Figure 1.** A shows weeks between starts. B is hypothetical. C shows one primary plate, six technical wells per history and their mean log trajectories. Days 22–28 were withheld for the later forecast. D is an exploratory fit to pooled counts, using every day through the indicated time. The short gray ranges omit each technical row. [Vector PDF](../../results/cx010/regrowth.pdf) · [Editable SVG](../../results/cx010/regrowth.svg)

## What was known and what was withheld

This is an informed follow-up to [CX-009](../cx009/scientific-report.md). The prior AU565 combination count excess, failed forecasts and conditional future-output bound were known. The [small audit](audit.md) reproduced every supplied outside-G1 ratio to two decimals. In AU011 the apparent 48 h crossing changes from 0.940 to 1.024 across conventions. Between 48 and 60 h the combination retained 96.5–103.4% of its non-G1 count while gemcitabine alone retained 59.4–64.7%. A shrinking denominator explains most of the ratio change. Neither tracked state transitions nor a common washout was documented. The earlier conditional 2.57-fold prediction remains untested.

We selected [public linked doxorubicin records](inventory.md) for a general test of post-exposure growth. The published method uses approximately 24 h exposure, aspiration and fresh medium. Residual intracellular drug, intervening culture selection and whole-course yield are unmeasured. The physical GH1830 log gives final dosing 18 December 2018 at 13:45 and removal 19 December at 13:40, elapsed 66 h 55 min. The raw count sheet and physical headers take priority over a conflicting loader map. On normalized auxiliary sheets, nominal pulse ends and conservative earlier cutoffs approximate release. Prior plates GH1818 and GH1825 were calibration only.

| Stage | What was withheld | Protocol | Forecast preserved before scoring |
|---|---|---|---|
| R | Days 14 and 21 in GH1830, GH1831 and GH1835. Predict at release and again at day 7. | [Primary](lock.md) and [training-selected contrast](recency-lock.md) | [9,072 forecasts](https://github.com/LouisMlt/helix-research/tree/1f37a00ce2e3b229d9e1a88111ad6eb041bf3eb5/results/cx010) |
| L | Days 28 and 33 in those same wells. Selection used days through 21. | [Late test](late-lock.md) | [2,892 forecasts and shape bounds](https://github.com/LouisMlt/helix-research/tree/93e4fe8e2e99183e3cf11043ee9e78ac8a838973/results/cx010) |
| X | Next week on the new GH1815 plate. Six other experiments reanalyzed on a changed clock. | [Transfer and provenance correction](transfer-lock.md) | [2,304 forecasts including reanalyses](https://github.com/LouisMlt/helix-research/tree/b3ded0a53b9cf4fc41aee1b9fc7e91f75a6a40f2/results/cx010) |

**Correction to the transfer inventory.** I initially treated six normalized workbooks as new. Their plate identities, frames and all 324 well coordinates match raw experiments in the earlier interval study. The [crosswalk](../../results/cx010/overlap.tsv) confirms 300 previously studied interval wells plus 24 controls on the same plates. All six are **exploratory**, including any shifted endpoints. Only GH1815 counts as a new transfer plate. The R and L sets are separate from these six. Git chronology documents the analysis sequence. It cannot confer biological independence or erase public prior knowledge.

The effective test units are one primary plate, two auxiliary plates and one subsequent new dose plate, all from the same program. They test different schedules and do not replicate the focal contrast. L adds no plate. For GH1830 each history has a single column. No well-level significance tests, biological confidence limits or claims of independent validation are warranted.

## 1 · What could be predicted at removal?

For starting count $S$, release count $N$ and future count $Y$ in a well, the primary target was $y=\log_2[(Y+1)/(N+1)]$. Adding $\log_2[(N+1)/(S+1)]$ gives the final log yield per starting object on the **last culture plate**. This changes neither paired error nor ranking. We used trailing six-hour medians, with no future interpolation. All 162 test wells were scored at both horizons. No observed endpoint reached the ±8 log₂ clip. Disappearing objects reduce the count, slow cycling remains in the denominator, and loss of fluorescence can look like death. There are no individual tracks or censoring labels to identify a live-founder denominator.

Models use identical time cutoffs and change only their inputs. S uses relative abundance and nominal seeding. C adds recent change and change in slope. H adds recorded regimen to S. CH combines C and the regimen. Other candidates include persistence, direct extrapolation, current absolute density, cumulative and decaying burden, and a one-week indicator selected using training data. The regression penalty was fixed at 0.1 with training-only standardization. The primary difference of 0.25 log₂ corresponds to a factor of 1.19 in yield, a practical quarter doubling rather than a measured instrument threshold.

### Held-out histories on raw GH1830

All received a final 75 nM pulse. Entries are means of six well-level log₂ changes from release to day 21. “First” denotes no earlier treatment. Gap labels are chronological weeks between pulse starts. The last column shows actual well variation.

| History | Snapshot S | Trend C | Combined CH | One-week rule | Observed | Well range |
|---|---:|---:|---:|---:|---:|---:|
| 4/4 | 2.42 | 2.81 | 2.79 | 2.86 | 3.13 | 2.68 to 3.47 |
| 4/3 | 1.65 | 1.72 | 2.05 | 2.10 | 2.10 | 1.74 to 2.38 |
| 3/4 | 2.67 | 3.10 | 3.04 | 3.04 | 2.78 | 1.81 to 3.11 |
| 4/2 | −0.53 | −0.78 | −0.19 | 0.38 | −1.30 | −2.56 to 0.92 |
| 3/3 | 1.75 | 1.81 | 2.15 | 2.18 | 2.61 | 1.79 to 3.05 |
| 3/2 | −0.37 | −0.65 | −0.03 | 0.50 | 1.17 | 0.84 to 1.67 |
| 2/3 | 1.33 | 1.18 | 1.92 | 1.73 | 1.66 | 0.82 to 2.66 |
| 2/2 | −0.26 | −0.53 | 0.05 | 0.58 | −1.73 | −2.12 to −1.27 |
| First | 3.23 | 3.66 | 1.50 | 1.86 | 2.29 | 1.71 to 2.99 |
| 2/1 | −0.33 | −0.51 | −0.26 | −3.13 | −1.57 | −3.12 to 1.17 |

[All plate and history predictions](../../results/cx010/history_errors.tsv) · [Per-well forecasts](../../results/cx010/forecasts.tsv) · [Paired errors](../../results/cx010/paired_errors.tsv) · [Observed yields](../../results/cx010/observed.tsv)

### Forecast accuracy and the risky comparison

| Plate | Wells | Observed mean | CH mean | S MAE | C MAE | H MAE | CH MAE | CH direction | CH coverage / full width |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GH1830 MCF7 | 60 | 1.115 | 1.302 | 1.010 | 0.991 | 0.878 | 0.905 | 80% | 97% / 4.63 |
| GH1831 MCF7 | 54 | 1.854 | 2.068 | 0.985 | 1.053 | 1.128 | 1.078 | 89% | 87% / 4.63 |
| GH1835 BT474 | 48 | 2.252 | 2.925 | 1.040 | 1.114 | 1.165 | 1.387 | 88% | 77% / 4.08 |

The primary gain was 0.086 log₂ and reversed on both other plates. Nominal 80% bands use absolute leave-one-training-plate-out errors. High coverage can reflect very wide intervals. There were seven scoreable MCF7 training plates and only two BT474 plates for day 21. The latter lack a one-week example. In the primary plate 30 wells exceed training seed support. The estimates extrapolate, especially in the most interesting groups. Absolute normalized levels may carry information about later handling. Relative features reduce, but cannot eliminate, that risk.

A single training plate, GH1820, gave a two-week minus one-week contrast of +4.24. At day 14 the one-week rule forecast +1.35 for GH1830 2/2 minus 2/1 versus +0.18 observed, and +1.26 versus +1.30 on GH1831. By day 21 the contrast was the largest practical disagreement with local trend.

| Day 21 contrast | One-week prediction | Observed | Range after deleting a row |
|---|---:|---:|---:|
| GH1830 2/2 minus 2/1 | +3.714 | −0.159 | −0.422 to +0.373 |
| GH1830 4/2 minus 2/1 | +3.518 | +0.274 | −0.384 to +0.966 |
| GH1831 2 minus 1 | +3.584 | +3.268 | +2.820 to +4.317 |
| GH1835 2 minus 1 | −0.004 | +1.978 | +1.869 to +2.132 |

Across all three two-week-ending GH1830 groups versus 2/1 the prediction was +3.62 versus +0.95 observed. Independent errors of ±0.10 or ±0.25 log₂ per reading permit ±0.40 or ±1.00 in each observed contrast. Even at the larger allowance the specific GH1830 2/2 prediction misses. On GH1831, 2 and 1 weeks gave +0.76 and −2.51. This narrower success depends on a normalized plate. Its magnitude is sensitive to individual wells and to aggregation.

The best primary day-21 MAE among tested rules was 0.860 for the one-week indicator plus trend. The same model scored 0.652 and 1.207 on the auxiliary plates. Updating CH at day 7 worsened primary error to 1.221, versus 0.972 for S. Even at day 14 release CH scored 0.785 versus 0.498 for C. Deleting a primary history left a 0.026–0.159 gain at day 21. Deleting a training plate gave 0.015–0.165. The gain flipped to −0.011 at penalty 0.01 and rose to 0.262 with three-hour windows. Capping count at 30,000 reduced it to 0.063. The original decision fails.

We permuted first intervals only at fixed seed and last gap. Header 2/3 has 4K rather than 3K, leaving $3!\,2!\,2!=24$ assignments. Eight assignments improved on the true pairing for one-week decay and 16 for four-week decay. Location and culture preparation may break exchangeability. The extra timing features carry little robust evidence.

[Complete scores](../../results/cx010/scores.tsv) · [Contrasts](../../results/cx010/contrast_scores.tsv) · [Training](../../results/cx010/training.tsv) · [Support](../../results/cx010/support.tsv) · [Sensitivity](../../results/cx010/sensitivity.tsv) · [Shuffles](../../results/cx010/shuffles.tsv)

## 2 · When similar counts conceal a large difference

This is **exploratory**. GH1830 histories 4/2, 3/2 and 2/2 were nominally seeded at 4,000. First exposures were 6, 13 and 20 November 2018. All three groups were then exposed on 4 and 18 December. The culture histories and column locations are confounded. The pooled accounting below divides **sums of raw counts** and uses no pseudocount.

| History | Mean start $S$ | Mean release $N$ | Mean day 21 $Y$ | $N/S$ | $Y/N$ | $Y/S$ |
|---|---:|---:|---:|---:|---:|---:|
| 4/2 | 4,640 | 3,412 | 2,142 | 0.735 | 0.628 | 0.462 |
| 3/2 | 4,653 | 3,727 | 8,584 | 0.801 | 2.303 | 1.845 |
| 2/2 | 5,065 | 4,302 | 1,324 | 0.849 | 0.308 | 0.261 |
| 2/1 | 4,235 | 3,457 | 2,301 | 0.816 | 0.666 | 0.543 |

The 3/2 and 4/2 release levels differed by 0.127 log₂ on the geometric scale. Their mean log recovery difference was 2.468, or a 5.53-fold ratio of geometric fold changes. The five individual pairs matchable within 0.15 log₂ gave 2.268. Deleting any one technical row gave 2.115–2.964. Three- and twelve-hour windows gave 2.485 and 2.450, corrected counts 2.472. No well in these four groups exceeded 30,000 or suffered an abrupt >50% consecutive drop through day 21. Twenty-five of the 60 primary wells crossed the high-count threshold elsewhere on the plate.

The pooled 3/2 to 4/2 productivity ratio was smaller, **3.668**. One 4/2 well accounted for over half its group's day-21 objects. The two statistics answer different questions. A pooled yield describes output per starting object and gives large cultures their full weight. A mean log ratio describes the typical multiplicative change across wells. Selection of survivors, earlier reseeding and loss of material mean neither estimates descendants per cell present before the first treatment.

A common multiplier applied to release counts cannot fit the pooled 3/2 and 4/2 data without allowing at least ±0.469 log₂ error in each input and output. For all three groups ending in two weeks, this rises to ±0.726. Across all ten histories the requirement is ±1.213. Splitting wells at median density (5,365) does not improve the latter fit. All three focal histories are below that cutoff. This rejects a particular equal-productivity restriction under the stated errors. It leaves local density, unobserved viability, nonlinear interactions and stochastic loss of founders open.

[Paired comparisons](../../results/cx010/matched.tsv) · [Pooled counts and yields](../../results/cx010/pools.tsv) · [Joint tests](../../results/cx010/joint.tsv)

## 3 · Does the difference last?

After the day-21 discovery, we locked day-28 and day-33 predictions. The focus comprised all 24 wells seeded at 4K with a last interval of one or two weeks. The first scoring pass filtered on 4K alone, also counting 2/3. We restored the locked 24, asserted their identities and retained the 30-well analysis under `all_4K`. No forecast changed.

| History | Day 28 from release CH | Day 28 updated slope regression | Day 28 limited trend | Day 28 observed | Day 33 limited trend | Day 33 observed |
|---|---:|---:|---:|---:|---:|---:|
| 4/2 | 0.620 | −0.067 | −0.947 | −0.994 | −0.796 | −0.384 |
| 3/2 | 0.757 | 2.668 | 2.456 | 2.838 | 2.971 | 3.503 |
| 2/2 | 0.809 | −0.735 | −1.789 | −1.257 | −1.834 | −1.031 |
| 2/1 | 0.504 | −0.444 | −1.615 | −1.330 | −1.815 | −0.848 |

All entries are means of log₂ change since release. The predicted persistence of an advantage over **both** other two-week-ending groups by at least 1 log₂ held. The differences were 3.83 and 4.10. This verifies persistence of a discovered contrast in later frames. It does not identify a causal first-interval effect.

The updated regression improved on snapshot by 0.215, below the 0.25 threshold. Adding schedule worsened its error from 0.751 to 0.772. Two simpler rules did better. Directly continuing the last three days of log growth gave 0.460 MAE and limiting positive growth toward 40,000 gave 0.445. The latter had bias −0.288, 87.5% coverage at width 1.36 and 0.415 error with a 30,000 endpoint ceiling. At day 33 its error rose to 0.698. Across the **whole** primary plate, slope regression did better than limited extrapolation at day 28 (0.371 vs 0.515). The best rule depends on density and the population evaluated.

The four named same-history calls were deliberately risky. F9 and G9 were predicted to double, B9 and D9 to fall short. Gains were +2.21, +0.79, −0.43 and −0.28. G9 missed. Direct and limited extrapolation called none of the four doublings, missing F9. Over the 24 wells each simple rule got 23 right, detecting nine of ten doublings. F9 subsequently lost more than half its count between adjacent frames after day 28.

A fixed-rate mixture implies log-convex growth. The sharper [moment envelope](demonstrations.md) also bounds acceleration. Among 21 focus wells staying below 30,000 through day 28, 11 fell below the exact lower bound, two remained below with ±0.10 log₂ uncertainty and none with ±0.25. At the latter tolerance the mean interval across the 24 wells spanned 3.74 log₂. This weak restriction cannot discriminate ordinary growth from delayed recruitment at that precision. Crowding can invalidate fixed growth rates.

[Late forecasts](../../results/cx010/late_forecasts.tsv) · [Individual increments](../../results/cx010/late_observed.tsv) · [Paired errors](../../results/cx010/late_errors.tsv) · [All scores](../../results/cx010/late_scores.tsv) · [Bounds](../../results/cx010/shape_scores.tsv)

![Release contrast predictions, late forecast errors and matched trajectory controls](../../results/cx010/forecasts.png)

**Figure 2.** A includes the unsupported one-week effect in BT474, where the model drops that indicator. B compares forecasts of the same endpoint. C and D include one new transfer plate and six exploratory reanalyses. In D the closer matching condition changes who is eligible. [Vector PDF](../../results/cx010/forecasts.pdf) · [Editable SVG](../../results/cx010/forecasts.svg)

## 4 · Can a recent trend travel to another plate?

**GH1815** has a common 100 nM final dose after different prior doses. The primary extrapolation at elapsed 574.55 h predicted the next 168 h. Error was 0.536, against snapshot 0.749 and persistence 1.106. The unrounded gain of 0.212 fell short, with 0.189–0.252 across prior-dose deletions. The gain was 0.183 after shifting both times six hours. Removing the offset changed direct error to 0.537. A secondary fitted slope model gave **0.459** but detected only 10 of 41 doublings. The two-rate mixture detected all 41 with two false positives but had 0.687 log error. Choosing an accurate mean and finding every fast-growing well are distinct decisions. A simultaneous zero at 662.67 h in all 60 wells, surrounded by substantial counts, suggests a frame artifact. It lies between the input and target windows. Nineteen wells reached 30,000 in this interval.

Direct extrapolation uses seven times the daily log slope from the preceding three days. Below, predictions and observations are mean weekly log₂ increments. Coverage is for a nominal 80% interval of full width 2.122. The last column gives the preselected matched difference in increments within each plate, predicted then observed. Each pair shared schedule and had similar current counts.

| Plate | Wells | Predicted | Observed | Direct MAE | Snapshot MAE | Coverage | Matched pair and contrast |
|---|---:|---:|---:|---:|---:|---:|---|
| **1815, new** | 60 | 0.719 | 0.864 | 0.536 | 0.749 | 90% | D8−C8 +0.70 → +0.31 |
| 1910, reused | 60 | 0.371 | 0.817 | 0.664 | 0.483 | 82% | F3−B2 +0.68 → −0.60 |
| 1911, reused | 60 | 0.373 | 0.506 | 0.317 | 0.917 | 97% | B10−E11 +0.82 → +0.73 |
| 1919, reused | 60 | 0.235 | 0.534 | 0.568 | 0.530 | 92% | F5−B4 +1.74 → +2.13 |
| 1920, reused | 60 | 0.257 | 0.501 | 0.310 | 0.373 | 97% | F3−F2 +1.74 → −0.75 |
| 1907, reused | 24 | 1.210 | 0.547 | 0.679 | 0.579 | 79% | F6−C6 +0.47 → −0.16 |
| 1908, reused | 60 | 0.436 | 0.741 | 0.443 | 0.705 | 95% | D4−G4 +1.19 → +0.24 |

Only four of seven matched directions were right and all difference bands included zero. On GH1815, reassigning slopes to other wells in the same prior-dose group raised MAE from 0.536 to 0.573. Among 29 wells with close same-dose partners the change was 0.563 to 0.615. Across all seven plates, mean losses were 0.503 versus 0.698 before matching and 0.461 versus 0.497 after matching on count (250 eligible wells). The latter gain is just 0.037 log₂. These are different eligible sets. This control gives little support for a large individual history signal once schedule and current level are similar.

**Exploratory only.** At imaging days 29–36 direct slope beat both simple baselines on three of the six reused plates, short of the required four. Across the seven plates it detected 75 of 139 normalized doublings with 17 false positives. Earlier data corrections matter. Raw counts yielded just one doubling each on GH1919 and GH1920, against 15 and five normalized. Despite differences below 0.002 log₂ in forecasts, endpoint increments changed by as much as 2.24. The exact timing relative to the final pulse also varies on these plates.

[All forecasts](../../results/cx010/transfer_forecasts.tsv) · [History means](../../results/cx010/transfer_history.tsv) · [Errors and doubling calls](../../results/cx010/transfer_errors.tsv) · [Score summaries](../../results/cx010/transfer_scores.tsv) · [Matches](../../results/cx010/transfer_calls.tsv) · [Re-pairings](../../results/cx010/transfer_control.tsv) · [Raw crosswalk](../../results/cx010/overlap.tsv)

## 5 · A new experimental prediction, conditional on two hidden fates

A viability-only explanation would require the viable fraction in 4/2 to be at most **27.3%** even if every 3/2 object were viable, assuming the endpoint measures reproductive output and each viable founder has the same mean yield. Allowing ±0.10 log₂ reading error raises the ceiling to 36.0%. Retained nonreproductive material can break this link. Direct viability and actual family counts are needed.

More generally, suppose there are two classes with arbitrary shared mean recovery profiles. Only their proportions vary. Additivity implies that one normalized trajectory lies between the others with **one constant coordinate**. We tried all three possibilities and allowed each pooled reading independent multiplicative uncertainty. Through day 21 only 4/2 could be interior at either of the two error allowances. At ±0.10 log₂, for adjusted normalized yields,

$$
R_{4/2}(t)=wR_{3/2}(t)+(1-w)R_{2/2}(t),\qquad 0.108\le w\le0.261 .
$$

This [post-score mathematical result](demonstrations.md) uses all daily readings. Neither reference must be pure. The interval widens to 0.023–0.475 at ±0.25. Changing measurement windows or using corrected counts gives similar limits at the smaller allowance. Omitting the row with the most productive 4/2 well gives 0.002–0.078. The full row-deletion envelope is 0.002–0.357. These are deterministic compatibility intervals, not sampling uncertainty. The tighter model fits through day 28 but fails by day 33 when crowding and a discontinuity complicate interpretation. [Feasibility results](../../results/cx010/profiles.tsv)

**Proposed test.** Repeat the three schedules in independently prepared cultures, randomize positions, and preserve the original denominator. Measure release viability and follow every counted object through a common observation period. Define sustained family formation before viewing outcomes, count zero-output objects and distinguish lost tracks from zero descendants. Record family size, death and delayed first division. Fit the coordinate from counts before opening family outcomes. If the probability of founding a sustained family is also a shared class-specific property, its three group means must have the **same coordinate**. For illustrative reference probabilities 0.50 and 0.10, the corresponding full-data 4/2 prediction is **0.143–0.204**. These probabilities have not been measured. Recompute the bounds in repeats and include culture-level uncertainty before rejecting a mechanism.

## Priority and prior art

* [Gross et al.](https://doi.org/10.1038/s41467-023-39122-z) already model phase-specific delays, death and antagonism. [Continued palbociclib during recovery](https://doi.org/10.1038/s41388-019-1102-1), [prolonged arrest](https://doi.org/10.15252/embj.2021108599) and [synchronization before drug challenge](https://doi.org/10.1016/j.ebiom.2021.103396) establish distinct mechanisms and endpoints. They do not measure the missing AU565 joint washout.
* [Howard et al.](https://doi.org/10.1371/journal.pcbi.1009104) already showed interval dependence, delayed recovery and non-recovery in this experimental program. [Schedule modeling](https://doi.org/10.3389/fmolb.2022.972146) reports better control at shorter intervals and [weekly imaging updates](https://doi.org/10.1080/15384047.2024.2321769) already improve prediction in MCF7. Our null result concerns transferable incremental forecast value and does not refute interval effects.
* [Multistate modeling](https://doi.org/10.1038/s41598-018-30467-w) previously tested known MCF7 mixtures. A [lineage preprint](https://doi.org/10.1101/2025.03.18.643980) reports varied responses within persisting clones in a different breast cancer model. The linear and moment inequalities are established mathematics. The application here is a sharp, error-aware coordinate for **another readout** in a specified schedule trio, alongside a documented failure of the simple rechallenge rule.

**Decision.** Prioritize randomized replication and linked reproductive fate over choosing a dosing interval. The observed divergence and the limited utility of recent growth require no intracellular memory. A reproducible violation of the family constraint would motivate more cell states or environmental mechanisms. A reproducible gain from the regimen beyond those measurements on new cultures would raise the priority of a history-dependent mechanism. Neither patient benefit nor a therapeutic window has been established.

---

**Reproducibility.** The [source ledger](access.tsv) accounts for 13,861,972 scientific HTTP bytes, including discovery, unsuccessful requests and response/request headers. An additional 1,292,899 bytes of prior numerical inputs were reused from verified local cache. No dependency download, GPU or incremental spend. Git and transport overhead are separately unmetered. The [checkpoint](CHECKPOINT.md) records CPU and verification. An isolated GitHub clone with the study outputs removed regenerated all tables, figures and the PDF byte for byte from the verified cache. The test suite passed 101 tests. These are computational checks. No independent biological experiment was performed.
