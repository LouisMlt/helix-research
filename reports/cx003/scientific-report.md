# Equal tubulin pools can conceal opposite responses to lower detyrosination

**CX-003 · Quantitative prediction for the STMN2–MATCAP hypothesis · 13 December 2026**

[Typeset report (PDF)](analysis.pdf) · [LaTeX source](analysis.tex) · [Paired activity bounds](paired-activity.md)

**Prediction.** Two mechanisms can restore the same polymer mass and detyrosination fraction, leaving even the two soluble pools identical. One accelerates assembly and both polymer exits together. The other slows the exit of tyrosinated subunits and speeds the exit of detyrosinated ones. After an isolated, sustained decrease in effective detyrosination, the first mechanism predicts **more soluble tyrosinated tubulin** at the new steady state and the second predicts **less**. The compensation settings must remain fixed during the change.

This sign separation holds for **every strictly partial decrease** over a defined interval of the published proliferative model. At a starting detyrosination multiplier of 2, a 20% decrease gives **+36.82 versus −35.10 nM** from a shared 3.52424 µM starting pool. The split response initially rises before it falls. A single early measurement could therefore suggest the wrong mechanism.

When the fractional change, initial pools and kinetic shapes are known, one late soluble Tyr concentration also identifies the initial ratio $J/q$ of gross exchange to modification flux. This ordering survives even when both responses have the same sign.

**Evidence status.** These are model deductions. There are no new biological outcomes. Neither the size of the catalytic increase, the clock, nor either STMN2 mechanism has been established in resistant lung cells. The discriminating measurement is a soluble tubulin concentration, separate from spindle localization, mitotic fidelity and outgrowth.

![Four pools, the feasibility limits, sign boundary, modeled time course and paired activity constraints](../../results/cx003/compensation.png)

**Figure 1. Equal steady pools, different responses to an isolated decrease in detyrosination.** All quantities are predictions with the proliferative CDTP constants and 5 µM total tubulin. **A** Soluble and polymer Tyr and Detyr exchange through assembly ($a$) and exit ($u_Y,u_D$). TCP removes terminal Tyr from polymer and TTL replaces it on soluble tubulin. The icons denote pools, not structures. **B** Required multipliers for exact recovery of the Detyr fraction within polymer. Joint scaling of assembly and exit and TTL adjustment at fixed exchange also preserve polymer mass. Exit alone does not. The logarithmic scale shows divergence at the dotted feasibility limits (triangles). Dots mark the reference and feasible examples at $k=2$. **C** Starting equilibria on the joint and selective-exit (split) branches have identical pools. The dark curve gives zero late change of soluble Tyr on the joint branch. With all other rates held fixed, both branches fall to its left and their signs differ to its right. The vertical dotted guide at 1.628 marks the onset of separation for all partial decreases. The upper and lower edges in percentage are limits. The right edge is the excluded joint limit. **D** For a 20% step at $k=2$, changes are relative to the common pre-step soluble Tyr concentration. The small early split increase reverses. Times use the model clock. Neither this clock nor the imposed rate change is calibrated in resistant cells. **E** The admissible effective activity ratio $K$ under common exits and fixed TTL depends on the paired constraints. With fixed assembly, matching polymer mass and composition forces $K=1$. The lower-mass example gives the R007 interval. With matched polymer pools and joint scaling, the measured exchange fold would give the upper limit. Open circles are excluded endpoints, diamonds give CDTP examples, and the ranges express mathematical feasibility without sampling uncertainty.

[Vector PDF](../../results/cx003/compensation.pdf) · [Editable SVG](../../results/cx003/compensation.svg) · [Complete numerical tables](../../results/cx003)

## 1. Which state is being restored?

Consider two comparisons. First raise the effective detyrosination multiplier $k$ above its reference value 1 and compare hypothetical compensated equilibria. Then start at each such equilibrium and lower $k$ alone, with **no readjustment** of compensation. The second comparison tests the responses of the mechanisms. It does not impose a new restoration condition.

