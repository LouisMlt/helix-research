# Can STMN2 change the sign of a tubulin modification response?

**Helix · Molecular mechanisms of PRMT5 inhibitor resistance · CX-006 · 13 December 2026**

**A two-step mechanism predicted a held-out molecular time course.** In published microtubule experiments, removing the terminal tyrosine in advance gave MATCAP1 a head start in generating ΔC2 tubulin. We derived a quantitative prediction for that advantage. Its time course should have the same shape as the *intermediate* measured in a separate assay. The normalized error was **0.082**, compared with **0.169** for a constant excess rate and **0.218** for a proportional change in downstream product. The advantage persisted in 50-second bins and disappeared at individual 5-second frames. This is a retrospective check of a molecular restriction within one publication. No tumor data entered the calculation.

**New conditional prediction for STMN2.** Shorter residence can suppress a two-cut response at low exposure yet amplify the *increment* near saturation. We derive two conditions on the timing of lattice renewal that force this sign change. A second result gives a sharp threshold at which faster modification overcomes even unfavorable renewal timing. The required timing and catalytic measurements are missing in resistant lung cells. Both a MATCAP-dependent explanation and a tubulin-availability mechanism remain plausible. Neither acquired resistance nor collateral paclitaxel sensitivity follows from the molecular measurements alone.

