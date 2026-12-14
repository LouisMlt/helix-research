# Can one mechanism explain resistance to PRMT5 inhibition and collateral paclitaxel sensitivity?

**Helix · CX-006 · Experimental data and conditional mechanistic predictions · 14 December 2026**

**A single harmful process struggles to explain three drug responses in the same resistant lineage.** In published mouse lung cancer curves, KP1-R6 shows less vehicle-normalized viability signal than either of two *Stmn2* deletion derivatives at 10 nM paclitaxel and more at 10 µM EPZ015666. We allowed each clone its own monotone response to a common injury, plus any clone-independent inhibitory effect at each dose. On the daily log scale the two observations can fit if the plotted means are allowed to move by 6.36 percentage points. **Adding the 1 nM paclitaxel point raises the minimum to 10.72 points.** With a ten-point allowance, all six possible orderings of the three conditions fail, even leaving one clone completely unrestricted at the added dose.

**The model makes an experimentally discriminating prediction.** From the two anchors alone, at a ten-point allowance a continuous shared mechanism requires an intermediate dose below 10 nM where the R6 signal exceeds both derivatives at once, by factors of at least about 1.17 and 1.11. The new lower-dose comparison challenges this explanation. A separate mechanism for paclitaxel sensitivity has no such obligation.

These are **exploratory mathematical deductions from published plots**. Terminal log signal and linear inhibition permit a fit at ten points. Reading allowances have no sampling coverage. The analysis cannot exclude the pathway statistically, identify MATCAP as the source of injury or prove that two pathways are required.

