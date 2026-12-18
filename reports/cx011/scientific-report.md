# Can culture counts predict which cells rebuild a population?

**Helix CX-011 · Scientific report · 18 December 2026 UTC**

[Manuscript PDF](manuscript.pdf) · [LaTeX](manuscript.tex) · [One-page experimental brief](brief.pdf) · [Brief source](brief.tex) · [Proofs](demonstrations.md) · [Reproduction and immutable predictions](reproduction.md) · [Evidence ledger](inventory.md) · [Iteration record](iterations.md) · [Recovery checkpoint](CHECKPOINT.md)

## Answer and proposed contribution

**The tested trajectories did not outperform simpler measurements.** In an independent cisplatin movie the trajectory prediction of multicell success tied the last-count prediction. In experimental mixtures it lost to the nearest dose. Mathematically, even exact count histories can have different underlying family outcomes. No eligible data set provided the preferred independent washout test with complete founder tracking.

The evidence supports a **methods manuscript**. It connects a specific measurement decision to a biological alternative. Given separate counts of two overlapping groups of labels within each generation, we can identify the minimum number of wells needing joint verification to bound multicell output. We tested this by masking published family records. The same calculation shows why the set of records to inspect depends on the biological question.

**Prediction for a new experiment.** Deleting whole families, even preferentially deleting the largest, cannot create a one-cell family. At matched cell yield, partial loss within surviving families can. With four control profiles from OCI-8227 and an illustrative 65% relative yield, independent cell loss predicts **+0.138 one-cell families per assigned well** on average. Uniform deletion of whole families predicts **−0.222**. Any size-selective deletion-only model predicts at most zero change with equal detection and loading. Test this in pre-harvest images, then compare with post-harvest recovery. The prediction is conditional. The existing observations do not establish altered reproductive survival or a drug mechanism.

![Equal counts can represent different losses.](../../results/cx011/families.png)

## 1. What a count can identify

For original units sharing a defined landmark and follow-up, write $Y=PF$, with stochastic rows of $P$ and physically admissible shared class contributions in $F$. For two profiles a bracketed middle history must have the same weight $w$ in **every** additive readout,

$$
Y_M=(1-w)Y_S+wY_F.
$$

This transfers probabilities of at least two descendants and the entire family-size distribution, including extinction, if conditional laws are shared. Output per successful founder generally needs different weights. Equal terminal output of 0.628, for example, permits 15.7% four-cell families or 3.925% sixteen-cell families if all other founders leave zero. Repeated counts alone need not separate the constructions.

For $K$ profiles, $\mathrm{rank}[\mathbf 1,Y]\le K$. A rank test is necessary. A containing hull of admissible class profiles is also required. If the measured count columns and an intercept span the mixture space, a new outcome is determined where measured reference rows span the target row. This is a linear factor-model result with familiar regression equivalents. Weak reference separation amplifies errors. Three arbitrary admissible histories always fit three unrestricted profiles. A selective survival mechanism and an induced change can have exactly the same post-landmark law.

The [proofs](demonstrations.md) cover the simplex counterexample, a verified five-history three-type example, partial observations, denominator uncertainty, coupled bins, physical ranges, stability, selection versus induction and the algorithms below. [Prior work and exclusions](inventory.md) trace multistate models, PhenoPop, birth-death and plasticity models, ClonMapper, simplex geometry, matrix completion, partial identification, division-dilution methods and MultiGen. We claim no priority for affine rank, pseudoinverse transfer, precursor mass or Fréchet limits.

## 2. Discovery plate and real validation challenges

### The apparent contradiction in MCF7

