# CX-006 · Frozen quantitative tests, version 1

13 December 2026. This protocol precedes numeric inspection of the product panels. It is a retrospective, within-publication prediction exercise. Qualitative conclusions in the papers are already known. Source roles and conditions are in [constraints.tsv](constraints.tsv). Primary data come from [Yue et al.](https://doi.org/10.1038/s44318-026-00772-6), with [BioStudies record](https://www.ebi.ac.uk/biostudies/studies/S-SCDT-10_1038-S44318-026-00772-6).

## Molecular hypotheses

For an initially intact α-tubulin tail, consider a single pass $Y\to D\to C$ with $D=\Delta Y$ and $C=\Delta C2$. For the common exposure model the effective hazards are $a h(t), b h(t)$ with $a,b>0$ in inverse seconds and dimensionless $h(t)\ge0$. Allow heterogeneous exposure histories, matched across substrates, and a shared rate ratio. Assume no tail exchange during the immobilized assay. If $Q$ is $C$ starting from $D$, the exact prediction is

$$Q(t)-C(t)=(b/a)D(t).$$

A fixed fraction of precleaved tails multiplies this difference by the fraction. Linear additive signals, equal gain within a comparison and comparable substrate populations are required. The relation survives averaging over common histories. Distinct changes in the first and second hazards, direct cleavage, preferential recruitment, probe changes and unmatched preparations can break it.

The calibration data are Fig. 3D simultaneous dual-channel responses (only after this freeze) and the already inspected binding panels 4C,E and 5B,D,F,H. No estimation from tumor viability, Matson curves or RNA. No held-out values will select the model.

### Primary test · substrate memory

Use the Fig. 3D mean ΔY trace to predict the **shape**, up to a single scale, of the excess ΔC2 response on precleaved compared with untreated MTs in Fig. 4H. Use all deposited common frames in 0–600 s. Check the starting frame and subtract it in all traces including raw intensity channels. Preserve signed differences. Reduce noise by averaging in six consecutive right-closed 100 s bins, excluding time zero. Divide each binned vector by its own final-bin mean. This cancels unknown amplitude, so there are five nontrivial comparisons. If a normalizer is nonpositive the corresponding positive-response shape prediction fails or is unevaluable. Report an unnormalized amplitude check as well.

Primary discrepancy is root mean squared difference across the first five bins, in final-bin units. Compare with two fixed benchmarks using exactly the same scoring rule. A persistent proportional difference in downstream signal or yield predicts a gap shaped like Fig. 3D ΔC2. A constant excess production rate predicts a linear ramp. Report all three scores, signed bin residuals and whether the predicted excess is positive after 100 s. A score ≤0.15 is the prespecified descriptive tolerance for a useful shape match. Give 0.10 and 0.20 sensitivity and the empirical discrepancy, with no claims of statistical rejection. Check full-resolution curves and one 50 s binning as sensitivity. A comparison to the score of a flexible interpolation is excluded.

Check whether the same time-course model permits **constant** second hazard. It requires $C(t)$ proportional to $\int_0^t D(s)\,ds$ in Fig. 3D, evaluated by trapezoids and the same bin score. This is a calibration diagnostic. Check transfer of the two Fig. 3D shapes separately to Fig. 2D and 2I MATCAP1, and the ΔC2 shape to the Fig. 4H untreated channel. Compare final-bin signals with lysate and VASH controls in Fig. 2. Check for identical or offset-identical trajectories before interpreting any comparisons as independent. Do not treat frames or microtubules as biological replicates.

### Independent numeric test · conformation

For Fig. 5D let $r_i$ be the mean binding intensity relative to the compact GDP reference. Use the pooled workbook ratios and, separately, reported 2.1 and 3.4. No fit to Fig. 6C. Under the stronger proxy hypothesis exposure is scaled by $r_i$ in each condition. Matched initial substrate and common proportional per-bound kinetics imply

$$D(r)/r \ \text{is nonincreasing and log-convex in } r.$$

This follows by conditioning on the first cleavage time and writing the scaled response as a nonnegative mixture of decaying exponentials. Test the order and three-point log-convexity at the **unseen numeric** Fig. 6C means. Also compare the nested low-conversion limit of linear dependence and the alternative of no state effect. Report multiplicative errors and the minimum independent symmetric log-error per point to restore each constraint with binding held fixed. Use 0%, 5%, 10% and 20% multiplicative tolerances, descriptive only. No per-molecule catalytic inference from intensity. The purified EV7 panels are a qualitative external consistency check within the same paper.

### Mechanistic transport and robustness

- Treat Fig. 5F as a separate exposure scenario for Taxol versus peloruside A (PelA), with its own tag, dose and assay. Derive bounds on $Y,D,C$ under matched and rescaled residence, and the reversal threshold for intact versus deficient STMN2. Contrast linear and quadratic low-exposure effects. Allow an unknown positive factor for joint methylation, exposure and per-bound changes. Do not substitute the methylated GMPCPP ratio. Check all positive ages and rates analytically, including the equal-rate limit, with nonexponential and mixed examples.
- Test reversal of two lattice exposures with identical total residence. Under proportional sequential hazards the order cannot matter. With effective hazards $(a_i,b_i)$ in each of two states, the sign for final ΔC2 after state 1 then 2 versus the reverse should follow $a_1 b_2-a_2 b_1$. Examine the case where VASH and CCP supply different fractions of those hazards. Compare a pure dynamics mechanism in which STMN2 changes tubulin availability or turnover, with the same chemistry allowed as a passenger. Require a directional deduction for each tumor endpoint only under an independently supported response law.
- Model rates and dwell times range over nonnegative values with finite positive exposure for ratios. Use dimensionless synthetic examples for limiting checks only. Include incomplete starting retyrosination, other cleavage routes, finite pool and saturation, and competing signs of STMN2 action. Test any catastrophe-to-residence shortcut against heterogeneity and rescue. The Matson bar readings are approximate feasibility checks only. No dose-response fit.
- No calibration of a death function, conversion of enzyme binding to flux as an observation, posterior selection of a favorable study, or inference from isolated guides. The 2021 resistance and taxane observations were known in advance. Any model addition made after evaluation will be explicitly marked exploratory.