**What was already known.** [Mueller et al. (2021)](https://doi.org/10.1073/pnas.2024055118) reported resistance, its association with STMN2, collateral paclitaxel sensitivity and combination effects. Our contributions are quantitative restrictions on possible explanations, a comparison with independent human perturbations and a separate molecular prediction evaluated on withheld numerical data. No experimental validation of STMN2–MATCAP compensation or therapeutic benefit is claimed.

[Drug-response research note](response-note.pdf) · [LaTeX](response-note.tex) · [Molecular note](note.pdf) · [Proofs](axis.md) · [Evidence ledger](phenotype-constraints.tsv) · [Numerical results](../../results/cx006/) · [Reproduction](reproduction.md)

![Feasibility of two possible injury orders, dependence on the response scale and the predicted reversal for both deletion clones.](../../results/cx006/axis.png)

**Figure 1. The two clone contrasts must travel together.** A compares the minimum burden that has to persist from one drug to the other with the maximum the second drug can supply. B shows the required allowance for each scale. C expresses each ratio as $(V_R/V_D)^{4/t}$ with $t$ in days, so equal differences of daily log burdens occupy the same point. Both axes are logarithmic. Each polygon shares a single R6 numerator. The green region is calculated from EPZ015666. Its appearance during a paclitaxel titration is a prediction. No unmeasured dose has been interpolated. [Vector PDF](../../results/cx006/axis.pdf) · [Editable SVG](../../results/cx006/axis.svg)

## 1. How much can a common mechanism explain?

### Establishing the two contrasts

The [mouse dose curves](https://pmc.ncbi.nlm.nih.gov/articles/PMC8403834/#fig04) concern established resistance. Deletion in the parental line before selection addresses acquisition separately. The [plotted readings](../../results/cx006/mouse_readings.tsv) are approximate fractions of the corresponding vehicle signal.

| Condition | R6 | Deletion 1 | Deletion 2 |
|---|---:|---:|---:|
| Paclitaxel $P$, 10 nM, day 4 | 0.43 | 0.70 | 0.88 |
| EPZ015666 $E$, 10 µM, day 5 | 0.74 | 0.43 | 0.46 |

Both derivatives have the same ancestor. R6 is replotted. The original paper compares response curves, so its probabilities cannot be assigned to these two doses. The Methods specify RealTime-Glo by default here, with different initial cell numbers for the two drugs. This corrects the earlier assignment of resazurin to these panels. At the [highest plotted paclitaxel dose](../../results/cx006/mouse_endpoints.tsv) the two derivatives remain below parental KP1 by about 0.22 and 0.16. Losing extra sensitivity over part of the curve need not restore the full parental response.

### An ordering constraint that allows clone-specific saturation

Let $x_d\ge0$ denote an unobserved injury level for drug condition $d$. For clone $g$ assume that normalized signal $V_{gd}$ satisfies

$$
b_{gd}=-\log V_{gd}/t_d=c_d+f_g(x_d),
\qquad c_d\ge0,\quad f_g(0)=0,\quad f_g\ \text{nondecreasing}.
$$

The functions may cross. A model of abnormal tail modification or of depletion of available tubulin can satisfy these assumptions. Each may have its own kinetics. The restriction is that the drug changes a common ordered state, and its remaining inhibitory effect is independent of clone. If $x_i\le x_j$ then

$$
b_{gi}-\min_h b_{hi}\le f_g(x_i)\le f_g(x_j)\le b_{gj}.
$$

For two conditions this is sufficient as well. Choose $c_i=\min_h b_{hi}$ and $c_j=0$, then interpolate the two residuals monotonically from zero.

At ±0.05 the deletion 2 excess under $E$ is at least $0.0596$ per day. Its *entire* $P$ burden can reach only $0.0463$. If $P$ induces less injury instead, R6 needs at least $0.1379$ per day under $E$ and has at most $0.0746$. Thus both orders fail. The minimum uniform signal change for either order is 0.0636 on this scale, 0.0745 on terminal log signal and 0.0528 on linear inhibition. Deletion 1 alone admits a daily log fit from 0.0198. The result depends especially on the second clone.

At ±0.065 a [synthetic example](../../results/cx006/synthetic_axis_witness.tsv) fits both anchors and the two high-dose endpoints. Considering these four points alone, at ±0.10 only one of six within-drug dose-preserving orders fits the daily model. Both EPZ levels must lie below both paclitaxel levels. If each drug instead multiplies the shared cost by its own positive $w_d$, the central anchor readings admit a common ordering for $w_P/w_E$ below about 0.34 or above about 2.97. A difference in time active could therefore matter.

### The discriminating prediction

Suppose both drug paths move continuously from the same vehicle state along the same side of one axis. If $x_E<x_P$, some $p^\star<10$ nM must reach $x_E$. Even for nonmonotone response functions, the common drug cost cancels from each contrast, giving **both** equalities at the **same dose**,

$$
\frac{V_R(p^\star)}{V_{D_k}(p^\star)}
=\left[\frac{V_R(E)}{V_{D_k}(E)}\right]^{4/5},\qquad k=1,2.
$$

The central readings imply ratios near 1.56 and 1.46, in the opposite direction from the observed 10 nM ratios of about 0.61 and 0.49. At ±0.10 the lower bounds are approximately 1.17 and 1.11. The opposite injury order, if permitted by another response law, predicts the reciprocal phenomenon on the EPZ titration, with exponent $5/4$. The daily model assumes equal coupling over time. Different multipliers change the exponent. Opposite directions from vehicle, different state paths in the clones, spatially distinct modification or a drug-specific effect on tolerance can avoid both crossings.

Precisely resolved joint ratios could challenge the common mechanism even if they never establish which pathway supplies resistance. Seeing the reversal would satisfy a necessary condition. It would leave mediation open. [Full proof and sensitivity](axis.md) · [Enumeration](../../results/cx006/axis_orders.tsv) · [Reversal bounds](../../results/cx006/axis_reversal.tsv) · [Independent linear programs](../../tests/test_cx006_response.py)

### Testing the prediction against a lower paclitaxel dose

![The lower dose signals and minimum reading changes compatible with three alternative response scales.](../../results/cx006/low_dose.png)

**Figure 1 continued. A third condition tests the proposed ordering.** D shows the added observations at the 1 nM tick. The second derivative is unconstrained at that dose. E shows the smallest allowance across all six orders for the indicated scale. [Vector PDF](../../results/cx006/low_dose.pdf) · [Editable SVG](../../results/cx006/low_dose.svg)

A subsequent inspection of Fig. 4E near 1 nM ($L$) gives R6 about 0.57 and deletion 1 about 1.00. At ±0.10 the two anchors already require $E$ below $P$. Could $E$ also lie below $L$? Deletion 1 would then need at least $0.0392$ per day at $L$, where its entire burden can reach only $0.0263$. Thus the remaining possibility is $x_L\le x_E\le x_P$. Under this ordering the common costs cancel and monotonicity requires

$$
(b_{RL}-b_{1L})+(b_{2E}-b_{RE})
\le f_2(x_E)\le b_{2P}.
$$

Here subscripts 1 and 2 label the derivatives. Even at favorable reading limits, $0.0732+0.0259$ exceeds $0.0618$ per day. **All six orders fail.** This post hoc test uses no unobserved doses, requires no continuity and allows any ordering of the latent response to the two paclitaxel doses.

The [minimum reading change](../../results/cx006/low_dose_orders.tsv) is now 0.1072 on daily log cost, 0.0878 on terminal log cost and 0.0637 on linear inhibition. With both anchors at ±0.10, widening only the new condition to ±0.15 permits two orders. The visible deletion 1 half-span at $L$ is about 0.25. It describes dispersion around the marker, without joint confidence limits. The printed data therefore challenge the model on the chosen scale but cannot exclude it statistically.

If the response functions can turn back, keep the continuous $E$-below-$P$ explanation as a separate hypothesis. The predicted reversal then needs an upward movement of at least about 2.4 percentage points in one normalized curve if it occurs below 1 nM, or 9.2 points if it occurs above 1 nM, at ±0.10. Simply missing a sharp fall between two readings would not suffice. [Proof and assumptions](axis.md) · [Three contrasts](../../results/cx006/low_dose_certificate.tsv) · [Rebound limits](../../results/cx006/low_dose_excursion.tsv)

## 2. Could proliferation or a mitotic delay suffice?

![Mouse response measurements, per-cycle time required for a pure delay, and two restrictions on the published acute combination heatmap.](../../results/cx006/response.png)

**Figure 2. A selected lineage and a separate acute assay.** A shows estimated markers or cap midpoints with reading allowances. B uses the colors of the two derivatives in A. The red line shows a different perturbation in U2OS cells. C categorizes one published heatmap. Light gray indicates censored scores. Orange cells exceed the static ceiling at central readings and red cells exceed it after the sensitivity analysis. D replots the four outlined cells. The crossing concerns excess over Bliss, with no interpolation of viability. [Vector PDF](../../results/cx006/response.pdf) · [Editable SVG](../../results/cx006/response.svg)

A stable rank of division opportunities cannot by itself account for opposite response directions if each drug's inhibition increases monotonically with those opportunities. Both signs survive ±0.10. More quantitatively, if $B=-\log V$ equals opportunities times a drug-specific common cost, then

$$
K=\frac{B_{R,P}/B_{D,P}}{B_{R,E}/B_{D,E}}
$$

is the factor by which the R6-to-derivative opportunity ratio must change between assays. The lower bounds are **1.84 and 3.32** at ±0.10. Different inocula (1,000 versus 150 cells per well), length of follow-up and unmeasured vehicle growth leave such changes possible. [Growth restrictions](growth.md) · [All scenarios](../../results/cx006/growth_limits.tsv)

Now consider the five-day EPZ gap $L=\log(V_R/V_D)$ alone. If vehicle growth and signal per viable cell cancel, R6 grows through $n$ effective binary divisions over $t=7200$ minutes, and a derivative differs only by a repeated additional time $d$, then

$$
L=n\log(2)\frac{d}{t/n+d},\qquad
d=\frac{t}{n}\frac{L}{n\log(2)-L}.
$$

The [Fig. 2G dilution scale](https://pmc.ncbi.nlm.nih.gov/articles/PMC8403834/#fig02) suggests $n\approx8.72$ under ideal dye partition. The required delays are **84 and 70 min per cycle**, or 28 and 18 min with ±0.10 adverse readings. Even with 12 divisions and that allowance they are 14.8 and 9.5 min. Compare the 6.90 min pooled delay to anaphase after MATCAP RNAi described below. That value is a benchmark from another cell system and perturbation, with no status as an upper limit in R6.

If the delay were 6.90 min at the dilution scale, the central gaps would additionally require about 5.7% and 4.7% less productive daughter yield per generation, or an unmeasured vehicle and signal factor of 1.66 and 1.52. Yield loss could include failure to resume proliferation. It is not a measured death rate. Variable cycle times replace the arithmetic mean by a reproduction-weighted mean. [Renewal derivation and limitations](growth.md) · [Timing and yield bounds](../../results/cx006/cycle_limits.tsv)

## 3. Why the acute combination deserves a separate explanation

[Mueller Fig. 5C](https://pmc.ncbi.nlm.nih.gov/articles/PMC8403834/#fig05) measures counts after four days of pretreatment, two days including a 25 nM paclitaxel pulse and four days of recovery. The matched ratio of paclitaxel effects with versus without continued EPZ is about 0.41. The combination bar is about one pixel high. Allowing two pixels per reading gives $[0,1.65]$. The EPZ-to-paclitaxel sequence lacks an EPZ-to-vehicle reference. This [recovery contrast](../../results/cx006/recovery.tsv) cannot separate damage from slower regrowth.

Fig. 5D instead displays one of three simultaneous three-day CellTiter-Glo experiments, discussed for KP1. The Methods also name R6. The panel cannot give a paired resistant-line or deletion contrast. For normalized single and joint signals $x,y,z$, the fractional Bliss score is $s=xy-z$. Consider a static mixture weighted by each state's contribution to untreated signal. If within-state responses $a,b$ lie in $[0,1]$, joint output $c\ge ab$ and signal adds linearly, then

$$
s=\mathbb E[a]\mathbb E[b]-\mathbb E[c]\le-\operatorname{Cov}(a,b)\le1/4 .
$$

Even two perfectly complementary susceptible groups cannot exceed 25 points. The bound also holds if $c\ge a+b-1$ and $c\ge0$. At an observed score above the ceiling, the sharp requirement on a bounded mixture with unrestricted joint action is

$$
\mathbb E[ab-c]\ge x+y-1-z\ge2\sqrt{s+z}-1-z\ge2\sqrt s-1 .
$$

The [display reconstruction](../../results/cx006/bliss_cells.tsv) peaks near 43 points at the printed 25 µM EPZ and 24 nM paclitaxel. The key may clip there. Eleven pairs exceed 25 at central readings and five do so across 360 display variants plus a five-point allowance. Capping the maximum at 40 and subtracting five gives a stress scenario of 35. This requires at least **0.183 of vehicle signal** in average departure from conditional product action. It cannot be interpreted as a fraction of dead cells. A concave assay reading of at least 0.592 at half input or aligned errors reaching about 0.061 in normalized arms can reproduce 35 points under the null. Stimulation above vehicle in a latent state, competition and run variability are further alternatives.

A different model lets EPZ freely select or induce either of two fixed paclitaxel response profiles $b_0,b_1$. With relative EPZ output $x_u$ and state weights $w,w_u$ before and after EPZ, the score must factor,

$$
s(u,p)=x_u(w-w_u)[b_1(p)-b_0(p)] .
$$

Every two-by-two determinant must vanish. An exploratory search away from the peak finds approximately $\left(\begin{smallmatrix}31.4&2.3\\11.4&22.6\end{smallmatrix}\right)$ points at 12 and 6 nM paclitaxel by 12.5 and 0.049 µM EPZ. Even adding ±5 points beyond each color envelope cannot make its determinant vanish. Time-dependent effects or more response profiles could evade this restriction. This is a descriptive contradiction on one display, without an estimate of sampling variability. [Proofs and assay alternatives](mixture.md) · [Rank witnesses](../../results/cx006/bliss_rank.tsv)

[Arun et al.](https://doi.org/10.1016/j.isci.2024.108905) study correlated drug action. [Vis et al.](https://doi.org/10.1016/j.xcrm.2024.101687) distinguish individual and population effects. The application of bounded mixtures and the two-profile restriction here addresses a specific acute matrix. [Dakroub et al., Results and Supplementary Figs. 2–3](https://doi.org/10.2147/BCTT.S430513) reported predominantly additive paclitaxel effects with simultaneous EPZ015938 in breast cancer lines and antagonism in MDA-MB-453. Their four-doubling-time Loewe comparisons differ from Mueller's Fig. 5E sequential EPZ015666 schedule and Bliss criterion. Neither establishes a transferable combination rule.

## 4. What do human cells add?

![Timing with VASH loss, GEF-H1 redistribution, human lung cancer drug screening and the context dependence of taxane shifts.](../../results/cx006/transfer.png)

**Figure 3. Independent perturbations challenge interchangeability.** A reports differences of pooled cell means. B uses three experiment means per arm, showing all possible cross-arm ratios as ranges. C shows published drug differences after resistant selection. Negative differences favor sensitization. D compares within-study paclitaxel midpoints. The interventions, cell lines and scales differ. [Vector PDF](../../results/cx006/transfer.pdf) · [Editable SVG](../../results/cx006/transfer.svg) · [Evidence and limitations](bridge.md)

**A human lung-cancer check.** The [comparison rules](phenotype-protocol.md) were committed [before extracting these contrasts](https://github.com/LouisMlt/helix-research/commit/9aff27ec268489fd0488052600a8fdfc5c5a229d). [Fu et al., Tables S2–S3](https://doi.org/10.3390/biom16081198) compare MRTX1719-selected and vehicle-selected MTAP-null lines in a six-day nuclear count screen. We retain the authors' reported differences. Their growth-rate analysis cannot be reconstructed at individual doses from these summaries.

| Selected minus control | H838 | H1437 |
|---|---:|---:|
| Paclitaxel | +0.0313 | +0.0265 |
| Adjusted $p$ for paclitaxel | 0.227 | 0.366 |
| Docetaxel | +0.0193 | +0.0172 |
| Cabazitaxel | +0.0301 | +0.0230 |
| Median taxane minus median vinca | −0.00543 | −0.00564 |

All six taxane differences point away from sensitization. Both ixabepilone and five of six vinca differences are positive. Neither class separates uniformly from the other. None meets the joint rule $|d|>0.25$ and adjusted $p<0.05$. H1437 vincristine has adjusted $p=0.014$ but $d=+0.047$. Trametinib and LLY-283 confirm orientation. These related compounds are not independent replications. [Every compound and source row](../../results/cx006/human_drugs.tsv) · [Class contrasts](../../results/cx006/human_comparison.tsv)

This challenges routine transfer of collateral sensitivity across resistance models. The data combine two runs and doses of 0.1, 1 and 10 µM, starting tenfold above the mouse anchor. They cannot test the sub-10 nM reversal, rule out a dose-specific effect or establish equivalence. The selection drug differs. An STMN2 requirement in the Fu models was not demonstrated. Mueller Fig. 5A,B provides a distinct H23 comparison under EPZ015666.

**A mitotic timing constraint.** In [Girão et al., Fig. 2b,c and Supplementary Fig. 2](https://doi.org/10.1038/s41467-024-54155-8), the mean U2OS time from nuclear envelope breakdown to anaphase increases by 6.90 min after MATCAP RNAi in controls and changes by −0.51 min on the VASH1/2-null background. The difference is −7.41 min. Earlier progression to metaphase still slows by 6.46 and 4.19 min, respectively. A near-zero added anaphase delay can conceal earlier impairment and shorter spindles. Deposited timing counts differ from captions by up to one. Minimal count reconciliation preserves the pooled anaphase sign. Unknown experiment assignments permit either sign for equally weighted runs. [Timing summaries](../../results/cx006/mitotic_interaction.tsv) · [Identification limits](../../results/cx006/mitotic_limits.tsv)

**An alternative lattice signal.** [Meiring et al., Fig. 3d and Extended Data 4d](https://doi.org/10.1038/s41556-026-02079-4) report GEF-H1 redistribution. In U2OS, acute 10 µM paclitaxel changed the microtubule-to-cytoplasm ratio from 1.452 to 1.083. MATCAP expression in a separate panel changed it from 1.321 to 1.368. Every observed paclitaxel decrease exceeds the largest MATCAP decrease by at least 0.155 across experiment-mean pairings. A monotone tail-only response plus at least as much relevant processing in the MATCAP arm would predict the opposite. Local processing was not matched, so this tests the conjunction. In purified material, expansion and reduced GEF-H1 binding coincide under paclitaxel. In HT1080 cells the vehicle-corrected RhoA2G change was +0.048 in wild type versus +0.021 after GEF-H1 knockout (Fig. 1a,c). A residual remains. The minimum dose in the separate signalling series is 100 times the mouse anchor. [Localization](../../results/cx006/gef_changes.tsv) · [Purified system](../../results/cx006/gef_purified.tsv) · [Signalling](../../results/cx006/rho_signal.tsv)

**Direction depends on context.** In [Lopes et al., Figs. 6F,I and 7E](https://doi.org/10.1083/jcb.202205092), TTL and MCAK depletion each sensitized HCT-116 and T-47D. The HCT-116 double-depletion midpoint divided by the product prediction with matched controls is about 1.31, consistent with partial overlap or saturation. The corresponding indices with CENP-E inhibition are 0.877 and 1.065. Both span one at ±0.20 nM per reading after correcting two SD caps initially read as bar means. Conversely, [Wang et al., Fig. 3A–C](https://doi.org/10.1038/s41419-024-07155-x) report a rise from 13.18 to 43.72 nM with VASH2 expression in H520 lung squamous cells. Distinct perturbations have other functions. A bulk detyrosination signal is insufficient to transport the direction of a taxane response. [Midpoint values](../../results/cx006/taxane_interventions.tsv) · [Sensitivity analysis](../../results/cx006/taxane_midpoint_interactions.tsv)

## 5. Which molecular step can be predicted directly?

The phenotype comparisons motivate a narrower question. Does the proposed enzymatic sequence predict product formation even before assuming a relation between microtubule modification and survival? The following analysis retains the original frozen comparisons and explicitly synthetic scenarios.

**A two-step mechanism predicted a held-out molecular time course.** In published microtubule experiments, removing the terminal tyrosine in advance gave MATCAP1 a head start in generating ΔC2 tubulin. We derived a quantitative prediction for that advantage. Its time course should have the same shape as the *intermediate* measured in a separate assay. The normalized error was **0.082**, compared with **0.169** for a constant excess rate and **0.218** for a proportional change in downstream product. The advantage persisted in 50-second bins and disappeared at individual 5-second frames. This is a retrospective check of a molecular restriction within one publication. No tumor data entered the calculation.

**New conditional prediction for STMN2.** Shorter residence can suppress a two-cut response at low exposure yet amplify the *increment* near saturation. We derive two conditions on the timing of lattice renewal that force this sign change. A second result gives a sharp threshold at which faster modification overcomes even unfavorable renewal timing. The required timing and catalytic measurements are missing in resistant lung cells. Both a MATCAP-dependent explanation and a tubulin-availability mechanism remain plausible. Neither acquired resistance nor collateral paclitaxel sensitivity follows from the molecular measurements alone.

**Previously established.** [Mueller et al.](https://doi.org/10.1073/pnas.2024055118) discovered the resistance and taxane phenotypes. [Nicot et al.](https://doi.org/10.1126/sciadv.adi7838) and [Yue et al.](https://doi.org/10.1038/s44318-026-00772-6) established MATCAP1 tail processing. Yue et al. reported the substrate lag and preferential binding on Taxol versus peloruside A (PelA). The molecular contributions here are the shape test, quantitative bounds, exposure-order prediction and conditional link to STMN2-dependent dynamics. These are deductions and reanalyses of existing experiments. No clinical benefit or experimental validation of compensation is claimed.

[Mathematical demonstrations](derivations.md) · [Frozen tests](protocol.md) · [Constraint ledger](constraints.tsv) · [Numerical outputs](../../results/cx006/) · [Reproduction](reproduction.md)

![A two-cleavage scheme, measured time courses, held-out substrate prediction and separate binding and product measurements.](../../results/cx006/substrate.png)

**Figure 4. A substrate comparison tests the reaction mechanism.** A shows the terminal glutamate (E) and tyrosine (Y) of the α-tubulin tail. B shows pooled changes in ΔC2-Fab fluorescence for intact and precleaved substrates. C compares their difference with templates fixed before the numerical curves were opened. Each series is scaled by its own final bin. D shows the sensitivity of the comparison to temporal resolution. The final point fixes scale and is excluded from error calculation. E compares separate assays, normalized to GDP vehicle within each assay. These means cannot resolve variation between experiments. Original analysis of [Yue et al., Figs. 3D, 4H, 5D and 6C](https://pmc.ncbi.nlm.nih.gov/articles/PMC13269789/). [Vector PDF](../../results/cx006/substrate.pdf) · [Editable SVG](../../results/cx006/substrate.svg)

## 6. What the molecular data actually constrain

The mechanistic question concerns a selected, established resistant state under continued PRMT5 suppression. The collateral taxane question concerns a separate drug response. A common cause of both would be an additional finding. The evidence below sets the boundaries for any such interpretation.

| System and source | Direct observation | What can enter a model |
|---|---|---|
| Murine KP1-R6, [Mueller et al., Figs. 2G–I, 4E–G and 5A–B](https://pmc.ncbi.nlm.nih.gov/articles/PMC8403834/) | After selection with $10\,\mu\mathrm M$ EPZ015666, R6 retained proliferation during drug exposure. Resistance persisted after ten passages without drug in the lines tested. Two *Stmn2* deletion derivatives lost acquired resistance in five-day EPZ015666 curves and the *extra* sensitivity in separate four-day paclitaxel curves. | The mouse dose-curve readout is relative to vehicle. Methods specify RealTime-Glo by default for these curves. Resazurin was used for the separate drug screen and Fig. 3C. Shared ancestry, possible clone selection and unmeasured baseline proliferation prevent tumor-level replication or a death-rate estimate. Parental deletion before selection tests acquisition. H23-R1/R2 showed induction and sensitivity without the same deletion comparison. |
| Resistant background, [Fowler et al., v1 Fig. S4c,e–h](https://pmc.ncbi.nlm.nih.gov/articles/PMC12889434/) and [v2 Fig. 2F,G](https://www.biorxiv.org/content/10.64898/2026.01.30.702866v2.full.pdf) | The first preprint reported that *Stmn2* alone failed to confer resistance in parental KP Late cells. The retrieved October revision reports induction and cites earlier necessity. Its data statement says deposition is in progress. | Sufficiency is a v1 observation. The updated main text is not an independent replication. No expression value was converted into active protein. |
| [Yang et al., J. Mol. Cell Biol., Figs. 3E–F, 4A–L](https://doi.org/10.1093/jmcb/mjag008) | PRMT5 methylation at R74/R99/R104 reduced MATCAP binding on GMPCPP microtubules at $30^\circ\mathrm C$ to about $0.47$ of the unmethylated intensity (visual estimate, 16 microtubules per group, three experiments). Fig. 4I shows attenuation on tubulin heterodimers. U2OS spindle signals increased after $5\,\mu\mathrm M$ EPZ015666 for 24 h. | A biochemical direction and a separate cellular phenotype. WT versus 3RK replacement gave roughly 24% versus 49% misalignment (31/37 cells across three experiments). The substitutions can change more than methylation. No crossed methylation and Taxol/PelA assay was identified. |
| [Yang et al., Nature Communications, Figs. 2i and 6b](https://doi.org/10.1038/s41467-026-75440-8) | Catalytically inactive E281Q retained CENP-E recruitment with mean normalized signal 2.555 versus 0.969 for WT (15 microtubules per group pooled across three experiments). Condensation variants impaired alignment. | [Previously calculated summaries](https://github.com/LouisMlt/helix-research/blob/fd444c1e66f5d650150632cf8c47412bc999433a/results/cx005/matcap.tsv). Whole protein removal, replacement and catalytic correction need different interpretations. |
| [Matson et al., preprint Fig. 1C–H and Supplementary Fig. 1](https://doi.org/10.64898/2026.11.07.764673) | Recombinant human STMN2 (TP302914) at $0,2,5,10\,\mu\mathrm M$ in $10\,\mu\mathrm M$ porcine brain tubulin, GMPCPP seeds with GTP at $37^\circ\mathrm C$. Approximate growth speeds $0.018,0.010,0.006,\sim0\,\mu\mathrm m/\mathrm s$ and distances $1.8,0.7,0.4,\sim0\,\mu\mathrm m$ by visual reading. More catastrophes at $2\,\mu\mathrm M$. | Three-minute recordings at 3 frames/s after about five minutes of equilibration. Only fully visible filaments were included. The faster, more catastrophe-prone end was designated plus. Five or more films per chamber do not establish independent samples. Event denominators and a numeric table were unavailable. |
| [Manna et al., abstract](https://doi.org/10.1021/bi061819d), [Deng et al., Figs. 3–4](https://doi.org/10.1083/jcb.202502192), [Beccari et al., Figs. 3–4](https://doi.org/10.1073/pnas.2502294122) | SCG10 enhanced early plus-end growth by about 50% at a 1:30 ratio in $20\,\mu\mathrm M$ tubulin, with distinct minus-end effects. Soluble tubulin binding stabilizes STMN2. Paclitaxel accelerated STMN2 loss in translation-blocked cells. A binding-deficient variant retained motor axon regeneration activity. | Universal growth suppression, a fixed active STMN2 concentration under taxane and universal dependence on tubulin binding are unsafe assumptions. Matson Fig. 3 also shows higher basal axonal growth yet impaired recovery after nocodazole washout following depletion. |

The mouse [Fig. 4 curves](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4b54/8403834/0ef677cebee2/pnas.2024055118fig04.jpg) cover multiple concentrations. The supplement request again returned HTTP 403. The figure supports direction and dose dependence with convergence at some doses. It cannot supply verified independent run estimates, equivalent target suppression during every taxane exposure or intracellular drug occupancy. No fitted midpoints were inferred from image coordinates. At the $10^{-8}$ M paclitaxel tick the resistant curve lies below the two knockout curves in Fig. 4E. The $10^{-5}$ M region of Fig. 4F shows the opposite ordering for EPZ015666. The original assessment used direction alone. The extension above reports visible markers with distinct digitization allowances. The [access ledger](access.tsv) and [verified prior sources](reuse.tsv) distinguish unavailable inputs from measured negatives.

## 7. A prediction from the reaction sequence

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

## 8. Does more binding quantitatively explain more product?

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

## 9. A quantitative prediction for STMN2-dependent renewal

**Exploratory extension after the frozen comparison.** Consider the fraction of newly incorporated dimers that reach ΔC2 before first exit or the end of the observation, whichever comes first. This avoids counting a modified dimer repeatedly. A snapshot of polymer fluorescence samples the survivors and is a different observable.

![Synthetic renewal intervals, a sufficient dominance bound, and the predicted reversal in the STMN2 difference in ΔC2 gains.](../../results/cx006/residence.png)

**Figure 5. Conditional mathematics and synthetic examples only.** A shows how two complete resets can give short or long exposures depending on timing. B gives the sufficient threshold for any increasing product response under uniform incorporation. C compares two hypothetical renewal profiles weighted by approximate Matson Fig. 1H bar heights. The illustrative multiplier 3.80 uses a reported binding contrast as a scenario. Neither a catalytic multiplier nor a tumor response was measured here. [Vector PDF](../../results/cx006/residence.pdf) · [Editable SVG](../../results/cx006/residence.svg) · [Example values](../../results/cx006/synthetic_interaction.tsv)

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

## 10. What can distinguish resistance mechanisms?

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

## 11. Reproduction and audit

The original [molecular release](https://github.com/LouisMlt/helix-research/commit/eddb1e4016571dfcd4ccfe455d4a220e6dbb18cd) and its frozen analysis remain recoverable. The [phenotype rules](phenotype-protocol.md), [mixture rules](mixture-protocol.md) and [intervention rules](bridge-protocol.md) document what was known before each numerical comparison. The ordered injury model was developed after inspecting the anchor readings. The lower-dose challenge is a post hoc comparison in the same figure. The reversal prediction has no independent experimental evaluation. The [additional source ledger](additional-access.tsv) records targeted searches including prior work on drug combinations, detyrosination and microtubule stabilizers. The new contributions concern applications and testable restrictions in this system. We make no general priority claim for the mathematical tools.

[Drug-screen reader](../../src/cx006_transport.py) · [Mouse anchors](../../src/cx006_anchors.py) · [Common mechanism](../../src/cx006_axis.py) · [Combination analysis](../../src/cx006_mixture.py) · [Molecular perturbations](../../src/cx006_bridge.py) · [Timing and midpoint calculations](../../src/cx006_budget.py) · [New figures](../../src/cx006_response_figure.py) · [Independent checks](../../tests/test_cx006_response.py) · [Checkpoint](CHECKPOINT.md)


The original quantitative results were first pushed at [2fbc1e4](https://github.com/LouisMlt/helix-research/commit/2fbc1e4c070cc59c50582b61aaa3802d33ac1db2). The [calculation and figure revision](https://github.com/LouisMlt/helix-research/commit/a91474f9d476583fbe22178135e6db86bb585762) is `a91474f9d476583fbe22178135e6db86bb585762`. From the report branch in the [recorded environment](../../environment/requirements-cx006.txt), run

```bash
bash scripts/cx006.sh --fetch
python3 -m unittest discover -s tests -v
bash scripts/cx006-note.sh
sha256sum -c reports/cx006/SHA256SUMS
```

The full replay uses 26 cached inputs. Fresh retrieval requires 5,415,247 verified response-body bytes, of which 461,375 are the original 13 molecular ZIP intervals. The [reproduction guide](reproduction.md) covers offline use, dependencies, checks and transfer accounting. The [molecular research note](note.pdf) and [LaTeX source](note.tex) preserve the earlier analysis. The [response research note](response-note.pdf) and [LaTeX source](response-note.tex) present the extension. [Input processing](../../src/cx006_data.py) · [Frozen tests](../../src/cx006.py) · [Model](../../src/cx006_model.py) · [Stress tests](../../src/cx006_stress.py) · [Figures](../../src/cx006_figure.py) · [Verification](../../tests/test_cx006.py)
