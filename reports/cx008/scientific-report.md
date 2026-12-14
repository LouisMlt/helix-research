# Which divisions predict daughter death?

**Helix CX-008 · 14 December 2026 · Computational study of recorded cell fate**

[Four-page research note](note.pdf) · [LaTeX](note.tex) · [Quantitative results](../../results/cx008) · [Reproduction](reproduction.md) · [Checkpoint](CHECKPOINT.md)

## Main result

The distribution of chromosome misalignments at anaphase predicted the **magnitude of acute daughter-cell death** in two reserved cancer-cell combinations. A model calibrated on Cal51 with vinorelbine used the fraction of mothers entering anaphase with at least two misaligned chromosomes. It predicted **49.09%** death after adding a CENP-E inhibitor to eribulin in Cal51 and **60.92%** after adding it to paclitaxel in MDA-MB-231. The observed means were **48.33%** and **57.25%**. The mean absolute error was **2.21 percentage points** (pp), versus **12.83 pp** for the best ordinary comparator. A probabilistic one-loss model was close at 2.63 pp. In a separately reserved 48-hour Cal51 experiment the first rule predicted 45.87% against 50.00% observed.

These are retrospective predictions conditional on measured early features **of the combination** and measured death on the microtubule drug alone. A scientist would need those inputs to use the rule. Only three or four movies contributed per arm. Numerical results were withheld and forecasts pushed before scoring. The published directions, study design and relevant classifications were known. The studies share researchers and cell models. The accuracy is fragile to movie selection, daughter weighting and inconsistent source counts.

Two findings survive beyond a ranking of curves.

1. **A limit on spindle geometry.** In Cal51 with eribulin, the rise in early multipolarity could increase average daughter death from 17.33% to at most 17.53% under stable class risks and arbitrary stable class-specific daughter yields. Observed death was 48.33%. The discrepancy persists in a separate calculation allowing all possible movie alignments. A change inside a class, altered observation or another factor is needed to reproduce these summaries.
2. **An experiment that could reverse the forecast.** Keep the same added mean burden but concentrate misalignments in fewer mothers. The two leading models predict changes in opposite directions, **+12.61 versus −3.36 pp** in an illustrative Cal51 comparison. Both signs remain compatible with current data. This prediction is untested.

![Measured daughter death, conditional forecasts and geometry-only ceilings](../../results/cx008/prediction.png)

**Figure 1.** A and B show the reserved outcomes. Black markers are equal-weight replicate means. Whiskers show observed ranges, without claims of population coverage. A uses anaphase misalignment count $K$. B uses a mixture of early spindle classes and a squared deviation of DNA from expected content. C is a post-score mathematical check including the vinorelbine calibration block. [PDF](../../results/cx008/prediction.pdf) · [SVG](../../results/cx008/prediction.svg) · [Editable source](../../src/cx008_figure.py)

## Why examine dividing breast cells?

Mueller et al. [4] observed attenuated EPZ015666 resistance and reduced collateral paclitaxel sensitivity after *Stmn2* deletion in two derivatives of the same selected mouse KP1-R6 parent. Vehicle-normalized signals, a repeated reference and different assay durations and inocula limit comparisons. Human MRTX1719-selected H838 and H1437 did not show a corresponding qualifying paclitaxel hit [5]. The [previous investigation](../cx007/scientific-report.md) developed an equilibrium and turnover mechanism for a possible sign reversal. Its free-pool trajectory, growth optimum and connection to tumor survival remain unmeasured.

A microtubule perturbation can instead be followed through a visible division. A spindle with extra poles can focus before segregation. A chromosome that remains near a pole may still be inherited unequally after focusing. CENP-E is a kinetochore motor involved in chromosome alignment. Published work already establishes the combination rationale and reports sensitization [1–3]. Here the scientific questions concern quantitative transfer across drug backgrounds and the difference between *how many chromosomes* are misaligned and *how the errors are distributed among mothers*. No coefficient was transported from KP1 or from prior molecular fits. No experiment here identifies a PRMT5-selected state, an STMN2 requirement or MATCAP mediation.

## Evidence and chronology

