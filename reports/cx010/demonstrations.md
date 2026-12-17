# What can one count, two counts or two hidden states explain?

Throughout, the count is of fluorescent nuclear objects. A release reading is not a census of live founders. An equality involving a viable cell count becomes a biological claim only under additional observation assumptions.

## 1. Two denominators

For starting count $S$, release count $N$ and output $Y$ on the same final plate,

$$
\frac{Y}{S}=\frac{N}{S}\frac{Y}{N}.
$$

With additive offset one, the identity holds if each count is replaced by count plus one. We predict log ratios using that offset. No observed test endpoint required clipping. Adding the known log release yield to both forecast and observation leaves absolute log error unchanged. In a pooled assay, first sum counts across the six wells and **then** take ratios, without offset. This weights high-yield wells differently from averaging logs. A calibrated viable fraction $v_h$ and per-viable-cell output $k_h$ would give $Y_h/N_h=v_h k_h$ only if the endpoint measured the corresponding reproductive output. Under that premise the raw 3/2 to 4/2 ratio 3.668 implies $k_3/k_4=3.668\,v_4/v_3$. A viability-only account with common $k$ needs $v_4\le 0.273$ even for $v_3=1$. At independent ±0.10 log₂ reading error, the ratio can shrink by $2^{0.4}$ to 2.78, weakening the upper limit to 0.360. This is a measurement target conditional on the assay bridge. Persistent nondividing nuclei can invalidate that bridge.

## 2. A joint linear restriction

Assume common nonnegative productivity $k_i$ per component and equal follow-up. For positive reference yield,

$$
Y_A/Y_B=\sum_{i:n_{Bi}>0}\frac{n_{Bi}k_i}{Y_B}\frac{n_{Ai}}{n_{Bi}}+
\frac{\sum_{i:n_{Bi}=0} n_{Ai}k_i}{Y_B}.
$$

Shared support makes this a weighted mean. A component absent only in B can defeat a finite upper bound. With zero reference yield, use equations, not ratios. A zero output forces every coefficient with positive input on that row to vanish. A positive output with no remaining input is impossible under multiplicative perturbations. Zeros that mean below detection need additive intervals.

Let $q=2^\epsilon$. Give every nonzero state amount and output its own interval $[x/q,qx]$. For fixed $k\ge0$, possible linear sums fill $[Nk/q,qNk]$ componentwise. Intersecting with the output intervals is equivalent to

$$
q^{-2}Y\le Nk\le q^2Y.
$$

This equivalence uses independent row errors. Shared controls and conservation constraints could tighten it. With one positive component, feasibility first occurs at one quarter the range of the log₂ fold changes. For multiple components bisect in $\epsilon$ and solve each nonnegative linear feasibility problem with HiGHS. Pairwise fits do not imply a joint fit. For inputs $(1,0),(0,1),(1,1)$ and outputs $1,1,3$, every pair is compatible, but the third row must sum to 2 when the first two are exact. Here $\epsilon_{\min}=\log_2(3/2)/4$.

[Joint diagnostics](../../results/cx010/joint.tsv) pool raw counts, partitioning **wells** at median release density, not classifying individual cells. Membership is fixed under perturbations. For the three late-gap-matched histories every well is in one bin. This coarse density split has no extra resolving power there. Arbitrary nonlinear density dependence, classification error, local structure and stochastic founder effects remain possible.

## 3. Shape-free test of two hidden fates

This is a post-score deduction. Use pooled daily columns $F$ (3/2), $M$ (4/2) and $S$ (2/2). Suppose there are two classes with arbitrary time-dependent **common** expected outputs per object present at release, $f(t),g(t)$ with $f(0)=g(0)=1$. Each normalized trajectory must be a mixture

$$
R_h(t)=p_h f(t)+(1-p_h)g(t).
$$

No particular delay, death rate or division law is imposed. If $p_F\ne p_S$ and $p_M$ lies between them, the same coordinate

$$
w=\frac{p_M-p_S}{p_F-p_S},\qquad R_M(t)=w R_F(t)+(1-w)R_S(t)
$$

must work on **every** day. Try all three possible middle histories. This is necessary and sufficient on three trajectories with free nonnegative profiles, since one can choose the extremes as the profiles. If all curves coincide the coordinate is unidentified. The profiles may involve common switching within lineages. This does not require that each class grows exponentially.

