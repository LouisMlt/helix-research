# Mathematical demonstrations

The [input](inventory.md) is normalized nuclear count and a two-class reporter fraction for AU565, manually tracked binary trees for AU565 and well counts after washout in three other lines. The following deductions have different assumptions. A failed test in one study supplies no fitted parameter in another.

## 1. How much output could have stayed arrested?

Write $Y$ for cell-count fold change normalized to the corresponding vehicle. At fixed time and dose put $x=Y_G$ for gemcitabine alone and $R=Y_{AG}/Y_A$ for its effect with blocker A. Normalize A output to one unit. Weight groups by what they would contribute under A. Let $z$ be the share shielded from G and let $h\le z$ be its contribution under the combination. Suppose the remaining group contributes $w\le x(1-z)$. This ceiling allows complete loss but rules out preferential tolerance or extra proliferation among exposed cells. Assume additivity of these contributions, so $R=h+w$. The restriction is meaningful for $0<x<1$ and $0<R\le1$. Then

$$
R\le h+x(1-h),\qquad \frac hR\ge L(x,R)=\max\left(0,\frac{R-x}{R(1-x)}\right).
$$

If shielded output stays in reporter G1, its observed G1 fraction $F$ must satisfy $F\ge L$. Sharpness follows by taking $h=z=(R-x)/(1-x)$, $w=x(1-z)$ with all exposed output non-G1 if $R>x$. For $R\le x$ take $h=z=0$. One may allocate exposed output to G1 to attain any higher fraction. $R>1$ already violates the yield restriction, independently of phase. With $x=1$ the lower phase bound at $R\le1$ vanishes. At $R=0$ a measured fraction has no meaning.

**What a deficit implies.** Retain the exposed ceiling and allow release from G1. At least $(L-F)_+$ of *all combination output* was then shielded and outside G1 at readout. Retain the G1 requirement instead and let the exposed ceiling change to $x'$. Its minimum feasible value is

$$
x'_{\min}=\frac{R(1-F)}{1-RF}
$$

for $RF<1$, attained with $h=z=RF$. This is a relative output ceiling, not a fold change in a molecular resistance parameter. If both assumptions can change, neither mechanism is individually identified. Allow a fraction $b$ of all combination output to be shielded but outside G1. A complete tradeoff for $F+b<1$ is $x'\ge R(1-F-b)/(1-R(F+b))$. The weaker test $F\ge1-x/R$ discards the reduction of the exposed pool. It is still useful if the counterfactual partition is uncertain. Small $1-x$ makes the strong bound sensitive to noise. The [stress test](../../results/cx009/shelter_test.tsv) decreases $R$ and increases $x$ by a factor $2^{0.1}$ in the adverse directions and increases $F$ by 0.05, because $L$ increases with $R$ and decreases with $x$.

## 2. Can changing only the distribution of effective exposure work?

This rival model is exploratory. Let an output unit have fractional drug access $U\in[0,1]$ giving relative yield $x^U$. Full exposure yields $x$, zero exposure yields one. This log-linear map is a modeling choice. At fixed mean $m=E[U]$ Jensen's inequality and the secant of $x^u$ imply

$$
x^m\le R=E[x^U]\le 1-m(1-x),\qquad
\frac{\log R}{\log x}\le m\le\frac{1-R}{1-x}.
$$

Both endpoints are sharp and every intermediate yield is attainable by mixing a point mass at $m$ and the endpoint Bernoulli with the same mean. This separates concentration of effective exposure from a change in its average. The mean is **not** known. Testing $m=s$ from non-G1 occupancy in blocker singles specifically challenges that proxy. If $R>1-s(1-x)$ even all-or-none access cannot fit at that mean. In particular at 30 nM gemcitabine with palbociclib the observed excess over this maximum is 0.105–0.178 across runs. Lowering $s$ by at least 0.115–0.191 is required in these wells under this map. An asynchronous stationary phase fraction need not equal time spent susceptible, especially with cycling, cell loss and transitions.

