# Exposure, order and finite windows

**Analytic results for CX-006.** Symbols denote molecular probabilities or amounts. The examples below are conditional. No fitted cell-survival law enters any derivation.

## 1. Two cleavages under one exposure history

A newly available tyrosinated tail $Y$ can lose tyrosine to become $D$ and then glutamate to become $C$. Here $D$ counts only the intermediate and $C$ denotes ΔC2. Let $z(t)=\int_0^t h(u)\,du$ be cumulative exposure in seconds, with nonnegative dimensionless effective activity $h$. In exposure time,

$$
\frac{d}{dz}\begin{pmatrix}Y\\D\\C\end{pmatrix}
=\begin{pmatrix}-a&0&0\\a&-b&0\\0&b&0\end{pmatrix}
\begin{pmatrix}Y\\D\\C\end{pmatrix}.
$$

The hazards $a,b$ have dimensions of inverse time. Columns sum to zero. A nonnegative initial vector stays nonnegative. Put

$$
K(a,b,z)=\int_0^z e^{-au-b(z-u)}du
=\begin{cases}(e^{-az}-e^{-bz})/(b-a)&a\ne b,\\ze^{-az}&a=b.\end{cases}
$$

For initial state $(1,0,0)$, $Y=e^{-az}$, $D=aK$ and $C=1-Y-D$. For initial state $(0,1,0)$, denote the product by $Q=1-e^{-bz}$. Subtracting gives the **substrate-history identity**

$$
Q-C=bK=\frac{b}{a}D.
$$

Replacing fraction $p$ of starting $Y$ by $D$ multiplies the left-hand excess by $p$. This identity holds at each age, after averaging and at exit, for any matched exposure distribution and constant $b/a$. A common random activity, common saturation or a reversible change in occupancy can therefore change elapsed time without changing this proportionality. An equivalent measured relation requires linear detector response, equal product gain between substrate groups, comparable baseline histories, and a matched intermediate trace. A common time origin shifted by a fixed delay preserves the difference identity if all traces are correspondingly baseline-subtracted. If $b/a$ varies, the observed multiplier is a $D$-weighted mean and can drift with age. Preferential priming of particular tracks has the same problem.

A related restricted prediction is $C(t)=b\int_0^tD(u)\,du$ for $C(0)=0$ and $h=1$. The absolute $b$ cannot be obtained from the proportionality of two different fluorescence channels of unknown gain.

### Occupancy and an envelope for the intermediate

A reversible binding proxy could take the form $\theta=E_\mathrm{free}/(K_d+E_\mathrm{free})$ or have an explicit delay. It must remain in $[0,1]$. If $B$ is bound enzyme, $E_\mathrm{tot}=E_\mathrm{free}+B$ and $B$ cannot exceed the number of binding sites. A snapshot of $B$ does not give $z$. To test a **stronger** hypothesis let all exposures in a matched population be multiplied by a state-specific scalar $r>0$ proportional to the binding signal. Then

$$
\frac{D(rz)}r = az\int_0^1 e^{-rz[au+b(1-u)]}\,du.
$$

A positive mixture preserves monotone decrease and log-convexity in $r$. The latter follows from Hölder's inequality, or because the second derivative of the log Laplace transform is the variance of the tilted exponent. Thus for $r_1<r_2<r_3$, $h_*=(r_2-r_1)/(r_3-r_1)$ and $w_i=\log(D_i/r_i)$,

$$
w_2 \le (1-h_*)w_1+h_* w_3,\qquad w_1\ge w_2\ge w_3.
$$

The minimum independent symmetric log-error radius for the first inequality is half the positive part of its violation. Raising both endpoints and lowering the middle by this radius achieves equality. For monotonicity take half the largest upward violation. For a common constant take half the range. The errors act on the three product means before normalization with fixed binding. They are descriptive feasibility distances, without a sampling model.

The two-step product has a separate bound. Write $C(z)$ as the integral of $ab e^{-au-bv}$ over $u,v\ge0$, $u+v\le z$. Rescale the triangle to find $C(rz)/r^2$ nonincreasing. Likewise $(1-Y(rz))/r$ is nonincreasing. For $r\ge1$ this gives $1\le C(rz)/C(z)\le r^2$ and $1\le [1-Y(rz)]/[1-Y(z)]\le r$ at positive exposure. If **only one** hazard scales by $r$, the triangle integrand instead gives an upper bound $r$ for the product ratio. This separates common acceleration from an isolated first-step effect with a fixed second enzyme. The intermediate can decline after its peak. These results apply to the ratios of means under matched histories too.

## 2. What a change of exposure order reveals

Let a newly intact cohort encounter two constant regimes $(a_i,b_i,t_i)$, $i=1,2$. Every rate is a hazard per elapsed second here. Both orders give the same uncut fraction. Concatenating the propagators and using $e^{-a_it_i}-e^{-b_it_i}=(b_i-a_i)K_i$ gives

