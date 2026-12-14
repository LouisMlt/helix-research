# Can tubulin availability reverse the effect of STMN2 on growth?

**Helix · Mechanistic model discovery · 14 December 2026**
Reanalysis of published measurements, conditional mathematical results and prospective experimental contrasts

[Illustrated research note](note.pdf) · [LaTeX](note.tex) · [Reproduction](reproduction.md) · [Numerical results](../../results/cx007) · [Evidence ledger](evidence.tsv) · [Checkpoint](CHECKPOINT.md)

## Executive result

The most discriminating new prediction is **when to look for STMN2 loss**. Published paclitaxel chases first sample at one hour [3]. In induced human neurons, a class of rapid-equilibrium protection models permits at most **85.5%** of starting signal at ten minutes. A model in which a susceptible fraction enters two sequential clearance steps predicts **92.1–95.3%**. The calculated gap persists when each one-, two- and four-hour plot reading can move by five percentage points, with separate rates for each cell system. The ten-minute values are predictions. The sharp distinction is lost if half the susceptible material is already in the second state. This makes the test informative about the **onset** of loss, including a possible assay delay.

For the cancer phenotype, one physically constrained explanation is sufficient in principle. If free tubulin has an optimum for growth, STMN2 can protect cells above that optimum and disadvantage them below it. A simple binding and turnover law predicts a **single minimum** in the absolute genotype advantage and an undershoot in free STMN2 after the soluble pool recovers. No drug-specific genotype coefficient is needed. The required movements of the tubulin pool in KP1-R6 have not been established. A possible upturn in the mouse response ratio disappears with just 1.4 percentage points of reading uncertainty.

An independent signaling comparison produced a more direct quantitative challenge. Eight models calibrated by PEtab Select on nocodazole gave distinct forecasts for paclitaxel [4,5]. The numerical leader changes with experiment omission. Yet **even allowing for the distribution of individual live-cell signals**, every shared monotone concave response in a specified class predicts at least 1.230-fold knockout F-actin. The largest of three reported experiment means is 1.052-fold. A steep shared response or a loss of effective signal transmission can account for the difference. Their low-dose predictions separate on pooled traces, but allowing signed single-cell responses can erase the separation.

**Scientific status.** Mueller et al. [1] established the context-specific phenotype and proposed the drug combination. This analysis identifies new conditional tests. It establishes neither the causal route to acquired resistance nor an effective treatment. No therapeutic candidate is nominated.

## 1. What needs explaining

In one murine KP1 lung cancer lineage selected under EPZ015666, two *Stmn2* deletion derivatives lost part of the resistant phenotype and showed less extra paclitaxel sensitivity [1, Fig. 4E,F]. The sign is drug-dependent. The table gives prior, approximate **marker readings**, rechecked against the published graph. A repeated R6 curve is one reference. D1 and D2 share ancestry.

| Condition | R6 signal | D1 | D2 | R6/D1 | R6/D2 |
|---|---:|---:|---:|---:|---:|
| EPZ015666, 10 µM, day 5 | 0.74 | 0.43 | 0.46 | 1.75 | 1.60 |
| Paclitaxel, 1 nM, day 4 | 0.57 | 1.00 | unresolved | 0.57 | — |
| Paclitaxel, 10 nM, day 4 | 0.43 | 0.70 | 0.88 | 0.61 | 0.49 |
| Paclitaxel, 10 µM, day 4 | 0.14 | 0.18 | 0.24 | 0.77 | 0.60 |

Ratios use unrounded readings from the corresponding panel. The Methods default is RealTime-Glo, with 150 cells per well for PRMT5 inhibition versus 1,000 for paclitaxel. Signals are normalized to each vehicle. They combine proliferation, survival and signal per cell. Run-resolved curves are unavailable. [Readings](../../results/cx006/mouse_readings.tsv) · [Sensitivity](../../results/cx007/genotype.tsv)

In human MTAP-null H838 and H1437, the published MRTX1719-selection screen gives small positive selected-minus-control paclitaxel differences, +0.0313 and +0.0265, with no qualifying hits [2, S2–S3]. Those summaries pool two runs at 0.1, 1 and 10 µM, starting at 100 nM. There is no verified STMN2 requirement. This challenges universal collateral sensitivity and does not resolve the low-nM mouse result. [Human comparison](../../results/cx006/human_comparison.tsv)

### What the earlier mathematics does and does not establish