**Previously established.** [Mueller et al.](https://doi.org/10.1073/pnas.2024055118) discovered the resistance and taxane phenotypes. [Nicot et al.](https://doi.org/10.1126/sciadv.adi7838) and [Yue et al.](https://doi.org/10.1038/s44318-026-00772-6) established MATCAP1 tail processing. Yue et al. reported the substrate lag and preferential binding on Taxol versus peloruside A (PelA). The contributions here are the shape test, quantitative bounds, exposure-order prediction and conditional link to STMN2-dependent dynamics. These are deductions and reanalyses of existing experiments. No clinical benefit or experimental validation of compensation is claimed.

[Mathematical demonstrations](derivations.md) · [Frozen tests](protocol.md) · [Constraint ledger](constraints.tsv) · [Numerical outputs](../../results/cx006/) · [Reproduction](reproduction.md)

![A two-cleavage scheme, measured time courses, held-out substrate prediction and separate binding and product measurements.](../../results/cx006/substrate.png)

**Figure 1. A substrate comparison tests the reaction mechanism.** A shows the terminal glutamate (E) and tyrosine (Y) of the α-tubulin tail. B shows pooled changes in ΔC2-Fab fluorescence for intact and precleaved substrates. C compares their difference with templates fixed before the numerical curves were opened. Each series is scaled by its own final bin. D shows the sensitivity of the comparison to temporal resolution. The final point fixes scale and is excluded from error calculation. E compares separate assays, normalized to GDP vehicle within each assay. These means cannot resolve variation between experiments. Original analysis of [Yue et al., Figs. 3D, 4H, 5D and 6C](https://pmc.ncbi.nlm.nih.gov/articles/PMC13269789/). [Vector PDF](../../results/cx006/substrate.pdf) · [Editable SVG](../../results/cx006/substrate.svg)

## 1. What the molecular data actually constrain

The mechanistic question concerns a selected, established resistant state under continued PRMT5 suppression. The collateral taxane question concerns a separate drug response. A common cause of both would be an additional finding. The evidence below sets the boundaries for any such interpretation.

| System and source | Direct observation | What can enter a model |
|---|---|---|
| Murine KP1-R6, [Mueller et al., Figs. 2G–I, 4E–G and 5A–B](https://pmc.ncbi.nlm.nih.gov/articles/PMC8403834/) | After selection with $10\,\mu\mathrm M$ EPZ015666, R6 retained proliferation during drug exposure. Resistance persisted after ten passages without drug in the lines tested. Two *Stmn2* deletion derivatives lost acquired resistance in five-day EPZ015666 curves and the *extra* sensitivity in separate four-day paclitaxel curves. | The mouse dose-curve readout is relative to vehicle. Methods specify RealTime-Glo by default for these curves. Resazurin was used for the separate drug screen and Fig. 3C. Shared ancestry, possible clone selection and unmeasured baseline proliferation prevent tumor-level replication or a death-rate estimate. Parental deletion before selection tests acquisition. H23-R1/R2 showed induction and sensitivity without the same deletion comparison. |
| Resistant background, [Fowler et al., v1 Fig. S4c,e–h](https://pmc.ncbi.nlm.nih.gov/articles/PMC12889434/) and [v2 Fig. 2F,G](https://www.biorxiv.org/content/10.64898/2026.01.30.702866v2.full.pdf) | The first preprint reported that *Stmn2* alone failed to confer resistance in parental KP Late cells. The retrieved October revision reports induction and cites earlier necessity. Its data statement says deposition is in progress. | Sufficiency is a v1 observation. The updated main text is not an independent replication. No expression value was converted into active protein. |
| [Yang et al., J. Mol. Cell Biol., Figs. 3E–F, 4A–L](https://doi.org/10.1093/jmcb/mjag008) | PRMT5 methylation at R74/R99/R104 reduced MATCAP binding on GMPCPP microtubules at $30^\circ\mathrm C$ to about $0.47$ of the unmethylated intensity (visual estimate, 16 microtubules per group, three experiments). Fig. 4I shows attenuation on tubulin heterodimers. U2OS spindle signals increased after $5\,\mu\mathrm M$ EPZ015666 for 24 h. | A biochemical direction and a separate cellular phenotype. WT versus 3RK replacement gave roughly 24% versus 49% misalignment (31/37 cells across three experiments). The substitutions can change more than methylation. No crossed methylation and Taxol/PelA assay was identified. |
| [Yang et al., Nature Communications, Figs. 2i and 6b](https://doi.org/10.1038/s41467-026-75440-8) | Catalytically inactive E281Q retained CENP-E recruitment with mean normalized signal 2.555 versus 0.969 for WT (15 microtubules per group pooled across three experiments). Condensation variants impaired alignment. | [Previously calculated summaries](https://github.com/LouisMlt/helix-research/blob/fd444c1e66f5d650150632cf8c47412bc999433a/results/cx005/matcap.tsv). Whole protein removal, replacement and catalytic correction need different interpretations. |
| [Matson et al., preprint Fig. 1C–H and Supplementary Fig. 1](https://doi.org/10.64898/2026.11.07.764673) | Recombinant human STMN2 (TP302914) at $0,2,5,10\,\mu\mathrm M$ in $10\,\mu\mathrm M$ porcine brain tubulin, GMPCPP seeds with GTP at $37^\circ\mathrm C$. Approximate growth speeds $0.018,0.010,0.006,\sim0\,\mu\mathrm m/\mathrm s$ and distances $1.8,0.7,0.4,\sim0\,\mu\mathrm m$ by visual reading. More catastrophes at $2\,\mu\mathrm M$. | Three-minute recordings at 3 frames/s after about five minutes of equilibration. Only fully visible filaments were included. The faster, more catastrophe-prone end was designated plus. Five or more films per chamber do not establish independent samples. Event denominators and a numeric table were unavailable. |
| [Manna et al., abstract](https://doi.org/10.1021/bi061819d), [Deng et al., Figs. 3–4](https://doi.org/10.1083/jcb.202502192), [Beccari et al., Figs. 3–4](https://doi.org/10.1073/pnas.2502294122) | SCG10 enhanced early plus-end growth by about 50% at a 1:30 ratio in $20\,\mu\mathrm M$ tubulin, with distinct minus-end effects. Soluble tubulin binding stabilizes STMN2. Paclitaxel accelerated STMN2 loss in translation-blocked cells. A binding-deficient variant retained motor axon regeneration activity. | Universal growth suppression, a fixed active STMN2 concentration under taxane and universal dependence on tubulin binding are unsafe assumptions. Matson Fig. 3 also shows higher basal axonal growth yet impaired recovery after nocodazole washout following depletion. |

The mouse [Fig. 4 curves](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4b54/8403834/0ef677cebee2/pnas.2024055118fig04.jpg) cover multiple concentrations. The supplement request again returned HTTP 403. The figure supports direction and dose dependence with convergence at some doses. It cannot supply verified independent run estimates, equivalent target suppression during every taxane exposure or intracellular drug occupancy. No fitted midpoints were inferred from image coordinates. At the $10^{-8}$ M paclitaxel tick the resistant curve lies below the two knockout curves in Fig. 4E. The $10^{-5}$ M region of Fig. 4F shows the opposite ordering for EPZ015666. These are visual directional checks only. The [access ledger](access.tsv) and [verified prior sources](reuse.tsv) distinguish unavailable inputs from measured negatives.

## 2. A prediction from the reaction sequence

Denote an intact tail by $Y$, detyrosinated but otherwise intact tubulin by $D$ and the doubly truncated product by $C$. A single exposure history $h(t)\ge0$ multiplies the effective first and second hazards $a,b>0$ in inverse seconds. It may include delayed binding, finite enzyme occupancy and variations in substrate accessibility. For example, a rapid equilibrium occupancy $E_{\rm free}/(K_d+E_{\rm free})$ saturates at one, with total enzyme conserved between free and bound forms. The data do not establish that equilibrium or fix $K_d$. Write $z=\int_0^t h(u)\,du$. For a retained cohort initially in $Y$,

$$
\frac{dY}{dz}=-aY,\qquad
\frac{dD}{dz}=aY-bD,\qquad
\frac{dC}{dz}=bD,\qquad Y+D+C=1.
$$

Put $Q=1-e^{-bz}$ for ΔC2 production starting from $D$. Solving the first two equations gives $Y=e^{-az}$ and $D=a(e^{-az}-e^{-bz})/(b-a)$, with limit $az e^{-az}$ for equal hazards. Hence

$$
\boxed{Q-C=(b/a)D.}
$$

This predicts the entire *shape* of the advantage from prior detyrosination. A fixed precleaved fraction $p$ scales that advantage by $p$. The identity still holds after averaging arbitrary matched exposure histories when $b/a$ is common. It needs no estimate of the absolute cleavage rates. It can fail if the second enzyme responds differently, if priming changes binding or substrate composition, or if fluorescence gain or saturation differs. In particular, a common clock is a restriction on two reactions, not a claim that one enzyme molecule remains on one tail.

### Locked numerical comparison

The [freeze at fa26437](https://github.com/LouisMlt/helix-research/commit/fa2643734b0f3db20da7a883f5f7a68ab807b9f9) preceded numerical inspection of product curves. Binding measurements, workbook headers, the published figures' qualitative conclusions and the 2021 outcomes were already known. No held-out values determined the equations, comparison curves, bins or tolerance. The numeric checks come from one study. Independence between preparations cannot be assumed.

- **Reference.** Yue et al. Fig. 3D tracks both Fab channels on 29 Taxol-stabilized HeLa microtubules across three experiments, using 1 nM Halo-MATCAP1 in COS-7 lysate at room temperature. The two shapes are the intermediate $D$ and product $C$ templates.
- **Test.** Fig. 4H reports product fluorescence on intact and VASH1/SVBP-precleaved, washed substrates, 24 microtubules per condition across two experiments. The arithmetic mean on intact substrates is subtracted from the mean on precleaved substrates without pairing individual filaments.
- **Scoring.** Subtract each initial frame. Average over six right-closed 100 s bins at 5 s spacing. Divide each curve by its own final-bin mean. Root mean squared error (RMSE) uses the first five bins. The final bin fixes scale. This is a retrospective shape comparison using the end of the held-out trace, with no forecast of its absolute amplitude. A descriptive tolerance of 0.15 was fixed before opening the values. Biological variance cannot be estimated from the 121 frames or from the pooled tracks without experiment identifiers.

| Time interval (s) | Observed excess (a.u.) | Scaled observation | Predicted from $D$ | Predicted from $C$ | Linear ramp |
|---|---:|---:|---:|---:|---:|
| 0–100 | 2.39 | 0.084 | 0.134 | 0.044 | 0.095 |
| 100–200 | 9.59 | 0.337 | 0.448 | 0.198 | 0.276 |
| 200–300 | 19.45 | 0.683 | 0.710 | 0.398 | 0.457 |
| 300–400 | 26.54 | 0.931 | 0.891 | 0.568 | 0.638 |
| 400–500 | 24.43 | 0.857 | 0.984 | 0.790 | 0.819 |
| 500–600 | 28.49 | 1 | 1 | 1 | 1 |
| **RMSE** | | | **0.082** | **0.218** | **0.169** |

The late mean change was 171.78 versus 143.29 a.u., a 19.88% excess. The signal difference was positive in 99 of 100 frames after 100 s, with a negative value at 125 s. These correlated observations describe a time course, with no binomial test. The additional diagnostic $C(t)\propto\int_0^t D(u)\,du$ for a constant second hazard scored 0.098 in Fig. 3D. A fit in normalized fluorescence does not identify a catalytic rate.

**How fragile is this result?** At 50 s the three RMSEs were 0.097, 0.204 and 0.156. At 5 s with the last frame fixing scale, they were 0.276, 0.218 and 0.199. All three failed the declared 0.15 tolerance at that resolution. Keeping the last 100 s for scale while evaluating individual frames through 500 s gave 0.212, 0.300 and 0.263 in an exploratory analysis. The difference of two large signals is fragile. Multiplying the precleaved trace by 0.95 gives 0.106 RMSE, by 0.90 gives 0.303, and by 0.834 erases the late excess. Omitting one influential intact microtubule raises the primary score to 0.167. These are sensitivity checks, without a confidence interval.

**Trace audit.** All 24 intact Fig. 4H trajectories match trajectories in Fig. 2I's 37-member MATCAP1 group after initial-frame subtraction. We count the shared records once. No such match to Fig. 3D was found. Single-channel Fig. 2D and 2I shapes differed from Fig. 3D by 0.024 and 0.028 RMSE. In Fig. 2 the mean final-bin ΔY changes for MATCAP1, VASH1/SVBP and lysate control were 180.81, 208.60 and −3.72 a.u. Corresponding ΔC2 changes were 131.98, 1.45 and 3.10 a.u. The Fig. 2 channels have different track counts and gains. These checks do not constitute an independent second validation.

[Bin means](../../results/cx006/gap.tsv) · [Signed residuals](../../results/cx006/shape.tsv) · [Scores](../../results/cx006/scores.tsv) · [Trace audit](../../results/cx006/overlap.tsv) · [Gain sensitivity](../../results/cx006/gain_sensitivity.tsv) · [Track influence](../../results/cx006/influence.tsv)

## 3. Does more binding quantitatively explain more product?

[Yue et al.](https://doi.org/10.1038/s44318-026-00772-6) measured microtubule association and modification in different assays. Fig. 4C counts prebound and new molecules over 30 s at 10 pM, with many dwell times right-censored. Its landing rate is unsuitable as an association constant. Fig. 4E at 1 nM gives mean WT binding 296.12 versus 294.31 a.u. on intact and precleaved Taxol microtubules. This supports checking a matched-history prediction without demonstrating equal catalytic access. Fig. 5H shows an additional route to increased binding with active KIF5C (353.86 versus 143.66 a.u. without motor, 142.78 with KIF5C and ADP).

### A restriction on the binding explanation

Use the Fig. 5D mean binding ratio $r$ as a deliberately stringent proxy for the multiplier of *both* cleavage hazards during the six-minute Fig. 6C assay. At each underlying exposure $z$,

$$
\frac{D(rz)}{r}=az\int_0^1 e^{-rz[au+b(1-u)]}\,du.
$$

This nonnegative mixture of exponentials must decrease with $r$, and its logarithm must be convex. These constraints survive arbitrary matched mixtures of baseline exposure. The linear low-conversion limit instead requires a constant product-to-binding ratio. The comparison uses the ΔY *intermediate* signal. Even at constant turnover per bound enzyme the second cut eventually removes that signal.

| HeLa lattice | Binding mean ± SD, Fig. 5D | ΔY mean ± SD, Fig. 6C | Binding fold | ΔY fold | Relative ΔY / binding |
|---|---:|---:|---:|---:|---:|
| GDP vehicle | 1100 ± 242 | 407 ± 106 | 1 | 1 | 1 |
| GDP + Taxol | 2173 ± 322 | 585 ± 103 | 1.975 | 1.440 | 0.729 |
| GMPCPP vehicle | 3410 ± 545 | 615 ± 100 | 3.099 | 1.512 | 0.488 |

Signals are background-subtracted a.u., mean ± microtubule SD. Binding uses 56, 67, 83 tracks and product uses 61, 62, 65, each panel pooling three experiments. Both use 1 nM Halo enzyme in lysate and 10% glycerol during binding or reaction with $20\,\mu\mathrm M$ Taxol or vehicle. The room-temperature snapshot and $37^\circ\mathrm C$ reaction followed by washing and Fab detection need not share an exposure multiplier.

The monotone inequality holds. Log-convexity **narrowly fails** using the deposited means. A factor of 1.0087 per product mean suffices to restore it. The article reports 2.1 and 3.4 binding folds, which give a passing curvature check. We could not recover the weighting behind those printed ratios. A common linear conversion requires at least a factor of **1.432** per mean using deposited ratios, or 1.499 using printed ratios. A state-invariant intermediate needs 1.230. Thus both rigid alternatives fail even at 20% multiplicative tolerance. These distances allow each product mean to move up or down by a common factor with binding fixed. They neither estimate sampling error nor establish the unique cause of the sublinear response. Purified protein in Fig. EV7C,E shows the same broad direction.

[Measured means, SDs and denominators](../../results/cx006/endpoints.tsv) · [Both normalizations](../../results/cx006/lattice.tsv) · [Feasibility distances](../../results/cx006/lattice_checks.tsv)

### Distinguishing two steps by reversing exposure order

For one retained cohort let two regimes have hazards $(a_i,b_i)$ over durations $t_i$. Compare the same two regimes in opposite order. The terminal intact fraction is identical. With $K_i=\int_0^{t_i}e^{-a_i u-b_i(t_i-u)}\,du$, direct propagation gives

$$
\boxed{C_{12}-C_{21}=Y_0(a_1b_2-a_2b_1)K_1K_2.}
$$

This is a sign test without a fitted clock. If lattice state changes only the common exposure, order has no effect. If state 2 selectively accelerates the first cut, it gives more ΔC2 when encountered **first**. If it selectively accelerates the second cut, it gives more when encountered **last**. Pre-existing intermediate cancels. In a simple additive background with constant VASH first-cut rate $v$, CCP second-cut rate $c$ and MATCAP rates $m_1,m_2$ multiplied by $r>1$ in state 2, the determinant is $(r-1)(v m_2-c m_1)$.

This prediction needs a retained cohort, verified state histories, equivalent integrated exposures across orders and no persistent change to the enzymes. Drug exchange alone cannot ensure those conditions. [Yue et al. 2023, Fig. 4](https://doi.org/10.1016/j.cub.2023.07.062) found higher VASH1/SVBP activity on GMPCPP microtubules without comparably higher binding. [CCP1 studies](https://doi.org/10.3390/biom13020357) show an alternative ΔC2 route in TTL-deficient HeLa cells. In the 2026 Yue study, Fig. 6D, CHL-1 cells lacking VASH1/2 showed little Taxol-induced detyrosination except at long blot exposure. These observations make the two-background simplification conditional. A positive or negative order effect could also reflect state-dependent turnover. A null result does not specify the enzyme.

In addition, under matched histories the two-cut product obeys $1\le C(rz)/C(z)\le r^2$ for $r\ge1$. If *only one* hazard scales, the upper limit is $r$. Both follow by integrating the two waiting-time densities over the triangle of completion before exit. A product gain above $r$ would therefore discriminate against a one-step change when the actual acceleration is independently established. The Taxol/PelA binding ratio alone cannot set that ceiling.

## 4. A quantitative prediction for STMN2-dependent renewal

**Exploratory extension after the frozen comparison.** Consider the fraction of newly incorporated dimers that reach ΔC2 before first exit or the end of the observation, whichever comes first. This avoids counting a modified dimer repeatedly. A snapshot of polymer fluorescence samples the survivors and is a different observable.

![Synthetic renewal intervals, a sufficient dominance bound, and the predicted reversal in the STMN2 difference in ΔC2 gains.](../../results/cx006/residence.png)

**Figure 2. Conditional mathematics and synthetic examples only.** A shows how two complete resets can give short or long exposures depending on timing. B gives the sufficient threshold for any increasing product response under uniform incorporation. C compares two hypothetical renewal profiles weighted by approximate Matson Fig. 1H bar heights. The illustrative multiplier 3.80 uses a reported binding contrast as a scenario. Neither a catalytic multiplier nor a tumor response was measured here. [Vector PDF](../../results/cx006/residence.pdf) · [Editable SVG](../../results/cx006/residence.svg) · [Example values](../../results/cx006/synthetic_interaction.tsv)

### What catastrophe measurements leave open

For an independent exponential exit clock of rate $\lambda$ and constant cleavage hazards, the two-cut probability is $ab/[(a+\lambda)(b+\lambda)]$. This standard identity is the Laplace transform of two waiting times. At $a=b=1/T$, three residence laws with mean $T$ give different probabilities. Deterministic residence gives 0.264, exponential residence 0.250, and equal masses at $0.1T$ and $1.9T$ give 0.632. The short and long subpopulations change the response substantially even with the same mean. [Residence examples](../../results/cx006/synthetic_residence.tsv)

Catastrophe initiates shrinkage at an end. Rescue can preserve much of the lattice. Incorporations at different depths therefore have different residence times. [Age-dependent tip dynamics](https://doi.org/10.1016/j.cub.2013.05.059), [stochastic enzyme and stability feedback](https://doi.org/10.1016/j.cub.2023.10.068) and a [2026 fibroblast turnover preprint](https://doi.org/10.64898/2026.09.10.750621) caution against reading age from detyrosination or assigning one exit hazard to a catastrophe histogram.

A simpler physical consequence is immediate. Continuous growth at speed $v$ gives age $d/v$ at distance $d$ behind a stationary growth front in the tip frame, without flux, loss or exchange. Slower growth **increases** exposure at that distance. Yet for a random new incorporation during uninterrupted constant growth the birth time is uniform regardless of $v$. Slower growth alone cannot reduce the fraction modified in that cohort. It can reduce the total number of modified dimers. Buffering must specify which quantity matters.

### A bound that does not require the exact reset times

Suppose growth is continuous at constant incorporation flux, a reset removes all new lattice instantaneously, and growth restarts immediately. Let $n$ be the number of positive segments including the last one in a film of length $T$. Segment lengths are $w_j T$ with $\sum_j w_j=1$. For a uniformly sampled incorporation the time $A$ to exit or censoring satisfies

$$
\Pr(A/T>u\mid w)=\sum_j(w_j-u)_+,\qquad
(1-nu)_+\le \Pr(A/T>u\mid w)\le (1-u)_+.
$$

Averaging and using convexity gives a sharp sufficient condition. If both hazards in a higher-activity group increase by factor $r$ relative to a reference observed for the same duration, then

$$
\boxed{r\ge\mathbb E[n_{\rm high}]\quad\Longrightarrow\quad
\mathbb E[C(r A_{\rm high})]\ge\mathbb E[C(A_{\rm ref})].}
$$

The result holds for every increasing response, including total Tyr loss and ΔC2. The intermediate alone need not increase. The proof uses stochastic ordering and makes no exponential assumption. The high-activity lower bound also holds if some new lattice survives resets with no additional exits and births unchanged. The sign-reversal calculation below requires the stronger complete-reset assumption. Nonuniform incorporation, a paused period, hidden exits and preferential loss of particular tails require measured residence distributions. [Proof and sharpness](derivations.md)

**Numerical feasibility, not a treated-cell estimate.** Matson Fig. 1H shows roughly $(36,45,17,2,0)\%$ and $(20,31,37,10,2)\%$ in categories of zero through four catastrophes for 0 and $2\,\mu\mathrm M$ STMN2 (reported Fisher $p=0.0013$). The plot labels percentages of events and shows three large points per category. Neither the main text nor the three-page supplement gives enough denominators or timing to reconstruct the individual risk sets. A targeted DataCite query using the preprint DOI returned no linked dataset. This leaves public availability of any separate table unresolved. If these weights described films, with each counted event a full reset, the illustrative mean segment counts would be **1.85 and 2.43**. Allowing ±2 percentage points per bar while maintaining unit total gives 1.77–1.97 and 2.31–2.55. This is a reading-error scenario only.

Yue Fig. 5F, using 2 nM mNeonGreen-MATCAP1 lysate on HeLa GDP microtubules stabilized in Taxol or PelA buffers, gives WT $666.70/175.56=3.798$ (70 and 71 microtubules). E281Q gives $626.90/203.27=3.084$ (51 and 58). Both pool two experiments. Let $r=3.798\,\eta$ where $\eta>0$ collects the unknown conversion from this WT binding contrast to a common catalytic speed multiplier in the target. For the second hypothetical profile, $\eta\ge 2.43/3.798=0.640$ would suffice, or 0.672 at the upper reading bound. If only one reaction scales, the common-multiplier theorem does not apply. If the two multipliers are known separately, their minimum supplies a conservative lower bound for ΔC2 by coupling the two waiting times.

**No measured Taxol/PelA ordering in KP1-R6 follows.** The stabilization buffers were $10\,\mu\mathrm M$ Taxol and $1\,\mu\mathrm M$ PelA. The binding comparison did not match drug-site occupancy, exposure history, intracellular free drug, polymer mass, isotype composition or end dynamics in resistant cells. [Kellogg et al., Table S1](https://doi.org/10.1016/j.jmb.2017.01.001) found axial repeats of 81.5 Å for GDP, 81.8 and 82.3 Å with Taxol added after or before polymerization, and 81.0 Å with peloruside. The protocol matters. The 0.47 methylation ratio from GMPCPP cannot be multiplied into the Taxol/PelA contrast. A meaningful comparison would establish the local activity ratio under the actual methylation state and match, or resolve quantitatively, polymer history and subunit residence within each STMN2 state. Equal nominal doses cannot accomplish this.

### When the STMN2 interaction must change sign

Let $s=1$ denote more active STMN2 and $s=0$ less. Define $\bar n_s=\mathbb E_s[n]$ and $M_s=\mathbb E_s\sum_j w_j^3$. $M_s$ weights long uninterrupted intervals strongly. Let $G_s(x)$ be the per-incorporation ΔC2 fraction at baseline dimensionless exposure $x=aT$, with fixed $\rho=b/a>0$ and matched interval distributions across the two activity conditions within each $s$. Define

$$
J(x)=[G_1(rx)-G_1(x)]-[G_0(rx)-G_0(x)] .
$$

This compares molecular gains. The small-exposure probability for each intact tail is proportional to squared residence, whereas the high-exposure deficit is proportional to the number of recent restarts. More precisely,

$$
\begin{aligned}
J(x)&=\frac{\rho(r^2-1)}6(M_1-M_0)x^2+O(x^3) &&(x\downarrow0),\\
J(x)&=\frac{(1+1/\rho)(1-1/r)}{x}(\bar n_1-\bar n_0)+o(x^{-1}) &&(x\to\infty).
\end{aligned}
$$

**If $M_1<M_0$ and $\bar n_1>\bar n_0$, the sign must change for every fixed $r>1$.** At low exposure short segments suppress the extra second cuts. At high exposure long-lived material is already almost fully converted, leaving the recently renewed population more room to respond. This statement concerns an increment. It does not imply a higher absolute ΔC2 level with STMN2. To vary $x$ while holding the laws fixed requires an activity change or a verified common rescaling of histories. Simply waiting longer can change the number and spacing of resets.

For equally spaced intervals within each hypothetical film, $M$ decreases from 0.493 to 0.326. At $r=3.798$ and $\rho=1$ the calculated $J$ is −0.0611 at $x=1$ and +0.0582 at $x=10$, with a zero near $x=3.60$. Varying $\rho$ from 0.1 to 10 moves the bracketed zero from 18.71 to 1.87. These dimensionless values are synthetic. At the same counts, clustering all but one segment into 2%-of-window intervals raises the second profile's $M$ to 0.918. Against the evenly spaced first profile the low-exposure sign then reverses. Counts alone cannot establish the premise.

For a fixed nonzero fraction of tails entering already in $D$, the leading ΔC2 response becomes linear. The molecular sign change is therefore most informative together with the starting-state, early-power and exposure-order tests. [Bound values](../../results/cx006/exposure_bounds.tsv) · [Sensitivity](../../results/cx006/bar_sensitivity.tsv) · [Timing counterexample](../../results/cx006/synthetic_partition.tsv) · [Crossings](../../results/cx006/synthetic_crossings.tsv)

## 5. What can distinguish resistance mechanisms?

### An independent physical alternative

STMN2 may act through soluble-tubulin availability or recovery during a broader PRMT5-dependent change in cell state. A passive competitor can be bounded without estimating its affinity. Express concentrations in tubulin dimers, with total $T_{\rm all}=P+F+B(F)$, polymer $P$, free tubulin $F$, and reversibly bound tubulin $0\le B(F)\le 2S$ at STMN2 concentration $S$. Assume a fixed amount of protein and nondecreasing binding. For a common draw $\delta P>0$ into polymer from the same initial nonpolymer pool and free concentrations $F_0,F_1$ before and after,

$$
0\le F_0-F_1=\delta P-[B(F_0)-B(F_1)]\le\delta P.
$$

Thus passive binding **cannot amplify absolute free-tubulin loss** relative to an unbuffered pool under this matched draw. It can leave less free tubulin at the end and can amplify fractional loss. For illustrative two-dimer binding $B(F)=2SF^2/(K^2+F^2)$, fractional amplification occurs exactly when $F_0F_1>K^2$. For a synthetic draw from 10 to 7 concentration units with $S=2$ and $K=1$, free tubulin falls from 6.10 to 3.33. The loss is smaller than three units but about 45% of baseline versus 30% unbuffered. At $K=20$ the fractional loss falls to 29%. [Calculation](../../results/cx006/synthetic_buffer.tsv)

This competitor naturally permits slower growth and a local reserve for recovery. The stimulation seen by Manna et al. excludes universal passive inhibition at fixed end conditions. Deng et al. also found drug-dependent STMN2 turnover, so a fixed reserve is a short-window restriction. Neither the passive reserve nor a spatial modification cost has an independently known map to viable outgrowth.

| Question | MATCAP-dependent buffering | Independent STMN2 function | Distinguishing observation |
|---|---|---|---|
| Why might R6 tolerate continued suppression? | STMN2 could reduce damaging exposure or lower susceptibility to an abnormal spindle pattern. | A soluble reserve, altered end behavior or tolerance of other PRMT5 effects could support recovery. MATCAP chemistry can coexist as a passenger. | Does selective correction of a verified abnormality preferentially restore deficient-cell alignment **and** outgrowth? |
| Why might R6 respond more strongly to paclitaxel? | A state-sensitive cleavage response could change the modification pattern. Its increment can change sign with exposure. | A smaller remaining free pool, altered recovery or drug-dependent STMN2 turnover could matter even with little MATCAP contribution. | Resolve the separate taxane response after matching suppression history, polymer change, occupancy and residence. Test whether a selective catalytic change removes the excess response while preserving recruitment. |
| What would disfavor the restricted physical mechanism? | A reproducible order effect with matched uncut fraction challenges proportional hazards. Failure of the conditional timing reversal challenges the two-step renewal model. | A larger absolute loss at equal polymer draw challenges passive equilibrium binding, as does enhanced growth under fixed monotone end conditions. | Establish the arm-specific histories and local readouts before interpreting the sign. |

Both explanations are permitted the measured tail chemistry and tubulin binding. Neither is assigned a fitted survival function. The measured-data comparisons are between restrictions on molecular responses with the same scale normalization. The competing tumor mechanisms have zero fitted survival parameters each and cannot be ranked by a likelihood, information criterion or number of curves reproduced. The comparisons exclude particular physical simplifications, leaving broader mechanisms viable.

### Resistance and taxane sensitivity require separate causal tests

For established resistant cells under equivalent verified PRMT5 suppression, let $\mu_Z(s,m)$ denote the interventional mean of endpoint $Z$ after setting STMN2 status $s$ and leaving MATCAP output native ($m=N$) or selectively normalizing an abnormal local catalytic component ($m=R$). Recruitment, scaffold function and other PRMT5 effects must remain comparable. With viable descendants per starting cell $Y_{\rm out}$ at fixed follow-up and congression-error risk $E$ at first tracked mitosis, define

$$
\Delta_Z(s)=\mu_Z(s,R)-\mu_Z(s,N),\qquad I_Z=\Delta_Z(0)-\Delta_Z(1).
$$

The [earlier causal prediction](https://github.com/LouisMlt/helix-research/blob/fd444c1e66f5d650150632cf8c47412bc999433a/reports/cx005/scientific-report.md) requires both $\Delta_{Y_{\rm out}}(0)>0$ and $I_{Y_{\rm out}}>0$, together with $\Delta_E(0)<0$ and $I_E<0$. A selective effect caused solely by injury to intact cells fails this prediction. Entry, competing death and unresolved tracks need their own denominators. Selection of resistant clones and changes during editing can bias comparisons. Even all four signs would not uniquely establish mediation. The molecular interaction $J$ uses a different outcome, orientation and intervention.

The taxane observation was made separately. [Lopes et al., Figs. 6–7](https://doi.org/10.1083/jcb.202205092) found that increasing detyrosination through TTL depletion or suppressing MCAK sensitized HCT-116 and T-47D but did not significantly reverse OVCAR-4 resistance. This offers context-dependent precedent and a MATCAP-independent route. A universal scalar story in which STMN2 only lowers harmful modification, paclitaxel preserves that ordering and less modification always protects would predict protection under both drugs. It cannot explain opposite **absolute** sensitivity under those conditions. Vehicle-normalized dose responses alone do not ensure matched baseline outgrowth. An explanation for the collateral shift needs an altered ordering, another affected variable, differential susceptibility or a baseline effect. The computed sign reversal concerns gains and by itself supplies no proof of that causal bridge.

### Scope, prior art and what would falsify the interpretation

The local tail model applies to a retained cohort or measured exposure histories. [Grignard et al.](https://doi.org/10.1371/journal.pcbi.1010236) and [the Helix four-pool analysis](https://github.com/LouisMlt/helix-research/blob/5e578bfa293893bd4817f3987ea4cb9c7e06225e/reports/cx003/scientific-report.md) track an effective modification flux. They do not specify which enzyme was bound, the order of states experienced by a tail or the second cut. Returning soluble $D$ can be retyrosinated by TTL. [ΔC2 lacks the directly retyrosinatable terminus](https://doi.org/10.1242/jcs.107.6.1529), so reuse of old material, CCP processing and protein turnover matter for long windows. A continuing pool with one-way $C$ formation would require measured sources, dilution or loss to sustain a stationary composition. No stationary extrapolation was made.

Strong spatial gradients, a finite enzyme pool, sequestration and feedback from modification to dynamics can couple the histories. Even under simple binding, occupied sites cannot exceed total enzyme or available sites. A lattice-specific dissociation constant or a peptide assay such as [Simon et al.](https://doi.org/10.1002/pro.70374) cannot recover the time integral of productive enzyme on mitotic microtubules. Matching average staining cannot ensure a common local distribution. A normal bulk average can conceal abnormal spindle-pole exposure.

The most direct molecular challenges are failure of the scaled precleavage relation with calibrated channels and matched cohorts, unequal product yields under exposure-order reversal with equal cumulative common action, or absence of the predicted sign change across **demonstrably** low and high exposures when both interval inequalities hold. Selective normalization with verified preservation of scaffolding and precise failure of the required absolute and differential rescue would disfavor the proposed compensation in that resistant state. A lack of the requisite abnormality in spatially sensitive measurements would undermine its premise. Neither additional RNA nor complete MATCAP loss resolves these tests.

Targeted Europe PMC searches covered MATCAP/TMCP1 tail processing, STMN2/SCG10, taxane and peloruside effects, detyrosination models and aging. The [ledger](access.tsv) includes search strings, dates and accessed records. No retrieved study reported the same held-out gap calculation or interval criteria for a differential STMN2 response. The underlying reaction laws, waiting-time methods and stochastic-order arguments are standard. This is a bounded literature assessment, with no claim of exhaustive priority.

## 6. Reproduction and audit

The original quantitative results were first pushed at [2fbc1e4](https://github.com/LouisMlt/helix-research/commit/2fbc1e4c070cc59c50582b61aaa3802d33ac1db2). The [calculation and figure revision](https://github.com/LouisMlt/helix-research/commit/a91474f9d476583fbe22178135e6db86bb585762) is `a91474f9d476583fbe22178135e6db86bb585762`. From the report branch in the [recorded environment](../../environment/requirements-cx006.txt), run

```bash
bash scripts/cx006.sh --fetch
sha256sum -c reports/cx006/SHA256SUMS
```

The numeric replay needs 461,375 source-body bytes across 13 verified ZIP ranges. The [reproduction guide](reproduction.md) covers offline use, dependencies, checks and transfer accounting. The [research note](note.pdf) and [LaTeX source](note.tex) present the quantitative arguments separately. [Input processing](../../src/cx006_data.py) · [Frozen tests](../../src/cx006.py) · [Model](../../src/cx006_model.py) · [Stress tests](../../src/cx006_stress.py) · [Figures](../../src/cx006_figure.py) · [Verification](../../tests/test_cx006.py)
