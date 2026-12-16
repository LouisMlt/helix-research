# When a shrinking population leaves more cells behind

**Helix CX-009 · 16 December 2026 · Distribution-driven therapeutic discovery**

[Four-page research note](note.pdf) · [LaTeX](note.tex) · [Mathematical demonstrations](demonstrations.md) · [All quantitative outputs](../../results/cx009/) · [Data and reproduction](reproduction.md) · [Checkpoint](CHECKPOINT.md)

## Main finding

In HER2-positive AU565 breast cancer cells, **adding 50 nM palbociclib to 30 nM gemcitabine left 3.40–4.18 times as many counted nuclei at 96 hours as gemcitabine alone**, across three runs [1]. Counts could still decline from their starting value. The comparison is between two exposures at the same time. The additional output appeared both inside and outside reporter-defined G1.

A mechanism in which all protected cells remain in G1 and the other cells respond at least as strongly as on gemcitabine alone requires a minimum G1 fraction. We derived and sealed this prediction from the counts before reading the paired phase outcomes. For palbociclib at the above dose the bound averaged **85.7% G1**, versus **57.8% measured**. All 11 assessable high-dose comparisons including lapatinib missed their respective bounds by more than ten percentage points (pp). Protection can be transient. Drug sensitivity, division history or marker behavior could also change. The data do not identify which.

**An experimentally discriminating prediction.** If counted cells are viable and their subsequent expected reproductive output depends only on terminal phase, the palbociclib combination above should leave at least **2.57 times** the expected absolute output after drug removal, even allowing arbitrary differences in productivity *between* phases. To leave less output, at least one phase would have to lose more than **61–71%** of its per-cell productivity compared with that same phase after gemcitabine alone, depending on run, or a different assumption would have to fail. The threshold is derived after scoring. Colony formation and long-term combination regrowth were **not** measured.

**Therapeutic interpretation.** This is evidence against an attractive strategy for these cells under these conditions. G1 blockade can preserve a large population during treatment. A separate earlier paper already describes antagonism [1]. The contribution here is a quantitative restriction on how the extra population could arise and what would be required to reverse its ranking. No selective therapy, acquired resistance mechanism or clinical benefit has been demonstrated.

![A mechanism schematic, observed dose contrasts, required and measured G1 fractions, and phase-resolved yields](../../results/cx009/shelter.png)

**Figure 1.** A depicts hypotheses. B shows within-run log count ratios averaged across runs, with ranges. Positive values mean higher count after adding the partner. The x positions denote tested concentrations. In C each open square denotes a conditional minimum and each filled circle the separately scored G1 fraction. D shows the two measured phase yields relative to the single drug. C and D reuse the same runs, with AU009 absent for lapatinib plus 30 nM gemcitabine. [Vector PDF](../../results/cx009/shelter.pdf) · [Editable SVG](../../results/cx009/shelter.svg) · [Figure code](../../src/cx009_figure.py)

## What was known and what was withheld

The [independent brief](independent/brief.md) went to a fresh context without Helix history, repository address or the proposed distribution hypothesis. Its [initial candidate record](independent/candidate-lock.md) was timestamped 15 December at 07:35:35 UTC and pushed at `0b5f0e5` before comparison. Isolation was by context and instruction on a shared filesystem. The investigator did not receive Appendix A. A usage interruption ended its follow-up after input collection. The coordinator, who knew prior science, implemented and scored the models. This supports independent initial hypothesis generation only.

The independent investigation chose **recovery after doxorubicin washout** [2]. Its hypotheses included delayed release, static survivor composition, rare founders and handling artifacts. The coordinator selected **tracked family output** [3] and **combination count and phase response** [1]. The observations and clocks differ, so no common likelihood or overall model ranking is appropriate.

