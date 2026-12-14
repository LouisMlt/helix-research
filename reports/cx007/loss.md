# A sharp four-hour restriction for a protected pool

Exploratory analysis of [Deng et al.](https://doi.org/10.1083/jcb.202502192) Fig. 3. Signal is proportional to remaining protein after translation block with a possible constant nonnegative background. Set $S(0)=1$. Time in hours. [Readings](fig3.tsv) give approximate manual marker and SD coordinates on the original JPEG from the upper left. Short overlapping caps (especially neuronal PTX at 2 and 4 h) are approximate to the marker width. An ink check guards against gross offsets. The time-zero reference is fixed by normalization. No run IDs or covariances are reconstructed.

## Two apparently different classes give exactly the same closed region

1. Any nonnegative mixture of exponential losses including stationary material. For one-hour retention $X\in[0,1]$, the three samples $(m,v,w)$ at 1, 2 and 4 hours are moments of orders $1,2,4$.
2. Finite, constant soluble tubulin $U=F+2C$ in dimer units. STMN2 concentration $S=A+C$ partitions between unbound $A$ and protected complex $C=A(F/K)^2$ at rapid equilibrium, one STMN2 per two dimers. $K>0$ has concentration units. This all-or-none approximation omits partial complexes. At each fixed $U>0$, $A(C)=CK^2/(U-2C)^2$ increases convexly for $0\le C<U/2$. Consequently $C(S)$ increases concavely with slope at most one. For $0\le d_C\le d_A$ per hour, $-\dot S=L(S)=d_A S-(d_A-d_C)C(S)$ is positive for $S>0,d_A>0$, increasing and convex, with $L(0)=0$. This gives a unique, nonnegative decaying solution. The proof also covers $C=A(F/K)^j$ for integer $j\ge1$ with $U=F+jC$. Saturation by itself does not break the restriction.

For the second class $\partial_t\log S=-L(S)/S$ and $\partial_t\log J=-L'(S)$ for $J=-\dot S$ both increase weakly with time. Thus both the residual **and its absolute loss flux** are log-convex. Nonnegative sums and time integrals preserve log-convexity by Hölder's inequality. This permits arbitrary fixed positive mixtures, constant offsets, unequal rate constants across cells and sums of independent bands normalized by their common initial signal. Zero flux terms drop out. A constant residual synthesis below initial loss merely shifts the stable equilibrium to $S_*$ and replaces $L$ by $L(S_*+z)-L(S_*)$ on excess $z\ge0$. This also obeys the restriction. Rising subpopulations, nonstationary synthesis, a changing $U$, delayed binding or changing detection weights can escape it.

For nontrivial decay, log-convexity of $S$ gives $m^2\le v\le m$ and $w\ge v^3/m^2$ by interpolation. Now let $D_i=S(i)-S(i+1)$ for $i=0,1,2,3$. These are consecutive translated integrals of $J$, so $D_{i+1}/D_i$ cannot decrease. Put $r=(m-v)/(1-m)$. The missing three-hour sample cancels,

$$
D_2+D_3=v-w\ \ge\ (m-v)(r+r^2),\qquad
\boxed{v^3/m^2\le w\le v-(m-v)(r+r^2)}.
$$

At $m=0,1$ use constant limiting retentions. The lower endpoint is attained in closure on $X\in\{0,v/m\}$, with probability $m^2/v$ on $v/m$. The upper uses $X\in\{r,1\}$ with mass $(1-m)/(1-r)$ at $r$. Mixing the two laws fills the interval. Infinite rates denote limits only. Single exponentials are available at $d_A=d_C$, so arbitrary heterogeneity in the binding class has the same closed attainable set. A *single* finite-pool trajectory need not fill it. This is a sparse moment calculation and a transfer of its bound to a physical feedback model. The inequalities themselves use classical theory.

## Exact box test and alternatives

For ranges $[m_-,m_+]$ and $[v_-,v_+]$ intersected with $[0,1]$, allowable $m$ lie in $[\max(m_-,v_-),\min(m_+,\sqrt{v_+})]$. The smallest lower bound uses $v=\max(m^2,v_-)$ and $m$ nearest $\sqrt{v_-}$. The largest upper uses $v=\min(m,v_+)$ and $m$ nearest $v_+$ (increasing up to that point and decreasing afterwards). The domain is connected and the envelopes continuous. Intersection with the $w$ interval is necessary and sufficient in closure. Bisection gives the minimum simultaneous absolute allowance on all three normalized readings. For a single exponential just intersect the three intervals after taking roots $1,1/2,1/4$. The independent SD boxes disregard correlation and only illustrate scale.

An alternative lag plus floor $S(t)=p+(1-p)e^{-k(t-\tau)_+}$ has three parameters for three readings. For $0\le\tau<1$ h take $x+x^2=(v-w)/(m-v)$, $k=-\log x$ per hour, $p=(v-xm)/(1-x)$, $\tau=k^{-1}\log[(m-p)/((1-p)x)]$. Only admissible fits are reported. This interpolation need not indicate a physiological lag. In particular a time-dependent production or extraction fraction can have the same appearance. One prospective check uses $S(0.5)\le\sqrt m$ under the original families. The lag witness gives 0.853 vs ceiling 0.675 for U2OS PTX, 0.675 vs 0.585 for neuronal PTX and 1 vs 0.742 for 4D at central readings. These are unmeasured predictions.

A lag-free way to quantify a discrepancy uses the adjacent log ratios $a_i=-\log(D_{i+1}/D_i)$. If $a_{i+1}-a_i\le c$ at each step then $v-w\ge(m-v)(r e^{-c}+r^2 e^{-3c})$. Invert for the smallest $c\ge0$. A positive value forces at least one increase in the log attenuation of hourly losses at those central readings. It is not a molecular rate estimate.

[Results](../../results/cx007/turnover.tsv) · [lag witnesses](../../results/cx007/lag_examples.tsv) · [calculation](../../src/cx007_turnover.py)