Equivalently, on true counts $M_t=a F_t+b S_t$ with $a,b\ge0$. At each time allow independent multiplicative error as above. Existence of common $a,b$ is exactly the joint restriction in section 2 with times as rows. For the **sharp interval** for $w$, retain the uncertain release normalization. Denote observed series by lower case $m_t,F^{o}_t,S^{o}_t$ and true release by $M_0$. Use the linear-fractional substitution $u=a/M_0$, $v=b/M_0$, $z=1/M_0$ (a common numerical rescaling is immaterial). Minimize and maximize $w$ subject to

$$
\begin{aligned}
&u,v\ge0,\quad 0\le w\le1,\quad 1/(qm_0)\le z\le q/m_0,\\
&uF^{o}_0/q\le w\le quF^{o}_0,\qquad vS^{o}_0/q\le 1-w\le qvS^{o}_0,\\
&z m_t/q^2\le uF^{o}_t+vS^{o}_t\le z m_t q^2\qquad (t>0).
\end{aligned}
$$

To see sharpness, invert $z$ and the coefficient scaling. Choose release amounts giving the specified shares, assigning any admissible release amount to zero-weight components. Later rows admit independent adjustments by interval intersection. Thus both endpoints are attainable. This is an application of ordinary nonnegative mixture geometry and [linear-fractional programming](https://doi.org/10.1002/nav.3800090303), not a new optimization theorem.

[Results](../../results/cx010/profiles.tsv) use days 0 through the indicated horizon, inclusive. Through day 21 only 4/2 can be interior at either tolerance. With ±0.10 the interval is [0.108, 0.261], versus [0, 1] through day 7, [0, 0.363] through day 14, [0.142, 0.250] through day 28 and empty through day 33. At ±0.25 it is [0.023, 0.475] at day 21. The 3 h, 12 h and corrected series give similar day-21 limits at ±0.10. Dropping one technical row at a time gives an envelope [0.002, 0.357]. There is no common intersection of all six deletion intervals. By day 33 dense growth and an abrupt F9 count loss offer reasons for failure.

**New, untested consequence.** Any additional *linear* output per release object having shared class-specific means, including the probability of producing a sustained family, must have that same interpolation coordinate when the extreme means differ. If the measured probabilities in 3/2 and 2/2 were 0.50 and 0.10, the corresponding 4/2 range would be 0.143–0.204 for the full day-21 fit. Those inputs are illustrative. The coordinate is neither an absolute fraction nor an inferred cell label. A repeat must estimate its own count uncertainty and biological variation. Nonadditive density effects, stochastic well-to-well shifts or more than two common profiles can violate it without intracellular memory.

## 4. A narrower rival with fixed rates

For $N_t=\sum_i A_i r_i^t$ with nonnegative amplitudes and weekly multipliers, take $x=N_{14},y=N_{21},z=N_{28}$ measured at weekly spacing. An added unit is a component with $r=1$. Normalize weights at day 14. The first and second moments of $r$ are $y/x$ and $z/x$. Nonnegative variance and $(r-l)(r-u)\le0$ give the sharp [moment bound](https://doi.org/10.1080/00029890.2000.12005203)

$$
l\le y/x\le u,\qquad y^2/x\le z\le (l+u)y-lux .
$$

Equality comes from one common rate or a two-point distribution at the limits. The lower bound is independent of the rate caps. Under error $q$, intersect the input rectangle with the allowed ratio wedge. At the smallest feasible $y$ choose the largest feasible $x$ for the lower bound. At the largest feasible $y$ choose the smallest feasible $x$ for the upper bound. These choices follow by monotonicity on each wedge segment. Widen the output by $q$ too. [Bounds](../../results/cx010/envelope.tsv) and [tests](../../results/cx010/shape_scores.tsv) use $l=1/4,u=8$.

For a point forecast from two fixed types let $p$ be today's growing fraction and $s$ the observed daily log₂ slope over three days. Looking backward gives $2^{-3s}=(1-p)2^{3/7}+p/2$. Clamp the resulting fraction to $[0,1]$ for forecasting. The prediction after $h$ days is the present count times $(1-p)2^{-h/7}+p2^{h/3}$. Passing the moment bound would not validate these specific rates. Finally, a time shift in exponential growth is just a scale change, $A e^{r(t-\delta)}=(A e^{-r\delta})e^{rt}$. Counts in that regime cannot identify release timing separately from the number of reproductive founders.
