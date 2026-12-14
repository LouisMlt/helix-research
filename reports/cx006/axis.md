# Can both drugs act through one ordered injury process?

[Mouse readings](../../results/cx006/mouse_readings.tsv) · [Feasibility calculation](../../src/cx006_axis.py) · [Orderings](../../results/cx006/axis_orders.tsv) · [Reversal predictions](../../results/cx006/axis_reversal.tsv)

This exploratory test was developed **after** the anchor readings were known. The [analysis plan](https://github.com/LouisMlt/helix-research/commit/58d88b5070b38ff1c2e00787594f4482d8f6ae2d) preceded enumeration. The most informative constraint comes from the second deletion derivative of KP1-R6 in [Mueller et al., Fig. 4E,F](https://doi.org/10.1073/pnas.2024055118). The two drawings of R6 define a single interval from their minimum to their maximum, enlarged on both ends by the stated allowance. The allowances are absolute changes on the normalized signal scale. They have no sampling coverage.

## A permissive common mechanism

Let $V_{gd}$ denote vehicle-normalized viability signal for clone $g$ at condition $d$ and let $t_d$ be the observation time in days. Consider a latent injury level $x_d$ and

$$
b_{gd}=-\log V_{gd}/t_d=c_d+f_g(x_d),
\qquad c_d\ge0,\quad f_g(0)=0,\quad f_g\ \text{nondecreasing on }[0,\infty).
$$

For example, increasing activity on the microtubule lattice could induce a progressively more harmful output. A clone's response can reflect its own modification kinetics, buffering, tolerance or saturation. The functions may cross. A change of clone ordering **alone** does not falsify this class. Each condition gets its own unrestricted common inhibitory burden $c_d$. No drug concentrations are matched and no saturation form, threshold, common slope or proportional sensitivity is imposed. The same test applies to a monotone loss of free tubulin. A failure is evidence against this reduction for either pathway.

This is a restriction on *relative signal*, with an additive cost per day. There must be a common ordering of latent exposure between conditions across clones. Genotype-specific pharmacology, unequal time dependence, a shift to the opposite side of the vehicle state, a U-shaped response, differential changes in vehicle growth, spatial redistribution or a separate effect on recruitment can invalidate it. It is not a general restriction on the existence of a single biochemical mediator.

## An exact test with two conditions

Write $i\preceq j$ for $x_i\le x_j$ and $m_i=\min_g b_{gi}$. Since $0\le c_i\le m_i$,

$$
b_{gi}-m_i\le f_g(x_i)\le f_g(x_j)\le b_{gj}
\quad\text{for every }g.
$$

Conversely, if the outside inequality holds for all clones, set $c_i=m_i,\ c_j=0$ and use the residuals as the two ordered values of $f_g$. Piecewise linear interpolation from zero suffices. Thus the restriction is sharp. For intervals $[L_{gi},U_{gi}]$, use the low end at $i$ and high end at $j$, with $c_i=\min_g U_{gi}$ and residuals clipped below at zero. The test becomes $L_{gi}-\min_h U_{hi}\le U_{gj}$ for every clone.

The **deletion 2** signals alone, together with R6, constrain both orders. Define $E$ as the 10 µM EPZ015666 anchor at day five and $P$ as 10 nM paclitaxel at day four. The [interval calculation](../../results/cx006/axis_limits.tsv) gives the following costs per day. Each row gives the most favorable comparison for that proposed order.

| Lower to higher injury | Allowance | Required minimum from lower injury | Available maximum at higher injury | Shortfall |
|---|---:|---:|---:|---:|
| $E\preceq P$, deletion 2 | 0 | 0.0942 | 0.0317 | +0.0625 |
| $P\preceq E$, R6 | 0 | 0.1801 | 0.0606 | +0.1196 |
| $E\preceq P$, deletion 2 | 0.05 | 0.0596 | 0.0463 | +0.0133 |
| $P\preceq E$, R6 | 0.05 | 0.1379 | 0.0746 | +0.0634 |
| $E\preceq P$, deletion 2 | 0.10 | 0.0259 | 0.0618 | −0.0359 |
| $P\preceq E$, R6 | 0.10 | 0.0976 | 0.0896 | +0.0079 |

The clone contrast under EPZ exceeds the **entire** paclitaxel burden of deletion 2. Reversing the proposed order fails because the clone contrast under paclitaxel exceeds the entire EPZ burden of R6. Both contradictions survive ±0.05. At ±0.10 only the second survives. In contrast, deletion 1 alone admits $E\preceq P$ from ±0.0198.

**Change of time scale.** Allow a drug-specific positive multiplier $w_d$ on $f_g$ to represent a different fraction of time active, or different coupling to the endpoint. The restriction becomes $w_j/w_i\le U_{gj}/(L_{gi}-\min_h U_{hi})$ for each positive denominator. At the central readings, the two anchors require $w_P/w_E\le0.3364$ or $w_P/w_E\ge2.97$ (rounded outward). At ±0.05, the corresponding approximate thresholds are 0.7765 and 1.850. An unknown multiplier can therefore reopen a shared explanation. This is a minimum required asymmetry on this model scale, with no measured intracellular multiplier.

## More doses and alternative endpoints

For an ordering of any number of conditions, choose common costs backwards, starting with the last equal to zero. At each earlier condition take

$$
c_i=\max\left(0,\max_{j>i,g}\{L_{gi}-U_{gj}+c_j\}\right).
$$

These inequalities are necessary because the residuals must increase. By backward induction each choice is componentwise minimal, so a cost above $\min_g U_{gi}$ proves infeasibility. Otherwise $f_g(x_i)=\max(0,\max_{k\le i}(L_{gk}-c_k))$ satisfies every interval. This proves sufficiency too. We bisect the common reading allowance for 40 steps and enumerate all orders. We also flag those preserving the within-drug dose order. No individual trajectory is inferred.

| Two anchors, R6 and both derivatives | Minimum allowance, $E\preceq P$ | Minimum allowance, $P\preceq E$ |
|---|---:|---:|
| $-\log(V)/t$ | 0.0636 | 0.1072 |
| $-\log(V)$ | 0.0745 | 0.0878 |
| $1-V$ | 0.0528 | 0.0637 |

Both high-dose endpoints can be added without raising the minimum in any of the three rows, taking the better ordering. On the per-day scale, among the six dose-preserving orders, **only** $E\preceq E_{\rm end}\preceq P\preceq P_{\rm end}$ works at ±0.10. A [synthetic witness](../../results/cx006/synthetic_axis_witness.tsv) even works at ±0.065 with the same common cost at both sampled doses of each drug. It establishes feasibility of this abstract class. Its offsets do not estimate biological contributions. The 0.0528 threshold for linear inhibition is particularly close to 0.05. The marker overlap, sampling variability and lack of run-level means preclude population-level exclusion.

## A prediction even if the monotonicity assumption is relaxed

Suppose only that both drug titrations move continuously from the same vehicle state along the same side of one axis. Their clone-specific response functions are shared and the common drug cost still cancels between clones. Even a nonmonotone $f_g$ must give the **same vector of clone differences at the same state**. If $x_P>x_E$, some paclitaxel concentration below 10 nM must reach $x_E$. At that one concentration $p^\star$ both deletion contrasts must satisfy

$$
\frac{V_R(p^\star)}{V_{D_k}(p^\star)}
=\left(\frac{V_R(E)}{V_{D_k}(E)}\right)^{4/5},\quad k=1,2.
$$

The predicted lower bounds are 1.56 and 1.46 at the central readings (rounded), 1.35 and 1.27 with ±0.05, and 1.17 and 1.11 with ±0.10. The direction is opposite to the one at 10 nM. If $x_E>x_P$, an intermediate EPZ dose below 10 µM must instead give $V_{D_k}/V_R$ at least about 1.85 and 2.46 at the central readings, or 1.47 and 1.99 with ±0.05. These are mutually alternative predictions. The monotone per-day model only admits the former ordering at ±0.10. If $w_P/w_E$ differs from one, the exponent in the first equation acquires that factor. The opposite titration uses its reciprocal.

The plotted points do not resolve a narrow intermediate reversal. A fitted monotone curve can obscure it. A common-dose reversal of **both** contrasts would be a necessary signature of the continuous shared-state model, subject to time and vehicle assumptions. Absence of both possible crossings across adequately resolved trajectories would challenge even a nonmonotone shared response. Simple drug-specific explanations do not require a crossing. Neither finding alone establishes a role for MATCAP.
