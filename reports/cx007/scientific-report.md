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