For one **fixed** access law across doses let $g=-\log x$, $H(g)=-\log E[\exp(-gU)]$. Differentiation gives $H'=E_g[U]$ and $H''=-\mathrm{Var}_g(U)$ under exponential tilting. Thus consecutive secants must lie in $[0,1]$ and cannot increase. [Necessary diagnostics](../../results/cx009/static_access.tsv) use the untreated origin and increasing G suppression. Intersect the feasible mean intervals before claiming a common law. None of the six blocker curves at 96 h passes the exact mean intersection. This noiseless test is fragile at weak doses. The stronger high-dose rejection of the **specified** palbociclib proxy survives the stated ratio allowance. No smooth interpolation, uniquely estimated access distribution or causal relation to phase follows. These are standard convexity and frailty arguments [Madansky](https://doi.org/10.1214/aoms/1177706203), [Vaupel et al.](https://doi.org/10.2307/2061224).

## 3. What could reverse the ranking after removal of drug?

This deduction followed P2. For each combination use $D=Y_{AG}/Y_G$ and the respective terminal G1 fractions $F,f$. The ratios of phase-resolved yields are

$$
d_1=D F/f,\qquad d_2=D(1-F)/(1-f).
$$

Suppose counts represent viable founders on a common scale. Suppose also that family interference is negligible and that future **expected** output per counted cell, conditional on its terminal phase, is common to the two histories. That output can mean a clonogenic success indicator or a descendant count at some prespecified future time. It can involve any subsequent phase transitions, unequal generation times, dependence among descendants or further common treatment. Nonnegative expected outputs $k_i$ need not be equal across phases. Whenever $f k_1+(1-f)k_2>0$ the future ratio is

$$
\frac{f k_1d_1+(1-f)k_2d_2}{f k_1+(1-f)k_2}\in[d_-,d_+],
\qquad d_-=\min(d_1,d_2),\quad d_+=\max(d_1,d_2).
$$

Both endpoints are attainable by setting one $k_i$ to zero. This condition is necessary and sufficient for a history-independent ordering under **all** nonnegative linear phase-specific futures. Equivalently a common nonnegative transition matrix preserves componentwise dominance. A common response of only one phase can erase much of a count difference but cannot invert the order if both $d_i>1$. This does not order extinction probabilities or nonlinear density-limited outgrowth.

**A quantitative discriminator.** If the combination instead leaves within-phase competence ratios $c_i$, the same argument applies to $c_i d_i$. For a lower expected absolute output at least one positively contributing phase must have $c_i<1/d_i\le1/d_-$. A uniform deficit must exceed $1-1/d_-$ even in the most favorable future. For a known mixture the exact boundary is $\sum_i w_i c_i d_i=1$ with $w_i$ the gemcitabine shares of future output. Setting all $c_i=0$ constructs the opposite outcome under the same measured counts. A washout test could therefore distinguish count retention from latent injury, but no $c_i$ has been measured. Apparent memory also arises from phase misclassification, unmeasured subphases, cell size or death lag. A before/after comparison at equal numbers of replated cells would remove the original yield factor and answer a different question.

[Computed bounds](../../results/cx009/memory.tsv) include native and common vehicle scaling, all nine actual paired frames, and simultaneous independent adverse shifts of 0.1 log2 in $D$ and five percentage points in each phase fraction. The minimum over phases and allowed readings commutes. For example $d_1$ is minimized by taking $F$ low and $f$ high. [Within-plate comparisons](../../results/cx009/memory_dox.tsv) cancel vehicle entirely. A delayed response that inverts the 96 h order would falsify at least one assumption.

## 4. Family concordance at an unchanged mean

Among tracked founders with first division in time bin $j$, let $X,Y$ count live descendants through the first and second daughter at the common endpoint. Randomize the order conceptually to obtain exchangeable marginals. With $d$ the founder-death fraction before division, $r$ the undivided living fraction and $a_j$ the fraction dividing in bin $j$, $d+r+\sum_j a_j=1$. The live-count generating function and its independent resampling version are

$$
P(t)=d+rt+\sum_j a_j E_j[t^{X+Y}],\quad
P_\perp(t)=d+rt+\sum_j a_j (E_j[t^X])^2 .
$$

