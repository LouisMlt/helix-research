# Can STMN2 buffer a harmful MATCAP signal in resistant lung cancer cells?

**Helix · CX-005 · Public intervention evidence and causal identification · 13 December 2026**

**The proposed rescue remains unidentified.** In established murine KP1-R6 cells, the strongest evidence concerns the loss of acquired EPZ015666 resistance after *Stmn2* deletion under native MATCAP regulation. Separate experiments link PRMT5 to MATCAP methylation and chromosome alignment in human cells. None of the verified sources measures how restoring abnormal MATCAP catalytic output toward a reference changes outgrowth and mitotic errors in resistant cells with and without STMN2. Both a compensatory mechanism and an independent STMN2 function can explain the observed contrasts.

**What this analysis adds.** Both targets are present in a public prostate screen. Their individual guide responses have mixed signs and fall centrally among control guides by median effect. A second analysis of published source measurements shows substantial CENP-E recruitment by catalytically inactive MATCAP. Removing the entire protein would therefore change at least one function that catalytic normalization might preserve. Neither result establishes the sign of a selective rescue in resistant lung cells. Recovery of tumor-cell growth would be mechanistic evidence with no implied benefit to a patient.

![Three evidence panels. DU145 target guide effects overlap controls. Inactive MATCAP retains CENP-E recruitment in vitro. Two other MATCAP variants increase U2OS misalignment.](../../results/cx005/evidence.png)

**Figure 1. Three different experimental questions.** **A** shows relative representation of individual guides after 21 days in DU145. Vertical marks show gene medians. Shading is the interquartile range of non-targeting guides. **B** summarizes CENP-E fluorescence normalized to microtubule signal in vitro. **C** shows mean chromosome misalignment across three U2OS experiments. Whiskers represent one sample standard deviation across pooled microtubules in B and experiment-level percentages in C. Neither is a confidence interval. Panels B and C examine different mutants. No panel contains a synthetic observation. [Vector PDF](../../results/cx005/evidence.pdf) · [SVG](../../results/cx005/evidence.svg) · [Guide effects](../../results/cx005/guide_effects.tsv) · [MATCAP summaries](../../results/cx005/matcap.tsv)

## 1. What would count as compensation?

The hypothesis is that, during continued PRMT5 inhibition, STMN2 buffers a harmful excess or abnormal **spatial distribution** of MATCAP-generated spindle detyrosination. It requires no direct binding of STMN2 to MATCAP. The target population $\mathcal{K}$ comprises matched, already resistant KP1-R6 cells. Fix sustained, verified PRMT5 suppression at $P=p^\star$. Let $S=1$ denote intact STMN2 and $S=0$ its loss after selection. $M=N$ leaves MATCAP regulation native to that arm. $M=R$ is a common, prespecified policy moving abnormal local catalytic output partway toward a reference while preserving scaffolding. Native output may itself vary with $S$.

Use viable descendants per starting cell at a fixed follow-up $\tau$ for $Y$. Define $E$ as the risk of a prespecified congression error among first tracked mitoses by a common observation horizon. The contrast is additive on each of these scales. Define the following means and differences for $Z\in\{Y,E\}$.

$$
\begin{aligned}
\mu_Z(s,m) &= \mathbb{E}\!\left[ Z \mid \mathrm{do}(S=s,M=m,P=p^\star),\,\mathcal{K}\right],\\
\Delta_Z(s)&=\mu_Z(s,R)-\mu_Z(s,N),\\
I_Z&=\Delta_Z(0)-\Delta_Z(1).
\end{aligned}
$$

The joint prediction is

$$
\Delta_Y(0)>0,\qquad I_Y>0,\qquad
\Delta_E(0)<0,\qquad I_E<0.
$$

The absolute contrasts protect against a misleading interaction. For example, a loss of two descendants in the intact arm and no change in deficient cells would give $I_Y=2$ with no rescue. Error risk has a changing denominator if death or failure to enter mitosis differs between arms. Also report entry, competing death and unresolved tracks per starting cell. A lower error fraction among selected entrants alone could reflect loss of vulnerable cells. A separate taxane response addresses collateral sensitivity.

## 2. Which interventions exist?