$$
C_{12}-C_{21}=Y_0(a_1b_2-a_2b_1)K_1K_2,\qquad K_i=K(a_i,b_i,t_i).
$$

$K_i$ has units of time and is positive for positive duration. The starting $D$ and $C$ fractions cancel. The sign is therefore independent of positive durations and of a common positive multiplier on both hazards. When both hazards are strictly positive the order contrast vanishes exactly for equal second-to-first rate ratios (or no initial $Y$). If state 2 selectively accelerates the first cut it is advantageous to encounter it **first**. If it selectively accelerates the second cut it is advantageous to encounter it **last**. The formula also holds with the effective integral of a common local activity within each segment replacing its duration.

For an expanded state with relative MATCAP action $r>1$ and invariant background hazards, let $a_1=m_1+v$, $b_1=m_2+c$, $a_2=r m_1+v$, $b_2=r m_2+c$. Then

$$
a_1b_2-a_2b_1=(r-1)(v m_2-c m_1).
$$

Here $v$ and $c$ could represent VASH and CCP. Their constancy is a testable restriction, especially questionable for VASH. The general determinant is preferable when other enzymes respond to the lattice. Changing presentation order cannot be interpreted as changing only the substrate if drugs persist, lattice states fail to reverse, free enzyme is depleted, or replacement tails enter. Select matched, retained cohorts and verify equivalent uncut fractions and integrated exposures. A zero contrast is compatible with several mechanisms.

## 3. Exit, observation and the age of a newly incorporated dimer

Let $A$ be the time from incorporation until first exit or a fixed censoring time, whichever comes first. If the two reaction times have independent exponential laws with hazards $a,b$, and an independent uncensored residence $A$ has survival $S_A$, then at constant activity

$$
P(C\text{ before exit})=\int_0^\infty bD(t)S_A(t)\,dt.
$$

For $S_A(t)=e^{-\lambda t}$, this gives $ab/[(a+\lambda)(b+\lambda)]$ by the Laplace transform of the two waiting times. For deterministic $A=T$ it is $C(T)$. The same mean does not fix the answer. At $a=b=1/T$, these give $0.25$ and $1-2/e$ respectively. For varying activity use $C(z(A))$ conditional on the exposure history when the first two cuts do not affect that history. Rescue, aging, preferential retention and modification-dependent exit violate an independent exponential interpretation.

### A finite-window bound without estimating exit rates

This section is an **exploratory deduction** beyond the frozen age-distribution checks. In a film of length $T$ sample uniformly from dimers incorporated during the film, with constant birth flux within each history. Suppose that a reset removes all new lattice instantaneously and growth immediately restarts. The $n$ positive intervals defined by resets and the film end have fractions $w_j>0$, $\sum_jw_j=1$. A dimer lands in interval $j$ with probability $w_j$. Given this interval, $A/T$ is uniform on $[0,w_j]$. Each history receives the weight it contributes to the target cohort. If films are equally weighted, define the target by first choosing a film uniformly and then choosing an incorporation uniformly within it.

For $u\ge0$, with $x_+=\max(x,0)$,

$$
P(A/T>u\mid w)=\sum_j(w_j-u)_+,\qquad
(1-nu)_+\le \sum_j(w_j-u)_+\le(1-u)_+.
$$

Averaging and applying Jensen yields $\Pr(A/T>u)\ge (1-\bar n u)_+$, $\bar n=\mathbb E[n]$. The upper bound is attained with no resets. Consequently, if the higher-activity group has common effective speed multiplier $r$ relative to a reference observed for the same duration, then

$$
\boxed{r\ge\bar n_{\rm high}\quad\Longrightarrow\quad
r A_{\rm high}\succeq_{\rm st} A_{\rm ref}.}
$$

The right side denotes first-order stochastic dominance, so **any common increasing molecular response** has at least as large a mean in the high group, including $C$ and total Tyr loss. The reference may have arbitrary reset timings. This is a sharp uniform threshold over that class. With a reset-free reference, the initial slopes of the survival curves are $-\bar n_{\rm high}/r$ and $-1$ on the scaled axis. If $r<\bar n_{\rm high}$ dominance fails near zero. The high-activity limit below shows failure can reach the two-cut product itself. The theorem does not assign a rate to a catastrophe. A partial rescue leaving subunits in place can only improve the lower bound for the high group if no earlier exits occur and births are unchanged. The same extension to the reference requires retaining its upper envelope. With nonuniform births the duration weights need replacement. For example, a birth flux bounded by $\beta$ times its film mean yields the weaker lower envelope $(1-\beta n u)_+$. Other exits, tip loss during growth, pauses and selection can invalidate the reset model entirely.

