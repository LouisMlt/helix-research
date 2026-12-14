# Synchronized entry or turnover of a pre-existing pool?

Exploratory extension after the control results. A model suggested by the rapid early loss and high plateau has a stationary fraction $p$ and a labile cohort entering a new removal pathway at stimulus addition. Each of $n$ irreversible transitions has rate $k$ per hour. This could represent release followed by disposal at $n=2$. It could also represent drug entry followed by clearance. Transitions are effective, with no particular enzyme assigned. The protected fraction can be a fixed floor over this experiment.

$$
S(t)=1-(1-p)G_n(kt),\qquad G_n(x)=1-e^{-x}\sum_{i=0}^{n-1}x^i/i!.
$$

The first state begins with fraction $1-p$, passes mass at $k$ to the next and the final state loses it at $k$. All live states are equally visible. There are two continuous parameters per independent curve. A deliberately stronger comparison forces one rate across systems and allows a distinct $p$ per arm. PTX in U2OS and induced neurons and the 4D mutant were grouped after seeing the plots because they were associated with weaker tubulin protection. 4D has no PTX and has no obvious reason for synchronized entry. All U2OS Fig. 3A arms and six controls provide negative checks. No independent validation of this grouping.

## Exact elimination

For reading $y_j$ at $t_j$ and absolute allowance $e_j$, intersect $[1-y_j-e_j,1-y_j+e_j]$ with $[0,1]$ to obtain $[l_j,u_j]$. At a fixed $k$ the labile fraction $1-p$ must lie in

$$
\left[\max_j \frac{l_j}{G_n(kt_j)},\ \min\left(1,\min_j\frac{u_j}{G_n(kt_j)}\right)\right].
$$

For $s<t$ the ratio $G_n(kt)/G_n(ks)$ decreases from $(t/s)^n$ to one. Write it as $(t/s)^n$ times the average of $e^{-(t/s-1)z}$ under the gamma density truncated to $0<z<ks$. Extending the truncation adds only smaller values. Thus each pair of lower and upper constraints gives a rate interval by scalar inversion. Intersect across pairs and arms and require $G_n(kt_j)\ge l_j$. This eliminates all floors. At any earlier time $0<t<1$, both extremal losses increase with rate by the same ratio property. The largest feasible rate gives the smallest remaining signal and the smallest rate gives the largest. [Code](../../src/cx007_stages.py) brackets roots and bisects the common reading allowance.

For the two PTX arms together the minimum absolute allowances for $n=1,2,3,4$ are 0.0189, 0.0091, 0.0164 and 0.0211. Adding 4D gives 0.0250, 0.0125, 0.0164 and 0.0211. Only two stages fit the approximate SD boxes of all three at a common rate. Using all three Fig. 3A conditions instead, one stage beats two (0.0383 vs 0.0520). Even the best common clock over six controls needs 0.0769. These discrepancies assess compatibility only. They are sensitive to marker uncertainty, selection and the common-rate assumption.

## New early-time prediction without any shared rate

Fit each arm independently, permitting each reading to move by 0.05. Every member of the stationary [loss families](loss.md) satisfies $S(t)\le (m+0.05)^t$ for $0<t<1$. This upper bound uses only the first hour. At **ten minutes** the separate two-stage profiles and these conservative ceilings give

| Panel | Ceiling | Synchronized two-stage range | Minimum separation |
|---|---:|---:|---:|
| U2OS PTX | 0.8925 | 0.9349–0.9638 | 0.0425 |
| Neuronal PTX | 0.8554 | 0.9205–0.9527 | 0.0651 |
| U2OS 4D | 0.9185 | 0.9421–0.9717 | 0.0236 |

Across 1–59 whole minutes the worst separation across the three is largest at minute 7 (0.0265). Ten minutes is a round comparison with a larger neuronal margin. For the latter, extra absolute uncertainty below 0.0325 would leave the two predicted regions disjoint even if both are widened by that amount. This precision has not been demonstrated. Independent matched time zero, assay linearity, onset of CHX action and a simultaneously measured CHX-only control matter. A high ratio supports delayed onset, which could be technical. A low ratio challenges synchronized entry. The early observations are unmeasured.

## Two challenges to a physical interpretation

* Replace the first rate by $rk$ and allow fraction $z$ of labile molecules to start in the last state. Their survival averaged over the two states is $e^{-x}[1+(1-z)(1-e^{-(r-1)x})/(r-1)]$, $x=kt$, with continuous limit at one. On 24,001 logarithmically spaced second rates from 0.05 to 40 per hour, profiling the floor, the gap persists at $z=0$ for the tested ratios 0.25, 0.5, 1, 2 and 4. At 10 the conservative separation is lost. At $r=1,z=0.25$ the neuronal margin is only 0.0133 and the other margins vanish. A negative margin against a conservative ceiling does not prove equivalence.
* Translation arrest alone cannot reset the age of existing molecules. With a constant pre-chase input and unchanged independent lifetimes $T$ of finite mean, the surviving fraction among pre-existing molecules is $\int_t^\infty P(T>a)\,da/E[T]$, by integrating over birth times. Its derivative is nondecreasing. This implies $2m-1\le v$ and $3v\le 2m+w$ even for non-exponential lifetimes. Central CHX-only 1G and 1I violate the first by 0.148 and 0.116, requiring allowances of at least 0.049 and 0.039. Induction and differentiation need not be stationary. In a steady two-step equal-rate chain half the labile pool is already in the second state. This $z=0.5$ case loses separation everywhere. A synchronized result would therefore demand a trigger, a nonstationary cohort or an assay explanation.

[Common rate sets](../../results/cx007/stages.tsv) · [half-hour envelopes](../../results/cx007/stage_predictions.tsv) · [independent early profiles](../../results/cx007/early_design.tsv) · [timing](../../results/cx007/design_summary.tsv) · [unequal rates](../../results/cx007/stage_stress.tsv) · [stationary renewal](../../results/cx007/renewal.tsv)
