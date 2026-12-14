# Do shared changes in growth explain the opposite responses?

## Two doses in established resistant cells

The [frozen comparison](phenotype-protocol.md) concerns [Mueller et al. Fig. 4E,F](https://pmc.ncbi.nlm.nih.gov/articles/PMC8403834/#fig04). The [manual readings](plot-readings.tsv) are in zero-based pixels from the top left of the [757 × 643 image](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4b54/8403834/0ef677cebee2/pnas.2024055118fig04.jpg). They locate the plotted markers or midpoints of visible standard deviation caps, including overlap warnings. No original replicates are reconstructed. The code checks image digests and presence of marks, then converts the recorded coordinates using the panel-specific tick rows. Repeat readings of the same reference check alignment. They are never averaged as independent experiments.

The paclitaxel $10^{-8}$ M tick is at column 511 on the left and 700 on the right. The EPZ015666 $10^{-5}$ M tick is at 206 and 400–401. The marks are within a pixel of the ticks. The high-dose EPZ mark is between $10^{-5}$ and $10^{-4}$ M, approximately $50\,\mu\mathrm M$. The paclitaxel endpoint is the $10^{-5}$ M tick. These anchors come from different experiments and have different follow-up.

| Drug | KP1-R6 | Deletion 1 | Deletion 2 |
|---|---:|---:|---:|
| Paclitaxel, 10 nM, day 4 | 0.43 | 0.70 | 0.88 |
| EPZ015666, 10 µM, day 5 | 0.74 | 0.43 | 0.46 |

These are approximate vehicle-normalized viability signals. The paper's Methods specify RealTime-Glo by default for the murine curves, with 1,000 cells seeded for paclitaxel and 150 for EPZ015666. Resazurin was used in the five-day multi-agent screen and Fig. 3C. The two deletion clones share one selected parent. The authors' statistical comparison uses area under the curves, so its reported probabilities cannot be assigned to these single doses.

## A growth restriction with no fitted parameters

Let $B_{gd}=-\log V_{gd}$ for normalized signal $0<V<1$. If control growth yields $n_g$ division opportunities per day and the only genotype-dependent drug effect is the number of such opportunities, then

$$
B_{gd}=n_g t_d h_d,
\qquad
K=\frac{B_{R,P}/B_{D,P}}{B_{R,E}/B_{D,E}}=1 .
$$

Here $R$ denotes intact R6 and $D$ one deletion derivative. $P$ denotes paclitaxel and $E$ denotes EPZ015666. Each schedule and drug may have its own common effect per division $h_d$. If the opportunity ratio can vary with plating or observation window, $K$ equals the **required change** in that ratio between the two assays. There is no requirement that $K$ equal one for arbitrary growth models.

For a symmetric reading allowance $e$, the smallest $K$ occurs by raising $V_{R,P}$ and $V_{D,E}$ by $e$ and lowering $V_{D,P}$ and $V_{R,E}$ by $e$. This follows from monotonicity of the negative logarithm. A second calculation replaces the allowances with approximate half-spans of visible error bars. That exercise is descriptive. SD bars provide no joint confidence region. The [complete results](../../results/cx006/growth_limits.tsv) retain the separate tick calibrations.

| Reading scenario | Minimum $K$, deletion 1 | Minimum $K$, deletion 2 |
|---|---:|---:|
| Central reading | 6.89 | 17.09 |
| ±0.05 | 3.50 | 7.16 |
| ±0.10 | 1.84 | 3.32 |
| Visible half-spans | 3.25 | 7.91 |

The large central ratio for clone 2 is particularly sensitive to a signal close to one. The sign test is more stable. With ±0.10, both derivatives retain a higher signal on paclitaxel and a lower signal on EPZ than R6. Even if each drug has its own nonlinear but nondecreasing relationship between division opportunity and inhibition, an **unchanged ordering** of opportunities cannot yield these opposite signs. If a positive factor $f_{gd}$ perturbs the burden model, with $1/m\le f_{gd}\le m$, then $K\le m^4$. At ±0.10 the necessary $m$ values are at least 1.16 and 1.35. Modest combined departures across multiple terms can matter.

The original Fig. 2G compared parental KP1 with R6. It supplies no matched untreated growth rates for the deletion derivatives. Different inocula, drug-specific changes in cell-cycle progression, metabolic signal per cell, confluence, selection and time-dependent death can break the restriction. Proliferation-only explanations with sufficiently different opportunity ratios across assays survive.

**Endpoint check.** At the highest plotted paclitaxel dose the [approximate readings](../../results/cx006/mouse_endpoints.tsv) are 0.40 for KP1, 0.14 for R6, and 0.18 and 0.24 for its two derivatives. The parent–derivative gaps exceed a ±0.05 reading allowance per mean. At ±0.10 only the first gap remains, by 0.02. This weakens literal equality to the parental curve at every dose. It cannot resolve a true high-dose asymptote, and the published finding about sensitivity across doses remains distinct.

## The pulse schedule

[Fig. 5C](https://pmc.ncbi.nlm.nih.gov/articles/PMC8403834/#fig05) counts cells after four days of pretreatment, two days of treatment and four days of drug-free recovery. Read the matched ratio

$$
R=\frac{N_{E\to E+P}/N_{E\to E}}{N_{0\to P}/N_{0\to0}}.
$$

The descriptive center is 0.41. The combination bar is about **one pixel** above zero on an axis spanning 40,000 cells. Allowing two pixels of error on each height gives $[0,1.65]$, including no interaction. The condition $E\to P$ has no $E\to0$ denominator. The sequential effect alone is therefore unavailable. The [recovery calculation](../../results/cx006/recovery.tsv) cannot separate damage during exposure from regrowth after drug removal. It is independent of the mathematical argument about the three-day heatmap, with no claim of independent biological replication.

## How much of resistance could a mitotic delay explain?

This **exploratory feasibility calculation** uses the five-day EPZ015666 comparison alone. It asks for the size of the biological change a timing explanation would require. There is no fitted cell-fate curve.

Write $L=\log(V_R/V_D)$ at a common dose and horizon $t=7200$ min. Let $G$ denote the actual between-line log difference in viable descendant expansion during EPZ exposure. If the vehicle growth factors are $W_R,W_D$ and $g$ is the ratio between lines of drug-to-vehicle signal per viable cell, then

$$
L=G-\log(W_R/W_D)+\log g.
$$

Initially assume $W_R=W_D$ and $g=1$. Suppose the treated R6 population is asynchronous, growing exponentially by binary division in $n$ effective generations of duration $T=t/n$. An added time $d$ per cycle in the deletion derivative gives

$$
G_{\rm delay}=n\log(2)\frac{d}{T+d},
\qquad d_{\rm needed}=T\frac{L}{n\log(2)-L}.
$$

If the only additional difference is a uniform fractional loss $q$ of productive daughter yield per division in the derivative, its expected multiplication per generation is $2(1-q)$. With an upper bound $d$ on the added time,

$$
q\ge\left[1-\exp\left(\frac{n\log(2)d-L(T+d)}{t}\right)\right]_+ .
$$

This yield is a model quantity. It can reflect loss of proliferative competence or nonproductive divisions. It cannot be read as a measured death rate or a chromosome-error probability. A fixed extra delay only once, an arresting subpopulation or changing cell state would require a different growth equation.

### A scale from the same resistant line

[Mueller Fig. 2G](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4b54/8403834/3f2980be2e48/pnas.2024055118fig02.jpg) plots reciprocal normalized CellTrace Violet intensity, three replicates per condition. In the day-five KP1-R6 panel zero and 400 are at rows 598 and 528. The treated and vehicle points near column 706 are around rows 524 and 513, giving roughly 420 and 490. With stable dye, unbiased sampling, symmetric partition, negligible loss and no measurement floor, the treated scale would correspond to $\log_2(423)\simeq8.72$ divisions. A reciprocal population-mean fluorescence is a proxy. The graph supplies neither the matched deletion control nor the actual division histories on the viability plates. The [calculation](../../src/cx006_budget.py) varies $n$ over 6, 8, 9, 10 and 12 in addition to this proxy.

Compare to the pooled **6.90 min** extra time to anaphase after MATCAP RNAi in control U2OS cells in [Girão et al.](https://doi.org/10.1038/s41467-024-54155-8). This is a different perturbation in a different cell line. It sets an empirical scale only. Depleting MATCAP and losing STMN2 in the presence of excess MATCAP could have very different consequences. A delay to anaphase may not extend the whole cycle by the same amount.

| At 8.72 divisions | Deletion 1 | Deletion 2 |
|---|---:|---:|
| Observed log signal contrast | 0.557 | 0.471 |
| Extra time needed per cycle | 84 min | 70 min |
| Time needed with ±0.05 adverse reading per signal | 55 min | 43 min |
| Time needed with ±0.10 adverse reading per signal | 28 min | 18 min |
| Productive yield loss needed at 6.90 min, central | 5.7% | 4.7% |
| Same yield loss, ±0.10 | 1.7% | 0.9% |

A **pure delay** of 6.90 minutes requires about 29.4 and 27.0 effective divisions within five days at the central readings. Even at 12 divisions with ±0.10 reading allowances, the required delays are 14.8 and 9.5 minutes. An effect expressed through loss of productive daughters can be much smaller per generation. Conversely, an unmeasured $gW_D/W_R$ of 1.66 or 1.52 at the central readings would close the entire gap above the benchmark delay. At ±0.10 these factors fall to 1.16 and 1.08. This is why simultaneous division, vehicle, outgrowth and error measurements are discriminating.

[All bounds](../../results/cx006/cycle_limits.tsv) · [Time versus yield](../../results/cx006/cycle_sensitivity.tsv)

### Variable cycle times

The constant-cycle result has a distributional extension. In a stable, age-dependent branching process let $C$ denote a positive reference cycle duration and $D\ge0$ an added delay, possibly correlated with $C$. Let the balanced growth rates be $r$ and $r'=r-G/t>0$. Assume the same cycle law apart from $D$, independent renewal at each generation and a constant relative yield factor $1-q$. The Euler–Lotka equations are

$$
2E[e^{-rC}]=1,\qquad 2(1-q)E[e^{-r'(C+D)}]=1.
$$

Define $E_*[Z]=2E[e^{-rC}Z]$. This weighting favors earlier reproduction. By Jensen's inequality,

$$
-\log(1-q)=\log E_*[e^{(G/t)C-r'D}]
\ge (G/t) E_*[C]-r'E_*[D].
$$

For pure delay this requires $E_*[D]\ge G E_*[C]/(rt-G)$. For constant $C=T,D=d$ equality recovers the first result. Under heterogeneity the relevant mean is tilted, and replacing it by $t/n$ need not be conservative. For example, at a fixed $r$, let $C$ have support near zero and very far above $1/r$ with weights chosen to satisfy the first equation. Then $E_*[C]$ can approach zero. Finite follow-up, nonstationary drug response and altered entry into division further limit numerical transport. Divisions and losses during the actual observation window resolve more than an endpoint ATP signal alone.