At small exposure, $C(t)=ab t^2/2+O(t^3)$. Since $\mathbb E[(A/T)^2\mid w]=\sum_j w_j^3/3$, define $M=\mathbb E\sum_jw_j^3$. For the two-cut product the leading ratio is $r^2 M_{\rm high}/M_{\rm ref}\ge r^2\mathbb E_{\rm high}[1/n^2]$. This is a limiting coefficient, not a finite-time guarantee.

### A sign change in the differential response

Let $\rho=b/a$, $x=aT$, and $F_\rho(x)$ denote the two-cut probability with hazards $1,\rho$ at dimensionless exposure $x$. Define

$$
G_s(x)=\mathbb E_s\sum_j\int_0^{w_j} F_\rho(xu)\,du,\qquad
J(x)=[G_1(rx)-G_1(x)]-[G_0(rx)-G_0(x)] .
$$

Here $s=1$ denotes more STMN2 and $s=0$ less. $J$ is a molecular difference in differences on the scale of ΔC2 fraction per new incorporation. It differs from the tumor rescue interaction. The birth and reset law in each $s$ must be matched across activity states. As $x\downarrow0$,

$$
J(x)=\rho(r^2-1)(M_1-M_0)x^2/6+O(x^3).
$$

The large-exposure limit follows by integrating the unconverted fraction. Each positive interval contributes $x^{-1}\int_0^{xw_j}[1-F_\rho(t)]dt$ to the remaining deficit. The integral tends to the mean waiting time $1+1/\rho$. For finite mean segment count, dominated convergence gives

$$
J(x)=\frac{(1+1/\rho)(1-1/r)(\bar n_1-\bar n_0)}{x}+o(x^{-1}).
$$

Thus $M_1<M_0$ and $\bar n_1>\bar n_0$ force a sign reversal somewhere at positive $x$ for every $r>1$ and finite $\rho>0$. No unique crossing is asserted. The first condition is measurable from intervals and cannot generally be inferred from counts. Many events clustered near the boundary leave $M$ close to one. The second requires actual removals for the equality, since nonremoving catastrophes need not create new residence intervals.

**Limits of specificity.** A one-hit cumulative product has a linear rather than quadratic low-exposure law and can also show a sign change. Pre-existing $D$ adds $p(1-e^{-bt})$ to the mixture with weight $1-p$ on the two-cut term. Even a small primed fraction changes the leading power. Direct conversion, processivity without a resolvable intermediate, product loss and heterogeneous state-dependent hazards require separate tests. Time reversal, the substrate-history check and the early power law probe different parts of the hypothesis.

## 4. A constrained MATCAP-independent competitor

**Exploratory deduction.** Use tubulin-dimer concentration units. Let $T_{\rm all}=P+F+B(F)$ with polymer $P$, free tubulin $F$, and reversibly sequestered dimers $B$. The accessible nonpolymer pool is $U=F+B(F)$. Compare STMN2-deficient $B=0$ and intact $0\le B\le 2S$ at fixed STMN2 capacity $S$. Other unchanged buffers, if present, must be accounted for separately. The ceiling represents two binding sites per STMN2. This is a deliberately restricted quasi-equilibrium model of the local pool. It has no MATCAP requirement.

For the same polymer draw $\delta P>0$ from equal initial $U$, let $F_0,F_1$ be free levels before and after the draw. A nondecreasing binding curve implies

$$
0\le F_0-F_1=\delta P-[B(F_0)-B(F_1)]\le\delta P.
$$

Thus a **larger absolute** free-tubulin loss cannot follow from passive sequestration alone. But $F_1$ may still be lower with STMN2, and the fractional loss can be greater. For positive free levels the latter occurs precisely when

$$
\frac{B(F_1)}{F_1}>\frac{B(F_0)}{F_0}.
$$

With a concerted two-dimer equilibrium $B(F)=2SF^2/(K^2+F^2)$ this reduces to $F_0F_1>K^2$ for $S>0$. This particular curve is illustrative. The absolute bound needs no choice of affinity. Synthesis, drug-induced STMN2 degradation, incomplete equilibration and changed polymer draw all break the simple comparison. If growth were a monotone function of $F$ alone at fixed pool and end conditions, increasing this passive binder could not speed growth. Reported SCG10 enhancement of plus-end growth in a different regime warns against assuming such universality.

A complementary prediction concerns spatial residence. Under steady uninterrupted addition at speed $v>0$ with no end loss, severing, flow or exchange, a tail at distance $d$ behind the tip has age $d/v$. A slower front raises the exposure there at fixed chemistry, even though it produces fewer new dimers. With constant growth throughout a common film, birth time conditional on a randomly sampled new incorporation is uniform for **any** constant $v$. Slower growth alone leaves the per-incorporation product fraction unchanged. The distinction between a fixed distance, a fixed age and a total amount per filament is essential.
