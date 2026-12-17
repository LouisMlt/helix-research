# Mathematical supplement · from histories to singletons

[Evidence](scientific-report.md) · [Finite checks](../../tests/test_cx011.py) · [Prior theory](inventory.md)

## 1. What must transfer

Fix an original unit selected uniformly from the landmark population in a specified experiment. Use the same selection law in every column. If sampling experiments with equal weight, average within experiment first. Pooling cells instead weights experiments by their landmark counts. A zero denominator is undefined.

Let $Z$ be class, $P_{hk}=\Pr(Z=k\mid h)$, and $F_{kj}=E(X_j\mid Z=k,h)$ invariant in $h$. Counting a missing lineage as extinct requires complete observation. Under correct ascertainment a zero outcome belongs to the distribution. Conditional expectation gives $Y=PF$. Correlated sisters or wells affect uncertainty but do not invalidate this expectation on their own. Common death, switching and delays can all enter $F$. Density-dependent competition that changes conditional means with history, saturation, inconsistent detection, informative censoring and a changing denominator can break it.

With two classes write $Y_h=f_0+p_h(f_1-f_0)$. For distinct reference weights and $p_M$ between them,

$$
Y_M=(1-w)Y_S+wY_F,\qquad
w=\frac{p_M-p_S}{p_F-p_S}.
$$

The result holds for extrapolation without the between condition, then $w$ may leave $[0,1]$. A separated observed column determines the weight in the noiseless model. With just three complete rows in a convex admissible set, segment membership for some ordering also suffices by taking the extreme rows as profiles. These rows need not be pure biologically. With coincident measured reference rows, equal latent weights force equal outcomes, but equal class count profiles permit arbitrary weights. A distinct third count vector against two coincident references contradicts the *assigned* interpolation, yet the two equal references can themselves be the same mixture. If all rows coincide on counts, target response is not identified from those counts.

Use common observed columns. Missing entries require existence of a single admissible completion. If a target value is absent in both references, interpolation alone usually gives only its physical range. For interval observations and fixed $w\in[0,1]$ with independent boxes, the middle interval must intersect the weighted interval at every coordinate. Shared denominators, simplex totals or paired measurements require a joint feasibility test. Intersecting independent marginal ranges can be too optimistic about feasibility.

For final descendant number $C$, every component $p_j=\Pr(C=j)$ including zero, $E[C]$, and $E[\mathbf1_{C\ge2}]$ is eligible when the entire conditional law is shared. Enforce $p_j\ge0$, $\sum p_j=1$, $E[C]=\sum j p_j$ and $\Pr(C\ge2)\le E[C]/2$. For a tail bin use a separate tail mass and compatible tail first moment. Independent founders would give multinomial covariance $(\mathrm{diag}(p)-pp^\top)/n$, singular. Related founders require cluster information. A conditional mean is a ratio. With success rates $(0.1,0.5)$ and conditional sizes $(10,2)$, equal mixing gives $1/0.3$, not 6. The correct weights are proportional to mixture share times success. Eligibility is about linearity across original units. The endpoint indicator can be nonlinear in an individual tree.

## 2. Rank, prediction and physically realizable profiles

Write $A=[\mathbf1,Y]$. Then $A=P[\mathbf1,F]$ and $\operatorname{rank}A\le K$. A rank violation is a certificate for exact data. Sufficiency requires a containing hull with at most $K$ vertices in the admissible class set, and any further restrictions on $P$. Proof in both directions follows by taking barycentric coordinates or the rows of $F$. All four corners of the probability square have augmented rank three. Any hull inside that square covering its four extreme points must contain each as a vertex. Thus three profiles cannot suffice. Conversely for three individually admissible rows and $K=3$, $P=I$ always works without extra restrictions.