Use the conserved, well-mixed [Grignard CDTP model](https://doi.org/10.1371/journal.pcbi.1010236) with positive multipliers and fixed kinetic shapes. Soluble Tyr and Detyr concentrations are $y,d$ and the polymer counterparts are $X,Z$, all in µM of tubulin equivalents. Define
$$
P=X+Z,\quad S=T-P=y+d,\quad f=Z/P,\quad m=P/T,\quad b=(d+Z)/T.
$$
Here polymer mass means $P$ at fixed volume or concentration scale. $f$ uses polymer alone and $b$ uses all tubulin. The common first-order assembly coefficient is $A=ap$. Unscaled exit rates $G_Y(X),G_D(Z)$ and TTL rate $H(d)$ have Michaelis–Menten form $Vx/(K+x)$. Effective TCP has $L(X)=\lambda X$. The rate constants are in [cdtp.json](../../data/cdtp.json). $k$ can absorb contributions from MATCAP, VASH/SVBP or accessibility. It is not a MATCAP-specific measurement.

Stationarity requires one modification flux $q$ and equal total gross entry and exit $J$, in µM/min.
$$
q=kL(X)=vH(d),\qquad Ay=u_YG_Y+q,\qquad u_DG_D=Ad+q,
$$
$$
J=AS=u_YG_Y+u_DG_D,\qquad \tau=P/J .
$$
$\tau$ is mean subunit time in polymer per entry under stationary exchange. Individual filament lifetime, catastrophe interval and growth velocity are different quantities.

## 2. Verification and limits of joint compensation

**Preliminary result independently recovered.** The supplied calculation proposed exact restoration of $P,f$ by varying common assembly and common exit at fixed TTL. To check it, decompose the exchange into the Detyr share of exit $\theta=G_D/(G_Y+G_D)$ and of entry $s=d/S$. For common exits $u_Y=u_D=u$, $q=J(\theta-s)$. Therefore
$$
d=H^{-1}(kL/v),\quad J=\frac{kL}{\theta-d/S},\quad
a=\frac{J}{pS},\quad u=\frac{J}{G_Y+G_D}.
$$
This gives $u/a=R=pS/(G_Y+G_D)$ and $a=q/(RG_D-pd)$ exactly. Given an interior target $0<P<T$, $0<f<1$, the **necessary and sufficient** condition is
$$
0<k<k_J=\frac{vH(d_*)}{L},\qquad d_*=S\theta=RG_D/p .
$$
Indeed $0<d_*<S$ and $H(d_*)<V_{\rm TTL}$. This single upper limit enforces both substrate availability and TTL capacity. The reconstructed state satisfies every balance and is unique. At the endpoint the net Detyr exit per unit exchange vanishes while $q$ remains positive. No finite multiplier works. As $k$ approaches $k_J$ from below, $J$ is asymptotic to $SvH'(d_*)k_J/(k_J-k)$, $b$ stays finite and $\tau$ tends to zero. This singularity limits the model family, with no implied biological threshold.

**Stronger exchange bound.** Compare two feasible joint states at the same $T,P,f,v$. With $r=k_{\rm new}/k_{\rm ref}>1$, $s_1>s_0$ and $\theta<1$ give
$$
\frac{a_1}{a_0}=\frac{u_1}{u_0}=\frac{J_1}{J_0}
=r\frac{\theta-s_0}{\theta-s_1}
>r\frac{1-s_0}{1-s_1}=r\frac{y_0}{y_1}>r .
$$
The strict inequality follows because the fraction decreases with $\theta$. Thus $b$ rises, exchange increases more than proportionally and $\tau_1/\tau_0<y_1/(r y_0)$. At $k=2$ the lower bound is 2.147 times the reference exchange. The actual prediction is 2.995 times. This comparison does not require estimating the exit share if $r$ and the two soluble Tyr levels are independently known.

**Numerical check.** Solving a scalar mass equation from the original constants gives $P=1.007918666$ µM, $f=0.244331238$, $d=0.208278541$ µM at $T=5$ µM, all multipliers one. The reference is interior with $d_*=0.989460747$ µM and $k_J=3.466292703$. The supplied joint and exit-only examples agree at the quoted precision apart from last-digit rounding. A 60-minute archived reference was used only as a check. No earlier grid was rerun.

|Model state|$k$|$a$|$u_Y$|$u_D$|$v$|$P/T$|$b$|$J$ (µM/min)|$\tau$ (min)|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|Reference|1|1|1|1|1|0.20158|0.09091|3.8923|0.25895|
|Joint|2|2.9952|2.9952|2.9952|1|0.20158|0.14282|11.6582|0.08646|
|Split exits|2|1|0.6534|2.0518|1|0.20158|0.14282|3.8923|0.25895|
|Common exit only|2|1|1.8989|1.8989|1|0.08550|0.05565|4.4582|0.09590|
|TTL only|1.2|1|1|1|4.4466|0.20158|0.05966|3.8923|0.25895|

All rows restore $f$. Both matched $k=2$ routes have $d=0.467842061$ µM and $q=1.523305302$ µM/min. See [matched.tsv](../../results/cx003/matched.tsv) for all routes at 1.2. The TTL route has **no positive solution at 2**.

## 3. When steady observables separate mechanisms

**Enzyme compensation.** At fixed $a,u,T,f$, conservation fixes $P$ since entry decreases and exit increases with $P$. Then $d=(uG_D-kL)/A$ decreases as $k$ rises. Required $v=kL/H(d)$ increases without bound as $k$ approaches $k_E=uG_D/L=1.266619668$ from below. $b$ falls and exchange is unchanged. This recovers the earlier enzyme argument.

**Common disassembly only.** At fixed $a,v,T,f$, define $C(P)=(T-P)\theta(P)$ with $X=(1-f)P$ and $Z=fP$. The balance reads $d+vH(d)/A=C(P)$. Increasing $k$ forces $P$ down. One direct justification is that the elasticity $P\theta'/\theta$ is $(1-\theta)$ times the difference of the two exit elasticities, each strictly between zero and one. Hence $PC'/C<1$. The flux $q(C)$ is increasing and concave through zero, since $dq/dC=AvH'/(A+vH')$ decreases with $d$. It follows that $q(C(P))/P$ decreases strictly, including where $C'\le0$. This ratio is proportional to $k$ and ranges from infinity to zero as $P$ runs from zero to $T$. Thus $u$ rises, $P$ and $\tau$ fall, and there is no finite upper $k$ limit for this restricted restoration of $f$.

