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

Entries are mean log₂ ratio versus gemcitabine alone. The preregistered secondary lapatinib comparison passed the 0.25 log₂ mean protection criterion at both high doses. One 17 nM run gave only +0.24. At 72 h the corresponding 17 nM mean was −0.026. Timing matters. The original paper describes antagonism at three of four doses [1]. This explicit relative-yield definition gives positive mean contrasts at two of four, also after [alternative smoothing](../../results/cx009/smooth_check.tsv). We do not assume equivalence to the authors' grouping, baseline or summary. For comparison, the palbociclib plus 30 nM gemcitabine mean log₂ fold change **from its own starting count** was approximately −0.15. An increase relative to gemcitabine need not mean net expansion. [Run-level contrasts](../../results/cx009/pair_rank.tsv)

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
