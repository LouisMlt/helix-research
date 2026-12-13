# Palbociclib after acquired PRMT5 inhibitor resistance

**CX-004 · 13 December 2026 · Retrospective analysis of Fu et al., final published Tables S2 and S3**

**The prespecified two-run test is unassessable.** The final human screen includes palbociclib. Its published response difference favored greater inhibition of resistant H838 cells, but the magnitude fell short of the authors' hit threshold. The H1437 difference was smaller. **Trilaciclib** was the selective CDK4/6 inhibitor that met the published criteria in H838. This resolves the identity of the class hit and weakens the proposed transfer of a specifically palbociclib-based finding from mouse to human cells.

The two conclusions concern different endpoints. A claim that palbociclib was a significant sensitizing **hit under the published rule** is contradicted by the workbook. Whether its low-concentration effect met the separate retrospective rule in both runs remains unknown.

![Fu study compound-level response differences for four CDK4/6 inhibitors in H838 and H1437](../../results/cx004/cdk46.png)

**Figure 1. Published drug-response differences after MRTX1719 selection.** The panels compare human MTAP-null lung cancer cells with their own long-term DMSO-selected controls. Points show individual compound summaries from [Fu et al.](https://doi.org/10.3390/biom16081198), S2 and S3. Lines connect each value to zero. A diamond requires a difference below $-0.25$ and adjusted $p<0.05$. The highlighted row is the prespecified drug. The study reports two biological screen runs and six-day nuclear counts at $0.1$, $1$ and $10\,\mu\mathrm M$. Neither runs nor concentrations appear separately in these tables. No error bars can be recovered. The figure is an original rendering of published aggregate data.

[Vector PDF](../../results/cx004/cdk46.pdf) · [Editable SVG](../../results/cx004/cdk46.svg) · [Exact workbook numbers and cell locators](../../results/cx004/cdk46.tsv)

## The named-drug test

[Mueller et al.](https://doi.org/10.1073/pnas.2024055118) reported a heatmap of fitted $\mathrm{EC}_{50}$ shifts in mouse KP1 derivatives selected with EPZ015666. The earlier reading of Fig. 3A suggested a modest palbociclib shift in four derivatives sharing one parent. [Fu et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13510389/) described an H838 CDK4/6 hit after selection with a different PRMT5 inhibitor. The question was whether **the same named compound** showed preferential low-dose activity in H838, with H1437 as a separate comparator. The human class observation was known in advance.

The [frozen protocol](protocol.md) requires conventional [Hafner GR](https://doi.org/10.1038/nmeth.3853), with lower values indicating more inhibition. For arm $a$, run $j$ and concentration $d$, conventional GR would require a valid growing vehicle reference and compatible time-zero counts or an independently verified equivalent. With starting count $N_{0,a,j}$ and endpoint counts $N_{a,j}$, the common-start formula is

$$
\mathrm{GR}_{a,j}(d)=2^{\log_2(N_{a,j}(d)/N_{0,a,j})/\log_2(N_{a,j}(\mathrm{vehicle})/N_{0,a,j})}-1.
$$

Vehicle in that equation means the within-arm growth reference. The long-term DMSO-selected comparator is a cell population. These roles are distinct. With $\Delta_j(d)=\mathrm{GR}_{R,j}(d)-\mathrm{GR}_{C,j}(d)$ and $D_j=[\Delta_j(0.1)+\Delta_j(1)]/2$, the H838 decision requires

$$
D_1<0,\qquad D_2<0,\qquad \frac{D_1+D_2}{2}\le-0.25,\qquad
\min_{d\in\{0.1,1\}}\frac{\mathrm{GR}_{R,1}(d)+\mathrm{GR}_{R,2}(d)}{2}\le0.5.
$$

All three doses and both runs were explicitly checked for availability in both models.

|Background|Run|$0.1\,\mu\mathrm M$|$1\,\mu\mathrm M$|$10\,\mu\mathrm M$|$D_j$|
|---|---:|---|---|---|---|
|H838|1|Missing|Missing|Missing|Unavailable|
|H838|2|Missing|Missing|Missing|Unavailable|
|H1437|1|Missing|Missing|Missing|Unavailable|
|H1437|2|Missing|Missing|Missing|Unavailable|

Missing means separate arm and dose values are absent from this release. The resistance-selected and control absolute GR levels, independent run directions and influence of $10\,\mu\mathrm M$ are unknown. No transformation, imputation, confidence interval, pooled test or dose-as-replicate inference was used.

## Observed compound summaries

Section 2.8 describes comparison by two-way ANOVA on cell-count-derived Hafner GRI. The Fig. 4 caption calls the plotted quantity a viability difference. The workbook gives `difference` and `p-adjust` for Group1 (MRTXR) versus Group2 (DMSO). The paper defines significant differences as $>0.25$ or $<-0.25$ with adjusted $p<0.05$. It does not specify enough detail to reconstruct the per-dose weighting, exact GRI formula used in this screen or multiple-comparison algorithm. The directional interpretation agrees with the known controls. We retained the reported scale.

|Compound|H838 difference|Adjusted $p$|H1437 difference|Adjusted $p$|
|---|---:|---:|---:|---:|
|**Palbociclib**|**−0.220195**|**0.042587**|**−0.062275**|**0.843310**|
|Ribociclib|−0.230787|0.044659|−0.066192|0.841042|
|Abemaciclib|−0.179750|0.114371|−0.190396|0.087968|
|Trilaciclib|−0.343859|0.000504|−0.113664|0.377704|

The palbociclib values at workbook precision are $-0.22019499514447299$ and $4.2587469976366497\times10^{-2}$ in S2 row 15, and $-6.2274881970735899\times10^{-2}$ and $0.84330952173435003$ in S3 row 110. H838 missed the effect boundary by $0.029805$ despite passing the adjusted-probability criterion. Ribociclib also met only the latter criterion in H838. The palbociclib H838 minus H1437 difference of differences is $-0.157920$ descriptively. Separate adjusted probabilities cannot test heterogeneity between backgrounds. A non-hit in H1437 does not demonstrate equivalence.

The four shared MEK inhibitors and RAPAMYCIN meet both sensitization cutoffs in both backgrounds. LLY-283 meets the opposite rule in both. The workbook also has distinct SIROLIMUS rows that do not pass. Rapamycin and sirolimus denote the same generic agent, so these differently labeled records cannot count as independent drugs. See [orientation checks](../../results/cx004/orientation.tsv). No broad drug ranking was performed.

## Coverage, mechanism and limits

Both sheets contain the same 574 distinct literal labels, 45 fewer than the stated 619 library entries. No plate IDs resolve the discrepancy. [PubChem CID 5330286](https://pubchem.ncbi.nlm.nih.gov/compound/5330286) confirms the palbociclib identifiers. Each sheet contains one explicit record and no second alias match. The [pre-outcome inventory](schema.md) records the source version, worksheet dimensions, license, labels and missing fields. The preprint was unnecessary and would not replicate this study.

No exact KP1 fitted midpoints or bounds were recovered. The mouse assay used day-five resazurin and a common parental reference. Dataset S1 concerns RNA and statistical Dataset S2 could not be retrieved. No heatmap colors were converted to numerical estimates. Differences in growth, selection history, drug mechanism and readout preclude pooling mouse and human effects.

Fu et al. verified resistance after one month of withdrawal. H838 later lost most resistance after approximately six months, while H1437 retained it. The screen does not tie palbociclib response to a verified drug-free interval with recovered PRMT5 activity. Differences in baseline proliferation, RB competence, CDK2 bypass and residual suppression remain plausible. No evidence here establishes RB dependence, durable killing, a safe tumor-versus-normal exposure window, clinically attainable free concentrations, combination benefit or patient benefit. A cytostatic signal can lower nuclear counts. The STMN2–MATCAP mechanism is a separate question.

**What would change the conclusion?** Linked arm-by-dose data from both screens with valid growth references and a documented normalization would resolve the retrospective gate. A persistent switch additionally requires preferential outgrowth suppression after verified PRMT5 recovery, with evidence of RB dependence and matched growth. Loss of the differential on recovery would argue against persistence.

## Reproduction

The analytical branch starts at Helix `e76c94c790623c46cb79bc1fc3994c602c1c2caa`. Protocol and input inventory were committed before inspecting the effects. The figure checkpoint is `fb5b154`. Run `bash scripts/cx004.sh --fetch` in the pinned Helix environment. The script retrieves only two verified ZIP ranges if the workbook is missing. For offline use place the checked workbook at `build/raw/S3.xlsx` and omit `--fetch`. Run `sha256sum -c reports/cx004/SHA256SUMS` to check the published files. Extraction preserves numeric XML strings and uses decimal comparisons. Tests cover strict boundaries, identities and observed hit status.

The [retrieval ledger](access.tsv) accounts for 4,152,819 body bytes plus 8,033 response header and 1,514 request bytes where measurable, including failures. No raw third-party data are redistributed. Python 3.12.14, standard-library ZIP/XML and decimal arithmetic, Matplotlib 3.10.8 and Bash were used. The initial schema inspection used openpyxl 3.1.5. No package installation, GPU or additional spending. See the [checkpoint](CHECKPOINT.md) for reproduction timing and source recovery.