The endpoint is a **fraction recorded dead among scored daughters during the movie**. It is neither normalized luminescence nor a growth rate. A mother may produce more than two daughters. Sisters and frames share an experimental history. The effective repeat unit is the biological replicate or movie, with equal weighting of the reported percentages within each arm. Remitosis, field exit and movie end can truncate observation. Window length is measured from acquisition, with variable postmitotic follow-up. No survival extrapolation or absolute viable count is inferred.

| Series | Measurements and exposure | Role |
|---|---|---|
| Zhou [1], MCF10A, 72 h | Inducible Plk4, ±2 µg/mL doxycycline. Vehicle or 1 nM paclitaxel or 1 nM vinorelbine. Fig. 4A paired DNA and status columns, 2E division histories, three replicates | Train on vehicle and paclitaxel ± induction. Reserve both vinorelbine arms |
| Zhou [1], Cal51, Fig. 6, 48–72 h | Vehicle or 4 nM vinorelbine ± 50 nM GSK923295. 6C,E,F, three replicates | Cancer calibration on two inhibitor contrasts |
| Tucker [2], Cal51 and MDA-MB-231, 72 h | 2 nM eribulin ± 15 nM inhibitor, three movies. 5 nM paclitaxel ± 10 nM inhibitor, four movies. 6B,D,E and 6H,L,M | Reserve both combination death columns. Other arms and early histograms are measured inputs |
| Scribano [3], Cal51, 48 h | 5 nM paclitaxel ± 50 nM GSK923295. 6J,K,M,O, three movies | Separate follow-up with combination death withheld, no refit to Tucker |

Tucker Fig. 6 identifies GSK923295. Its timelapse Methods give the stated nmol/L concentrations but print **GSK923235**. We identify the intervention by figure and target, preserve the discrepancy and make no potency comparison. All concentrations are nominal in vitro. See the [source decision](inventory.md), [cell ranges, digests and rights](reproduction.md) and [request ledger](access.tsv).