Let $X$ contain the intercept and count columns. Then $\mathcal C(X)\subseteq\mathcal C(P)$, with equality iff their ranks agree. Observed rank $K$ under the model suffices. For another common linear outcome $z=Pf$, equality implies $z=X\beta$. Let $B$ be an orthonormal basis for $\mathcal C(X)$. For reference set $I$, target $h$ is linearly determined exactly when $B_h$ is in the row span of $B_I$. Indeed any solution of $B_I^\top a=B_h^\top$ gives $z_h=a^\top z_I$. Otherwise a null vector changes that prediction without changing any reference. This necessity is for unrestricted coefficients or local interior alternatives. For a known $P$ and $0\le f\le1$, use linear programming over $f$ for the sharp physical interval. If $P$ is unknown, optimizing over $0\le B\gamma\le1$ with reference bounds is an outer interval. Exactness then requires an admissible common factorization. Coupled bins require shared constraints. Without span equality an unobserved direction in $P$ may change the new column while leaving counts unchanged.

For $K=3$ take

$$
P=\begin{pmatrix}.7&.1&.2\\.1&.6&.3\\.2&.2&.6\\.3&.5&.2\\.4&.4&.2\end{pmatrix},
\quad F_X=\begin{pmatrix}0&1\\1&.1\\.5&.9\end{pmatrix},
\quad f=(.2,.4,.9)^\top.
$$

Solving for targets from the first three observed rows returns $0.44,0.42$. Adding 0.05 to the last target makes augmented rank four, checked numerically. A conditional choice of $P$ is not used for prediction. A least squares pseudoinverse or exact matrix completion yields the same answer when identified. This is established factor-model theory.

At fixed $B$, reference error $\|\delta z_I\|_2\le e$ contributes at most $e\|B_hB_I^+\|_2$, bounded by $e\|B_h\|_2/\sigma_{\min}(B_I)$ with full column rank. Count errors can rotate $B$ too. In the two-profile case, set $d=F-S$ for observed reference trajectories, with each trajectory perturbed in Euclidean norm by at most $\eta$. Projecting onto the perturbed line gives error in $w$ at most $2\eta/(\|d\|-2\eta)$ for interpolation and a positive denominator, by Cauchy–Schwarz on the residual at the true weight. Clipping cannot increase this error. A gap 0.01 with uncertainty 0.005 permits coincidence. Never infer precision from a clipped coefficient alone.

**Mechanism counterexample.** Start half of each type. Retain the two types with probabilities $(p_h,1-p_h)$ to obtain half the initial count and type-one share $p_h$ in expectation. Alternatively retain half indiscriminately and redraw type with probability $p_h$. Even the joint distribution of observed landmark type and extinction for each original unit is identical if the initial type is unobserved and sampled independently. Assign the same future stochastic process by landmark type. All post-landmark laws coincide. A third stable type with row $(1,1)$ alongside $(0,1),(1,0)$ violates a two-profile restriction without induction. Distinguishing selection requires linked pretreatment type, loss and later state, or an intervention that fixes the initial type and observes transition separately from survival. More unlinked post-treatment time points need not help.

## 3. Perturbing raw measurements

For the proposed central history $M$, unknown unnormalized mixing coefficients $a,b\ge0$ absorb the three release denominators. At each visit, including release, perturb each positive pooled reading by a factor in $[1/q,q]$, $q=2^\epsilon$. Independent boxes admit an exact mixture iff

$$
q^{-2}\le (aF_i+bS_i)/M_i\le q^2 .
$$

Indeed the two intervals for the common value intersect exactly in this case. A uniform shift within each pool also realizes this pool correction if individual bounds are identical. These are perturbations of summarized readings, not a reconstruction of every camera trajectory. Minimize $d$ with $1-d\le A_i\beta\le1+d$, $A_i=(F_i,S_i)/M_i$, $\beta\ge0$. Scaling $\beta$ by $1/\sqrt{1-d^2}$ gives symmetric log limits and $\epsilon=\log_2[(1+d)/(1-d)]/4$. The inverse scaling proves optimality. Split each log residual equally with opposite signs for the two sides. The [witness](../../results/cx011/witness.tsv) gives every shift. A positive dual certificate on lower day 0, upper day 14 and lower day 21 has weights 0.438878, 0.459364 and 0.101759. The signed rows cancel and weights sum to one. Complementary slackness forces those three contacts in every optimum. Both coefficients are positive, so each contact requires opposite extreme corrections to middle and both references.