The sign of bulk change along this route depends on the parameters. Specifically,
$$
T\frac{db}{dP}=f-\frac{\theta-(T-P)\theta'}{1+vH'(d)/A}.
$$
At CDTP for $k\ge1$, $\theta'>0$ by the exit constants, $\theta\le0.24786$, and $f[1+H'(T)/p]>0.321$. Thus $b$ falls with $P$. For a counterexample in the same kinetic class, take $T=4.5$, $f=1/2$, $A=v=1$, $L=0.4X$, $G_Y=X/(1+X)$, $G_D=4Z/(1+Z)$, $H=d/(2.4+d)$ in the same units. Now $\theta=0.8$ while $f[1+H'(d)]\le0.70834$. The sign reverses. From $k=1$ to 2, $P$ falls from 2 to 1.18826 µM but $b$ **rises** from 0.57778 to 0.61516 ([values](../../results/cx003/bulk_counterexample.tsv)). Bulk direction alone cannot identify joint compensation.

**Split exits defeat even a complete steady pool measurement.** Keep $a=v=1$. At exactly the same $P,f,k$ as the joint path, $d$ and $y$ are unchanged from that path. Set
$$
u_Y=\frac{py-q}{G_Y},\qquad u_D=\frac{pd+q}{G_D}.
$$
The Tyr exit must slow while the Detyr exit accelerates. Positive solutions persist until $p(S-d)=H(d)$, a unique crossing giving $k_S=3.705690221$. At that boundary $u_Y=0$. Gross exchange remains $pS$. Thus equal $T,m,f,b$ distinguish the three common-exit routes under their stated restrictions, but leave joint and split exactly confounded in the overlap. This ambiguity persists even if $q$ is measured.

This failure is separate from the familiar common-clock ambiguity. Within the fixed-shape common model all four multipliers can be rescaled together with no change in equilibria. An absolute $J$, calibrated subunit residence time, or calibrated response in physical time provides a clock. With split exits, $J$ alone distinguishes these two specified alternatives but does not generally recover all five free rates. At known $J$ and state, changing $q$ and readjusting both exits and TTL can still preserve everything measured. No pool measurement assigns the effective TCP contribution to MATCAP.

### A paired activity bound when soluble Detyr is unavailable

**R007 result.** At fixed assembly and TTL, the audit established unique common-exit compensation and the strict feasibility condition $0<d<S\theta$. For the exit-only example with reduced mass its sharp admissible activity ratio is $1.993115<K<2.104524$ with one unknown shared assembly-to-TTL scale. Restoring both mass and composition instead forces $K=1$ at equal total. Here $K=k_1/k_0$ measures effective activity per Tyr substrate, not total flux.

**Extension here.** If assembly and common exit accelerate together while TTL stays fixed and both polymer observables are restored, the scale changes by a known factor if the exchange fold $g=J_1/J_0>1$ is measured. With just that fold and the matched polymer pools, the sharp interval becomes $1<K<g$. At $g=2.995223$ this admits the illustrated doubling. Each bound uses a single unknown basal scale across the pair. Neither bound applies to split exits. [Equations, sharpness and uncertainty](paired-activity.md) give the tests for experimental use.

## 4. A challenge that separates matched states

**New deduction relative to the starting calculation.** At the matched equilibria, lower only $k$ and wait for a new equilibrium. Write $Y,D,W$ for the secant slopes of $u_YG_Y,u_DG_D,vH$ on their respective substrate changes. The new $q$ must fall, $d,Z$ must fall and $X$ must rise. Difference of the balances and conservation give
$$
(A+Y)\Delta y=(1-\Gamma)\Delta q,\qquad
\Gamma=Y/W+(Y/D)(1+A/W).
$$
Hence $\Gamma>1$ predicts a **rise** in $y$. For Michaelis–Menten laws the secant is $VK/[(K+x)(K+x')]$. As the decrease grows, $Y$ falls and $D,W$ rise, so $\Gamma$ strictly decreases. This brackets all partial responses between the infinitesimal and zero-TCP limits. The [full proof](sign-rule.md) establishes the following interval, convergence, and the amplitude boundary in Figure 1C.

- On the joint branch the limiting $X_*$ at zero TCP solves $p(T-X_*)=G_Y(X_*)$ and is independent of the compensation factor. The limiting change in $y$ is $d-(X_*-P)$. A nonnegative limit guarantees a strictly positive change for every partial reduction.
- For split exits, the largest possible $\Gamma$ is below one on the elevated CDTP branch. At the reference its tangent value is 0.988823, close to the boundary. Its decline with starting $k$ is proved for these constants. The sign guarantee requires reassessment under recalibration.
- With $X_*=1.371933944$ µM and $v=1$, the separation holds for $H(X_*-P)/L(X)\le k<k_J$, approximately **1.62751 to 3.46629**, upper endpoint excluded. Equivalently, for the matched starting pools $(X_*-X)/T\le b<(Z+d_*)/T$, or **12.206% to 24.715%** using rounded CDTP values. This equivalence presumes the fixed model and restored $P,f$. Fluorescence alone cannot establish the interval. Below it the sign can depend on amplitude. At $k=1.2$ reducing by 20% raises joint $y$ by 3.91 nM, whereas reducing by 90% lowers it by 70.09 nM.

**Early measurements.** Immediately after a pure step let $B=d+Z$ and $w=\dot B(0^+)$. Then $\dot Z=w=-\dot X$ and $\dot y=\dot d=0$. Differentiation gives
$$
-\ddot y(0^+)/w=u_Y G_Y'(X),\qquad \ddot d(0^+)/w=u_D G_D'(Z).
$$
These are absolute rates in inverse minutes. At fixed $P,f$ their folds across states equal the exit multiplier folds without knowing the step amplitude. For a downward step both routes initially gain soluble Tyr. For split exits at $2\to1.6$ the predicted small early increase peaks at 0.706 nM around 8.42 model seconds and crosses zero near 13.94 seconds. The late signals are about 1% of the starting soluble Tyr pool, with opposite signs. The assumed fixed controls and a resolved new plateau matter more than sampling at a particular model time. If other rates adapt, a failed sign prediction is ambiguous.

### How much exchange can one plateau identify?

**A stronger ordering.** For any positive parameters of these rate laws, at the same four initial pools, half-saturation constants and fractional decrease $\rho=k'/k$, final soluble Tyr increases strictly with the initial ratio $J/q$. The matched branches share $q$, so the joint plateau is higher after every such decrease, even outside the opposite-sign interval. At $1.2\to0.12$ both changes are negative, yet the joint response is $-70.09$ nM and the split response is $-187.55$ nM.

Set $\eta=q/A=S/(J/q)$ and $r=q'/q$. The final pool equations normalized by their initial values depend on $\rho,\eta,r$ and the half-saturation constants. They eliminate all maximal rates. Conservation fixes $r$ uniquely for each $0<\eta<y$. The [implicit derivative and inversion](plateau.md) show that a single exact plateau in the attainable range determines one $J/q$. The implied initial Detyr share of exit $(d+\eta)/S$ can then be checked against $\theta$. Absolute rates still require a clock.

For the illustrated $2\to1.6$ change the two inferred ratios are 7.65326 and 2.55515. A 1 nM increase in the plateau changes them locally by about 2.38% and 1.08% respectively at fixed inputs. This is a sensitivity calculation. Uncertainty in the starting pools, fractional step and kinetic shapes must be included in any experimental estimate.

## 5. Experimental interpretation and boundary of the claim

|Observation with interpretable uncertainty|Implication within the stated models|
|---|---|
|Higher effective $k$, restored $f$, lower $P$ and shorter residence|Compatible with common exit alone. A lower mass also has other causes.|
|Same $T,P,f$, lower bulk Detyr|Consistent with feasible TTL co-compensation. Fixed-TTL joint and split routes require higher bulk Detyr.|
|Same $T,P,f$, higher bulk Detyr, unchanged $J$|Contradicts joint scaling with fixed TTL. Compatible with split exits.|
|Same matched state in the separation interval, late $y$ rises after a verified isolated partial decrease|Contradicts the specified split mechanism. A fall contradicts the joint mechanism. An unresolved sign is inconclusive.|

A fair comparison requires matched, near-stationary resistant cells under maintained PRMT5 inhibition, comparable mitotic stage and total available tubulin, and independent biological replication. Verify the elevated effective rate and stable TTL, exclude concurrent exchange changes during the challenge, and distinguish accessible soluble Tyr from sequestered tubulin, other isotypes and ΔC2 products. Calibrate mass recovery and the sensitivity to changes of order 1% in the illustration. Prespecify equivalence margins for restoration from real assay precision. A nonsignificant difference is insufficient. Verify spindle-specific distribution, MATCAP attribution and CENP-E scaffolding separately. Heterogeneous polymers, spatial redistribution, feedback and irreversible modification can defeat the four-pool inference.

**Empirical gate.** [Grignard S1 Data](https://doi.org/10.1371/journal.pcbi.1010236.s006) contains intensity summaries without the necessary partition. [Beccari et al.](https://doi.org/10.5281/zenodo.15346391) provide accessible growth, extraction and nocodazole tables, but no joint exchange and modification measurement. [Matson et al.](https://doi.org/10.64898/2026.11.07.764673) report growth, catastrophe and relative partition in different assays. These observations challenge a universal sign for STMN2 effects. They do not calibrate resistant-cell fluxes. The [targeted file audit](measurement-audit.md) records the eligibility rule, file sizes, source limits and exclusions. No new biological table qualified for analysis.

**Prior work and causality.** [Grignard](https://doi.org/10.1371/journal.pcbi.1010236) established the model and studied parameter co-variation. [Tang](https://doi.org/10.1016/j.cub.2023.10.068) showed how heterogeneous enzyme action and stabilization can shape spatial enrichment. The [previous Helix analysis](../scientific-report.md) demonstrated ambiguity of aggregate measurements. The R009 analysis already gave the common-exit obstruction, enzyme route and relative-rate reconstruction. The joint formula and its numerical example were supplied for verification. The R007 audit added the common-exit activity bound. The additional results here are the joint exchange bound, the bulk sign criterion, the split mimic, the finite-change discriminator and the single-plateau inversion. No claim of worldwide originality is made.

[STMN2-dependent resistance](https://doi.org/10.1073/pnas.2024055118) and [PRMT5-dependent MATCAP regulation](https://doi.org/10.1093/jmcb/mjag008) come from separate experimental contexts. [MATCAP loss can itself impair congression](https://doi.org/10.1038/s41467-026-75440-8). The missing causal comparison remains STMN2-intact versus deficient resistant KP1-R6 cells with native versus selectively normalized MATCAP output during maintained PRMT5 inhibition. Both the additional mitotic errors and the viable-outgrowth deficit must narrow through improvement in deficient cells. Corrected local catalysis without preferential recovery of both would challenge that joint claim. A kinetic sign by itself cannot establish rescue or clinical benefit.

## Reproduction

Run `bash scripts/cx003.sh` from the Helix root in the existing environment. [Calculation notes](reproduction.md) give the pinned inputs, tolerances, file guide, limits and numerical checks. The [complete proof](sign-rule.md) and [measurement audit](measurement-audit.md) are integral supplements.
