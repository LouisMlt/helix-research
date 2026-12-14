# Can geometry alone account for the increment?

Post-score calculation on observed summaries. The question concerns the strongest composition-only rival at a specified resolution. An early multipolar spindle can give two daughters or more, and some daughters may never be scored. A change in the frequency of multipolar **mothers** is therefore not a change of the same size in the fraction of **daughters** at risk.

## A sharp upper envelope

Let $p_i,q_i>0$ denote the fractions of dividing mothers in history $i$ before and after adding inhibitor. Allow **any** strictly positive class yield $g_i$ of scored daughters, shared between treatments. The normalized daughter weights are $P_i\propto p_i g_i$ and $Q_i\propto q_i g_i$. Within each class let $a_i,b_i\in[0,1]$ be the recorded death probabilities, $d_0=P\cdot a$, $d_1=Q\cdot b$. Define

$$L=\frac{\max_i q_i/p_i}{\min_i q_i/p_i},\qquad R_L(x)=\frac{Lx}{1+(L-1)x}.$$

For any $0\le z_i\le1$, the odds of $Q\cdot z$ are the ratio of two weighted sums with factors $q_i/p_i$. Bound the numerator by the largest factor times $P\cdot z$ and the denominator by the smallest times $1-P\cdot z$. Thus $Q\cdot z\le R_L(P\cdot z)$. Under invariant risk, **$d_1\le R_L(d_0)$**. This handles unfavorable as well as favorable spindle classes and includes arbitrary stable differences in ascertainment. If yield ratios change between arms, the required spread of $g_{1i}/g_{0i}$ is at least the observed death odds ratio divided by $L$ (or one if larger). A class disappearing or first appearing can defeat the bound.

Suppose now that $b_i\le a_i+\delta$ for every class. Set $s=1-\delta$, $z_i=\min(1,a_i/s)$. Then $b_i\le\delta+s z_i$, hence

$$d_1\le 1-s+sR_L(\min(1,d_0/s)).$$

For $s\ge d_0$, rearrangement gives $s^2-(d_0+1-d_1)s-(1-d_1)(L-1)d_0\le0$. Consequently the smallest possible upper bound on the positive risk increase is

$$\delta_*=\left[1-\frac{u+\sqrt{u^2+4(1-d_1)(L-1)d_0}}{2}\right]_+,\qquad u=d_0+1-d_1.$$

The upper envelope is sharp. Put baseline weight $d_0/s$ on the largest ratio, the rest on the smallest, with $a$ equal to $s$ and zero respectively. Increase both by $\delta$. Any such weights can be realized by class yields, with unused classes approaching zero weight in a limit. For $s<d_0$ the upper bound is one. If $d_1$ is below the invariant upper bound, a zero lower bound does not establish invariance. The formulas limit a within-class change in **observed** risk, including compositional changes inside a class, ascertainment and follow-up. They do not identify a causal effect on a particular mother.

## Confrontation with data

[Arm means](../../results/cx008/geometry_limits.tsv) treat the published averages as single effective compositions. For Cal51 with eribulin, early multipolarity is 60.00% vs 60.33%. The implied ceiling is 17.53% from a 17.33% death baseline. Observed combination death is 48.33%. To retain unchanged class risks would require at least a 4.40-fold spread in relative yield changes. Under stable yields at least one class must change by 30.82 percentage points. The partition at two misalignments remains feasible on all four mean pairs, as does any misalignment with free stable yields. Neither feasibility proves a cause.

Averaging percentages can distort a ratio. [Enumerate every matching](../../results/cx008/geometry_matching.tsv) of the four marginal lists in each experiment series. Fix one list and permute the other three independently, $(n!)^3$ assignments. Within each putative pair let the reference risks and yields vary freely across pairs, with yields stable **inside** a pair. Give zero lower bound for absent classes. Minimize the mean and maximum of the pairwise $\delta_*$ separately. Even the most favorable pairing requires mean maximal increases of 9.75, 18.28 and 7.94 pp for Cal51 with vinorelbine, eribulin and paclitaxel. The analogous MDA-MB-231 lower bound vanishes. No assignment is presumed correct. This sensitivity conditions on the reported percentages, treats groups as pairable and allows no sampling noise. It is not a confidence bound.

For Zhou Cal51 vinorelbine, [four histories](../../results/cx008/geometry_weights.tsv) from 6D give 18.12% at most with arbitrary stable weights on the mean composition vs 25.40% observed. With fixed daughter yields $(2,2,2,3)$, normalize within movies then average. Maximize $Q\cdot a$ subject to $P\cdot a=d_0$ by filling classes in descending $Q_i/P_i$ until the risk budget is exhausted. An exchange from smaller to larger ratio cannot decrease the objective. Direct linear programming agrees on 14.72%. The last-class weights 2–5 are sensitivity scenarios.

Zhou 6G gives a direct [stratified comparison](../../results/cx008/focused.tsv). In the early-focusing class alone, recorded vinorelbine daughter death increases from 10.83% to 49.40%. Even the lowest combination percentage exceeds the highest single-agent percentage by 29.0 pp. The corresponding paclitaxel gap is at least 8.3 pp. These are associated subgroups of a post-treatment variable. Mixing the 6D weights with 6G arm means assumes compatible sampling, so the resulting contributions are illustrative. This check is neither new validation nor proof that focusing caused resistance.

[Implementation](../../src/cx008_bounds.py) · [Inputs](../../results/cx008/cancer_inputs.tsv) · [Original protocol](protocol.md)