To bound $w$ at specified radius, divide by observed $M_0$ first. Write $t=1/M'_0$, $u=ta$, $v=tb$, $w=uF'_0$, $1-w=vS'_0$. Enforce $1/q\le t\le q$, $uF_0/q\le w\le uF_0q$ and its analogue for $v$. At other days use $tM_i/q^2\le uF_i+vS_i\le tq^2M_i$. Optimize $w$ in this linear system. The former 0.10 is only a comparison point.

## 4. What information survives masking

**Anonymous trees.** Each recovered terminal leaf at depth $g$ consumes $2^{-g}$ in one binary tree. A collection of such weights fits $m$ founders iff the sum is at most $m$. Pack largest first. Each residual space is an integer multiple of the next weight, so failure would imply no space anywhere. Within a founder the same argument places leaves in aligned dyadic subintervals of a unit segment, yielding a prefix tree. Missing branches may be lost. This allows unobserved deaths and asynchronous divisions but rules out fusion and repeated sampling of one living cell.

Reserve one whole slot for each undivided cell, leaving $b$ slots and $t$ positive-depth leaves sorted by decreasing weight. If exactly $k$ slots hold at least two leaves, at most $b-k$ other leaves can be singletons. Assign the largest $b-k$ singly. The remaining mass must be at most $k$. Conversely pack that remainder into $k$ bins. At the smallest such $k$ fewer multicell bins would contradict minimality. The upper endpoint is $\min(b,\lfloor t/2\rfloor)$. To see attainability, move a leaf from a bin with at least three leaves to a singleton, or move two spare leaves to an empty bin. Every leaf weighs at most one half. As long as the claimed maximum is unmet there are enough spare leaves, possibly from different bins. Total divided mass $z\le k+(b-k)/2$ gives the weaker $\lceil2z-b\rceil$ lower bound in addition to the count restriction. Anonymous total $n$ alone gives $[\mathbf1_{n>m},\min(m,\lfloor n/2\rfloor)]$ for positive $m$. A depth error is explored for reported depths 0 through 30. Among positive replacements 30 permits every assignment possible at a shallower depth. Union with a possible zero. No certificate with unknown loading.

**Two marginal counts.** Map four codes to $00,01,10,11$. For stratum $g$ observe $(n_g,a_g,b_g)$, the total and the two positive counts separately. Write $n,a,b$ for sums. For each integer

$$
\sum_g\max(0,a_g+b_g-n_g)\le x\le\sum_g\min(a_g,b_g),
\quad c=(n-a-b+x,b-x,a-x,x).
$$

the vector $c$ is feasible. Nonnegativity gives these Fréchet limits in each stratum and the sum of integer intervals has no gaps. This is sharp for the recording problem without extra constraints on division trees. Pooling can widen but never tighten it. One further scalar, the total $11$ count, suffices for exact recovery of $c$. A third binary margin for unequal bits also supplies it via $(a+b-n_{\rm unequal})/2$. When full labels are already tabulated use those.

Evaluate $K(c)=\sum_i\mathbf1_{c_i\ge2}$, $S(c)=\sum_i\mathbf1_{c_i=1}$, $L=n-S$ and $T=\sum_i c_i(c_i-1)$ over the integer interval. Endpoint evaluation alone fails, e.g. $n=4,a=b=2$ permits two pairs or four singletons. With totals only, $S$ ranges from $\mathbf1_{n=1}$ to $n$ for $n\le4$ and to 3 for $n>4$. For pooled conditional size, keep the lowest and highest $L$ for each attainable cumulative $K$ when adding a well. This recursion is exact by induction since future additions do not depend on past assignments. Divide by $K>0$ only at the end. Report undefined if none. Disjoint groups permit opposite extremes for a contrast or ratio with positive denominator. A single cell recoding can change $K$ by at most one, since a removal cannot create a success and an addition cannot remove one. Reassigning cells across wells or changing the denominator is a different error.

For a sum, independent well extrema add. Reading a well eliminates exactly its width regardless of its true result. At unit cost any policy buying $k$ wells can remove no more width than the sum of the $k$ largest widths. Thus descending width gives a minimax certificate, even against adaptive ordering. This proof assumes no shared errors or cross-well constraints, an accurate joint read, fixed cost and an absolute width target. It does not optimize the cost of obtaining the margins or decide significance. Conditional random pairing instead treats $x_g$ as hypergeometric with population $n_g$, successes $a_g$ and draws $b_g$. Convolution gives the exact point comparator.