The [initial protocol](protocol.md) was pushed at [40c5d84](https://github.com/LouisMlt/helix-research/commit/40c5d84c9f2e627a32a3ec71015506d345661705) before numerical calibration or testing. The loader discarded test fate labels and sorted the union of DNA entries. It withheld cancer combination death columns. Forecasts were frozen at [5812290](https://github.com/LouisMlt/helix-research/commit/58122902f9be274ffa44d9f7ecdcccb953ff0ee7) and [d98d83b](https://github.com/LouisMlt/helix-research/commit/d98d83b593faca54ea3e34dc77556c7174447e5f), followed by [first scoring](https://github.com/LouisMlt/helix-research/commit/346d3faf6069f47aa1da1edc5c8b195e20048c9f). Only after that comparison did we choose the [shorter follow-up](transport.md), lock its protocol at `8e098ca` and push [predictions](https://github.com/LouisMlt/helix-research/commit/4a6e7369220d4efbc3118ba77ac48485ae155b38) before [opening 6O](https://github.com/LouisMlt/helix-research/commit/5337f0da409a46d8050fc885ba19b8dd4b1ea938). Results from this third test stay separate. The subsequent proofs, model challenges and redistribution test are exploratory.

The frozen criterion for useful transfer was ≤5 pp absolute error on each arm and ≥2 pp improvement in mean absolute error over the best ordinary baseline. A miss above 10 pp challenges the proposed transport. Differences under 2 pp do not order models. These are practical resolution criteria chosen for this comparison. They have no clinical or significance interpretation.

## Cancer predictions

### From a chromosome count to recorded death

Write $i=0,1$ for absence and presence of inhibitor on a given background, $d_i$ for the daughter death fraction and $m_i=E_i[f(K)]$ for the expected trigger probability among mitotic mothers. A threshold uses $f(k)=\mathbf{1}_{k\ge j}$. If each misalignment independently gives a particular daughter a loss with probability one half, the chance of at least one is $1-2^{-k}$ and that of at least two is $1-(1+k)2^{-k}$. This idealization need not hold for lagging chromosomes, correction, co-segregation, multiple daughters or chromosome-specific vulnerability. A misalignment is an opportunity for injury. The data do not establish which chromosomes a daughter lost.

Under nested exposure, the fraction newly triggered among untriggered units is

$$q=\frac{[m_1-m_0]_+}{1-m_0},\qquad \widehat d_1=d_0+(1-d_0)\theta q,\qquad 0\le\theta\le1.$$

Set $q=0$ at $m_0=1$. The model assumes that baseline survivors face this same additional exposure, with a common conditional lethality $\theta$. It transports a **risk increment** and uses no fitted intercept for a new cell line. The upper count bin is coded at its lower limit, 4 in Zhou and 3 in the other studies.

[PEtab Select](../../models/cx008) [6] enumerated eight alternative exposures on the same six Cal51 inhibitor-arm death fractions, two backgrounds with three replicates each. Besides the five count rules, we used early multipolarity, its product with any misalignment under independence, and direct action $q=1$. The static SBML observation contains the appropriate exposure for each candidate. Input means are treated as fixed. For $x_j=(1-d_{0j})q_j$ and observed inhibitor-arm fraction $y_j$,

$$\widehat\theta=\operatorname{clip}_{[0,1]}\frac{\sum_j x_j(y_j-d_{0j})}{\sum_j x_j^2}.$$

A common Gaussian working scale of 0.05 gives the same solution. There are only **two distinct calibration contrasts** with correlated inputs. No information criterion or likelihood ratio is interpreted inferentially. The [analytical adapter](../../src/cx008_select.py) checked all materialized problems and reproduced the fits with bounded scalar optimization. No final fit failed. The early, concurrence and two-loss estimates reached the upper bound. [Inputs](../../results/cx008/select_inputs.tsv) · [Fits and curvature](../../results/cx008/select_fit.tsv) · [Forecasts](../../results/cx008/combination_predictions.tsv) · [Scores](../../results/cx008/combination_scores.tsv)

### Observations and alternatives

| Death, % | Cal51 eribulin | MDA-MB-231 paclitaxel | Original MAE, pp | Cal51 paclitaxel, 48 h |
|---|---:|---:|---:|---:|
| Measured drug alone | 17.33 | 39.75 | — | 25.33 |
| **Measured combination** | **48.33** | **57.25** | — | **50.00** |
| Movie range for combination | 29–62 | 46–68 | — | 45–57 |
| At least two, $\theta=0.571$ | 49.09 | 60.92 | 2.21 | 45.87 |
| One or more losses, $\theta=0.581$ | 44.72 | 55.59 | 2.63 | 43.89 |
| Any misalignment | 41.42 | 54.99 | 4.59 | 43.69 |
| Two or more losses | 42.58 | 53.60 | 4.70 | 39.16 |
| At least three misaligned | 52.88 | 64.77 | 6.03 | 42.84 |
| Independent concurrence | 48.76 | 69.09 | 6.14 | 57.72 |
| Additive inhibitor risk difference | 26.67 | 53.25 | 12.83 | 36.33 |
| Multiplicative survival | 25.23 | 48.99 | 15.68 | 33.83 |
| Direct fitted action | 24.15 | 44.72 | 18.36 | 31.49 |
| Early multipolarity | 18.02 | 49.36 | 19.10 | 25.33 |
| Unchanged | 17.33 | 39.75 | 24.25 | 25.33 |

The ordinary references use the measured inhibitor-alone and vehicle arms of each test study. Under additivity the incremental risk is $d_G-d_V$. Under independent survival the remaining fraction is $(1-d_0)(1-d_G)/(1-d_V)$. The largest advantage over these baselines comes from eribulin. The additive prediction for MDA-MB-231 alone misses by just 4 pp. [Original observations](../../results/cx008/combination_outcomes.tsv) · [Short-window forecasts](../../results/cx008/short_predictions.tsv) · [Short-window score](../../results/cx008/short_scores.tsv)

### What the apparent fit cannot establish

* **No unique trigger.** Using 6K to rescale Tucker 6L prevalence changes the first two MAEs to 2.79 and 2.05 pp. Assigning the 3+ bin four events lowers the one-loss MAE to 1.14 pp. Deleting a training replicate index gives worst-arm errors of 3.36–3.87 pp for the two-error threshold and 3.61–4.69 pp for one loss. Omitting one entry independently from each test input and outcome list allows signed threshold errors from −11.34 to +9.50 pp for eribulin and −3.31 to +11.00 pp for MDA-MB-231. These are [stress tests](../../results/cx008/combination_stress.tsv) and [omission extrema](../../results/cx008/test_omissions.tsv), without assumed pairing or frequency weights.
* **A literal two-hit rule fails.** On the Scribano vehicle background, inhibitor alone raises death by 11 pp while the fraction with $K\ge2$ increases by 5 pp. If only newly triggered units can add deaths, equal weighting and nesting require $d_1-d_0\le m_1-m_0$. The fitted-law coefficient required there is 2.24. Smaller misalignments, injury within previously exposed classes, delay, differential scoring or another route may matter. The threshold is an effective predictor on a drug background. [All background contrasts](../../results/cx008/background.tsv)
* **The risk mapping is unresolved.** A slope times the absolute increase in $m$, or a separable survival ratio $(1-\lambda m_1)/(1-\lambda m_0)$, also works well with the two-error threshold. These rivals were added after Tucker scoring. On the separately locked short test they predicted 46.38% and 44.59%. A constant-extra-hazard adjustment to two thirds of the effective window gives 39.74% for the primary threshold, missing by 10.26 pp. Actual postmitotic observation time varies. [Rivals](../../results/cx008/rivals.tsv)
* **Denominators matter.** If mothers at $K\ge2$ contribute $w$ times as many observed daughters, their fraction becomes $wm/(1-m+wm)$. With $w=2/3$ and recalibration the two original errors become 6.65 and 8.56 pp. Tucker 6I daughter-number categories sum to 58% and 142% in two paclitaxel rows. We do not infer missing links or repair entries. Misalignment totals disagree by up to 14 pp in Tucker and 14.2 pp in Scribano. Rescaling Scribano 6K to 6J gives 42.74% against 50%, outside the target. [Yield audit](../../results/cx008/yield_audit.tsv) · [Tilt](../../results/cx008/daughter_tilt.tsv) · [Unknown dependence](../../results/cx008/dependence.tsv)

## A biological restriction independent of the fitted trigger

Let $p_i,q_i$ be the fractions of dividing mothers in history $i$ before and after inhibitor addition, with common positive support. Allow any positive mean number $g_i$ of recorded daughters per mother, stable between treatments within class. The daughter weights are $P_i\propto p_i g_i$ and $Q_i\propto q_i g_i$. For a fixed vector of class risks $z_i\in[0,1]$, bound the ratio of weighted deaths to nondeaths by putting the largest $q_i/p_i$ in the numerator and the smallest in the denominator. This gives

$$L=\frac{\max_i q_i/p_i}{\min_i q_i/p_i},\qquad \frac{d_1}{1-d_1}\le L\frac{d_0}{1-d_0}.$$

This ceiling is sharp. Concentrate baseline daughter mass $d_0$ and $1-d_0$ on the largest and smallest ratios, assigning risks one and zero. With class risks allowed to increase by at most $\delta$, applying the same argument to the initial risks divided by $1-\delta$ and capped at one gives a lower bound on the largest required increase. Write $u=d_0+1-d_1$. Then

$$\delta\ge\left[1-\frac{u+\sqrt{u^2+4(1-d_1)(L-1)d_0}}{2}\right]_+.$$

For Cal51 eribulin the early multipolar fraction rises from 60.00% to 60.33%. The implied minimum within-class increase is **30.82 pp** on arm means. Invariant class risks would require at least a 4.40-fold spread in relative yield changes. In Cal51 vinorelbine even four spindle histories permit at most 18.12% death vs 25.40% observed under stable effective weights. Directly in the early-focusing stratum, Zhou 6G gives 10.83% vs 49.40% on vinorelbine. That conditional comparison is selected after treatment.

Ratios of means can mislead. We also enumerated every matching of early-pole fractions and death fractions within and across treatments, allowing separate reference risks and yields in each pair. The smallest mean of the pairwise lower bounds is 9.75, 18.28 and 7.94 pp for Cal51 vinorelbine, eribulin and paclitaxel respectively. It vanishes for MDA-MB-231. These restrictions treat recorded summaries as exact. Sampling variation, changed ascertainment and changes within the broad history classes remain possible. [Proof and numerical cross-check](geometry.md) · [Limits](../../results/cx008/geometry_limits.tsv) · [All-matching extrema](../../results/cx008/geometry_matching.tsv)

## A second route through inherited DNA

The nontransformed MCF10A arm tests a different mediator. Early-G1 H2B fluorescence gives a DNA proxy $r$ in units where expected diploid content is one. Let $x=(1-r)_+$, $g=(r-1)_+$ and $z=x+g$. We fitted survival $(1-b)\exp(-a h)$ with constant, loss, gain, symmetric deviation, squared loss, squared deviation, severe-loss indicator and independent double-deletion loads. The last uses $h=-\log(1-\min(x,0.999)^2)$ as an idealized disomic loss calculation. We also fitted separate loss and gain hazards and logistic death on loss. Bounds were $b\in[0.0001,0.9999]$, hazard coefficients in $[0,1000]$, logistic intercept in $[-12,12]$ and slope in $[0,200]$. A convex reparameterization of baseline hazard allowed independent L-BFGS-B and SLSQP fits. The Bernoulli objective averages within each arm and replicate first. It is a composite score because sisters are dependent.

For the other candidates, mothers are classified by early spindle polarity, polarity at anaphase and final daughter number. The four histories are $2\to2\to2$, $3+\to2\to2$, $3+\to3+\to2$ and $3+\to3+\to3+$. Multiply by assumed daughter yields $(2,2,2,3)$ and normalize. Estimate two bounded class risks by least squares on training replicate fractions, splitting at early, anaphase or persistent multipolarity. Two paclitaxel-alone history totals are 105.81% and 94.19%. Omitting those inputs leaves early and anaphase errors at 1.04 and 2.00 pp MAE.

Of 975 daughters with recorded DNA and status, 671 contributed to fitting. Vinorelbine alone gives 1/155 deaths and with Plk4 induction 62/149. Equal-replicate means were **0.72% and 41.71%**. The early model predicted 0.58% and 39.19%, the anaphase model 0.64% and 44.91% (MAEs 1.33 and 1.64 pp). Copying paclitaxel gave 5.75 pp. The best DNA training fit, squared deviation, predicted 4.92% and 36.91%, missing the required baseline advantage. Squared loss gave a better daughter log score than early geometry (0.318 vs 0.360 nats) but 6.29 pp arm MAE. Deleting a training index pushed the early model's worst error to 6.67 pp. A 5% upward DNA scaling pushed the squared deviation's worst error to 7.67 pp.

The early model's common 53.73% risk for exposed daughters masks observed 3.70%, 49.13% and 74.07% after early focusing, late focusing and persistent divisions with induced Plk4 and vinorelbine. **Good mean prediction coexists with poor subgroup calibration.** The 4A summaries also differ by up to 1.8 pp from 2C within movies. The 1,127 entries in 2H are a different denominator. We did not combine those records. No exactly matching full control triplets were found in the [specified checks](../../results/cx008/reuse.tsv) or the [MCF10A subset comparison](../../results/cx008/coverage.tsv). These checks cannot exclude shared movies, individual cells or partial control reuse.

[Training](../../results/cx008/inheritance_fit.tsv) · [Arm and replicate forecasts](../../results/cx008/inheritance_predictions.tsv) · [All 15 scores](../../results/cx008/inheritance_scores.tsv) · [Stress tests](../../results/cx008/inheritance_stress.tsv) · [Denominator audit](../../results/cx008/daughter_audit.tsv) · [Subgroups](../../results/cx008/within_history.tsv)

## A prospective equal-burden experiment

![Synthetic anaphase schematics and opposite predictions for concentration of errors](../../results/cx008/grouping.png)

**Figure 2.** Synthetic perturbations on the measured eribulin background. Each cartoon pair shows mothers affected by the redistribution. The rest of the population retains its original histogram. [PDF](../../results/cx008/grouping.pdf) · [SVG](../../results/cx008/grouping.svg) · [Simulated values](../../results/cx008/discriminator.tsv)

Move fraction $a$ of mothers from zero to one misalignment, or $a/2$ from zero to two. Both raise the mean by $a$. For a monotone trigger with $f(0)=0$ the difference in predicted death, concentrated minus dispersed, is

$$\Delta d=\frac{a(1-d_0)\theta}{2(1-m_0)}\left[f(2)-2f(1)+f(0)\right].$$

The sign is the discrete curvature. A two-error threshold gives $+1$ inside the brackets. For $f(k)=1-(1-\pi)^k$ it is $-\pi^2$. The weak negative sign survives correlated losses if the marginal chance per opportunity is unchanged and the trigger is at least one loss. The bracket then equals minus the probability of both losses. A linear mean-only law predicts zero.

In the Cal51 eribulin background, 82.51% have zero misalignments under the source histogram. At $a=0.5$, the two-error model gives 17.33% dispersed vs 29.94% concentrated. One-loss gives 30.78% vs 27.42%. The contrast ranges under training deletion and upper-bin substitution are +12.42 to +12.73 pp and −3.52 to −3.21 pp respectively. These ranges reflect assumptions, without measured uncertainty. They extrapolate to a population rich in exact singlets.

Can existing counts already decide the sign? A separate monotone family gives pair $j$ its own intercept and common nonnegative jumps $\beta_k$ in risk at counts 1, 2 and 3. Require $\alpha_j+\sum_k\beta_k\le1$ and fit $\alpha_j+\sum_k\beta_k\Pr(K\ge k)$ on both arms. With error at most 2.5 pp on all 16 means including vehicle comparisons, linear programming gives **−9.18 to +4.01 pp** for $0.25(\beta_2-\beta_1)$. Both endpoints have explicit feasible witnesses. This deterministic range belongs to the alternative family. It is not a confidence interval. [Demonstration](discriminator.md) · [Witnesses](../../results/cx008/curvature.tsv)

**Discriminating measurement.** In independent movies retain mother and sister identities, pre-anaphase history, chromosome identity and actual inheritance, duration, number of daughters, time to death, renewed division and longer outgrowth. First estimate the standardized difference in risks between the two prespecified histograms with common follow-up, allowing competing events. For a causal test, grouping must vary independently of the direct effect of the intervention, with comparable baseline burden, total added count, daughter sampling and cellular state. A matched observational contrast alone cannot guarantee this. No particular compound is known here to realize those two distributions.

## Significance and limits of novelty

The original studies already implicated persistent multipolarity, DNA loss and CENP-E inhibition in sensitization [1–3,7]. Interventions that increase chromosomal instability have prior precedent [8]. Markov and population models already connect missegregation and karyotype to viability and extinction [9,10]. Identity-dependent loss [11], tissue-specific chromosome selection [12] and experimentally selected escape from CENP-E inhibition [13] are serious challenges to universal transfer. GSK923295 has already been studied in humans [14].

The contribution here is a **conditional numerical transfer across recorded interventions**, a sharp requirement on within-class changes despite unknown yields, and a matched-mean test that distinguishes the signs of two injury mechanisms. The underlying odds inequality, finite differences and optimization techniques are standard. A targeted search using misalignment, polar chromosomes, clustering, CIN, missegregation models, CENP-E/CENPE and GSK923295 found no exact prior test of this combined forecast and redistribution contrast. Search records `prior0` through `prior18` in the ledger delimit that statement.

If confirmed, the result would let researchers prioritize measurements of **the entire anaphase count distribution** and test whether dispersing errors protects or harms daughters despite unchanged mean burden. A predictor based only on the frequency of early multipolarity would miss large increments. There is no matched normal-cell safety comparison, clinically relevant free-exposure calculation, test of persistent outgrowth, or acquired-state drug switch. MCF10A sensitivity under engineered Plk4 induction argues for caution. The evidence cannot decide whether a common adaptation causes both KP1-R6 resistance and collateral sensitivity. No drug or clinical schedule is nominated.

## Reproduction and verification

The study began from verified [CX-007](https://github.com/LouisMlt/helix-research/commit/0cda93b8f9abef50e057cba3caa0de9e8e1c6e5d). [Instructions, exact versions and three source hashes](reproduction.md) · [Manifest](SHA256SUMS) · [Live checkpoint](CHECKPOINT.md). With Python 3.12.14 and the inherited pinned environment, run from the repository root.

```bash
python -m pip install -r environment/requirements-cx007.txt
bash scripts/cx008.sh --fetch
bash scripts/cx008-note.sh
python -m unittest discover -s tests -v
sha256sum --quiet -c reports/checksums reports/cx003/SHA256SUMS reports/cx006/SHA256SUMS reports/cx007/SHA256SUMS reports/cx008/SHA256SUMS
```

PEtab Select 0.4.0 with PEtab 0.8.2 and libSBML 5.22.0 handles the common endpoint comparison. SciPy 1.17.0, HiGHS and direct algebra address the convex, discrete and bounded problems. openpyxl reads the tables. Matplotlib generates original vector art and LaTeX typesets the note. All 78 local tests passed, including independently constructed extremizers, direct aggregate checks and LP witnesses. Tests of computation and exact replay are separate from biological replication.

The [ledger](access.tsv) accounts for 7,414,832 HTTP bytes in 74 requests including failed attempts (7,325,681 body, 74,570 headers, 14,581 request). The transfer meter uses curl counters, excludes transport overhead and may miss interrupted or redirected bytes. New dependency downloads were zero. Git and GitHub control traffic was separate and unmetered. The CPU meter is the shared cgroup counter relative to 285,958,921 µs, which can include unrelated work and excludes remote compute. Limits were 50 MB decimal and 900 CPU seconds. No GPU or incremental spending.

A fresh single-branch clone of [1385f40](https://github.com/LouisMlt/helix-research/commit/1385f40c24330c0418c4f37541e4bab11e39e530) reconstructed all 41 CX-008 results and the PDF note byte-for-byte from three digest-verified cached workbooks after moving the originals aside. All 78 tests and 307 manifest entries passed and Git was clean. All seven prior branch heads matched the opening record. The GitHub Actions query for that SHA returned no push run. These checks ran locally. At this replay the shared CPU delta was 81.39 s. The verification clone stored a 9,343 KiB Git pack, separate from scientific HTTP. See the [checkpoint](CHECKPOINT.md) for the final status.

## References

1. Zhou et al. [Diverse microtubule-targeted anticancer agents kill cells by inducing chromosome missegregation on multipolar spindles](https://doi.org/10.1371/journal.pbio.3002339). *PLOS Biology* (2023).
2. Tucker et al. [CENP-E inhibition induces chromosomal instability and synergizes with diverse microtubule-targeting agents in breast cancer](https://doi.org/10.1158/0008-5472.CAN-23-3332). *Cancer Research* (2024).
3. Scribano et al. [Chromosomal instability sensitizes patient breast tumors to multipolar divisions induced by paclitaxel](https://doi.org/10.1126/scitranslmed.abd4811). *Science Translational Medicine* (2021).
4. Mueller et al. [PRMT5 inhibition and acquired resistance in lung cancer, Fig. 4](https://doi.org/10.1073/pnas.2024055118). *PNAS* (2021).
5. Fu et al. [MRTX1719 resistance and secondary drug screening](https://doi.org/10.3390/biom16081198). *Biomolecules* (2026).
6. Pathirana et al. [PEtab Select](https://doi.org/10.1371/journal.pcbi.1014774). *PLOS Computational Biology*.
7. Tucker et al. [Misaligned chromosomes are a major source of chromosomal instability in breast cancer](https://doi.org/10.1158/2767-9764.CRC-22-0302). *Cancer Research Communications* (2023).
8. Janssen et al. [Elevating the frequency of chromosome mis-segregation as a strategy to kill tumor cells](https://doi.org/10.1073/pnas.0904343106). *PNAS* (2009).
9. Elizalde et al. [A Markov chain for numerical chromosomal instability in clonally expanding populations](https://doi.org/10.1371/journal.pcbi.1006447). *PLOS Computational Biology* (2018).
10. Kimmel et al. [Intra-tumor heterogeneity, turnover rate and karyotype space shape susceptibility to missegregation-induced extinction](https://doi.org/10.1371/journal.pcbi.1010815). *PLOS Computational Biology* (2023).
11. Worrall et al. [Non-random mis-segregation of human chromosomes](https://doi.org/10.1016/j.celrep.2018.05.047). *Cell Reports* (2018).
12. Watson et al. [Chromosome evolution screens recapitulate tissue-specific tumor aneuploidy patterns](https://doi.org/10.1038/s41588-024-01665-2). *Nature Genetics* (2024).
13. Pisa et al. [Distinct mechanisms of resistance to a CENPE inhibitor emerge in near-haploid and diploid cancer cells](https://doi.org/10.1016/j.chembiol.2020.05.003). *Cell Chemical Biology* (2020).
14. Chung et al. [First-in-human study of GSK923295 in refractory cancer](https://doi.org/10.1007/s00280-011-1756-z). *Cancer Chemotherapy and Pharmacology* (2012).
