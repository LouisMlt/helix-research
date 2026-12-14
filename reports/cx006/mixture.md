# Can complementary sensitivities explain the EPZ015666–paclitaxel heatmap?

[Exploratory protocol](mixture-protocol.md) · [Display measurements](../../results/cx006/bliss_cells.tsv) · [Bounds](../../results/cx006/bliss_limits.tsv) · [Code](../../src/cx006_mixture.py)

## What is actually measured

[Mueller et al., Fig. 5D and Methods, Synergy Experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC8403834/#fig05) report a simultaneous three-day combination assay using CellTiter-Glo and a vehicle reference. Their fractional excess over Bliss is $s=xy-z$ where $x,y,z$ denote relative signals under EPZ015666 alone, paclitaxel alone and both. The displayed score is $100s$. The article discusses KP1 and also mentions R6 in the Methods. Only one representative matrix is plotted. It cannot provide an R6 versus KP1 contrast, an STMN2 deletion contrast, or independent replication at each dose.

The 14 by 14 grid was read from the [published JPEG](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4b54/8403834/cb80c0cd96e2/pnas.2024055118fig05.jpg). Grid edges span columns 487–690 and rows 261–464 in zero-based pixels. The colored key has dark ticks at rows 284, 319, 354 and 389 corresponding to 40, 30, 20 and 10. Their linear extrapolation places zero at row 424, slightly below the visible strip. We also anchored zero at the bottom edge (420). Match median RGB within each central seven-pixel square to the nearest key color. Treat gray as censored above at zero. Repeat with sizes 5, 7 and 9, center and four one-pixel offsets, mean and median, Euclidean RGB, absolute RGB or green-channel distance, and four calibrations (360 readings per cell). This quantifies display sensitivity only.

The largest reading is approximately **43 points** at the printed $25\,\mu\mathrm M$ EPZ015666 and $0.024\,\mu\mathrm M$ paclitaxel, close to the key maximum. The match touches the sampled strip boundary. Of 74 colored cells, 11 exceed 25 at the central reading and 5 still exceed 25 taking each cell's minimum across variants less 5 points. There is no information about run-to-run variance at the maximum. Use **35 points** for a conservative stress scenario, capping at the highest numbered tick of 40 and subtracting 5 more. This is a sensitivity scenario, without probabilistic coverage.

## I. Arbitrarily many fixed subpopulations

Let the untreated contribution of each latent state to total signal define its weight. Viable biomass is one possible additive readout. Let $a,b\in[0,1]$ be its single-drug outputs relative to its own untreated output and $c\ge0$ its joint output. This admits arbitrary differences in baseline proliferation, prevalence and single-drug sensitivity. With common starting composition, additive readout, and no interactions across states, $x=E[a],y=E[b],z=E[c]$. Conditional Bliss independence sets $c=ab$. Even allowing $c\ge ab$,

$$
s\le -\operatorname{Cov}(a,b)\le
\frac{\operatorname{range}(a)\operatorname{range}(b)}4\le\frac14.
$$

The second inequality follows by Cauchy–Schwarz and the variance bound for bounded variables. Equality is possible with equally weighted states having perfectly complementary responses $(1,0)$ and $(0,1)$. The same ceiling holds for any explanation satisfying $c\ge a+b-1$, including a fixed set of cells killed by either single drug and no additional joint loss. The covariance bound only needs $c\ge ab$.

**A quantitative shortfall.** For $s>1/4$ and single-drug outputs bounded by one,

$$
E[ab-c]\ge x+y-1-z\ge 2\sqrt{s+z}-1-z\ge 2\sqrt s-1.
$$

Here $(1-a)(1-b)\ge0$ and $0\le s+z=xy\le1$, so the middle expression is nondecreasing in $z$. Even $x+y-1-z$ is bounded below. Thus some output lies beyond what can be lost by simply combining the two pre-existing susceptible sets. For sharpness give weight $2\sqrt s-1$ to $(a,b,c)=(1,1,0)$ and weight $1-\sqrt s$ each to $(1,0,0)$ and $(0,1,0)$. At 35 points the minimum is 0.183 of the vehicle signal. This is a conditional bound on aggregate departures from a model of relative output. It does not measure a fraction of dead cells.

**How the conclusion can fail.** Exact conditional product action requires the product of single-drug response ranges to be at least $4s$. If both lie in $[0,U]$ this requires $U\ge2\sqrt s$, about 1.18 at 35 points. Subpopulations growing above their vehicle controls, density-dependent competition or a change in signal per cell can matter even if both population means are below one.

Suppose the *true* relative outputs are in $[0,1]$ but a common increasing concave assay function $f$ with $f(0)=0,f(1)=1$ is applied to aggregate output. Under the static null, $x+y\le1+z$. Consequently

$$
f(x)f(y)-f(z)\le f((1+z)/2)^2-f(z)\le f(1/2)^2.
$$

The first step uses the arithmetic–geometric mean inequality and concavity. The last expression before the bound decreases with $z$ because $f((1+z)/2)f'((1+z)/2)\le f'(z)$ almost everywhere. Complementary states attain the bound. At 35 points a half-input signal of at least 0.592 could explain the score. For $f(v)=v(1+k)/(1+kv)$ this needs $k\ge(2\sqrt s-1)/(1-\sqrt s)$, about 0.449. This is a falsifiable alternative, with no measured assay calibration in the matrix.

As another check, let each **normalized arm** have additive error at most $e\le1/3$, with true and observed readings in $[0,1]$. The largest possible apparent score is

$$
\max_{0\le z\le 1}\left[\min\{1,(1+z)/2+e\}^2-(z-e)_+\right]
=\left(\frac{1+3e}{2}\right)^2 .
$$

The maximum occurs at $z=e$ since the first term has slope at most one. A mixture with mass $e$ on $(1,1,1)$ and the rest equally split between complementary states attains it with aligned errors. At 35 points at least 0.061 error in one arm is required. This is distinct from image error. Unknown assay errors and choice of a representative experiment prevent population-level rejection.

## II. A two-state switch fails a different test

Consider any two fixed paclitaxel response profiles $b_0(p),b_1(p)$. EPZ015666 dose $u$ can freely change their weights through selection **or induction**. Let $w$ be the untreated fraction of output in state 1, $w_u$ the fraction under EPZ alone and $x_u$ the total relative output under EPZ. If the paclitaxel response conditional on the resulting state is independent of EPZ and its timing, then

$$
s(u,p)=x_u(w-w_u)[b_1(p)-b_0(p)] .
$$

Thus every two-by-two determinant must vanish, even allowing outputs above one and nonmonotone response curves. This statement concerns the displayed signal scale. With $K$ invariant profiles the differences of weights sum to zero and the rank is at most $K-1$. A continuous change in transition time can give multiple effective profiles even with just two named cell states.

An exploratory scan over rectangles in the published matrix yields a [witness](../../results/cx006/bliss_rank.tsv) away from the peak. With rows $p=(0.012,0.006)$ and columns $u=(12.5,0.049)$ in the printed micromolar units, the displayed scores are approximately

$$
\begin{pmatrix}31.4&2.3\\11.4&22.6\end{pmatrix}.
$$

The stronger of the two paclitaxel responses **reverses order in excess-over-Bliss score** between the EPZ columns. This is a contrast of combination residuals, not an ordering of absolute viability. At a further ±5 points beyond all color variants, the diagonal product is at least $(31.17-5)(22.05-5)$ and the other product is at most $(3.75+5)(11.52+5)$. The lower left entry stays positive. The gap cannot close with that display tolerance. A separate witness includes a censored gray corner. For intervals with diagonal lower bounds $a,d$ and off-diagonal upper bounds $b,c$, compare $(a-e)(d-e)$ with $(b+e)(c+e)$ while the diagonal and at least one off-diagonal entry stay positive. Their difference is linear in $e$. The code searches all orientations and reports the largest certified margin under this check.

These are two restrictions on a representation of one reported matrix. They challenge a simple selection-only story and an invariant two-profile switch. Time-dependent induction, more profiles, direct changes in drug action, nonspecific stress, readout distortion and sampling error remain live alternatives. No identification of MATCAP, STMN2 or a clinical exposure follows.