The previous [CX-008 report and exact tables](../cx008/scientific-report.md) were prior evidence. Its 2.21 pp acute death error required combination misalignment measurements. The nearly tied one-loss alternative, small movie samples, weighting sensitivity and opposing synthetic redistribution signs preclude using that fit as a law of offspring. Earlier [palbociclib work](https://github.com/LouisMlt/helix-research/blob/183a877ee9e735eaa38b896878430d100121f55a/reports/cx004/scientific-report.md) concerned PRMT5-selected lung models. Neither context supplies parameters here. The present analysis changes the phenotype, intervention and time horizon. It does not resolve chromosome loss, CENP-E, STMN2, MATCAP or PRMT5 mediation.

### Sequence of retrospective tests

All numerical forecasts were pushed before scoring their respective reserved measurements. Public methods, qualitative results, dose labels and some captions were known. The [inventory](inventory.md) and individual locks document prior exposure. No claim of prospective experimental replication.

| Test and information available | Protocol | Forecast commit | Outcome commit |
|---|---|---|---|
| W · Separate training plates and seven days after washout in all held schedules | [W](washout-lock.md) | `3e1e91b` | `286d56d` |
| W2 · Fourth week, chosen after seeing day 21 | [W2](late-lock.md) | `ec32671` | `c24667d` |
| W3 · Fifth week, chosen after day 28 | [W3](w3-lock.md) | `6d9a6ef` | `594559d` |
| L · Two training runs. S · phase contrast discovered in those runs | [L](lineage-lock.md), [S](state-lock.md) | `74707aa` | `037da09` |
| P · Single agents and controls only. Rank question chosen from forecasts | [P](pair-lock.md), [rank](rank-lock.md) | `0f20f30` | `19089a9` |
| P2 · Counts and separate drug phases known. Dual-drug terminal fractions withheld | [P2](shelter-lock.md) | `c50bcd1` | `d382eb1` |
| E · Other plate codes, only first 96 frames of tracked families | [E](extension-lock.md) | `b4ca33d` | `0272930` |

## 1. Can we predict an intervention from its component drugs?

Gross et al. [1] measured a cell-cycle reporter and normalized nuclear counts every half hour. We used AU00901, AU01001 and AU01101, each with two matched plates. The [plate map](inventory.md) defines 14 individual exposures, two vehicles and 32 combinations. We compared the median counts over 92–96 h to the first hour within each well, then divided by the equivalent change in its plate's vehicle. Drug effects are base-two logarithms of these relative yields. Lower means fewer nuclei. Doses are nominal nM. These are imaging-based population readouts, without a direct count of reproductive survivors. The 72-hour endpoint uses 68–72 h.

The AU009 plate 2 D1 record is one at baseline followed by 192 zeros, making its initial median zero. It was unscorable by the stated rule, also omitted by the original authors. We scored 95 of 96 dual-drug records per horizon. We average errors over runs within a dose pair and then over dose pairs, avoiding unequal weighting from this missing well. One well per condition per run, shared vehicles and repeated use of single agents limit inference. The two AU565 studies share investigators, system and possible single-drug source material. Their well identifiers differ. We make no cross-laboratory claim.

### Count forecasts from singles

For a putative G1 blocker A and stress drug B with separate log effects $a,b$, the occupancy law predicts $a+s b$, with $s$ the ratio of average fractions outside G1 on A and vehicle from 12 h to readout, capped at one. Time-varying attenuation uses corresponding 12-hour increments. The fixed version sets $s=1/2$. These versions use the stronger effect for two blockers and add the log effects of two stresses. The terminal model multiplies within-phase yields before adding them. See the [complete specifications](pair-lock.md) and [input effects](../../results/cx009/pair_singles.tsv).

| Model | 96 h MAE | 96 h signed error | 72 h MAE |
|---|---:|---:|---:|
| Fixed half of the stress effect | 0.301 | +0.040 | 0.224 |
| Measured occupancy | 0.413 | −0.120 | 0.268 |
| Time-varying occupancy | 0.431 | −0.143 | 0.280 |
| Stronger plus half the weaker effect | 0.468 | −0.199 | 0.304 |
| Stronger single | 0.474 | +0.041 | 0.334 |
| Mean log effect | 0.513 | +0.477 | 0.416 |
| Bliss on counts | 0.566 | −0.438 | 0.332 |
| Independence within terminal phase | 0.572 | −0.416 | 0.365 |
| Blocker rule with full stress effect | 0.609 | −0.359 | 0.350 |

[Forecasts](../../results/cx009/pair_predictions.tsv) · [Measured contrasts](../../results/cx009/pair_observed.tsv) · [Scores by run, exposure family and plate](../../results/cx009/pair_scores.tsv) · [Individual dose pairs](../../results/cx009/pair_means.tsv)

The fixed rule improved on the best ordinary comparator by 0.167 log₂ units, exceeding the 0.1 criterion with the same direction in all three runs. Error was 0.298 using only fully observed pairs, 0.279 using a common vehicle, and 0.250 weighting drug families equally. Among the 56 assessable blocker–stress records alone it scored 0.248 versus 0.289 for the simple midpoint, a smaller improvement. A coefficient of one half here is a forecast rule. It has no direct interpretation as a fraction of protected cells.

### A consequential error and a successful directional prediction

For positive single-agent suppression magnitudes $A_L>A_P$ on lapatinib and palbociclib, the occupancy rule switches the predicted order when $(s_P-s_L)G>A_L-A_P$, where $G$ is gemcitabine's log₂ suppression. It forecast such a switch between 5 and 30 nM in every run. The two blockers' combinations are on the **same plate**, so vehicle normalization cancels. Measured log₂ lapatinib-to-palbociclib count ratios averaged −0.476, −0.602, −0.678 and −0.656 at 5, 10, 17 and 30 nM. The forecast at 30 nM was positive in both assessable runs. **Neither switched.**

| Added agent | 5 nM gemcitabine | 10 nM | 17 nM | 30 nM |
|---|---:|---:|---:|---:|
| Lapatinib 100 nM | −0.672 | −0.190 | +0.538 | +1.334 |
| Palbociclib 50 nM | −0.196 | +0.412 | +1.217 | +1.915 |
| Doxorubicin 20 nM | −0.852 | −1.050 | −0.637 | −0.104 |

Entries are mean log₂ ratio versus gemcitabine alone. The predeclared secondary lapatinib comparison passed the 0.25 log₂ mean protection criterion at both high doses. One 17 nM run gave only +0.24. At 72 h the corresponding 17 nM mean was −0.026. Timing matters. The original paper describes antagonism at three of four doses [1]. This explicit relative-yield definition gives positive mean contrasts at two of four, also after [alternative smoothing](../../results/cx009/smooth_check.tsv). We do not assume equivalence to the authors' grouping, baseline or summary. For comparison, the palbociclib plus 30 nM gemcitabine mean log₂ fold change **from its own starting count** was approximately −0.15. An increase relative to gemcitabine need not mean net expansion. [Run-level contrasts](../../results/cx009/pair_rank.tsv)

## 2. Is an arrested subpopulation sufficient?

Let $x=Y_G$ be gemcitabine's relative yield and $R=Y_{AG}/Y_A$ its effect with a blocker, each $Y$ normalized to vehicle. A protected fraction $z$ of the output under A contributes $h\le z$. The exposed remainder can contribute at most $x(1-z)$. The assumptions concern potential *output*, allowing heterogeneous founder productivity. They require a shared exposed-response ceiling and exclude amplification of shielded output. If all protected output remains in G1 and its observed fraction is $F$,

$$
R\le h+x(1-h),\qquad F\ge h/R\ge L(x,R)=\max\left(0,\frac{R-x}{R(1-x)}\right).
$$

This sharp restriction uses $0<x<1$ and $0<R\le1$. [Proof, sharpness, and tradeoff under relaxed assumptions](demonstrations.md)

| Combination with gemcitabine | Runs | Mean required G1 | Mean observed G1 | Mean deficit | Required relative exposed ceiling $x'_{\min}/x$ |
|---|---:|---:|---:|---:|---:|
| Lapatinib + 17 nM | 3 | 71.7% | 40.7% | 31.0 pp | 1.25–2.46 |
| Lapatinib + 30 nM | 2 | 85.7% | 41.5% | 44.2 pp | 3.22–3.40 |
| Palbociclib + 17 nM | 3 | 78.6% | 47.8% | 30.7 pp | 1.71–2.33 |
| Palbociclib + 30 nM | 3 | 85.7% | 57.8% | 27.9 pp | 2.33–2.68 |

Averages are calculated from each run before rounding. **If the exposed ceiling holds**, at least $(L-F)_+$ of combination output must have avoided that restriction and ended outside G1. **If protection remains confined to G1**, the effective ceiling for other cells must instead rise to at least $R(1-F)/(1-RF)$. Neither alternative is uniquely necessary when both can change. Classification error, altered gemcitabine uptake or metabolism, longer transit through S, delayed death and shared well effects are viable rivals.

The minimum deficit was 14.5 pp. All 11 also violate the weaker $1-x/R$ bound. Ten of 11 still exceeded 10 pp after jointly decreasing $R$ by a factor $2^{0.1}$, increasing $x$ by that factor and raising $F$ by 5 pp. All 11 exceed 10 pp with a common vehicle, at the final frame alone and after the authors' 41-frame cubic smoothing with raw relative counts. At 72 h ten exceed 10 pp and one changes sign. These are stress tests, not estimates of measurement noise. The closest numerical phase comparator at 96 h was gemcitabine's own fraction (7.87 pp MAE), followed by the halfway log-odds rule (8.84), blocker alone (12.34), multiplied phase odds (12.62), the minimal G1 prediction (32.50) and the residual mixture (40.59). The main test is the inequality. A point close to a lower bound is not required under the null.

[Pre-score restrictions](../../results/cx009/shelter_predictions.tsv) · [Each well and sensitivity](../../results/cx009/shelter_test.tsv) · [Phase scores](../../results/cx009/shelter_scores.tsv)

### Distinguishing mean exposure from its distribution

In a separate exploratory model, a cell-output unit with fractional effective access $U\in[0,1]$ retains $x^U$. Holding its mean $m$ fixed gives the sharp interval

$$
x^m\le E[x^U]\le1-m(1-x).
$$

The endpoints concentrate $U$ at the mean or distribute it between zero and one. For **every** 17 and 30 nM palbociclib–gemcitabine record the yield exceeded even this upper limit if $m$ equals the measured non-G1 occupancy ratio. The excess survives the two adverse ratio shifts. At 30 nM the implied mean must fall by at least 11.5–19.1 pp from the proxy. This rejects the specified occupancy-to-access link even allowing arbitrary shape. No direct measurement of access or injury is available. The [fixed-law test across four doses](../../results/cx009/static_access.tsv) is more sensitive to low-dose noise and cannot identify the distribution.

### What would distinguish a less productive residual population?

The following analysis was developed **after** the paired phase test. Put $D=Y_{AG}/Y_G$ and let $F,f$ be the G1 fractions with and without A. Phase-specific count ratios are $d_1=DF/f$ and $d_2=D(1-F)/(1-f)$. With common nonnegative expected future outputs per counted cell $k_1,k_2$, a positive reference and no density interference,

$$
\frac{\mathrm{future\ output}_{AG}}{\mathrm{future\ output}_G}
=\frac{fk_1d_1+(1-f)k_2d_2}{fk_1+(1-f)k_2}\ \ge\ d_-=\min(d_1,d_2).
$$

The expectation ratio is a convex combination. The lower limit is attainable if only the less enriched phase is productive. It holds for arbitrary common phase-specific growth, including later transitions. It does not determine the probability of population extinction.

| Regimen | Range of $d_-$ | Minimum proportional loss of productivity needed in at least one phase to invert the order |
|---|---:|---:|
| Lapatinib + 17 nM | 1.14–1.58 | >12–37% |
| Lapatinib + 30 nM | 2.13–2.21 | >53–55% |
| Palbociclib + 17 nM | 1.66–2.28 | >40–56% |
| Palbociclib + 30 nM | 2.57–3.42 | >61–71% |

Each threshold is $1-1/d_-$ within a run. With history-specific competence ratios $c_i$, reversal requires $c_i d_i<1$ in a contributing phase. A deficit in one class may still be insufficient. If all counted cells in the combination were irreversibly damaged, the same count snapshots would permit complete reversal. Both phase ratios exceeded one across all nine simultaneous frame pairs per high-dose comparison. A joint allowance of 0.1 log₂ on $D$ and 5 pp on each fraction retained dominance in 10/11, with the weakest lapatinib 17 nM comparison losing it. A same-plate comparison to doxorubicin plus gemcitabine also favors larger counts in both phases in all 11. [Thresholds by run](../../results/cx009/memory.tsv) · [Same-plate alternative](../../results/cx009/memory_dox.tsv)

The informative measurement would follow absolute output per **original** population and phase-specific output per residual viable cell after removal. Equalizing residual cell numbers alone would remove the observed yield difference. Delayed reproductive failure within the same reporter phase could signal latent damage. It could also reflect a finer phase distribution, nonviable nuclei or density dependence. This is the distinction a follow-up must resolve.

## 3. What did actual washout reveal?

Howard et al. [2] recorded GFP-positive nuclear objects after doxorubicin pulses. The independent investigator proposed a held-out test of recovery after varying the drug-free interval. We trained on 360 wells from concentration and serial plates and withheld **all six interval plates**, 25 two-pulse schedules × 12 wells. Interval arms used MCF7 at 75 nM, BT474 at 35 nM and MDA-MB-231 at 200 nM. The endpoint was $\log_2(1+\text{count})$ after capping the median nuclear count at 30,000. We used trailing half-day medians or the last available value within one day, with no interpolation forward. We averaged absolute errors over wells, schedules within a line, then equally over cell lines. These are technical wells clustered by plate. Nuclear counts cannot distinguish clonogenic survival from persistent arrest.

![Washout predictions in three breast lines and treatment-sensitive lineage outcomes in AU565](../../results/cx009/transfer.png)

**Figure 2.** A compares forecasts issued at day 7. B uses later input and a different target, log of the schedule mean. Each point is a dose interval on one plate. C gives a directly falsified drug–phase contrast. D shows the run spread of conditional family loss predictions on different plates. [PDF](../../results/cx009/transfer.pdf) · [SVG](../../results/cx009/transfer.svg)

### Is early curvature informative?

| Model, given days 1, 4 and 7 | Day 14 MAE | Day 21 MAE |
|---|---:|---:|
| Linear, days 1–7 | 0.360 | 1.164 |
| Ridge with level, slope and curvature | 0.384 | 0.994 |
| Ridge with level and slope | 0.387 | 0.937 |
| Recent trend, days 4–7 | 0.396 | 1.361 |
| Current count | 0.413 | 0.985 |
| Ridge increment from level | 0.430 | 0.931 |
| Ridge final count from level | 0.465 | 0.951 |
| Static growing and declining subpopulations | 0.599 | 1.076 |
| Transfer two-pulse median increment | 0.719 | 1.367 |

No candidate met the prespecified 0.25 log₂ material improvement over the best simple forecast in the primary comparison. The fraction doubling from day 7 rose from 0.62% at day 14 to 27.04% at day 21 under the stated weighting. A near-zero call rate at day 14 therefore offers little discrimination. The day-21 increment forecast missed the doubling frequency by 28.7 pp when averaging individual calls, versus 27.0 pp for a call on the mean. Static mixtures had 25.4 versus 28.4 pp. No stable event advantage.

The 14-day linear error was 0.348 on novel gaps, 0.358 excluding abrupt losses, and 0.352–0.378 with ±4 h timing shifts. Omitting GH1908 let curvature beat linear extrapolation. One GH1920 day-18 dosing timestamp is approximate. An early truncated header display for GH1907 was corrected before scoring. The actual interval labels are present. Two measurements reached the cap at day 14 and 22 at day 21. In an exploratory ranking check, 7/43 within-plate schedule pairs swapped order between days 7 and 14. Linear extrapolation corrected four inversions and introduced three. No statistically independent pair count is implied.

[Calibration and fitted coefficients](../../results/cx009/wash_training.tsv) · [5,400 numerical forecasts](../../results/cx009/wash_predictions.tsv) · [Scores, changes of time origin and plate omissions](../../results/cx009/wash_scores.tsv) · [Coverage](../../results/cx009/wash_coverage.tsv) · [Inversions](../../results/cx009/wash_order.tsv)

### Static selection and fourth-week rebound

For arbitrary noninteracting types with fixed weekly multipliers $U$, weekly counts from day 7 satisfy $n_j=n_0E[U^j]$. Before saturation this implies $n_{28}\ge n_{21}^2/n_{14}$ using calendar-day subscripts. It also gives sharp upper limits for bounded $U$. Of 204 wells observed through day 28, 77 fell below this lower bound, 70 even after clipping. Across four time points, 49 required more than 0.1 log₂ change in at least one reading to permit log convexity, 16 more than 0.25. Excluding wells with large consecutive-frame drops or any ceiling reading left 29/170 and 6/170 respectively. A static law cannot exactly explain these data. Crowding below the chosen ceiling, reporter behavior, media exchanges, stochastic bottlenecks and changing rates remain alternatives. The allowances are deterministic.

Well-level day-28 MAEs were 0.514 for a 0.25 weekly declining multiplier, 0.525 recent trend, 0.562 logistic, 0.591 for the specified 0.50 multiplier, 0.638 longer trend, 0.704 for 0.75, 0.718 quadratic and 0.866 persistence. The mixture fallback was the recent trend when infeasible. Only 159/204 admitted the 0.50 version. No material individual improvement.

**A distribution helped on a different endpoint.** Forecasting wells separately and averaging their projected counts reduced error for the log of the mean count from 0.579 to 0.426. Eleven of 17 schedules improved. Omitting one plate at a time gave gains of 0.057–0.254. But a bias correction learned from other plates scored 0.468 and deliberately re-pairing unrelated wells within a schedule scored **0.337** after unblinding. Before clipping, the upward shift from individual extrapolation is proportional to the weighted variance of weekly growth multipliers. That variance can include measurement noise. Re-pairing removes information about persistent well identity and can increase the correction.

For four schedules still observed at day 35, the separately locked comparison gave 0.375 versus 0.766 for pooled counts and 0.692 after bias correction. The gain against pooled counts was positive in each line. Against bias correction it was positive in BT474 and MDA-MB-231 but negative in MCF7. One MDA-MB-231 schedule contributed a 1.09 log₂ improvement over pooling. These temporal extensions re-use known wells and favor short gaps. They do not independently establish a survivor type.

[Mathematical restrictions](demonstrations.md) · [Bounds](../../results/cx009/late_bounds.tsv) · [Day-28 errors](../../results/cx009/late_scores.tsv) · [Schedule means](../../results/cx009/late_schedules.tsv) · [Additional contrasts and day 35](../../results/cx009/w3_scores.tsv)

## 4. Do sister outcomes predict loss of an entire family?

### Observed events and missing information

Mohammadi et al. [3] tracked AU565 families by hand. We reconstructed the binary trees from the public worksheets, grouping by physical AU00601, AU00701 and AU00801 prefix rather than by a loader that interleaves control files. We included all populated roots, without selecting families for reaching a minimum size. There was one empty training template and no rejected populated trees. At frame 180, about 90 h, a living undivided root counted as one. Divisions increased count by one and deaths decreased it by one. The final experimental frame codes censoring. We checked this accounting by recursive subtree counts. Pre-existing exclusion of untrackable or incomplete families can affect estimates. A terminal count of one cannot distinguish arrest, slow cycling, senescence or later death.

We retained A3 and A5 controls, B6/C5/D5 lapatinib and C3/C4/D3 gemcitabine. We use codes because labels such as `uM` in variable names conflict with article nM units, and low lapatinib annotations differ. C5 and D5 correspond to 50 and 250 nM and gemcitabine to 5, 10 and 30 nM in [3]. This study included a drug refresh and must not be joined to [1] as if the same cells had been tracked.

### Transfer to a whole run

AU006 and AU007 contributed 675 and 474 founders, receiving equal weight in training. All 575 AU008 founders were reserved. Predictions below average equally over seven conditions. Full distribution error is the ranked probability score, the sum of squared cumulative probability errors over integer count thresholds, averaged over families. The targets are different, so columns have separate rankings.

| Forecast | Complete loss MAE, pp | At least four members MAE, pp | Ranked score |
|---|---:|---:|---:|
| Root death before division | 4.11 | 11.70 | 0.693 |
| Re-pair from different mothers | 6.72 | 9.95 | 0.685 |
| Independent, times pooled | 6.77 | 11.62 | 0.693 |
| Opposite daughter quantiles | 6.92 | 10.01 | 0.690 |
| Independent, 12 h division bins | 7.09 | 9.43 | 0.683 |
| Independent, 6 h bins | 7.41 | 8.76 | 0.681 |
| Mean-only Poisson | 9.19 | 11.80 | 0.716 |
| Actual pairs transferred | 10.68 | 6.47 | 0.682 |
| Matched daughter quantiles | 12.35 | 5.43 | 0.688 |
| Treatment-blind empirical | 13.48 | 24.62 | 0.906 |
| Mean-only geometric | 26.21 | 14.78 | 0.918 |

The root comparator assumes at least one living member after division and uses a shifted Poisson with rate floored at zero. It cannot reproduce the low training mean at D3. Its apparently strong transfer coincided with lower mortality in AU008. For example D3 complete loss was forecast at 66.3% by the paired law, observed 32%. The paired law overpredicted every arm. Its 10.68 pp error became 11.41 pp on treated arms alone, 10.37 and 10.99 pp using either single training run, and 9.5–12.7 pp on omitting individual test fields. Root-only error was 3.20 pp versus 8.07 pp paired at frame 144. The full-law scores of the leading variants are nearly tied. Neither the 5 pp gain nor the 2 pp pairing gain occurred.

**Dependence is real in the records without conferring a transfer advantage.** Among 1,724 founders, 1,337 divided by frame 180 and 109 subsequently lost both daughter subtrees. Let $q$ denote marginal loss and $\delta$ discordance of the two branches in one division-time stratum. Actual joint loss is $q-\delta/2$, compared with $q^2$ after drawing independently. Re-pairing leaves expected cell yield identical. The measured complete-loss fraction exceeded the split prediction in 20/21 arm–run groups, by 5.5, 5.4 and 5.4 pp at C4. This within-run diagnostic uses the same observed daughter marginals. Shared environment, correlated censoring and identity errors compete with heritable biology.

[All forecasts](../../results/cx009/family_predictions.tsv) · [Observed event counts](../../results/cx009/family_observed.tsv) · [All scores](../../results/cx009/family_scores.tsv) · [Dependence](../../results/cx009/family_dependence.tsv) · [Field sensitivity](../../results/cx009/family_omit.tsv)

### Two predictions that did not transfer

**Initial phase.** Comparing D5 with C4 in the first two runs suggested choosing gemcitabine for initially G1 founders and lapatinib for those already in S/G2. We locked that contrast after examining training outcomes. In AU008, D5 versus C4 complete losses were **6/36 versus 10/78** in G1 and **3/39 versus 7/47** in S/G2. Both signs reversed. The predicted interaction of +32.1 pp became −11.0 pp and remained negative under single-field omissions (−15.6 to −0.9 pp). At frame 144 the interaction was +7.7 pp. The four phase-conditioned risks had 10.79 pp MAE versus 6.61 phase blind and 5.49 with either common adjustment. For D3 the G1 versus S/G2 root death difference was +25.0 pp, below the predicted 30 pp. S/G2 family loss lagged G1 by 25.4 pp, outside the 10 pp allowance. No state-specific treatment choice survived.

**Later competence.** If each living member independently forms a colony with unknown common probability $p$, the chance of any colony is $1-E[(1-p)^N]$. We solved every cross-drug polynomial contrast. No paired interior crossing reproduced across both calibration runs. In AU008 B6 versus C3 crossed near 0.748 and D5 versus C4 near 0.913. Neither supplies a validated ranking. Perfectly shared competence instead gives $p\Pr(N>0)$, eliminating such interior switches. Different competence by treatment can reverse either direction. No clonogenic probability is estimated, and repeating this censored family law as a stationary branching process has no empirical basis.

[Phase forecasts](../../results/cx009/state_predictions.tsv) · [Denominators and outcomes](../../results/cx009/state_observed.tsv) · [Interactions](../../results/cx009/state_interactions.tsv) · [Scores](../../results/cx009/state_scores.tsv) · [Phase mixture](../../results/cx009/state_mixtures.tsv) · [Omissions](../../results/cx009/state_omit.tsv) · [Predicted](../../results/cx009/family_crossings.tsv) and [observed-law crossings](../../results/cx009/family_order.tsv)

### Can an early family census do better?

On the additional AU00602–00802 plates we reserved all 26 workbooks, 650 families in 11 run–well conditions. We kept anonymous codes because the public loader duplicates a treatment assignment. We forecast family disappearance at frame 180 from a frame-96 census, using the earlier plate series to estimate individual and phase-specific risks. These held interventions share run dates with the training data. Eighty families were already lost, 78 more disappeared. In ten of 11 coded arms paired loss exceeded the independent sister calculation, with one tie.

Condition MAE in pp, weighted equally within run then over runs, was **6.77** for constant family disappearance hazard, 7.17 for maximal shared phase-dependent loss, 7.93 independent phase risks, 8.13 count histogram, 9.25 common shared risk, 9.42 independent cell risks, 9.99 risk at mean surviving size, 10.20 bounded Poisson growth, 11.18 pooled risk with known losses, 11.50 persistence, 12.41 unadjusted Poisson estimate and 15.27 raw pooled mortality. The hazard forecast was $1-(1-z)^{180/96}$ from early loss $z$. Its MAE on dropping one field at a time ranged from 6.35 to 7.18 pp. No distributional model met the 3 pp material criterion. For individual families still alive, the shared phase model scored 0.1065 Brier versus 0.1153 for hazard and 0.1226 for independent cells. These modest differences do not identify a causal coupling.

[Early risks](../../results/cx009/early_rates.tsv) · [Forecasts](../../results/cx009/early_predictions.tsv) · [Condition totals](../../results/cx009/early_observed.tsv) · [All scores and Brier diagnostics](../../results/cx009/early_scores.tsv) · [Field sensitivity](../../results/cx009/early_omit.tsv)

## 5. Biological opportunities and limits

| Candidate, mechanism and context | Quantitative evidence or prediction | Closest rival and boundary |
|---|---|---|
| Palbociclib, CDK4/6 inhibition, concurrent with gemcitabine in AU565 | A 50 nM partner increased both phase yields at 17 and 30 nM gemcitabine. At 30 nM a phase-only future predicts at least 2.57-fold output in every run. Compare absolute regrowth and within-phase competence. | Persistent arrest alone is insufficient under the response ceiling. Delayed injury or altered nucleoside pharmacology could invert a later result. Neither RB1 dependence nor an acquired state was manipulated here. |
| Lapatinib, HER2/EGFR kinase inhibition, concurrent with gemcitabine in AU565 | At 100 nM the mean contrast changed sign between 10 and 17 nM gemcitabine. Both phases increased at high doses. Rank switching against palbociclib failed. | HER2 growth suppression, EGFR effects, changed exposure and dose-dependent transit are alternatives to a unique G1 pathway. Single-agent family selectivity also failed in a different experiment. |
| Doxorubicin, topoisomerase II and other DNA damage effects, 20 nM as a comparison | With 17 nM gemcitabine it reduced counts versus the stronger single in every run, by 0.40–0.82 log₂. Both phase yields were lower than with either blocker paired with that dose. | More direct injury or parallel toxicity can explain the result. The advantage attenuated at 30 nM. There is no matched benign-tissue comparison. |
| RB1-dependent differential protection, a prior therapeutic concept | Blume et al. [4] reported protection of murine intestinal organoids after palbociclib pretreatment and no corresponding protection in RB1-mutant Panc02.03 and SW837 cancer cells. | This is prior evidence with different tissues and timing. AU565 dual exposures demonstrate a risk of also protecting cancer-cell output. Matched human normal versus cancer selectivity cannot be inferred. |

**Selectivity and exposure.** A useful discriminator for proposed normal-tissue protection would measure whether a tumor also increases output in *both* phases. Total inhibition relative to untreated controls could hide this failure. The tumor phenotype, arrest competence, dose and order of administration must be distinguished. The organoid paper's underlying data are available by request, outside the public-file analysis. A phase I lapatinib–gemcitabine trial [5] and a different CDK4/6 inhibitor trial [6] document human co-exposure and toxicity. They cannot establish that the specific nominal culture concentrations, unbound exposure histories or interactions tested here are achievable or beneficial in tumors. Preclinical combination activity without a G1 arrest has also been reported with another CDK4/6 inhibitor [7]. No class-wide extrapolation, patient selection or regimen follows.

**What appears distinctive.** We searched experimental, translational and mathematical literature beyond the supplied reports. Queries and unsuccessful requests appear in the [ledger](access.tsv), especially `prior0`–`prior10`, `tit0`–`tit11`, `other0`–`other5` and `ref0`–`ref3`. Some returned no results or were rate limited. This is a targeted comparison, not a systematic novelty determination.

- Gross et al. [1] already used phase-specific progression and death rates to model combinations and described antagonism. We do not claim discovery of this pharmacology or superior performance to their fitted model. The new comparison here is a **minimum phase fraction for an entire set of protection models**, its signed violations in withheld measurements, and a quantitative within-phase reproductive deficit required for later reversal.
- Howard et al. [2] already modeled regrowth and schedule effects. The independent track challenges transfer across schedules and computes what arbitrary static mixtures can explain. Mohammadi et al. [3] inferred latent states and transitions from trees. Dai et al. [8] used sisters to study primed resistance. Our contribution is the matched-mean re-pairing comparison and its failure to improve a reserved run's family-loss prediction.
- Classic results on convexity, frailty, bounded moments and rearrangement [9–12] underlie the calculations. None of those general identities is claimed as new. Earlier chromosome models [13,14] concern different states. The actionable distinction here is that an increased cell count can sometimes be explained by changing the mix of phases, but a componentwise increase cannot be undone by any common linear phase response. Biology can still violate that response assumption.

## 6. Reproducibility and evidential status

All data are public, with pinned versions and exact SHA-256 values in the [ledger](access.tsv). The [reproduction guide](reproduction.md) documents selection, environment, commands, source limitations and tests. The analysis used deterministic Python array methods, SciPy numerical solvers, polynomial algebra, openpyxl for the native binary-tree layouts, a separate linear-program verification of sharp bounds and LaTeX for presentation. Discrete empirical laws, analytical restrictions and temporal splits were better matched to these questions than fitting an additional mechanistic likelihood with PEtab Select. All rankings concern the same endpoint within a comparison. No test outcome was used to retune its locked forecast. Reinterpretations and follow-ups are marked separately.

Combined scientific HTTP traffic was **10,758,710 of 50,000,000 bytes** across 231 attempts including failures. No new dependencies, GPU use or incremental spending. Git, platform and low-level network overhead are separate and unmetered. A fresh GitHub clone at [46e65d5](https://github.com/LouisMlt/helix-research/commit/46e65d58c959203f6a647ece6a2006f581bdf27e) regenerated the 54 tables, six figure files and four-page PDF byte for byte from 145 verified inputs. All 90 tests and 410 checksums passed. The [checkpoint](CHECKPOINT.md) records CPU use against the 900 s limit. This replay verifies computation only. [Integrity manifest](SHA256SUMS) · [Verification tests](../../tests/test_cx009.py) · [Rebuild script](../../scripts/cx009.sh)

The calculations concern public in vitro experiments. The 96-hour evidence is strongest for a **constraint on an explanation**, while the later therapeutic ranking remains unmeasured. The independent washout data show why that distinction matters. Substantial rebound appeared on a longer clock, even when early doubling was rare.

## References

1. Gross et al. Analysis and modeling of cancer drug responses using cell cycle phase-specific rate effects. *Nature Communications* (2023). [doi:10.1038/s41467-023-39122-z](https://doi.org/10.1038/s41467-023-39122-z) · [Versioned data](https://github.com/meyer-lab/DrugResponseModel.jl/tree/377638d2adde53065f995255a8636bd17b1a6cf4/data)
2. Howard et al. Breast cancer response dynamics following doxorubicin. *PLOS Computational Biology* (2022). [doi:10.1371/journal.pcbi.1009104](https://doi.org/10.1371/journal.pcbi.1009104) · [Versioned data](https://github.com/brocklab/Drug-Response-Dynamics-Model-Calibration/tree/d854c6524c0a65d705924bc2f9ff69e1c3fee1b8/Raw%20Data)
3. Mohammadi et al. A lineage tree-based hidden Markov model for cellular heterogeneity. *Communications Biology* (2022). [doi:10.1038/s42003-022-04208-9](https://doi.org/10.1038/s42003-022-04208-9) · [Versioned data](https://github.com/meyer-lab/tHMM/tree/5efb3ea1d8c00733d34ff8bb80ca71772495c3e0/lineage/data/LineageData)
4. Blume et al. CDK4/6 inhibition confers protection of normal gut epithelia against gemcitabine and the active metabolite of irinotecan. *Cell Cycle* (2023). [doi:10.1080/15384101.2023.2217003](https://doi.org/10.1080/15384101.2023.2217003)
5. van der Noll et al. Phase I and pharmacological trial of lapatinib in combination with gemcitabine. *Investigational New Drugs* (2015). [doi:10.1007/s10637-015-0281-z](https://doi.org/10.1007/s10637-015-0281-z)
6. Norman et al. A phase I study of the CDK4/6 inhibitor ribociclib combined with gemcitabine in patients with advanced solid tumors (2025). [doi:10.1038/s44276-024-00107-0](https://doi.org/10.1038/s44276-024-00107-0)
7. Gelbert et al. Preclinical characterization of the CDK4/6 inhibitor LY2835219 alone and in combination with gemcitabine. *Investigational New Drugs* (2014). [doi:10.1007/s10637-014-0120-7](https://doi.org/10.1007/s10637-014-0120-7)
8. Dai et al. Tracing back primed resistance in cancer via sister cells. *Nature Communications* (2024). [doi:10.1038/s41467-024-45478-7](https://doi.org/10.1038/s41467-024-45478-7)
9. Madansky. Bounds on the expectation of a convex function of a multivariate random variable (1959). [doi:10.1214/aoms/1177706203](https://doi.org/10.1214/aoms/1177706203)
10. Vaupel, Manton and Stallard. The impact of heterogeneity in individual frailty on the dynamics of mortality (1979). [doi:10.2307/2061224](https://doi.org/10.2307/2061224)
11. The truncated matrix Hausdorff moment problem (2012). [doi:10.4310/MAA.2012.v19.n1.a2](https://doi.org/10.4310/MAA.2012.v19.n1.a2)
12. Rearrangement inequalities (1972). [doi:10.4153/CJM-1972-093-x](https://doi.org/10.4153/CJM-1972-093-x)
13. Kimmel et al. Chromosome missegregation and population fate (2023). [doi:10.1371/journal.pcbi.1010815](https://doi.org/10.1371/journal.pcbi.1010815)
14. Elizalde et al. Modeling chromosome missegregation and selection (2018). [doi:10.1371/journal.pcbi.1006447](https://doi.org/10.1371/journal.pcbi.1006447)