## 5. A loss model that can be falsified

Let $H_s$ be the expected number of codes of size $s$ per **assigned** well. Define $M_j=\sum_s(s)_j H_s$ with falling factorials. Then $R=M_2/M_1$ is the number of other relatives of a random recorded cell in a pooled population. This is a ratio of expectations. For independent cell retention $q$, ordered $j$-tuples survive with probability $q^j$. Whole-family survival $u$ independent of size multiplies every positive moment by $u$. If both apply independently, density ratio $d=uq$, relative sibling burden $r=q$ and relative $M_3/M_1=q^2$. The apparent decomposition $q=r,u=d/r$ only works for $0<d\le r\le1$ and under these assumptions. It fails for size-dependent survival, correlated losses, different observation processes or unequal starting profiles.

Allow any complete-family retention $0\le p_s\le1$. Then $H_s'=p_s H_s$ for $s>0$. At fixed retained cells $dM_1$, minimizing $M'_2$ is fractional knapsack with cost $s-1$ per cell. Fill smallest sizes first, reversing for the maximum. All intermediate values follow by convexity. Mixing the minimum rule with the constant $d$ rule even supplies a nonincreasing retention schedule for every feasible $r\le1$. With two moments fixed, optimize the third over the same box. [Numerical witnesses](../../results/cx011/selective_loss.tsv) use empirical distributions as exact templates. Empirical incompatibility is not population rejection.

Crucially for any size-selective **deletion only**, $H'_1\le H_1$. Under independent thinning,

$$
H'_1=\sum_{s\ge1} H_s s q(1-q)^{s-1}.
$$

Apply this same equation to predicted counts in all codes, including zeros. In an assigned well with sizes $c_i$, the singleton count has generating function $\prod_i(1-p_i+p_i z)$ where $p_i=c_i q(1-q)^{c_i-1}$ for occupied codes and zero otherwise. For whole deletion use $p_i=\mathbf1_{c_i=1}p_{c_i}$. Average over control wells before drawing new wells. Omitting blanks divides each arm's mean by its own nonempty probability. That can reverse the inequality. A positive change with fixed loading refutes the deletion-only rival at the population level. It cannot identify thinning uniquely. Slower growth, disrupted family links, differential recovery and splitting a family across two codes can also create singletons.

## 6. A bound for the observation artefact

Let both arms start with the same distribution of latent families. In the treated arm allow deletion of any intact families independently of subsequent detection conditional on true counts. Survivors retain exactly their control sizes. Each cell is detected independently at a constant arm-specific rate. Write $t=q_J/q_P$ for the **relative sensitivity of the readout**. Neither rate is the illustrative relative biological cell retention.

For $t\le1$ couple by first detecting at the PBS rate, then independently retaining each detection with probability $t$. Additional deletion of entire families cannot create a singleton. The maximum possible observed increase is thus bounded by

$$
B(t)=\sum_{s\ge1}H^{P,\rm obs}_s s\,t(1-t)^{s-1}-H^{P,\rm obs}_1 .
$$

This upper bound is attained without family deletion. For $t>1$ thin the treated detections back to control sensitivity. Each observed singleton survives with probability $1/t$, and larger recovered families can add more. At that common rate the population after complete-family deletion can have at most the control number of singletons. Consequently $H_1^{J,\rm obs}\le tH_1^{P,\rm obs}$. For $|t-1|\le\delta$, maximize the polynomial on $[1-\delta,1]$ using the endpoints and its stationary points and compare with $\delta H_1^{P,\rm obs}$. [Calculations](../../results/cx011/capture_sensitivity.tsv) include both a common ratio for equal-weight templates and the maximum over individual templates.

This is conditional on the observed control **population** distribution and the stated detection model. Estimated probabilities, random well effects, false positives and erroneous family labels require independent calibration. Use an upper uncertainty limit on the bound or independent complete images. A plug-in constant from these templates has no unconditional coverage guarantee. For actual blur or loss of tracks, carry through possible scores at preparation level and decline any decision that changes across completions.