* [The prior causal analysis](https://github.com/LouisMlt/helix-research/blob/fd444c1e66f5d650150632cf8c47412bc999433a/reports/cx005/scientific-report.md) leaves selective MATCAP rescue unidentified under the available interventions. MATCAP remains possible. PRMT5 methylation reduces MATCAP association in a purified preparation [6]. Catalytically inactive MATCAP can still recruit CENP-E [7]. Protein removal and normalization of catalysis have different meanings. Modification also depends on accessible lattice history and alternative enzymes [8].
* [The previous comparison](../cx006/scientific-report.md) used known curves. The 100 s-bin sequential-tail shape error of 0.0818 against 0.1688 and 0.2183 concerns one publication, with gain, track and normalization sensitivity. It cannot supply an absolute concentration or a survival law. At $a=b=1/T$, the equal mixture of $0.1T$ and $1.9T$ gives **0.285465**, since $\frac12\sum_{x\in\{0.1,1.9\}}[1-(1+x)e^{-x}]$ has that value. The inherited example stating 0.632 is erroneous. [Erratum](inherited.md)
* The earlier three-condition common-injury challenge requires 10.72 percentage points on daily log signal, 8.78 on terminal log and 6.37 on linear inhibition. Its dependence on scale precludes a universal rejection. The 0.25 static Bliss ceiling requires bounded within-state outputs, a linear assay and static mixtures. The digitized combination display has neither a sampling variance nor matched deletions. The recovery experiment lacks the needed EPZ-to-vehicle sequence. None resolves the molecular mediator.

We therefore separate a **growth mechanism**, a **turnover law** and a **signaling readout**. Each faces a different possible failure. The only likelihood comparison is among models of the same experiment-level readout.

## 2. A new measurement window for STMN2

![Published chase readings, stationary limits and timing forecasts](../../results/cx007/turnover.png)

**Figure 1.** A shows visual readings of normalized bands in human U2OS with induced STMN2-V5. Lines guide the eye. B gives the attainable four-hour range conditional on the central earlier readings. C compares unobserved early values in induced neurons. D changes the fraction already primed for clearance. A nonpositive margin means that separation by the conservative ceiling is lost. [PDF](../../results/cx007/turnover.pdf) · [SVG](../../results/cx007/turnover.svg)

Deng et al. [3, Figs. 1–4] observed stabilization with soluble tubulin binding. In U2OS, expression was induced for 16 h before 20 µg/mL cycloheximide (CHX). Both V5 bands were included, one lacking the membrane-binding domain. Induced neurons express endogenous protein. CHX-only half-life was described as about two hours. Fig. 3 adds paclitaxel (PTX) or combretastatin A4 (CA4) alongside CHX, with means and SD from four replicates per system. Fig. 3Biii has three replicates of WT and phosphosite mutants. The retrieved text and Fig. 3 provide no explicit PTX or CA4 chase concentration. The separate Fig. 4A fractionation conditions, 1 µM PTX and 300 nM CA4 for two hours, cannot fill that gap. We do not transfer the U2OS CHX dose to neurons. Band loss during arrest cannot calibrate intact-cell abundance in low-nM paclitaxel.

### From protection chemistry to an attainable region

Take time in hours and scale remaining signal $S$ to one at zero. In a rapid equilibrium model the free dimer concentration $F$ and unbound STMN2 $A$ form a complex $C=A(F/K)^2$. The available soluble pool $U=F+2C$ stays fixed during the modeled interval. $S=A+C$ in consistent concentration units before normalization. The all-or-none binding stoichiometry is an idealization motivated by stathmin-family biochemistry [18]. It was not measured here.

For $0\le d_C\le d_A$ per hour, the loss $L(S)=d_AS-(d_A-d_C)C(S)$ is convex. Indeed, $A=CK^2/(U-2C)^2$ increases convexly in $C$, so $C(S)$ is concave. Both $S$ and its absolute loss flux $J=L(S)$ are log-convex in time since

$$
\frac{d}{dt}\log S=-L(S)/S,\qquad
\frac{d}{dt}\log J=-L'(S)
$$

increase as $S$ falls. The property survives positive sums and integrals by Hölder's inequality. Write $m=S(1),v=S(2),w=S(4)$ and $r=(m-v)/(1-m)$. The consecutive one-hour losses $D_i=S(i)-S(i+1)$ are integrals of translated $J$, so their consecutive ratios cannot decrease. Eliminating the unmeasured third hour gives

$$
\boxed{m^2\le v\le m,\qquad v^3/m^2\le w\le v-(m-v)(r+r^2).}
$$

The upper limit uses $D_2+D_3\ge D_1(r+r^2)$. The lower follows by log-convex interpolation of $S$. Static mixtures of any number of exponential rates including a fixed nonnegative floor have **exactly the same closed region** as arbitrarily heterogeneous rapid-equilibrium models. With one-hour retention $X$, the endpoint distributions on $\{0,v/m\}$ and $\{r,1\}$ attain the two extrema in closure. These are moment constraints [10]. Their transfer to finite-pool feedback depends on flux convexity. A stationary background or constant partial synthesis in a declining pool cannot by itself remove the ceiling. Time-varying input, weights or binding nonequilibrium can. [Proof and exact interval inversion](loss.md)

| Approximate reading [3] | 1 h | 2 h | 4 h | Stationary ceiling at 4 h | Smallest common allowance | Single exponential allowance |
|---|---:|---:|---:|---:|---:|---:|
| U2OS CHX | .617 | .448 | .277 | .341 | .000 | .063 |
| U2OS CHX + PTX | .455 | .236 | .196 | .112 | .0189 | .101 |
| Neuronal CHX + PTX | .342 | .120 | .064 | .020 | .0108 | .042 |
| U2OS 4D under CHX | .550 | .349 | .335 | .218 | .0250 | .126 |

The common allowance moves each of the three normalized readings independently in a symmetric interval. Across **all nine** Fig. 3 curves the broader family fits within the approximate SD boxes. The two PTX deviations disappear already at ±0.02. The 4A mutant misses in the opposite direction. These discrepancies do not constitute statistical rejection. [All positive and negative results](../../results/cx007/turnover.tsv)

### A test that survives uncertainty in the later readings

A fraction $p_0$ may remain visible throughout the chase while the rest enters $n$ equal-rate sequential states. Its survival is

$$
S_n(t)=p_0+(1-p_0)e^{-kt}\sum_{j=0}^{n-1}\frac{(kt)^j}{j!},\qquad 0\le p_0\le1,\quad k>0.
$$

Two transitions could reflect release and degradation, or delayed drug action. The lag-plus-floor alternative has three free parameters for three observations and cannot establish a biological delay. For each fixed $n$, the sequential model uses only $k$ and $p_0$. With $G_n$ the unit-rate gamma CDF, divide each admissible loss interval by $G_n(kt)$ and intersect to eliminate $1-p_0$. For $t>s$ the ratio $G_n(kt)/G_n(ks)$ decreases with $k$, permitting exact rate intervals and extrema without sampling the parameter space. [Derivation](stages.md)

Post-inspection, a common rate across the two PTX arms and 4D needs minimum allowances of 0.0250, 0.0125, 0.0164 and 0.0211 for one through four stages. The apparent two-stage advantage does **not** extend to all three U2OS drug conditions. No shared rate among the four structures fits six CHX controls inside 0.05. We drop rate sharing for the prediction below.

| Unmeasured ten-minute readout | Rapid-equilibrium ceiling | Two synchronized stages | Guaranteed gap under these assumptions |
|---|---:|---:|---:|
| U2OS PTX | .8925 | .9349–.9638 | .0425 |
| Induced neurons PTX | .8554 | .9205–.9527 | .0651 |
| U2OS 4D | .9185 | .9421–.9717 | .0236 |

Each later reading may move by ±0.05. The ceiling follows from $S(t)\le(m+0.05)^t$ for $0<t<1$. The staged intervals profile all admissible rate and floor pairs for each system. Across 1–59 whole minutes, minute 7 maximizes the smallest of the three margins. Ten minutes gives a larger neuronal margin. For that arm the limits remain disjoint with added symmetric uncertainty below 0.0325 per prediction. This precision has not been demonstrated. A reading in the gap with sufficient precision would challenge both models.

**The strongest objection is synchronization.** A pre-existing stationary two-stage chain has half its labile molecules in the second state. That initial condition erases the calculated separation. A fourfold rate difference between steps still leaves a gap in the tested unprimed scenarios. A tenfold difference loses it. More generally, stopping synthesis without changing independent lifetimes $T$ leaves the residual fraction $\int_t^\infty P(T>a)\,da/E[T]$, a convex function. Even this weak model requires $2m-1\le v$. Control panels 1G and 1I miss it by 0.148 and 0.116 centrally. Induction, differentiation or a delay in translation arrest could explain this. [Early profiles](../../results/cx007/early_design.tsv) · [Unequal rates and pre-existing states](../../results/cx007/stage_stress.tsv) · [Renewal check](../../results/cx007/renewal.tsv)

### An unfavorable transfer check

The numerical CHX-only controls in Fig. 1B,E were reserved until the [Fig. 3 calculations were pushed](https://github.com/LouisMlt/helix-research/commit/d26c3d88d7ac0b6c6ce81a770ede3bae717ffcdd). Using the corresponding Fig. 3 controls to predict Fig. 1 gave RMSE **0.117 and 0.139**, worse than **0.075 and 0.036** from a fixed two-hour exponential. The published half-life summary was already known from the targets. Even the approximate SD boxes in controls 1B,G,I miss the full stationary region. Any early test must therefore compare the onset of CHX action and PTX-dependent behavior in the same experiment. An isolated high ten-minute signal could indicate a technical delay. [Errors](../../results/cx007/control_transfer.tsv) · [Controls](controls.md)

The same figure suggested a separate retrospective check. Under fixed detection, no new synthesis and a common initial molecular population, the fraction retained individually by both inhibitors but lost under CHX alone is at least $\max(0,S_X+S_Y-1-S_C)$ by a union bound. MG132 and TAK-243 require overlapping protection of at least 0.185 in U2OS and 0.240 in neurons with ±0.05 reading allowance. The neuronal MG132 center is 1.036, impossible as literal retention. We leave that central bound undefined. The order of the two drugs reverses across systems. This is compatible with the known ubiquitin–proteasome role, without identifying direct substrates or a combination effect. [All pairs, including null constraints](../../results/cx007/shared_loss.tsv)

## 3. Can a lattice signal predict a second drug?

![Withheld paclitaxel forecasts, RhoA contrasts and low-dose predictions](../../results/cx007/signaling.png)

**Figure 2.** A compares stored forecasts with geometric means and ranges across three experiment means. B uses the central live-cell time series and the most permissive observed actin ratio. C shows alternative Hill curves constructed **after** scoring. D shows the effect of allowing a response to each cell's signed input before averaging. [PDF](../../results/cx007/signaling.pdf) · [SVG](../../results/cx007/signaling.svg)

### Locked comparison

Meiring et al. [4] reported taxane-dependent GEF-H1 redistribution, RhoA activation and actomyosin responses. We knew the direction of their observations and had seen earlier RhoA measurements. The new comparison held out **entire numerical actin conditions**. It is a within-publication prediction with prior qualitative knowledge. The [protocol](protocol.md) was pushed at [7e327da](https://github.com/LouisMlt/helix-research/commit/7e327da702623d334701c0b6613afcf0ae5db9e7) before numerical extraction. [Predictions](../../results/cx007/predictions.tsv) were pushed at [3d6d147](https://github.com/LouisMlt/helix-research/commit/3d6d14700c996d1d332289ea6c29dd44a00a3436) before test values were opened.

Serum-starved human HT1080 WT and GEF-H1 knockout (KO) provide the comparison. From Fig. 1a,c we subtract the four-frame baseline and corresponding vehicle change, then average the 14 complete frames from 4 to 30 minutes. The pooled inputs are 0.06887, 0.01058 for nocodazole (N) and 0.04830, 0.02078 for paclitaxel (P), respectively. These cover 43/48 and 49/50 cells across three experiments. The workbook supplies no linkage to fixed cells. Pooled means can differ from the authors' experiment-weighted graph. Fig. 2c,d supplies three independent-within-arm experiment averages of phalloidin intensity relative to the experiment's DMSO mean at one hour. All three compounds were used at 10 µM in these arms. Equal nominal concentration does not imply matched target occupancy.

Let $Z$ be log actin fold. With $\dot Z=\lambda(Bx-Z)$ and $Z(0)=0$, only $b=B(1-e^{-\lambda\,1\mathrm{h}})$ is identifiable, giving $Z(1\,\mathrm h)=bx$. We use the exact endpoint. Let $u$ denote the RhoA2G input relative to WT N and let $v_P$ denote WT minus KO under P relative to that difference under N. $u_{WP}=0.7013$, $u_{KP}=0.3018$, $v_P=0.4721$. Each model restricts the signal $x$ before calibration.

PEtab v1 with SBML constants and PEtab Select v1 model-space files represent the signals. PEtab Select 0.4.0 enumerated eight subspaces in a complete brute-force iteration. A custom analytical backend read each materialized PEtab problem, checked the observable and switches with SymPy, and fitted **only six N experiment means**. For log observations $z_i$ and working Gaussian variation, $\hat b=\sum x_i z_i/\sum x_i^2$ clipped to $[0,4]$, and $\hat\sigma$ is the residual RMS clipped to $[10^{-4},2]$. The null fixes $b=0$. NLLH on the fold scale includes the lognormal Jacobian. SciPy bounded least squares from gains 0.02, 2 and 3.95 verified each active estimate to $10^{-6}$. Eight fits completed, zero calibration failures, zero active parameter boundary estimates. A model identifier parsing problem was corrected before the first successful calibration. [Definitions](../../models/cx007) · [Adapter](../../src/cx007_select.py) · [Training and solver counts](../../results/cx007/training.tsv)

A common log SD is a working approximation for multiplicative run variation. Vehicle normalization can couple arms. The mutation and treatment runs are not demonstrably independent across conditions. No information criterion, cell-wise significance or population uncertainty is inferred. The primary score is the equal-arm RMS difference between predicted and observed **mean log** paclitaxel folds. The observations were WT **1.852** (range 1.578–2.235) and KO **1.038** (1.022–1.052) on the geometric scale.

| Signal hypothesis | Gain | Log SD | N NLLH | P forecast WT / KO | Primary RMSE | Experiment RMSE |
|---|---:|---:|---:|---:|---:|---:|
| WT gate on measured $u$ | .747 | .081 | −4.297 | 1.688 / 1 | .0705 | .124 |
| WT release switch for N or P | .747 | .081 | −4.297 | 2.110 / 1 | .0958 | .140 |
| Bulk $u$ in both | .733 | .102 | −2.874 | 1.672 / 1.247 | .1490 | .180 |
| WT excess $v$ only | .747 | .081 | −4.297 | 1.423 / 1 | .1883 | .215 |
| Shared drug stress | .384 | .371 | 4.866 | 1.469 / 1.469 | .2954 | .313 |
| Lattice loss in WT only | .747 | .081 | −4.297 | 1 / 1 | .4366 | .448 |
| Depolymerization in both | .384 | .371 | 4.866 | 1 / 1 | .4366 | .448 |
| No change | 0 | .534 | 7.057 | 1 / 1 | .4366 | .448 |

Four models tie on training. The gate, switch and bulk models fall within $\log(1.10)$ of the smallest test error. The 5% and 20% versions retain two and four models. The switch leads in three of nine single-omission pairings for training and three of nine for the test. Refitting linear excess preserves the gate lead. Under independent ±20% perturbations of five input summaries the gate leads in 16 of 32 corners, switch in eight and difference in eight. These are counts of scenarios, not probabilities. **No stable winner.** [Scores](../../results/cx007/held_out.tsv) · [Robustness](../../results/cx007/stress_summary.tsv)

A strict zero KO response misses all three P means slightly. Proportional bulk transmission is close by the prespecified resolution yet overpredicts KO appreciably. A model activated only by depolymerization misses the WT response. These observations motivated [post-score tests](post-test.md), without changing the original retention rule.

**Secondary challenges.** Discodermolide (D) actin fold is close to one. The gate's D log RMSE is .071, versus .038 for the switch. KO D input was unavailable and set to zero solely for this control. WT P exceeds D in all possible pairings. KO P minus D spans −.036 to +.057 on the log scale. Recalibrating only the WT N gain in Swiss 3T3 and U2OS gives P log errors +.105 and −.079 for the gate, +.437 and +.060 for the switch. In 30-minute actin-normalized p-MLC blots, P/D geometric ratios are 2.44, 2.13 and 1.64 in HT1080, Swiss 3T3 and U2OS. All cross-pairings exceed one. The D/vehicle sign is ambiguous in U2OS. These comparisons describe the published conditions. They do not rank drugs at equal intracellular exposure. [Pairing](../../results/cx007/pairing.tsv) · [Transfer](../../results/cx007/other_backgrounds.tsv) · [Myosin](../../results/cx007/myosin.tsv)

### A test across every nonnegative time filter

Let $w,k$ be the paired-time WT and KO P traces of pooled corrected means, not paired cells. At every included frame $k_i\ge q w_i$ with $q=0.35448$. For any shared coordinatewise nondecreasing concave function $F$ of these means with $F(0)=0$,

$$
F(k)\ge F(qw)\ge qF(w).
$$

The largest observed KO log induction divided by the smallest WT induction is only $B=0.11064$ (central 0.0600). In linear excess it is 0.08955. A common positive temporal average and saturating concave law cannot deliver so little output from that much residual input. Even two different positive averages with weights normalized to one give a lower ratio of 0.33739. If only output gain differs, $g_K/g_W\le B/q=0.3121$, or at most 0.4682 after allowing ±20% errors in every corrected input.

Alternatively at least **68.8% of the WT signal-weighted drive** must lie outside the measured window for an extended common positive filter followed by concave activation, provided omitted KO drive is nonnegative. The slightly negative KO reading at minute zero, delayed feedback, sensor gain, local activity and the unobserved final half-hour are genuine limitations. The result requires a common control-normalized law. [Proof and error breakdown](ordering.md) · [Frame means](../../results/cx007/traces.tsv)

### A viable rival and a counterexample to overinterpretation

A common differentiable scalar activation after positive averaging needs log elasticity at least $\log B/\log q=2.123$ somewhere. Using the uniform average, an exploratory Hill law $Z=Mx^n/(H^n+x^n)$ with $n=5.139$, $H=0.541$ and $M=0.778$ matches both WT centers and the KO P center. It predicts 1.001-fold KO N, within 0.976–1.057. This uses test data and three free parameters. Its exponent is an effective shape, without a molecular cooperativity interpretation. [Other compatible examples](../../results/cx007/hill_examples.tsv)

After aligning the separate WT dose panel [4, Fig. 1e] by its 10 µM mean (factor 1.09847), every frame of the 1 µM input $\ell$ satisfies $0.20336w_i\le\ell_i\le0.85443k_i$. A monotone law of the pooled signals then gives **at most 1.052-fold** WT actin at 1 µM. A positive linear WT log response gives **at least 1.097-fold**, even using the smallest WT high-dose observation. Independent input errors of 7.85% can break the low-versus-KO ordering. Confirm simultaneous traces before applying the prediction.

The next objection is that the biology acts on individual cells. We profiled the entire cone of nonnegative nondecreasing maps of per-cell average signal, both with and without concavity. We divided predicted mean actin by its own vehicle prediction. On a finite grid a monotone function is a sum of nonnegative steps and a constant. For concavity use capped linear ramps instead. Scaling the target vehicle to one reduces the fold optimization to a linear program [17]. Of 120 objectives, 118 attained optima with primal and dual checks and two were infeasible in the same late-window sensitivity. [Derivation and failures](population.md) · [Results](../../results/cx007/population.tsv)

Conditioning only on WT P, even the smallest KO P fold under concavity is **1.230** with negative changes clipped to zero, **1.244** with signed changes. The contradiction survives these empirical distributions under uniform per-cell time averaging. However, allowing monotone nonconcave responses and imposing the observed N, P and WT D ranges gives a low-dose WT interval of **1.007–1.054** after rectification, versus **1.000–1.270** with signed deviations. Consequently a single low-dose mean cannot by itself establish gating. Match the activation distributions, including the negative tail and vehicle behavior, within the same runs. A residual genotype effect at matched distributions and histories would challenge every common response in this class. Separate live and fixed samples, no experiment IDs for the traces and possible spatial restriction limit transport.

## 4. A possible explanation for the genotype reversal

![Tubulin binding, a single minimum in genotype advantage and a recovery undershoot](../../results/cx007/buffer.png)

**Figure 3.** A is an original schematic of reversible tubulin binding, membrane access and clearance. It is not a micrograph. B–C are dimensionless model consequences, with no cancer growth or chase rates fitted. The model lumps all unbound states into one loss class. Distinct membrane kinetics could break that approximation. [PDF](../../results/cx007/buffer.pdf) · [SVG](../../results/cx007/buffer.svg)

Simple removal of protection can at most erase an **absolute** advantage when everything else is equal. A different possibility is that the same buffering action is beneficial on one side of an optimum and harmful on the other.

Use concentrations in units of $K$, time in units $1/d_A$, positive synthesis $p$ in units $Kd_A$ and relative loss $\rho=d_C/d_A\in[0,1]$. Dimer transfer to polymer changes $U$ while total dimers can remain conserved. We condition on $U$ because no dose-to-pool relation has been measured. At rapid equilibrium,

$$
U=F+2C,\quad C=AF^2,\quad S=A+C,\quad \dot S=p-A-\rho C .
$$

At fixed $S$, $F+2SF^2/(1+F^2)=U$ has one physical root. The loss is increasing with slope between $\rho$ and one, giving stable recovery. At steady state

$$
h(F)=2C=\frac{2pF^2}{1+\rho F^2},\qquad U=F+h(F).
$$

Deletion has $S=0$ and free dimers $F_D=U$ if the two genotypes have the same available pool. For growth rate $g=g_0-c(t)-\alpha(F-F_*)^2$, $c$ is any common cost and $\alpha,F_*>0$. The quadratic penalty is a hypothesis about departure from an optimal free supply. The absolute R6 advantage divided by $\alpha$ is

$$
G=(U-F_*)^2-(F-F_*)^2=h(F)(U+F-2F_*).
$$

The advantage changes sign once at $U+F=2F_*$. Differentiation gives $\tfrac12\,dG/dF=h+h'(U-F_*)$. Since $h/h'=F(1+\rho F^2)/2$, the unique minimum obeys

$$
\boxed{F_*=U_{\min}+\tfrac12 F_{\min}(1+\rho F_{\min}^2)},\qquad
0<U_{\min}<F_*<U_{\mathrm{cross}}.
$$

This holds for every $p>0,0\le\rho\le1$ on the mathematical domain. Finite total tubulin may exclude the minimum or crossing. Any differentiable strictly convex cost with an interior minimum still gives an interior negative trough and an increasing advantage above $U=F_*$. Uniqueness of the trough depends on stronger assumptions. [Derivation](buffer.md) · [Parameter checks](../../results/cx007/synthetic_landmarks.tsv)

**What it would explain.** With steady pools and linear counts, the daily vehicle-normalized log contrast is proportional to $G(U)-G(U_0)$. Sufficient conditions for opposite signs are $U_E>U_0\ge U_{\mathrm{cross}}$ and $0<U_P<U_0$. Absolute disadvantage needs $U_P<U_{\mathrm{cross}}$. Continued depletion below the minimum then **weakens** the absolute disadvantage, even if both populations keep shrinking. A fixed positive power of counts preserves the ordering. An upward EPZ-driven displacement remains unverified. If both drugs lower $U$ from that baseline the model cannot explain the positive EPZ contrast. Low-nM paclitaxel may alter dynamics with little change in total soluble tubulin.

For illustration only, $p=.75,\rho=.2,F_*=1$ gives $G=.186$ at $U=1.5$, $.535$ at $1.75$, $-.236$ at $.76$ and $-.064$ at $.20$. The minimum is at 0.761 and the crossing at 1.319. The mouse upturn between 10 nM and 10 µM in section 1 can be erased by absolute signal allowances of just 0.01434 and 0.01408. This is below the earlier 0.05 reading allowance. The difference between D1 and D2 also challenges a single ideal deletion phenotype. There is no empirical localization of a minimum. [Sensitivity](../../results/cx007/upturn.tsv)

**A history test.** Subtract initial steady balance and integrate with unchanged production and degradation. Put $I_X=\int_0^t(X-X_0)\,ds$. Then

$$
I_A+\rho I_C=S(0)-S(t).
$$

This identity tolerates slow binding. After total abundance recovers, complete protection ($\rho=0$) forces exact cancellation of the signed free-protein areas. Otherwise $-I_A/I_C$ gives the relative loss coefficient when $I_C\ne0$. All measurements must be on consistent concentration scales. If translation changes or other loss compartments matter, the inference fails.

Under rapid equilibrium a transient fall of $U$ raises free STMN2 immediately. For $\rho<1$ the stock falls, and restoring $U$ sends unbound STMN2 **below** baseline during recovery. A subsequent challenge encounters less buffering than after an unperturbed history, even at matched instantaneous $U$. An upward prime predicts the reverse. The difference between two stocks contracts between factors $e^{-t}$ and $e^{-\rho t}$. A memoryless lattice sensor alone cannot retain this effect once its input resets. Persistent tail marks or expression changes could. [Synthetic recovery](../../results/cx007/synthetic_memory.tsv)

**A stronger growth test.** For condition $j$ relative to its vehicle define $X_j,Y_j$ as differences of time averages of $F_D^2-F_R^2$ and $F_D-F_R$, respectively. Under the quadratic growth law, daily log count contrasts satisfy

$$
L_j=\alpha X_j-2\alpha F_*Y_j .
$$

Two noncollinear conditions specify the coefficients with signs $+,-$. A third must make $\det[X,Y,L]=0$, with measurement uncertainty propagated. This also applies to time-varying, genotype-specific measured free pools. It needs no fitted drug dose function. A residual effect at identical histories of free pools falsifies this restricted growth mechanism.

**Serious assay rival.** Let raw signal $M=N b$ for live count $N$ and per-cell output $b$. If the raw drug response still satisfies $M_R\ge M_D$, the vehicle signal ratio must be at least $V_D/V_R$ for normalized signals $V$. At 10 nM paclitaxel the required vehicle advantage is 1.65 or 2.06, still at least 1.14 or 1.48 under ±0.10 favorable movement. A change in signal per cell can invalidate inference about counts. An absolute count reversal with no corresponding per-cell change would defeat this explanation.

## 5. Which mechanisms survive?

The rows concern different observables. Training likelihoods cannot compare a turnover hypothesis with a growth or actin hypothesis.

| Candidate | Biological basis | Empirical prediction or failure | Robustness and falsifier | Potential addition to prior work | Therapeutic relevance |
|---|---|---|---|---|---|
| Rapid soluble protection or static pools | Supported binding direction [3], idealized equilibrium | Central PTX plateaux exceed ceiling | SD boxes admit both. High early retention challenges both. | Same sharp constraint despite feedback | No exposure transport |
| Triggered sequential removal | Release plus disposal is possible | Two stages accommodate PTX plus 4D with modest allowance | Pre-existing advancement weakens timing gap. Controls challenge specificity. | Seven- to ten-minute contrast | Molecular readout only |
| GEF-H1 gate, saturated switch, WT excess | Conformation and redistribution [4,12,13] | Gate leads, switch sometimes leads, excess survives at 20% | Condition on activation distribution and history | Quantified ambiguities of a known response | No established sign for fitness |
| Proportional bulk or shared steep activation | RhoA effects on actomyosin | Bulk retained under original tolerance but KO output too high. Steep law fits ranges. | Concavity fails under both reductions. Signed cell distributions weaken dose test. | Bound on attenuation and necessary elasticity | No efficacy inference |
| Depolymerization alone or common acute stress | Polymer loss or drug burden | Both miss P responses in WT or KO | Fails as sole actin driver here | Negative control | No candidate |
| Buffer plus free-tubulin optimum | Sequestration, regulated turnover [3,18], growth law hypothetical | Can generate both signs. Mouse upturn unresolved. | Third-condition determinant, vehicle counts and recovery | One minimum and signed memory | Conditional resistance hypothesis |
| PRMT5–MATCAP, lattice history or scaffold | Methylation, cleavage and recruitment [6–8] | Interventions do not identify a selective rescue | Compare matched catalytic correction with scaffold-preserving controls at matched pool history | Orthogonal rival with a different intervention dependence | Tumor rescue alone would not demonstrate benefit |
| Durable selection, RNA processing or altered growth/readout | Ancestry, other PRMT5 substrates, inoculum and baseline growth | Ratio reversal possible without absolute harm | Matched raw counts, divisions, daughter yield and per-cell reporter | Minimum baseline advantage quantified | Essential confounders |

The useful contrasts are specific. First, compare early retention against the two conditional ranges and verify CHX onset. Second, compare actin at matched activation **distributions** and histories, including vehicle tails. Third, establish absolute count direction and the free-pool determinant before assigning residual growth effects to lattice chemistry. MATCAP catalysis would be implicated more specifically by a selective genotype interaction under catalytic normalization with recruitment retained, matched PRMT5 inhibition and matched tubulin histories. Loss of the whole protein cannot make that distinction. None of the three measurements has been reported here in resistant KP1-R6.

## 6. Prior art and significance

The search covered STMN2/SCG10, turnover, PRMT5 and taxanes, GEF-H1 concentration and threshold effects, age-dependent degradation, exponential mixtures, moment bounds, sequestration and integral feedback. [Access and query log](access.tsv) includes failures and nonresponsive results. Articles and primary panels were prioritized for decisive claims. The search was targeted, with incomplete indexing and multiple failed Europe PMC requests. No priority claim follows.

Deng et al. [3] already propose tubulin-dependent stabilization and an alternative membrane function. Deng and Mitchison [11] explicitly consider cargo and signaling alternatives. Stathmin sequestration [18] and non-exponential protein degradation [9] have long precedents. McShane et al. model newly made proteins switching states. A translation-block assay of pre-existing molecules has a different initial age distribution. Here the advance is a constraint shared by stationary mixtures and finite-pool feedback, and a time window that can distinguish them from **synchronized** entry. Hölder, moment inequalities [10] and staged waiting times are established mathematics.

Meiring et al. [4] and Asensio-Juárez et al. [13] establish the taxane–GEF-H1–actomyosin connection. The latter report attenuated release with K40R. Roy et al. [12] report acetylation-triggered release, so contraction is not a unique reporter of either tail cleavage or one lattice perturbation. The response-cone calculation [17] quantifies how much an alternative must suppress or reshape output. PEtab Select [5] supplied the comparable calibration framework.

Adaptation, integrated responses [14,15] and stathmin-family involvement in taxane response [16] predate this work. The proposed additions are the signed free-versus-bound area test and the position of a single growth minimum under a specified law. They do not predict a clinically useful concentration, establish a selective intervention or add a new combination to Mueller et al. [1]. No therapeutic nomination, efficacy claim, clinical positioning or patent novelty opinion is made.

## References

1. Mueller et al. [Acquired resistance to PRMT5 inhibition and collateral sensitivity](https://doi.org/10.1073/pnas.2024055118), Figs. 2, 4 and 5, Methods.
2. Fu et al. [Resistance to a PRMT5 inhibitor in human lung cancer models](https://doi.org/10.3390/biom16081198), Tables S2–S3.
3. Deng et al. [Tubulin regulates stability and localization of STMN2](https://doi.org/10.1083/jcb.202502192), Figs. 1–5, CHX chase methods.
4. Meiring et al. [Taxane-induced lattice changes and GEF-H1](https://doi.org/10.1038/s41556-026-02079-4), Figs. 1–3, Extended Data Fig. 2, source workbooks.
5. Pathirana et al. [PEtab Select](https://doi.org/10.1371/journal.pcbi.1014774). [Model definitions](https://petab-select.readthedocs.io/en/stable/problem_definition.html) and [calibration](https://petab-select.readthedocs.io/en/stable/calibration_tools.html).
6. Yang et al. [PRMT5-dependent MATCAP methylation](https://doi.org/10.1093/jmcb/mjag008), Figs. 3–4.
7. Yang et al. [MATCAP and CENP-E recruitment](https://doi.org/10.1038/s41467-026-75440-8), Figs. 2 and 6.
8. Yue et al. [MATCAP1 activity and lattice state](https://doi.org/10.1038/s44318-026-00772-6), Figs. 3–6.
9. McShane et al. [Kinetic analysis of protein stability reveals age-dependent degradation](https://doi.org/10.1016/j.cell.2016.09.015), especially Fig. 2.
10. Schmüdgen. [The Moment Problem](https://doi.org/10.1007/978-3-319-64546-9), classical background.
11. Deng and Mitchison. [STMN2 as a membrane regulator or tubulin effector](https://doi.org/10.1002/bies.70200), perspective abstract.
12. Roy et al. [OptoTAT and acetylation-dependent GEF-H1 release](https://doi.org/10.1083/jcb.202508095).
13. Asensio-Juárez et al. [Paclitaxel, GEF-H1 release and NM2 contraction](https://doi.org/10.1002/1878-0261.70333).
14. Gupta and Sontag. [Cumulative dose responses for adapting biological systems](https://doi.org/10.1098/rsif.2024.0877).
15. Andrews et al. [Biochemical integral feedback and neutral stability](https://doi.org/10.3389/fsysb.2026.1945919).
16. Li et al. [Stathmin-family control of microtubule dynamics and paclitaxel resistance](https://doi.org/10.3389/fonc.2026.1940719), review.
17. Charnes and Cooper. [Programming with linear fractional functionals](https://doi.org/10.1002/nav.3800090303).
18. Jourdain et al. [Stathmin and the ternary complex with two tubulin molecules](https://doi.org/10.1021/bi971491b).

## Reproducibility

Start with the [reproduction guide](reproduction.md), [source keys and hashes](sources.tsv), [search audit](provenance.md), [model-selection protocol](protocol.md) and [analysis manifest](SHA256SUMS). The scientific source meter recorded 19,330,572 bytes including failed requests, excluding Git and software dependencies. All analyses used CPU only, at no additional monetary cost. See the [recovery record](CHECKPOINT.md) for separate dependency estimates, execution checks and limits. Source workbooks and article images remain at their public locations. The committed results are reductions, mathematical witnesses and original graphics.