These have identical derivatives at one. If each living cell independently produces a colony with unknown probability $p$, the no-colony contrast is $P(1-p)-P_\perp(1-p)$. With $Z_X=(1-p)^X$ each summand is $a_j\{\mathrm{Var}_j(Z_X)-E_j[(Z_X-Z_Y)^2]/2\}$. At $p=1$ the convention $0^0=1$ gives the *measured* complete-loss contrast. With marginal loss $q_j$, joint loss lies in $[\max(0,2q_j-1),q_j]$. Sorting marginal outputs together or oppositely attains the extrema for the product of these monotone transforms. Swapping the partners of two ordered pairs changes their product sum by the product of the ordered differences. Repeating establishes the extremizers without assuming real cells pair this way. Different-mother resampling subtracts self-pairs before renormalization. It cannot remove shared field or founder selection effects.

A common $p$ need not hold. If viable siblings share a single competence draw, family success becomes $p\Pr(N>0)$. Under arbitrary dependence with common marginal $p$ and fixed $N>0$, success is between $p$ and $\min(1,Np)$ by containment and the union bound. Assign coincident or maximally spread events on the unit interval for sharpness. Even if different independent $p$ values are constant within arms, increasing the value for one arm from zero to one spans the full interval from zero to recorded family presence. Thus neither an interior polynomial crossing nor a zero at the end of a movie identifies a durable ranking. No stationary Galton–Watson iteration of the movie histogram is justified.

## 5. Stable survivors and recovery

Let $n_j=n_0 E[U^j]$ be successive weekly positive counts starting at day 7. Weights are proportional to starting abundance of each type, and its net multiplier $U$ is constant over time. Cauchy–Schwarz gives $n_{j+1}^2\le n_jn_{j+2}$. With $0\le U\le B$ apply the same inequality under the weight $B-U$. Hence

$$
n_2^2/n_1\le n_3\le Bn_2-\frac{(Bn_1-n_2)^2}{Bn_0-n_1}.
$$

With feasible first two normalized moments $m=n_1/n_0$, $s=n_2/n_0$ satisfying $m^2\le s\le Bm$, the support pairs $\{0,s/m\}$ and $\{(Bm-s)/(B-m),B\}$ with weights matching $m$ realize the endpoints. Use the single-atom limit for zero variance or $m=0,B$. Convex mixing fills the interval. These are bounded-moment results, not evidence that constant rates hold. For a fixed declining multiplier $a$ the second atom $b=(n_2-a n_1)/(n_1-a n_0)$ gives $n_3=(a+b)n_2-abn_1$ when feasible. The label `valid50` marks this algebraic feasibility, not evidence of a numerically rare growing component.

For $y_i=\log_2 n_i$, the least uniform reading adjustment that can restore convexity is

$$
\epsilon_*=\tfrac12\max_{i<j<k}\left[y_j-\frac{(k-j)y_i+(j-i)y_k}{k-i}\right]_+ .
$$

Indeed perturbing by at most $\epsilon$ can remove at most $2\epsilon$ of any chord violation. Conversely the lower convex envelope of the original points, raised by $\epsilon_*$, remains within $\epsilon_*$ of every point. Only two supporting points are needed for each segment. For a triple this reduces to $[2y_1-y_0-y_2]_+/4$. Convex repair need not yield an exact moment sequence.

Finally let $x_i=1+n_{14,i}$ and $y_i=1+n_{21,i}$. Before clipping the sum of recent-trend forecasts minus the forecast based on pooled counts on the one-plus scale is

$$
\sum_i \frac{y_i^2}{x_i}-\frac{(\sum_i y_i)^2}{\sum_i x_i}
=\left(\sum_i x_i\right)\mathrm{Var}_{x_i/\sum_jx_j}(y_i/x_i).
$$

This follows by expanding the weighted variance. It predicts a systematic upward correction even from measurement noise and random re-pairing. The 30,000 cap can invert the sign. Thus an improvement in the mean by preserving each well does not identify a lineage mechanism.
