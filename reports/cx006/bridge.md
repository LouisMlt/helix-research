# Which molecular readouts can distinguish the explanations?

[Analysis rules](bridge-protocol.md) · [Source measurements](additional-access.tsv) · [Workbook analysis](../../src/cx006_bridge.py) · [Plot coordinates](bridge-readings.tsv)

## A VASH-dependent response to MATCAP loss

[Girão et al., Nature Communications (2024), Fig. 2b,c and Supplementary Fig. 2](https://doi.org/10.1038/s41467-024-54155-8) studied human U2OS cells. They reported that MATCAP RNAi lowered bulk detyrosination by about 35% in controls and had a marginal effect in VASH1/2-null cells whose baseline was already below 10%. They also reported nonadditive delay. We quantified its dependence on **which mitotic endpoint is scored**. Use only the groups expressing Tyr-GFP-tubulin and the H2B reporter. The movies sampled at two-minute intervals at $37^\circ$C. Time zero is nuclear envelope breakdown.

| Pooled mean | Control | MATCAP RNAi | VASH1/2 KO | Both | Difference of RNAi effects, KO minus control |
|---|---:|---:|---:|---:|---:|
| Metaphase (min) | 23.26 | 29.72 | 34.30 | 38.49 | −2.27 |
| Anaphase onset (min) | 29.29 | 36.19 | 45.91 | 45.40 | −7.41 |
| Spindle length (µm) | 10.67 | 10.64 | 10.38 | 9.54 | −0.82 |

The mean incremental delay to anaphase is 6.90 minutes in controls and −0.51 minutes on the double-null background. The median interaction is −6.93 minutes. At metaphase the corresponding mean increments are 6.46 and 4.19 minutes and the median interaction is only −0.06 minutes. Even a vanishing anaphase contrast can coexist with an appreciable earlier delay and a decrease in spindle length. A model in which MATCAP loss adds a single fixed delay regardless of context misses the pooled anaphase means. VASH-dependent substrate limitation, an already delayed checkpoint, a floor in modification or different selection into the timed population remain possible.

**Sensitivity to the recorded population.** The caption gives 57, 68, 72 and 102 cells across 16, 16, 20 and 25 experiments, respectively, in table order. [Workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11550433.1/41467_2024_54155_MOESM9_ESM.zip) D,H,F,I give 57, 67, 73 and 101 metaphase times and 57, 68, 72 and 101 anaphase times. No row pairing is assumed. The spindle-length counts are 160, 84, 126 and 94. We retain all numerical entries as deposited.

- Capping each observed time at 30, 60, 90 or 120 minutes yields anaphase interactions from −1.57 to −7.41 minutes. This is a tail diagnostic, without censoring correction.
- Minimally reconciling counts to the caption, by dropping an excess value or adding a missing one anywhere between zero and 122 minutes, gives −7.85 to −6.66 minutes for anaphase. The upper endpoint allows one frame beyond the longest recorded time. Persistent failures to align could fall outside this scenario.
- Experiment IDs are absent. Over arbitrary assignments of $N$ cells to $m$ nonempty runs, the largest equal-run mean puts the $m-1$ largest values in singleton runs and pools the rest. To see sharpness, individual weights are at most $1/m$ and at least $1/[m(N-m+1)]$. Assigning maximum weight to those largest values and minimum weight to the rest exhausts the unit total and is attainable. Reverse the order for the lower bound. Combining marginal ranges without matching arms permits both signs (−70.6 to +52.7 minutes for anaphase). This is an extreme identification interval. It prevents a claim of run-level significance from pooled cells.

[Summaries](../../results/cx006/mitotic_summary.tsv) · [Interactions](../../results/cx006/mitotic_interaction.tsv) · [Count and grouping sensitivities](../../results/cx006/mitotic_limits.tsv)

**Discriminating implication.** In an initially low-detyrosination spindle, total MATCAP depletion can shorten spindles and further delay alignment while having almost no incremental effect on mean anaphase time. Treating anaphase timing alone as a readout of selective catalytic rescue is unsafe. The proposed resistant-cell mechanism specifically requires an abnormality amenable to normalization, and protection of recruitment. Inferring a beneficial effect of general depletion from PRMT5-dependent binding is unjustified.

## A lattice signal separable from tail processing

[Meiring et al., Nature Cell Biology (2026)](https://doi.org/10.1038/s41556-026-02079-4) reported that taxane-induced lattice expansion releases GEF-H1 and promotes RhoA signalling. This offers an independent reason that drugs with similar stabilization can have different consequences. The original paper established the phenomenon. We checked whether tail modification alone could quantitatively reproduce that signal using two sets of source measurements.

In U2OS cells let $R$ be the GFP-GEF-H1 microtubule-to-cytoplasm fluorescence ratio. In Fig. 3d, paclitaxel treatment ($10\,\mu\mathrm M$, 15 minutes) and discodermolide treatment (15 minutes) are compared with the labeled DMSO control (2 h). In Extended Data Fig. 4d, MATCAP or VASH2/SVBP overexpression is compared to no modifying construct. These are separate panels with different baselines and expression procedures. Compute equal-weight averages of the three reported experiment means per arm, and the range across all nine possible treated-minus-control comparisons. The latter is a sensitivity envelope, without nine independent observations.

| Intervention | Control mean | Treated mean | Difference | All cross-run differences |
|---|---:|---:|---:|---:|
| Paclitaxel | 1.452 | 1.083 | −0.369 | −0.491 to −0.264 |
| Discodermolide | 1.452 | 1.449 | −0.002 | −0.155 to +0.159 |
| MATCAP | 1.321 | 1.368 | +0.047 | −0.109 to +0.184 |
| VASH2/SVBP | 1.321 | 1.385 | +0.064 | −0.059 to +0.195 |

Every observed paclitaxel decrease is larger than even the largest MATCAP decrease by at least 0.155 ratio units across those means. Within-panel treated/control ratios give a similar separation (paclitaxel at most 0.808, MATCAP at least 0.923). Cell-pooled changes are −0.360 and +0.047. Normalized GFP intensity changes by about +4.6% and −2.2% on the experiment-mean scale. Discodermolide shows a larger GFP intensity difference (−15.7%). The Fig. 3e vehicle intensity column contains 38 entries versus the 37 cells in the caption and Fig. 3d. No alignment of these two measurements by row was imposed.

A common monotone release model *plus* an assumption of at least as much relevant tail processing in the MATCAP arm would predict the reverse ordering. That conjunction fails on the reported means. Modifications were demonstrated by staining, with no matched spatial calibration of tail processing. This comparison therefore cannot prove that cleavage has no contribution. It does show the cost of treating a taxane response as a specific marker of MATCAP.

In the reconstituted assay (Fig. 4i,l, $20\,\mu\mathrm M$ paclitaxel or $200\,\mathrm{nM}$ discodermolide), mean lattice expansion was 2.77% versus 0.088% across 16 and 14 microtubules. The mean of experimental means for GFP-GEF-H1 binding changed by −79.5% and +10.4% respectively across three experiments. Even the least negative paclitaxel mean (−68.1%) is below the most negative discodermolide mean (−30.9%). The stability and concentration protocols differ. The measurements do not identify comparable intracellular occupancy or yield a survival ordering.

**Functional check.** In serum-starved HT1080 cells carrying a RhoA2G FRET sensor (Fig. 1a,c), subtract the mean from −8 to −2 minutes from the mean at 4–30 minutes, then subtract the corresponding DMSO change. The $10\,\mu\mathrm M$ paclitaxel signal is +0.0483 in WT versus +0.0208 in GEF-H1 knockout (49 and 50 exposed cells). Serum retains a positive response and WT discodermolide gives +0.0048. In the separate WT series (Fig. 1e), the responses are +0.0125, +0.0281 and +0.0440 at 1, 5 and 10 µM. Common windows avoid blanks at 2 or 32 minutes. These are pooled normalized signals across cells in three experiments with no run identifiers. Even the lowest dose is 100 times the mouse anchor. No transfer to nanomolar paclitaxel or mitotic survival is assumed.

[Experiment summaries](../../results/cx006/gef_summary.tsv) · [Envelope comparisons](../../results/cx006/gef_changes.tsv) · [Purified system](../../results/cx006/gef_purified.tsv) · [Signalling](../../results/cx006/rho_signal.tsv)

## The sign of a modification–taxane link is context dependent

[Lopes et al., JCB (2023), Figs. 6F,I and 7E](https://doi.org/10.1083/jcb.202205092) measured resazurin fluorescence after 72 h of taxol exposure. In HCT-116, compare normalized midpoint shifts with a multiplicative reference, respecting two different control RNA concentrations. If $I$ denotes the reported paclitaxel midpoint in nM, define

$$
H_{TM}=\frac{I_{TM}/I_{100}}{(I_T/I_{50})(I_M/I_{50})},
$$

where $T,M$ denote TTL and MCAK depletion, and 50 and 100 denote nM control RNA. A value above one means less combined sensitization than the product of individual midpoint shifts. It is a descriptive effect-scale contrast. Multiplicativity of midpoints is distinct from Bliss independence of cell responses.

Fig. 6F gives about 5.45, 3.84 and 4.00 nM (control, TTL, MCAK, seven experiments) versus 5.25 and 3.57 nM (higher control, double depletion, six experiments). Thus $H_{TM}=1.31$ (1.15–1.50 for ±0.10 nM reading error per bar). In Fig. 6I use the same vehicle control for both factors with 20 nM GSK923295 to inhibit CENP-E (control, TTL and MCAK groups from six, five and four experiments). The corresponding indices are 0.88 for TTL with CENP-E inhibition and 1.06 for MCAK with CENP-E inhibition. Both ranges include one at ±0.20 nM. These readings are compatible with partial overlap of the TTL and MCAK pathways. They cannot establish unique epistasis, since saturation, sampling variation and different perturbation efficiencies could produce the same result. [Means](../../results/cx006/taxane_interventions.tsv) · [Sensitivity](../../results/cx006/taxane_midpoint_interactions.tsv)

In T-47D the bar heights yield about 14.3, 6.6 and 4.1 nM for control, TTL depletion and MCAK depletion. OVCAR-4 does not show comparable reversal (Fig. 7G,H). Crucially, a **lung cancer** comparator points the other way. [Wang et al. (2024), Fig. 3A–C and 6E](https://doi.org/10.1038/s41419-024-07155-x) report 48 h paclitaxel midpoints of 13.18 and 43.72 nM for H520 control and VASH2 overexpression, a **3.32-fold increase**. The sensitivity difference narrowed at higher doses. The study also implicates KIF3C and EGFR recycling and shows responses to other drugs. Lung squamous cells, VASH2 expression and the TTL perturbation are biologically distinct. Opposite directions defeat a universal transport rule based solely on a bulk detyrosination signal. They cannot assign the causal effect of MATCAP in adenocarcinoma.
