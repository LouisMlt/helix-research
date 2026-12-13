# Palbociclib after selection for MRTX1719 resistance

**13 December 2026 · CX-004 · Retrospective protocol frozen before retrieving outcome tables**

The question inherited from R004 §5 is whether the same named drug implicated in a murine KP1 heatmap preferentially inhibits MRTX1719-selected human H838 cells relative to their matched long-term vehicle controls. H1437 is a distinct, prespecified contrast. The published class-level result and control directions were known when the question was chosen. This is a retrospective screen check.

## Inclusion and endpoint

1. Prefer the final [Fu et al. supplement](https://doi.org/10.3390/biom16081198) S2/S3. If inaccessible, try the [preprint](https://doi.org/10.64898/2026.04.16.719008) as a provisional version of the same experiment. Record source, bytes, digest, reuse terms, schema, pre/post aggregation, dose units, run labels, coverage and missingness before inspecting outcomes. Confirm the palbociclib identity including PD-0332991 / PD 0332991, Ibrance and any salt labels or identifiers. Do not combine formulations or duplicated records silently.
2. Use conventional division-normalized GR only after confirming the scale and orientation. For each cell background, run $j$ and concentration $d$ in $\mu\mathrm M$, take

$$
\Delta_j(d)=\mathrm{GR}_{R,j}(d)-\mathrm{GR}_{C,j}(d),\qquad
D_j=\frac{\Delta_j(0.1)+\Delta_j(1)}{2}.
$$

   $R$ denotes the selected population, $C$ its matched vehicle-selected population. Report $10\,\mu\mathrm M$ separately. For H838 require **all** of

$$
D_1<0,\quad D_2<0,\quad (D_1+D_2)/2\le-0.25,\quad
\min_{d\in\{0.1,1\}}\frac{\mathrm{GR}_{R,1}(d)+\mathrm{GR}_{R,2}(d)}{2}\le0.5.
$$

3. Show both runs and absolute responses without treating doses as replicates. No imputation. A complete qualifying contrast meeting every condition supports the screening premise. A measured failure with adequate coverage contradicts that criterion. Insufficient coverage is unassessable. Distinguish drug absence, omission from a hit list, missing run or dose resolution, and a measured unfavorable direction. With only author summaries, report the published statistic, adjusted probability if given and hit status separately. No reconstructed observations or fabricated uncertainty.
4. Other selective CDK4/6 agents are class context only, including non-hits where available. Use the shared MEK inhibitors, rapamycin and LLY-283 as orientation checks. No replacement primary, new ranking, or cross-model pooling. Consider original [Mueller et al.](https://doi.org/10.1073/pnas.2024055118) KP1 estimates only as separate $\log_2(\mathrm{EC}_{50,R}/\mathrm{EC}_{50,parent})$ contrasts if numerically available.

This test cannot establish persistent dependence after PRMT5 recovery, RB causality, killing, a safe exposure window or patient benefit. No mechanistic simulation or experimental intervention is part of this study.