Evidence classes refer to the target above. A **partial causal test** intervenes on one link in its own system. **Indirect** evidence measures an adjacent process or a different outcome. **Missing coverage** requires checking the target roster. **Unavailable** means that the necessary data could not be verified. **Directly identifying sources found in this review — zero.** The [access ledger](access.tsv) gives exact URLs, access dates, byte ranges, response status and digests, including failed attempts. This was a targeted search.

| Source and evidence class | Condition, experimental unit and evidence | Limitation for compensation |
|---|---|---|
| [Mueller et al., PNAS, Fig. 4E–G](https://pmc.ncbi.nlm.nih.gov/articles/PMC8403834/) · **Partial causal test** | Murine KP1-R6 and two derived *Stmn2* deletion clones. Five-day EPZ015666 viability relative to vehicle and separate four-day paclitaxel response. Both clones lost acquired resistance and the extra taxane sensitivity. | The clones share one resistant parent. No MATCAP assignment, linked error endpoint or independent tumor replication. The day-12 parental knockout comparison concerns acquisition. |
| [GSE157715](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE157715) · **Indirect** | Fifteen RNA libraries, three each for parental vehicle and drug and resistant R3, R6 and R7 **off drug**. Library independence within lineage is uncertain. | No joint perturbation. Prior Helix RNA analysis was left unchanged. |
| [Yang et al., J. Mol. Cell Biol., Figs. 1, 3, 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13811285/) · **Partial causal test** | Human cell and biochemical assays of PRMT5, methylation, microtubule association, spindle detyrosination and chromosome congression. U2OS comparisons pool cells across three experiments. | No resistant KP background or STMN2 arm. The methylation-site substitution changes the protein. |
| [Yang et al., Nature Communications, Figs. 2 and 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC13522474/) · **Partial causal test** | In vitro microtubules and U2OS replacement experiments separate recruitment, condensation and chromosome alignment. Three experiments per reported comparison. | No matched PRMT5 suppression or STMN2 comparison. Different functions are perturbed in different panels. |
| [Fowler et al., preprint v1, Fig. S4c](https://pmc.ncbi.nlm.nih.gov/articles/PMC12889434/) · **Indirect**, processed RNA **unavailable** | KP Late-R1, parental cells, two previously described *Stmn2* knockout clones and two *Sox11* knockout clones. RNA state remained similar to resistant cells in the *Stmn2* clones. | Same group and reused derivatives. Similarity does not establish equivalence, catalytic activity or independent replication. |
| [H2171 EpiC screen, Tables S1–S2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6547413/) · **Missing coverage** | Day 18, EPZ015666 versus vehicle, three count columns per arm with independence unresolved. The targeted library reports 1,016 genes. Of 12,214 annotation rows with 1,118 distinct labels including controls, neither target appears. | Ten PRMT1 and ten **SMN2** entries confirm that a near spelling match would be misleading. |
| [PRJNA917317](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA917317) · [GSE222018](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE222018) · **Indirect** | DU145 prostate loss-of-function screen. Day zero and day 21 vehicle or EPZ015666, one deposited count column per condition. Six guides per candidate. | Relative population fitness, single perturbations, no established resistant lung background or catalytic measurement. |
| [TNG908 study, Fig. 6A](https://pmc.ncbi.nlm.nih.gov/articles/PMC11832951/) · **Unavailable** | MTAP-null A549 clone, Calabrese-based CRISPR activation, TNG-0240105 versus DMSO over 14 days. MAT2A and WDR77 are named hits. Independent screen replication unclear. | Article and both supplement PDFs gave no verifiable target-level table or guide identities for the candidates. Activation, genotype and inhibitor differ. |
| [Paralog v2, LU99 and SW1573](https://pmc.ncbi.nlm.nih.gov/articles/PMC13014710/) · **Missing coverage** | LU99 with MRTX9768 in duplicate and SW1573 with MRTX1719 in a single replicate versus vehicle, 21–25 days. The paper describes 4,547 single genes and 7,644 pairs. Checked [Table 2](https://figshare.com/articles/dataset/30125715) and [Table 3](https://figshare.com/articles/dataset/30125712), 12,196 and 165,448 data rows. | Neither target nor their pair occurred in the deposited labels. The row counts include assay labels and are not counts of independent comparisons. |
| [Pancreatic screen](https://pmc.ncbi.nlm.nih.gov/articles/PMC12717533/) · **Unavailable** | MIA PaCa-2, custom library of about 1,000 genes, five guides per gene, two weeks of BMS-986504 versus vehicle in triplicate cultures and a separate xenograft comparison with five animals per arm. | AACR S1–S3 records cover xenograft characteristics, antibodies and splicing. Candidate coverage and processed screen scores remain unknown. |
| [BioGRID ORCS](https://orcs.thebiogrid.org/Gene/653319) and targeted pair searches · **Indirect** | The KIAA0895L index aggregates hits across screens. No specific matched joint intervention could be verified from this record or the PubMed, GEO and Europe PMC searches. | Index counts and standard single-gene dependencies cannot supply a joint contrast. This search cannot exclude unindexed data. |

**Identity checks.** Reviewed UniProt entries [Q68EN5](https://www.uniprot.org/uniprotkb/Q68EN5/entry) and [Q93045](https://www.uniprot.org/uniprotkb/Q93045/entry) map human MATCAP1, KIAA0895L and MATCAP to Gene 653319 and STMN2, SCG10 and SCGN10 to Gene 11075. The reviewed mouse entries are Q810A5 (*Matcap1*, 74356) and P55821 (*Stmn2*, 20257). Ensembl calls each relationship one-to-one. Orthology supplies a name mapping, with no guarantee of identical effects. The [coverage audit](../../results/cx005/coverage.tsv) excludes partial matches such as MATCAP2 and SMN2.

**Access boundaries.** Mueller's data links for S1 and S2 returned HTML preparation pages. The tested public object for S2 returned 404 and the publisher returned 403. The article establishes direction. Exact clone-level effects and uncertainty were not recovered. S1 concerns differential expression. The [Fowler version record](https://api.biorxiv.org/details/biorxiv/10.64898/2026.01.30.702866) lists a 10 October 2026 revision under the title *PRMT5 inhibition induces a histone methylation switch that drives chromatin plasticity, drug resistance, and metastatic progression*. The accessible 2 February version promises deposition or access by request. The revision HTML and XML returned 403. Searches by title, authors, drug, cell labels and genes in GEO and BioProject did not verify a corresponding public knockout series. PRJNA662553 concerns earlier work. The revision's deposition status therefore remains unknown. No authors were contacted.

## 3. Quantitative evidence

### The two PRMT5 and MATCAP comparisons address different mechanisms

**Reported experiments.** In [Yang et al., J. Mol. Cell Biol.](https://doi.org/10.1093/jmcb/mjag008), Fig. 1D, U2OS misalignment rose from approximately $13\%$ with vehicle to $40\%$ with EPZ015666 (61 and 84 cells across three experiments, reported Tukey-adjusted $p<0.0001$). Fig. 4B–C shows higher spindle MATCAP and detyrosinated tubulin signals under inhibition (26 and 27 cells). Figures 3 and 4 implicate methylation at R74, R99 and R104. In vitro, normalized microtubule association fell from approximately $1$ to $0.47$ with methylation (16 microtubules per group pooled over three experiments, Fig. 4H). With endogenous MATCAP depleted, U2OS replacement with wild type versus the methylation-impaired 3RK variant yielded approximately $24\%$ versus $49\%$ misalignment (31 and 37 cells across three experiments, Fig. 4K, reported $p=0.0013$).

These approximate values are visual readings of published bars. The article and supplement did not yield experiment-level numeric tables for those panels. The reported tests were not recalculated. The three substitutions can affect features besides methylation, and a spindle staining change does not isolate a MATCAP-specific catalytic flux. In particular, increasing dysregulation in U2OS does not measure the effect of partial correction in KP1-R6.

**New summaries of published measurements.** In a separate [Yang et al., Nature Communications study](https://doi.org/10.1038/s41467-026-75440-8), the Fig. 2i source workbook gives the following normalized CENP-E recruitment values in vitro.

| MATCAP condition | Mean ± sample SD | Microtubules |
|---|---:|---:|
| CENP-E alone | $0.408\pm0.055$ | 15 |
| Wild type | $0.969\pm0.164$ | 15 |
| $\Delta\mathrm{IDR}$ | $0.471\pm0.089$ | 15 |
| Catalytically inactive E281Q | $2.555\pm0.411$ | 15 |

The inactive construct retains recruitment, with a higher observed mean than wild type. This is evidence against treating catalytic loss and protein removal as interchangeable. It also cautions against assuming that a catalytic mutant exactly preserves wild-type recruitment. Experiment labels are absent for the pooled microtubules, so the SD quantifies variation among microtubules only.

For Fig. 6b, the workbook supplies **three percentages per condition** following endogenous depletion and replacement in U2OS. Equal-weight means and between-experiment SDs are $23.9\pm3.5\%$ for wild type, $48.0\pm4.0\%$ for $\Delta\mathrm{IDR}$ and $37.9\pm3.1\%$ for 8A. The latter two increases are $24.1$ and $14.0$ percentage points. The figure legend reports 51, 58 and 53 cells across three experiments. In Fig. 6f, corresponding mean spindle CENP-E signals are $1.013$, $0.525$ and $0.771$ (15, 18 and 16 pooled cells). These perturbations affect condensation or localization. Without reliable pairing and clustering information, the descriptive differences do not support new replicate-level tests. The data are compatible with harm from disrupted recruitment as well as harm from excess detyrosination. **The sign of a complete MATCAP knockout is unconstrained.**

### Targeted DU145 reanalysis

The [study](https://pubmed.ncbi.nlm.nih.gov/39218291/) deposited guide counts for [day zero](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM6911751), [DMSO](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM6911752) and [$1\,\mu\mathrm{M}$ EPZ015666](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM6911753). The last two samples were collected at day 21. Despite the archive name `GSE222018_RAW.tar`, its three files are processed counts. The annotation contains 123,411 IDs. All three tables share 119,461 uniquely mapped IDs. No unobserved row was filled with zero. Each target has three guides from each library half.

GEO names MAGeCK without giving full options or a deposited gene-level score table. The [pre-extraction specification](https://github.com/LouisMlt/helix-research/commit/7a6304352ba4ce748233922ab6511004fdff2029) fixed a median-ratio analysis. This is an independent descriptive calculation. For guide $i$ and sample $j\in\{0,V,D\}$ use

$$
a_{ij}=c_{ij}+1,\qquad
g_i=\left(\prod_j a_{ij}\right)^{1/3},\qquad
f_j=\operatorname{median}_i(a_{ij}/g_i),\qquad
\ell_{ij}=\log_2(a_{ij}/f_j).
$$

The drug contrast is $L_i=\ell_{iD}-\ell_{iV}$. The distinct baseline comparison is $B_i=\ell_{iV}-\ell_{i0}$. Negative $L_i$ denotes relative depletion with drug. [Size factors](../../results/cx005/normalization.tsv) were $1.188$, $1.159$ and $0.735$. To check sensitivity to a broad distributional shift, the depth analysis replaces $f_j$ by $\sum_i c_{ij}$.

| Label | Median $L$ | Guide range | Negative | Median $B$ | Depth-scaled median $L$ |
|---|---:|---:|---:|---:|---:|
| STMN2 | $+0.146$ | $[-0.265,0.540]$ | 2/6 | $-0.202$ | $+0.122$ |
| MATCAP1 (KIAA0895L) | $-0.144$ | $[-0.508,0.608]$ | 4/6 | $+0.008$ | $-0.168$ |
| RPA3 | $-0.212$ | $[-2.512,0.866]$ | 4/6 | $-0.485$ | $-0.236$ |
| Non-targeting | $+0.036$ | $[-1.975,1.689]$ | 459/1,000 | $+0.087$ | $+0.012$ |

[Complete summary](../../results/cx005/du145.tsv) · [All twelve candidate contrasts](../../results/cx005/guide_effects.tsv)

Each library half separately gives a positive STMN2 median and a negative MATCAP1 median. Both halves contain guides pointing in opposite directions within each target. Both overall target medians fall inside the middle half of the 1,000 non-targeting controls, $[-0.206,0.262]$. This is a scale comparison, with no equivalence or significance claim. RPA3, a common essential-gene check, shows depletion relative to day zero in vehicle and drug (drug median versus start $-1.286$). Its variability limits its use as a calibrator. No validated drug-specific positive control for this comparison was established in the deposited files.

The STMN2 median points opposite to simple extrapolation of sensitization after loss in resistant KP1-R6. Differences in species, lineage, selection history, expression, perturbation efficacy and endpoint preclude adjudication between the mechanisms. Relative guide abundance can change without any increase in absolute cell numbers. A single deposited sample per arm leaves treatment-level variability unknown. Six distinct guides share that exposure and cannot substitute for six biological replicates. No gene-level significance test or joint-effect estimator was applied.

## 4. Identification before estimation

### Time order and two competing explanations

Let $X$ describe lineage and genotype, $H_{-1}$ the prior drug history, $S_{-1}$ preselection STMN2, $U$ latent clonal fitness and other shared causes, $L_0$ survival through selection, and $B_0$ the established cellular state. Each structural function below can also contain its own disturbance. Only the selected population is observed as resistant.

$$
L_0=f_L(X,H_{-1},S_{-1},U),\qquad
B_0=f_B(X,H_{-1},S_{-1},U,L_0).
$$

Conditioning on survival can open the path $S_{-1}\to L_0\leftarrow U\to Y$. An association among selected cells can therefore arise even without a causal response to changing STMN2 after selection. The target instead holds the distribution of established backgrounds fixed **before** assigning $(S_1,M_1,P_1)=(s,m,p^\star)$. This distinction also prevents a change in acquisition frequency from being interpreted as maintenance of resistance.

Write $A_2$ for MATCAP methylation, $W_2$ for splicing and other PRMT5-dependent processes, $T_2$ for early tubulin dynamics, $G_2$ for noncatalytic MATCAP functions including recruitment, and $V_2$ for other detyrosination and retyrosination machinery including VASH and TTL. Local MATCAP catalytic output $C_3(x)$ and the resulting detyrosination field $D_4(x)$ vary over spindle position $x$. A shared upstream model is

$$
\begin{aligned}
A_2 &= f_A(P_1,B_0,U), & W_2&=f_W(P_1,B_0,U),\\
T_2 &= f_T(S_1,W_2,B_0,U), & G_2&=f_G(A_2,B_0,U),\\
V_2 &= f_V(W_2,B_0,U),\\
C_3(x)&=\pi_{M_1}\big(f_C(x,A_2,G_2,T_2,B_0,U),x\big),\\
D_4(x)&=f_D(x,C_3,T_2,V_2,B_0,U).
\end{aligned}
$$

The native policy $\pi_N$ is the identity. $\pi_R$ moves the abnormal component toward a fixed reference by a prespecified fraction. A common rule need not give the same attained value in both STMN2 conditions. This definition assumes no direct change in $G_2$, $W_2$ or $P_1$ from the policy. Without a verified abnormality and a common reference, $R$ has no unique biological interpretation. Later feedback from the spindle can enter subsequent time steps. It cannot change an earlier variable in this diagram.

**Model A, buffering.** Let $d(D_4)\geq0$ measure the harmful deviation of the local pattern and $b(T_2,S_1)\geq0$ its impact given tubulin dynamics. In the proposed regime, loss of STMN2 raises susceptibility to the same disturbance. Write $h$ for a risk link and $F$ for mean outgrowth, decreasing with error burden in this regime. Suppress fixed background arguments.

$$
\begin{aligned}
J_5^A &= b(T_2,S_1)d(D_4),\\
e_5^A &=h\!\left(q(G_2,W_2,U)+J_5^A\right),\\
y_\tau^A &= F(e_5^A,W_2,B_0,U).
\end{aligned}
$$

The four predicted signs additionally require sufficient correction, a responsive error range and no offsetting fitness cost. Saturation or a spatially misdirected intervention can break the prediction even when the pathway exists.

**Model B, independent resistance function.** STMN2 can instead affect dynamics or tolerance of other consequences of PRMT5 inhibition independently of the MATCAP abnormality. One restrictive alternative in the target range is

$$
\begin{aligned}
J_5^B &= r(T_2,S_1,W_2,B_0,U),\\
e_5^B &=h\!\left(q(G_2,W_2,U)+J_5^B\right),\\
y_\tau^B &=F(e_5^B,W_2,B_0,U)+k(S_1,W_2,B_0,U).
\end{aligned}
$$

Here $D_4$ may change with correction but has no consequence over that target range. Effects of $D_4$ in other contexts remain free. A broader independent model could allow the same additive benefit of normalization in both arms. Even separate biological causes can interact statistically through a nonlinear response scale. In either model a distinct paclitaxel outcome in a parallel exposure arm is $Q_\tau=f_Q(S_1,T_2,B_0,U,\text{taxane exposure})$. Neither model requires MATCAP mediation of this outcome.

### Selection diagram for transport

The square context nodes below mark mechanisms or distributions that can differ between a source study and the target. Solid arrows give a union of possible causal paths. The arrow from the spatial pattern to errors is active in model A and can be absent in model B in KP1-R6.

```mermaid
flowchart LR
  ZB["Context: species, lineage, selection"] -.-> B
  ZP["Context: drug and perturbation version"] -.-> P
  ZP -.-> C
  ZG["Context: scaffolding and tubulin machinery"] -.-> G
  ZG -.-> D
  ZY["Context: response and assay"] -.-> E
  ZY -.-> Y
  H["Prior exposure and preselection STMN2"] --> L{"Survival"}
  U(("Latent fitness")) --> L
  H --> B["Established state"]
  U --> B
  L --> B
  U --> Y["Outgrowth"]
  B --> T["Early dynamics"]
  B --> W["Splicing and other effects"]
  P["PRMT5 suppression"] --> W
  P --> A["Methylation"]
  A --> G["Recruitment"]
  A --> C["Catalytic output"]
  G --> C
  S["STMN2 after selection"] --> T
  W --> T
  T --> C
  M["Output policy"] --> C
  C --> D["Spatial detyrosination"]
  T --> D
  G --> E["Mitotic errors"]
  D --> E
  T --> E
  W --> E
  E --> Y
  W --> Y
  S --> Y
  S --> Q["Separate taxane response"]
  T --> Q
```

Cross-context inference would require comparable versions of the intervention, common support in relevant effect modifiers and invariance of the conditional outcome response after adjustment. The selection nodes allow differences even after matching gene names. Neither U2OS or HeLa cell biology, prostate or H2171 fitness screens, nor MTAP-null A549 activation establishes these invariances. Pooled abundance, spindle fluorescence and normalized viability do not share an outcome scale. No weighting of the observed source populations restores an unobserved target intervention.

### An explicit nonidentification proof

**Synthetic proof only.** Fix the target background, set $m=1$ for normalization and $m=0$ for native regulation. Consider the following two special cases, with equal entry into mitosis and a separate arbitrary taxane sensitivity score $Q=S$.

$$
H_A=(1-S)(1-m),\qquad H_B=1-S,\qquad
e_j=0.1+0.2H_j,\qquad y_j=8-20(e_j-0.1),\qquad j\in\{A,B\}.
$$

In model A, correction removes the *harmful component* of the abnormality, which can occur with partial correction of total catalytic activity. These numbers illustrate logical possibilities. They do not estimate any experimental mean.

| STMN2 | Output | A, $(y,e)$ | B, $(y,e)$ |
|---|---|---:|---:|
| Intact | Native | $(8,0.1)$ | $(8,0.1)$ |
| Lost | Native | $(4,0.3)$ | $(4,0.3)$ |
| Intact | Normalized | $(8,0.1)$ | $(8,0.1)$ |
| Lost | Normalized | $(8,0.1)$ | $(4,0.3)$ |

The models agree on both native arms, the separate taxane response and even a hypothetical intact-cell normalization result. Only the deficient, normalized cell differs. Model A yields $(\Delta_Y(0),I_Y)=(4,4)$ and $(\Delta_E(0),I_E)=(-0.2,-0.2)$. Model B yields four zeros. [Exact rational calculation](../../src/cx005_witness.py) · [Synthetic rows](../../results/cx005/synthetic_countermodels.tsv)

The argument does not depend on these illustrative numbers. Give the two models identical laws for every observed source intervention, including the actual KP native responses, and identical measurement processes. Choose an identical unobserved law for intact-cell correction. The deficient-cell correction law can still be changed in one model alone, with error probability kept in $[0,1]$ and outgrowth nonnegative. This changes both interactions without changing any observed distribution. The context nodes permit carrying all other studies unchanged. Therefore the target is **not point identified** from these sources. A numerical estimator or a graphical adjustment routine cannot supply this missing support.

## 5. What would distinguish the mechanisms?

**Strongest supported subclaim.** In two deletion derivatives of one already resistant mouse line, loss of STMN2 abolished the acquired EPZ015666 resistance phenotype under native MATCAP regulation. The causal interpretation assumes that selection of particular clones and off-target changes do not explain the shift. Separate experiments support regulation of MATCAP by PRMT5 and a recruitment function that survives catalytic inactivation. The combination leaves both the target abnormality and its rescue unresolved.

**Identification conditions.** For both endpoints the missing evidence is a common four-arm table in established, matched resistant backgrounds at verified equivalent PRMT5 suppression. It must include measurements of the local catalytic abnormality and its correction, preservation of recruitment or scaffolding, entry and loss denominators, and outgrowth at a common time. Even the published native viability curves cannot populate the specified absolute outgrowth and error cells. Report culture-level replication and within-background pairing. Cells, tracks and wells nested in the same assignment are not independent assignments.

With baseline covariates $Z_0$ sufficient for exchangeability, consistency of the policies, positivity of all four assignments, no interference and valid follow-up, one could standardize each arm's mean over the same pre-assignment target distribution. For outgrowth this would give

$$
\mu_Y(s,m)=\int \mathbb{E}[Y\mid S=s,M=m,P=p^\star,Z_0=z,\mathcal K]\,dF_{\mathcal K}(z).
$$

For the entrant-specific risk, standardize the joint frequency of error and entry and the frequency of entry separately, then divide. Assignment, efficacy, survival and measurement must remain distinguishable. Conditioning only on cells that achieved a desired post-assignment marker can introduce bias. Unknown clonal fitness, selection during editing and changes in other MATCAP functions threaten these assumptions. An interventional interaction would still leave open parallel mechanisms and mediator–outcome confounding.

**Falsification criteria in the specified regime**

- A sensitive, spatially resolved assessment showing no relevant MATCAP-dependent excess or mislocalization under continued suppression would undermine the premise that there is a harmful abnormality to correct. A bulk average alone could miss it.
- Given verified selective normalization, an adequately precise contradiction of any required sign falsifies the joint prediction on the declared scales. Equal improvement in both backgrounds would support a general effect while failing the differential prediction. An apparent interaction caused solely by injury to intact cells fails absolute rescue.
- Improved outgrowth with unchanged or worse error burden would challenge the proposed congression pathway. Fewer errors without improved outgrowth would leave resistance unexplained. Changes in entry or competing death must be resolved first.
- Intervals spanning effects in both directions, failed normalization, changes in scaffolding or loss of PRMT5 suppression leave the test inconclusive. A taxane shift alone cannot resolve it. Prespecify biologically meaningful tolerances and simultaneous uncertainty for the four contrasts before interpreting a near-zero result.

A processed replicate-by-condition table with those joint outcomes would address identification. Additional single-gene score files or the Fowler knockout expression matrix could answer narrower questions about coverage or state. Neither supplies the missing intervention.

## 6. Reproduction

The [calculation and figure revision](https://github.com/LouisMlt/helix-research/commit/43e8814df311ae4fb4c7114e63b8dacece66d6d6) is `43e8814df311ae4fb4c7114e63b8dacece66d6d6`. From the repository root on the report branch, with the [pinned environment](../../environment/requirements-cx005.txt), run

```bash
bash scripts/cx005.sh --fetch
sha256sum -c reports/cx005/SHA256SUMS
```

The [reproduction guide](reproduction.md) describes offline replay, source checks, file formats and resource accounting. [Access ledger](access.tsv) · [Calculations](../../src/cx005.py) · [Figure code](../../src/cx005_figure.py) · [Tests](../../tests/test_cx005.py) · [Integrity manifest](SHA256SUMS)