[GH1830](https://github.com/brocklab/Johnson_Integrated_Modeling/blob/ab4630e91a912ca3407429a0b306e8e85aec7ca1/data/GH1830_MCF7_PredModel_3rd_Dose_Vary_Interval_v2.xls) records green objects per well. One unit need not be a viable clonogenic founder. Ten columns, B–G in each, map in order from column 2 to 11 to 4/4, 4/3, 3/4, 4/2, 3/3, 3/2, 2/3, 2/2, prior untreated and 2/1. All three focus columns were labelled 4K cells. Their first pulse dates in 2018 were 6, 13 and 20 November for 4/2, 3/2 and 2/2, then 4 December and a common pulse starting 18 December.

Imaging started at 18:45 on 16 December. Final 75 nM doxorubicin ran from 13:45 on 18 December to 13:40 on 19 December, **23 h 55 min**. Release is elapsed 66 h 55 min. The separate 69-hour aspiration annotation is 125 minutes later. Take each well's median in the preceding six hours and divide the pooled daily count by the pooled release count. Starting density, preparation, location and history remain confounded. Six wells are technical repeats.

| Pulse gaps in weeks | Column | Mean release count | Day 1 | Day 11 | Day 21 |
|---|---:|---:|---:|---:|---:|
| 3/2 | 7 | 3,727 | 0.657 | 0.4310 | 2.3032 |
| 4/2 | 5 | 3,412 | 0.649 | 0.3474 | 0.6279 |
| 2/2 | 9 | 4,302 | 0.695 | 0.3986 | 0.3078 |

Early fluorescent-object loss is substantial. Crowding can depress later counts, especially in the other arms. Final 4/2 counts ranged from 546.5 to 6,604.5. D5 accounts for more than half of the 4/2 pooled final total. There was no exclusion from the primary analysis.

* The day-21 coordinate 0.16042 predicts 0.40380 on the previously selected day 11. Observed 4/2 is 13.96% lower. A uniform **raw** $\log_2$ perturbation radius of **0.058756** suffices and is minimal over all three middle choices. At release and day 21 the central count must move down and both references up at the boundary. Day 14 must move in the opposite direction. These contacts follow from a positive dual certificate. [Every required shift](../../results/cx011/witness.tsv).
* Three- and twelve-hour windows give minima 0.05973 and 0.06136. The 69-hour convention gives 0.05031, the alternative exported sheet 0.04175. Under the inherited illustrative 0.10 allowance the coordinate spans 0.108–0.261, falling to 0.002–0.078 on omission of row D. [All orientations and leave-row checks](../../results/cx011/compatibility.tsv).
* [Independent technical comparison](../../results/cx011/noise.tsv) used same-line plates GH1820 and GH1831. Robust short-frame roughness, the median absolute second difference of log readings divided by $0.67449\sqrt6$, was 0.0084–0.0086. This proxy includes curvature and assumes white errors for its scale. Median across-column SD of six log readings was 0.065–0.068 at release, 0.155–0.321 at day 11 and 0.317–0.492 at day 21. None measures systematic error in a pooled history. No measured acceptance radius follows.
* [Search calibration](../../results/cx011/scan.tsv) sampled six complete residual trajectories from a random external column per arm, centered by that column's arithmetic daily means. Ten synthetic arms mix a declining curve and the same curve plus $2(t/21)^5$. Compare absolute log residuals for one middle history fixed in advance, scan visits, and then sort triples by the observed endpoint, trying endpoint and path coordinates. The largest of 120 triples and 21 days exceeded the original fixed discrepancy in 86.84% of null trials versus 6.00% for the fixed test. A fixed cutoff rejected 83.64% after that search. A separately calibrated maximum cutoff rejected 4.36%, detecting a 14% day-11 drop only 4.64% of the time and a 35% drop 84.92%. This is a synthetic illustration of selection, not a retrospective plate $p$-value.

### What transferred on new records?

[Protocols](design.md) and [time-ordered predictions](reproduction.md) document previous exposure to publications, scoring rules and masked fields. Only linkage or numerical outcomes specified there were withheld. This was retrospective masking by the analyst, without independent custody of the files.

**HCT116, common cisplatin challenge.** Using 394 paths we deduplicated 277 live IDs at frame 97 immediately before treatment. Young, middle and older groups were defined by 0–11, 12–23 and at least 24 half-hour frames since division. References gave $6/82$ and $16/100$ successes. Six anonymous counts through 72 hours projected the middle group beyond the segment ($w=1.274$). Clipping gave 0.160, tying terminal projection. Other forecasts were 0.117 by reference mean and 0.321 at the endpoint ceiling. The revealed middle group had 51 zeros, 27 singletons and 17 pairs among 95. No larger families. Anonymous division limits were 8–20 successes. The 0.019 error met the absolute target but failed the 0.025 comparative gain. The 4,000-draw descriptive span of 0.077–0.233 exceeded 0.15 width. Of resamples over 50 pre-existing lineage blocks, 66.05% extrapolated. No evidence of independent age preparations. Two path reappearances and one apoptosis discrepancy at frame 241 left the target unchanged under alternative masks and at frame 243. [Inputs](../../results/cx011/movie_inputs.tsv) · [Fates](../../results/cx011/movie_fates.tsv) · [Scores](../../results/cx011/movie_scores.tsv).

**Ba/F3, known recipes.** All four mixture groups at 1.25 μM imatinib were withheld. We used counts at 9 and 48 hours for the scored fold and retained 14, 14, 13 and 11 matched wells. Pure reference measurements at that concentration were allowed. The reimplementation of [PhenoPop](https://doi.org/10.1016/j.crmeth.2023.100417) used all training times with first-count offsets, two Hill-modulated exponential components, Gaussian error and two profiled scales. It follows the code's numeric thresholds (all training concentrations below 6, elapsed time at least 14 h for the second group), valid residual sums and nominal sample count convention. The positive rate-factor floor was $10^{-7}$. We used log EC50, bounded L-BFGS-B and analytical gradients checked by finite differences. Four successful solutions within 0.02 objective and 0.01 test-fold spread were required. The four fits took 29, 20, 20 and 186 starts. Some parameters reach bounds. Agreement among local solutions is no global optimality proof.

| Predictor | Mean absolute held-fold error |
|---|---:|
| Nearest measured dose (0.5 μM) | **0.145** |
| Segment projection | 0.246 |
| Two-donor least squares | 0.298 |
| PhenoPop refit | 0.368 |
| Nominal recipe with pure yields | 1.170 |
| Equal reference mean | 2.360 |

The best trajectory method failed the specified improvement. Estimated sensitive-share errors versus nominal recipes averaged 0.079 for PhenoPop and 0.126 for projection. Recovering a recipe and predicting a held dose are different tasks. The resistant pure fold was 8.44 at one density and 9.95 at the other. The actual fraction at first imaging can differ from seeding. Technical resampling used 2,000 within-dose draws for empirical methods. These challenges cannot stand in for common drug withdrawal. [Fit diagnostics](../../results/cx011/mixture_fit.tsv) · [Held responses](../../results/cx011/mixture_scores.tsv) · [Density check](../../results/cx011/dose_audit.tsv).

## 3. A different measurement changes the decision

![Joint reads, recorded contrasts, matched rivals and a prospective test.](../../results/cx011/evidence.png)

### Two tests on the same MultiGen archive

[Donada et al.](https://doi.org/10.1038/s41467-026-75250-y) studied clonal synchrony. Their Fig. 5e reports altered concordance with 5 nM JQ-1 in OCI-8227 at 72 hours and the paper reports no significant clonogenicity change. The new endpoint concerns recovered family counts. These analyses do not contradict that result.

**A, rejected.** With $m$ founders, binary division gives each generation-$g$ leaf weight $2^{-g}$. The first design packed these weights to bound the number of families containing two or more recovered leaves. It required 155 OCI reviews versus 161 for totals alone. The simpler divided/undivided split needed 159, precursor mass plus elementary constraints 155. A precursor mass point proxy had mean absolute group error 0.110 compared with 0.029 for the sharp midpoint. Four wells exceeded capacity before opening links. After opening, 17 wells had more than four families and seven missed their bounds. No within-family depth overflow was found. The four-slot premise failed. We retain the [failed plan](../../results/cx011/regions.tsv) and [scores](../../results/cx011/family_scores.tsv).

**A2, revised before outcome scoring.** The extra Y labels and poor anonymous performance led to a new [recording protocol](partial-lock.md). Encode CF, CV, VC and VI as $00,01,10,11$. Keep all represented wells, including 22 OCI wells with no retained cell. Within generation $g$ preserve the total $n_g$ and two separate positive counts $a_g,b_g$. Their sums are $n,a,b$. Each possible overlap $x$ gives possible code counts

$$
c=(n-a-b+x,b-x,a-x,x),\qquad
\sum_g(a_g+b_g-n_g)_+\le x\le\sum_g\min(a_g,b_g).
$$

Every integer occurs. Evaluate multicell count $K$, singleton count $S$, cells in multicell families $L=n-S$ and relative pairs across all feasible tables. The same count and margins can represent four one-cell families or two pairs. The algorithm retains the joint relationship between $K$ and $L$ when bounding $L/K$. For sums, one correct joint read removes that well's entire uncertainty width. Reading in descending width gives the minimum number of equal-cost reviews. A single overlap count per selected well is enough. An available third binary contrast counting unequal bits would identify every table immediately.

* We masked 1,229 distinct experiment–well pairs. Four-code estimates use 1,152 of 1,544 OCI cells, 744 of 744 in the two primary AML sheets, and 6,146 of 6,147 in cord blood. Wells are assessed together by source, experiment, time, original population and condition. Family keys did not span wells. Unique color and Family corresponded within each well.
* Target full width was 0.05 of four slots per represented well in each block. OCI used **12** joint reviews against 132 for total only, 102 for one bit and 31 for two pooled margins. The mean experiment-level reduction versus totals was 92.9%. The two alternative label layouts required 16 each. Same-sized random strata required $23.2\pm0.20$ reviews (Monte Carlo SE from 100 permutations). Generation structure contributed beyond arbitrary partitioning in this archive. [Plan](../../results/cx011/margin_plan.tsv) · [Permutation](../../results/cx011/permutation.tsv).
* Across sources the plan used 25 joint reviews versus 856 for totals and 122 for pooled margins. [All 37 saved intervals](../../results/cx011/sealed_test.tsv) contained the subsequent outcome. The matched random pairing point estimator slightly beat midpoint error in OCI, 0.0112 versus 0.0120 before review. No uncertainty guarantee follows for that point estimator. Coverage of the masked labels checks the algorithm and parsing. The ground truth derives from the same annotations and cannot establish a new assay.
* The exercise prices **records needing joint linkage**. Generation or coarse labels may themselves require full linkage. Against pooled margins the incremental cost of stratification per well must be below 0.086 of a review for the multicell task or 0.159 for exact singleton reporting. Where the raw labels already exist, use them. [Cost calculation](../../results/cx011/cost.tsv).

### What the families showed

| Experiment | Saved difference range | Observed difference | Mean size ratio among multicell codes |
|---|---:|---:|---:|
| OCI AD230109 | −0.103 to −0.019 | −0.062 | 0.805 |
| OCI AD230331 | −0.124 to −0.091 | −0.124 | 0.868 |
| OCI AD230406 | −0.138 to −0.059 | −0.109 | 0.829 |
| Primary AML S9k | +0.079 to +0.148 | +0.134 | 1.059 |
| Primary AML S9o | −0.026 to +0.011 | −0.011 | 0.995 |

Differences are JQ-1 minus PBS in $K/(4W)$ for $W$ represented wells. Ratios divide JQ-1 by PBS. AD230313 has no JQ-1 arm in this sheet. Conditional size ratios are post-score results. Even without reviews their generation-stratified upper endpoints in OCI are 0.987, 0.868 and 0.937. The ratios do not imply a causal drug effect. A sign reversal in S9k rules out a common observed direction. Two extra missing PBS blank wells or three cell recodings could threaten the weakest partial-review direction by conservative bounds. [Comparisons](../../results/cx011/comparisons.tsv) · [Joint limits and sensitivity](../../results/cx011/detection.tsv).

**All labels, post-score.** The excluded 392 OCI records are Y or Y+. At most one extra family occurred per well. With its separately reported count one can add the known contribution to both limits. We checked every reconstructed family multiset. The same 12 reviews guarantee an absolute width of 0.20 multicell families per well for all 1,544 cells. All 577 observed families enter. The full-label multicell changes per represented well are −0.347, −0.634 and −0.438 and the singleton changes are +0.100, +0.070 and +0.378. Adding a separate total carries information cost. [All-label analysis](../../results/cx011/auxiliary.tsv).

## 4. A falsifiable alternative and its strongest rival

Let $H_s$ be expected families of size $s$ per **assigned** well, $M_j=\sum_s(s)_j H_s$ the falling factorial moments and $R=M_2/M_1$ the mean other relatives per sampled cell. Independent thinning multiplies $M_j$ by $q^j$. Uniform whole-family survival multiplies every positive moment by $q$. Relative sibling burdens 0.738, 0.478 and 0.608 in the three OCI pairs appear to favor the corresponding relative cell counts 0.731, 0.469 and 0.678 over a ratio of one.

**Counterexample.** Allow survival to vary by family size. At matched cell yield, retaining the smallest families first minimizes sibling burden. Mixing that solution with uniform deletion exactly reproduces the observed first two moments in all three pairs. This also holds with the extra labels. An LP with both moments fixed excludes the observed third moment twice on empirical templates. Large families dominate it. These are compatibility calculations on observed counts, without population-level rejection. Under independent thinning, normalized generation and within-well pair composition should also be preserved in expectation. AD230331 shows a generation total variation distance of 0.268 for the four codes and 0.340 for all labels. A 10,000-draw within-arm well bootstrap allows unity for full-label pair sharing in all three comparisons. [Explicit deletion witnesses](../../results/cx011/selective_loss.tsv) · [Diagnostics](../../results/cx011/loss.tsv).

**Sharper consequence.** No whole-family deletion model starting from the same population can increase $H_1$. Independent retention instead predicts

$$
H'_1=\sum_{s\ge1}s q(1-q)^{s-1}H_s.
$$

At $q=0.65$, $H_1$ changes from 0.634 in control to 0.772 per well under independent loss versus 0.412 under uniform whole-family loss. Exact singleton reporting needs 46 OCI reviews with stratification versus 81 pooled or 171 with totals. The original 12-review policy targeted a different outcome. [Predictions](../../results/cx011/singletons.tsv) · [Read requirements](../../results/cx011/singleton_reads.tsv).

### Two checks against artefact

1. **Denominators.** The S9e sorted-cell table has six experiments. In three columns, paired recovered totals match the three OCI blocks uniquely (115/116, 64/48, 73/86). IDs differ. Subject to this unverified mapping, 175 control versus 190 treated sorted cells imply all-label singleton changes of +0.020, +0.005 and +0.084 per sorted cell. In the third pair the overall clonogenicity difference would be positive while multicell success decreases. The sign of an endpoint can depend on counting the singletons. No undocumented identity join enters the main results. [Crosswalk sensitivity](../../results/cx011/crosswalk.tsv).
2. **Recovery.** The authors' methods include microscopy followed by flow recovery and refer to inspecting wells containing cells. Fig. S1d yielded 41 controls with microscope counts 2–108. With 0.6 published recovery the [saved binomial limits](../../results/cx011/recovery_lock.tsv) covered 38/41. Recovered totals were 615 against 1,087 nominal cells, with one blank and no singletons versus 1.375 expected. Mean absolute error was 2.01 cells versus 2.07 for leave-one-out pooled recovery. One record has four recovered for three counted, impossible under exact denominators. This failure takes priority over all dispersion diagnostics. Omitting that row only for sensitivity gives 611/1,084 and 95% coverage. None of the ancillary tests crossed its prespecified significance threshold in 10,000 simulated null panels. [Control scores](../../results/cx011/recovery_score.tsv).

At constant independent detection probabilities with treated-to-control ratio within 5% of one, an upper bound on the false excess is less than 0.037 per well on the four fixed control templates. Thin the better observed arm to the other arm's sensitivity to obtain the bound. It is conditional on a correct detection model and control distribution. False positives, family collisions and correlated losses remain threats. The real control mismatch makes independent pre-harvest images especially important. [Observation sensitivity](../../results/cx011/capture_sensitivity.tsv).

## 5. Calibration, failure and experimental decision

![Prospective trial precision and the empty-well artefact](../../results/cx011/precision.png)

Simulation rates use 2,500 independent trials per scenario, giving at most one percentage point binomial Monte Carlo SE conditional on fitted thresholds and templates. This precision does not quantify the uncertainty of the calibration sources. Additional calibration panels are independent of test panels.

* [Path transfer](../../results/cx011/transfer_stress.tsv) simulated 600 founders per history with stochastic extinction and delayed death, two shared classes and measured external technical residuals. The standard middle mixture has 20% fast founders. Calibration used the 95% order statistic of absolute errors separately for the true mean and a new 600-founder sample. Under shared profiles the path MAE was 0.0259 versus 0.0310 for terminal-only. Mean coverage was 94.0%, width 0.150. Prediction coverage was 94.88%, width 0.164. The residual test rejected 5.48%. An induced history with the identical post-landmark law behaved similarly. With rare 24-cell families coverage dropped to 91.08%. At coincidence of expected count curves it collapsed to 20.96%. Broader calibration over valid weak and boundary cases restored 94.88% at coincidence but mean width reached 0.585, always above the useful threshold.
* Additional stress included a third stable type, shifted death delays, density-dependent saturation, normalization error, a plate effect and non-additive interactions. The narrow test rejected all simulated strong third-type, density and denominator shifts, but just 15.84% under interaction. Halving middle success and doubling the productive family's expected final contribution preserved mean counts. The test rejected 5.68% while mean coverage fell to 42.8%. No general claim of calibrated inference across mechanisms survives.
* [Masked records](../../results/cx011/mask_stress.tsv) resampled panels of 32 PBS wells with whole-family and independent cell loss. The deterministic intervals covered every intact panel. One random bit error in each nonempty well reduced ordinary coverage to 68.84%. The one-error union restored 100% in those trials at 17.67 reviews on average versus 2.24. It covered only 87.56% under label collision. Reviews are assumed capable of recovering the original truth. Directly verify labels before relying on singleton scoring.
* [Paired preparations](../../results/cx011/trial.tsv) were independent draws from four empirical PBS profiles with replacement, with separate control and test wells from the same profile. Exact conditional singleton distributions account for zeros and family size. For 12 pairs and 96 wells per arm, a positive lower two-sided 95% $t$ limit occurred 94.60% under cell thinning and 2.16% under selective deletion preserving all singletons. Omitting blanks raises the latter to 40.44%. Under cell thinning 5.4% were inconclusive. The mean interval had 95.44% coverage and width 0.156. The new-pair interval had 94.52% coverage and width 0.562. With a 0.037 artefact margin detection falls to 73.64%. At 32 wells, corresponding unadjusted and adjusted rates were 57.00% and 32.84%.

**Action.** First obtain the assignment ledger and check archived images including blanks. In a pilot split six independently prepared cultures between balanced positions and blinded conditions. Verify unique loading, paired variance, missed tracks and recovery before sizing. For a +0.14 effect and paired SD 0.15, a two-sided 95% interval with 80% power requires 12 independent pairs at zero margin or 19 at 0.037 under a normal paired model. Use uncertainty in the margin for actual planning. [Sizing grid](../../results/cx011/sizing.tsv).

A pre-harvest lower limit above the calibrated artefact bound challenges intact deletion alone. An interval spanning zero and +0.138 retains both explanations. If the upper limit excludes a +0.10 increase at planned yield, discontinue pursuit of a material excess. An increase confined to post-harvest measurements directs attention to capture. Track the same baseline founders under common follow-up to day 7 to separate durable success from size conditional on success. A one-day count, viability readout or colony threshold alone misses this distinction. See the [one-page brief](brief.pdf).

## 6. Review of the manuscript and claims

| Requirement or claim | Status and basis | Strongest challenge and surviving wording |
|---|---|---|
| Original contribution | **Supported as a methods application.** [Audit](inventory.md), [masked results](../../results/cx011/sealed_test.tsv), [budget](../../results/cx011/cost.tsv) | Established marginal bounds and complete joint tables can give the same numbers. The contribution combines minimum targeted review for nonlinear outcomes with an experimentally discriminating deletion test. Priority is provisional. |
| Mathematical validity | **Supported.** [Proofs](demonstrations.md) and [independent tests](../../tests/test_cx011.py) | A probability square defeats rank sufficiency. A third type defeats a two-type test. Only conditional identification is justified. |
| Anonymous four-slot inference | **Contradicted.** [Recorded loading](../../results/cx011/family_truth.tsv) | Extra labels violate the premise. Preserve the failed comparison and limit the revised target to known codes. |
| Reliable inference | **Supported conditionally.** [Calibration](../../results/cx011/trial.tsv), [stress tests](../../results/cx011/transfer_stress.tsv) | Weak separation, selection and label error can defeat nominal inference. Distinguish logical limits, calibrated mean intervals and future-culture predictions. |
| Advantage of trajectory transfer | **Contradicted in the two scored challenges.** [Movie](../../results/cx011/movie_scores.tsv) and [mixtures](../../results/cx011/mixture_scores.tsv) | Tied endpoint and superior nearest dose. There is no independent multi-history washout validation. |
| Biological application | **Supported for recorded family output.** [Full-label analysis](../../results/cx011/auxiliary.tsv) and [primary samples](../../results/cx011/comparisons.tsv) | A patient sample reverses the direction. Missing blanks prevent a causal or original-founder assertion. |
| Experimental value | **Supported as a falsifiable prediction.** [Deletion witnesses](../../results/cx011/selective_loss.tsv) and [brief](brief.pdf) | Size selection reproduces two moments. The singleton inequality survives selective whole deletion given a common starting distribution and reliable ascertainment. |
| Manuscript and reproducibility | **Supported.** [Paper](manuscript.pdf), [editable source](manuscript.tex), [procedures](reproduction.md), [history](iterations.md) | Raw records remain external. Two fresh remote checkouts reproduced the calculations, figures and typeset files from hash-verified inputs. |
| Sustained regrowth or therapeutic action | **Open biological question.** | Requires matched assignment records, true founder identities through follow-up and an independently repeated comparison. No experimental validation of a therapeutic hypothesis is claimed. |

The most serious draft objection was that the acquired singleton direction could be entirely artificial. Reopening it uncovered the impossible recovery control, a conditional denominator sensitivity, a quantitative bound for differential detection and revised sizing. A subsequent check included every recorded OCI cell. These additions are exploratory. The primary numerical predictions and failures remain unchanged.

## 7. Preservation

[Computational freeze](https://github.com/LouisMlt/helix-research/tree/d13eb152daafef53ca8c0bb62e5766091cd608a2) at `d13eb152daafef53ca8c0bb62e5766091cd608a2`. A clean clone rebuilt 39 TSV files, three figures in three formats and both PDFs byte for byte. **111 tests passed**, including ten dedicated tests. See [checksums](SHA256SUMS), [access record](access.tsv), [exact recovery steps](reproduction.md) and [checkpoint](CHECKPOINT.md). The 128 logged scientific requests consumed 12,492,776 of 50,000,000 bytes including recorded headers and request sizes. Verified earlier inputs were reused. No GPU or incremental spending. No previous branch was merged or modified.

**What a cancer biologist can now learn.** Beyond MultiGen's division-synchrony analysis, a biologist can determine which family links need checking to bound multicell output and whether an excess of one-cell families is too large for selective loss of intact families alone.
