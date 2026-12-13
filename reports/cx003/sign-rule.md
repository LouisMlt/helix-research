# A finite-change test for identical equilibria

This deduction concerns the four-pool equations. It does not assert an STMN2 effect in cells. All comparisons start from an interior steady state. Hold the controls fixed after an isolated, sustained decrease of effective TCP from $k$ to $k'$ with $0<k'<k$. Keep total tubulin fixed. Use $A=ap$ and write $G_Y,G_D,H$ for the three Michaelis–Menten curves of Helix. Subscripts on $u$ allow distinct Tyr and Detyr exits.

## An exact response formula

Let $q=kL(X)$ at the start. At equilibrium the equations reduce to

$$
d=H^{-1}(q/v),\quad Z=G_D^{-1}((Ad+q)/u_D),\quad
y=(u_YG_Y(X)+q)/A,\quad X=q/(k\lambda),
$$

where $L(X)=\lambda X$. The total rises strictly from zero to infinity with $q$ up to the first inverse singularity. For fixed $q$ a lower $k$ would increase $X,y$ and hence the total. The new $q'$ must therefore fall. Both $d,Z$ fall and $X$ must rise, since if it did not, $y$ would also fall, violating conservation.

Define $Y,D,W$ as the positive secant slopes of $u_YG_Y,u_DG_D,vH$ between the initial and final concentrations of their own substrates. At coincident endpoints take derivatives. $\Delta$ means final minus initial. Subtraction gives

$$
\Delta d=\Delta q/W,\quad
\Delta Z=(1+A/W)\Delta q/D,\quad
A\Delta y=Y\Delta X+\Delta q.
$$

Eliminate $\Delta X$ by conservation. The exact result is

$$
(A+Y)\Delta y=(1-\Gamma)\Delta q,\qquad
\Gamma=Y/W+(Y/D)(1+A/W).
$$

Thus $\Gamma>1$ means soluble Tyr **rises** after lowering $k$. A Michaelis–Menten secant for $Vx/(K+x)$ is $VK/[(K+x)(K+x')]$. As the decrease grows, $Y$ falls and $D,W$ rise. Consequently $\Gamma$ strictly decreases, from its tangent value to its zero-TCP limit. These two endpoints bracket *every* partial decrease. If they straddle one, the direction depends on the size of the change. Equality at a limit does not give equality inside. This gives a direct test without assuming the lowest-order approximation remains valid.

For a fixed initial state and $q,v$, the tangent $\Gamma$ increases strictly with $A$ along the family of exits compatible with that state. Indeed $Y$ is proportional to $Ay-q$, $D$ to $Ad+q$, and $(Ay-q)/(Ad+q)$ has positive derivative $q(y+d)/(Ad+q)^2$. This ordering alone does not ensure opposite signs.

## Why the separation holds throughout an interval in CDTP

**Joint route.** Every compensated state in the reference parameterization has $a=u_Y=u_D$. When $k'$ tends to zero, $d',Z'$ vanish and the final polymer is pure Tyr. Its common limit $X_*$ solves $p(T-X_*)=G_Y(X_*)$. The limiting change in soluble Tyr is $d-(X_*-P)$. Hence for
$$
k \ge k_{\rm sep}=H(X_*-P)/L(X)
$$
at fixed $v=1$, this change is nonnegative, so all strictly partial decreases give a strictly positive change by secant monotonicity. Here $0<X_*-P<S\theta$, where $\theta=G_D/(G_Y+G_D)$. Below this boundary a sufficiently deep cut gives a negative change.

**Split route.** With $a=v=1$ the initial $d$ indexes the matched states. Set $h=K_{m,\mathrm{TTL}}$, $W=H'(d)$. The tangent $Y$ is a positive constant times $p(S-d)-H(d)$ and $D$ is a positive constant times $pd+H(d)$. Thus $Y$ decreases and $D$ increases. Furthermore $Y/W$ decreases whenever

$$
N(d)=(p+W)(h+d)-2[p(S-d)-H(d)]>0 .
$$

This follows by differentiation since $W'/W=-2/(h+d)$. At the CDTP reference $N(d_0)=3.14856$ µM/min, and $N'=3p+W>0$. Hence $\Gamma=Y/W+Y/D+p(Y/W)/D$ decreases along the split family as $k$ rises. Its reference tangent value is 0.988823, already below one. Every partial decrease of $k$ therefore gives a negative late change in $y$ on the elevated split branch.

**Intersection.** For these constants $X_*=1.37193394$ µM and $k_{\rm sep}=1.62751020$. The joint family ends first at $3.46629270$. The two predictions are opposite throughout $[1.62751020\ldots,3.46629270\ldots)$ for any partial reduction with compensation held fixed. This is a sufficient and sharp interval for the all-amplitudes contrast on the elevated branch. For example, at $k=2$ the joint limiting $\Gamma$ is 1.40304 and the split tangent is 0.55367. These are parameter-dependent statements. No threshold is inferred in lung cells.

## Late versus early

The final state attracts the initial state for positive fixed controls. The concentration simplex is forward invariant by mass balance and nonnegative inward flux at any empty pool. On it the Jacobian has zero column sums and nonnegative off-diagonals on a fixed strongly connected reaction graph. Each edge derivative is bounded away from zero on this compact simplex for the positive controls. The difference of any trajectory from equilibrium solves the linear equation with the Jacobian averaged on the segment between them. Its transition over one fixed positive time is column stochastic with all entries uniformly positive. To see the lower bound, add a fixed diagonal shift to make the matrices nonnegative, retain a path term in the iterated integral for each ordered pair, then undo the shift. Subtracting the uniform entry lower bound from every entry leaves its action on zero-sum differences unchanged and reduces every column sum below one. This contracts their 1-norm on repeated intervals. Zero TCP is only an algebraic limit here.

Immediately after a downward step $w=\dot B(0^+)<0$ and $\ddot y(0^+)=-Y_{\rm tangent}w>0$ for both routes. Hence on the split route the initially positive change must reverse sign at least once. The result gives no universal crossing time or guarantee of monotonicity for the joint route.

## Constructing the sign boundary in the figure

On the joint path write $g_Y=G_Y'(X)$ and $g_D=G_D'(Z)$ at the common polymer state. The tangent criterion becomes
$$
\Gamma_{\mathrm{tan}}=g_Y/g_D+u (g_Y+p g_Y/g_D)/H'(d).
$$
It increases strictly with starting $k$ because $u,d$ increase and $H'$ decreases. It reaches one at $k=1.01276053$. For smaller elevations both responses are negative for every partial decrease. Between this value and $k_{\rm sep}$ the tangent exceeds one but the zero-TCP limit is below one. Continuity and strict secant monotonicity give one interior zero of the joint response at each such starting $k$. The curve was solved by bracketing that zero in the fractional decrease. At $k=1.2$ the crossover is a 43.33% reduction. At this starting value reducing by 20% gives +3.91 nM, while reducing by 90% gives −70.09 nM. These cases are a counterexample to extrapolating the sign separation to all increases in effective TCP.
