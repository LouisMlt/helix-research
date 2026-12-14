# Locked comparison · 14 December 2026

[Evidence definitions](evidence.tsv). The Meiring article's directions and the prior localization, binding and RhoA summaries are known. Only text labels and sheet structure of the new F-actin workbooks have been inspected. This is a quantitative within-publication prediction with prior qualitative knowledge. No untouched tumor outcomes. Deng Fig. 3 plots are already seen. Deng Fig. 1 numerical curves have not been opened here. The reported approximately two-hour half-life is known.

## Lattice signal versus a generic drug effect

Let $r_{gd}$ be the inherited HT1080 RhoA2G change at 4–30 min versus baseline, minus the vehicle change, in [the fixed table](../../results/cx006/rho_signal.tsv). WT and GEF-H1 knockout (KO) are $W,K$. Nocodazole, paclitaxel and discodermolide are $N,P,D$. This is a pooled cell summary, treated as a fixed input with no matched run IDs. Relative input is $u_{gd}=r_{gd}/r_{WN}$, with differential $v_d=(r_{Wd}-r_{Kd})/(r_{WN}-r_{KN})$. These are proxies for net drive over the first hour. They cannot resolve subcellular delivery. $v$ assumes that subtracting unrelated cell populations cancels the independent pathway.

For the actin response $Z=\log(A/A_0)$ an effective relaxation $\dot Z=\lambda(B x-Z)$ from baseline gives $Z(1\,\mathrm h)=b x$, $b=B(1-e^{-\lambda\,1\mathrm h})$. Only $b$ is identifiable from this endpoint. Compare seven structural signals plus no change. Codes are one-hot switches in the [model space](../../models/cx007/space.tsv).

| Model | $(WN,KN,WP,KP,WD,KD)$ inputs | Restriction |
|---|---|---|
| bulk | $(1,u_{KN},u_{WP},u_{KP},u_{WD},0)$ | measured bulk RhoA scales the effect |
| gate | $(1,0,u_{WP},0,u_{WD},0)$ | only WT transduces the measured response |
| difference | $(1,0,v_P,0,0,0)$ | only the WT excess over KO drives actin |
| switch | $(1,0,1,0,0,0)$ | either route releasing GEF-H1 is sufficient in WT |
| loss | $(1,0,0,0,0,0)$ | only lattice loss activates GEF-H1 |
| stress | $(1,1,1,1,1,1)$ | common high-dose drug/readout response |
| polymer | $(1,1,0,0,0,0)$ | depolymerization affects both genotypes |
| null | zero | no detectable change |

The missing KO DDM RhoA input is set to zero solely for secondary control prediction. Nocodazole and paclitaxel differ in their effects on polymer mass. DDM and paclitaxel stabilize microtubules but differ in their measured lattice effects. Same nominal 10 µM concentrations within these panels do not guarantee matched occupancy.

### Calibration and validation

Use only the source experimental averages of F-actin in [Meiring et al.](https://doi.org/10.1038/s41556-026-02079-4) Fig. 2c,d, $n=3$ per arm. Fit on $WN,KN$ only. The DMSO mean defines the scale, with no residual assigned to it. Require positive finite responses. A common Gaussian error on the log of a normalized experiment mean represents multiplicative run variation. Estimate its SD $\sigma$ from all six calibration residuals. Use working independence across genotypes and experiments, never across cells. Unknown pairing between genotypes, shared normalization within an experiment and the small sample make this conditional. No information criterion or claim of significance. The denominator is shared across drugs, so the reserved arms do not constitute independent experiments.

Encode the endpoint in PEtab v1 with SBML constants, natural log observation transformation and normal noise. Enumerate by PEtab Select brute force with negative log likelihood. Profile by bounded least squares and log residual scale, $0\le b\le4$, $10^{-4}\le\sigma\le2$. Fix $b=0$ in the null. Bounds are numerical guards spanning no induction through 55-fold and two log units of dispersion. Check optimum with direct solution and record boundary fits or failures. Pass predicted endpoints through the actual selected parameters. No attempt to discriminate models with identical calibration predictions by training score.

**Primary test.** Only after calibration, predict all reserved paclitaxel responses $WP,KP$. Score the root mean square of errors in the two arm means of log signal, equally weighted. Also report separate signed errors, genotype contrast, all experiment ranges and RMSE over individual experiment means. Use the smallest primary error descriptively. Retain all within $\log(1.10)$ of that error as practically close for this exercise. Also report 5% and 20%. These are resolution choices, without clinical or statistical status. A stable lead requires persistence across dropping one run per training arm in every pairing, dropping one test run per arm, and changing to linear fold excess $A/A_0=1+b x$ with a new least-squares gain on training folds. Check perturbing each nonzero inherited input independently by ±20% before taking ratios or differences. Report sensitivity to arbitrary pairing of normalized WT drug and control means. No new parameter for the test drug.

**Secondary tests.** Report prediction errors for $D$ separately. For Swiss 3T3 and U2OS (Extended Data Fig. 2c,d) use only the respective log-average $N$ induction, floored at zero, to set the WT gain. Apply the same $P$ and $D$ coefficients without fitting them. No claim that these cell lines share HT1080 RhoA levels. Check the sign of the 30-minute p-MLC contrast $P$ vs $D$ in WT HT1080 (2h), Swiss 3T3 and U2OS (Extended Data 2i,j) separately using log averages and ranges over all pairings. No log transform if the measurements are not positive. These assays and controls are not selection scores. No comparison to cell survival by likelihood.

## STMN2 turnover and adaptive feedback

Deng et al. Fig. 3A,Biii,C will be read as ratios at 1, 2 and 4 h, with time zero defined as one. Compare (i) one exponential, (ii) arbitrary static mixtures of nonnegative loss rates, (iii) instantaneous equilibrium protection in a conserved finite soluble tubulin pool, (iv) delayed clearance plus a persistent fraction, and a signal floor. Test shape restrictions on concentrations and successive losses. Use ±0.01, ±0.02 and ±0.05 of time zero plus reported dispersion as a separate stress check. No independent likelihood across times or bands. Derive which restrictions survive heterogeneity, changed translation, incomplete binding and altered readout. Reserve Fig. 1B,E controls for a check of same-system CHX-only transfer from Fig. 3A,C. Compare absolute differences at each common time, RMSE at 1, 2 and 4 h if present and a fixed two-hour exponential benchmark. Do not assign new treatment effects from the control comparison. Any further variations, mathematical consequences or new sources will be marked exploratory.
