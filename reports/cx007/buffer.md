# Can sequestration reverse the sign of a genotype contrast?

A post-score mechanism and explicit counterexample to the need for a separate drug-specific survival term. No measured tubulin pools are available in the resistant clones. The algebra below offers tests. None of its constants is estimated from their viability. The ideal comparison is between a single selected background with and without STMN2. Two deletion derivatives from one ancestry are an imperfect proxy.

## Stock, availability and an adaptation identity

Let $U$ be the nonpolymerized pool available to this subsystem, $F$ free dimers, $C$ STMN2 complexes, $A$ unbound STMN2 and $S=A+C$. Binding transfers two dimers per complex. If total dimers $T$ are conserved through a rapid redistribution, the polymer pool is $T-U$ and $0\le U\le T$. For long exposures synthesis and other competitors can change this total. We condition on $U$ without assigning a dose-to-pool function. Initially take common $U$ across genotypes. Measure concentrations in $K$ and time in $1/d_A$. Write $p$ for synthesis in units $Kd_A$ and $\rho=d_C/d_A\in[0,1]$.

$$
U=F+2C,\quad C=AF^2,\quad \dot S=p-A-\rho C .
$$

At fixed $S$, $U=F+2SF^2/(1+F^2)$ uniquely specifies $0\le F\le U$. The free component $A=S/(1+F^2)$ increases with $S$ and falls with $U$. The loss is increasing with slope in $[\rho,1]$, strictly positive slope at finite $U$ even for $\rho=0$. Thus the steady state is globally attracting and positive for $p>0$. Deletion has $p=S=0$. At stationarity

$$
A=\frac{p}{1+\rho F^2},\qquad h(F)=2C=\frac{2pF^2}{1+\rho F^2},\qquad U=F+h(F).
$$

For unchanged synthesis and loss coefficients, subtract the initial steady balance and integrate to **any** time $t$,

$$
I_A+\rho I_C=S(0)-S(t),\qquad I_X=\int_0^t (X-X_0)\,ds.
$$

This holds even with slow binding as long as all STMN2 belongs to these two loss classes. Once $S$ recovers, $\rho=0$ requires exact cancellation of the signed free-protein areas. For $\rho>0$ the residual is $-\rho I_C$, identifying a relative loss coefficient if $I_C\ne0$ and all species are on one concentration scale. Absolute rates, binding constants and activity at membranes are not identified. A third loss compartment or altered translation invalidates this interpretation.

For an isolated downward step of $U$, rapid equilibrium immediately reduces $C$ and raises $A$. If $\rho<1$, loss increases and $S$ falls toward a lower steady value. Restoration of $U$ therefore sends $A$ **below** its starting level. The return is monotone. With $\rho=1$ the stock is unchanged and there is no undershoot. At fixed recovery conditions two stocks differing by $\delta S(0)>0$ remain ordered and their difference is between $e^{-t}\delta S(0)$ and $e^{-\rho t}\delta S(0)$ by the slope bound. A subsequent challenge encounters less buffering after the downward step even at matched instantaneous $U$. An upward prime predicts the opposite. If the challenge leaves both free pools below their optimum, more buffering increases injury under the cost below. Above the optimum the direction reverses. A memoryless sensor of current lattice state has no such history contrast once its state is reset. A persistent change in lattice marks or expression can mimic memory and must also be measured.

## A unique minimum in genotype advantage

Take productive log growth rate $g=g_0-c(t)-\alpha(F-F_*)^2$, $\alpha,F_*>0$. This is a local quadratic penalty for departure from an optimal free pool, extrapolated here as a testable restriction. The common drug cost $c(t)$ cancels. Its magnitude is neither fitted nor needed. With $F_D=U$ in deletion and $F_R=F$ in the selected background, absolute advantage in units of $\alpha$ is

$$
G(U)=(U-F_*)^2-(F-F_*)^2=h(F)(U+F-2F_*).
$$

Only the second equation for $G$ uses steady binding and turnover. In steady state $U+F$ increases from zero without bound in the mathematical domain. There is one nontrivial sign change at $U+F=2F_*$. For $F>0$,

$$
\frac12\frac{dG}{dF}=h+h'(U-F_*).
$$

Dividing by $h'>0$ shows that the unique minimum obeys

$$
\boxed{F_*=U_\mathrm{min}+\tfrac12 F_\mathrm{min}(1+\rho F_\mathrm{min}^2)}.
$$

The right side increases strictly from zero. The order $0<U_\mathrm{min}<F_*<U_\mathrm{cross}$ holds for **all** $p>0$ and $0\le\rho\le1$. A finite total may make one or both landmarks inaccessible. Even an unknown differentiable strictly convex cost decreasing below $F_*$ and increasing above it gives negative advantage for $0<U\le F_*$, an interior negative minimum since $G(0)=0$, and strictly increasing advantage for $U\ge F_*$. Uniqueness of the minimum is specific to stronger shape assumptions.

With matched durations, vehicle state $U_0$ and linear readout of counts at equal initial numbers, the daily log contrast of normalized responses is proportional to $G(U)-G(U_0)$. A fixed positive power of counts preserves the ordering. Sufficient conditions for opposite signs are $U_E>U_0\ge U_\mathrm{cross}$ and $0<U_P<U_0$. An **absolute** paclitaxel disadvantage needs $U_P<U_\mathrm{cross}$. Beyond the minimum, further depletion must attenuate the absolute disadvantage, returning it to zero at exhaustion. The normalized contrast then tends to the negative vehicle advantage. No increase in raw viability is required. If both drugs move $U$ down from such a baseline, this mechanism cannot generate the observed positive EPZ contrast. A PRMT5-dependent upward displacement has **not** been measured. Low-nM paclitaxel may chiefly alter dynamics without an appreciable pool displacement.

[Illustration](../../results/cx007/synthetic_steady.tsv), with $p=.75,\rho=.2,F_*=1$, gives $G=.186$ at $U=1.5$, $.535$ at $1.75$, $-.236$ at $.76$ and $-.064$ at $.20$. The minimum is $U=.761$ and crossing $1.319$. The chosen inputs exhibit the phenomenon, without calibrating a drug effect. [Eighty scenarios](../../results/cx007/synthetic_landmarks.tsv) check the analytic order. [Pulse example](../../results/cx007/synthetic_memory.tsv) switches $U$ from 2 to .6 for two time units and restores 2. At $\rho=.2$ the immediate post-return unbound deviation is $-.224$. In the fully protected case the final free area is zero to numerical precision. These examples use dimensionless values, not the CHX rate estimates.

## A test without a dose model and an assay rival

For each condition $j$ relative to its vehicle define $X_j$ as the treatment minus vehicle difference of time averages of $F_D^2-F_R^2$ and $Y_j$ the analogous difference of $F_D-F_R$. Under the growth law the daily normalized log contrast must be

$$
L_j=\alpha X_j-2\alpha F_*Y_j .
$$

This holds also for nonsteady or genotype-specific measured free pools. Two noncollinear observations determine both coefficients with required signs $+,-$. A third must make $\det[X,Y,L]=0$. Uncertainty in free pools must be propagated. Identical pools with persistent genotype effects rule out this free-pool-only growth mechanism. A clone-specific change in proliferation opportunities or per-cell metabolism can break the restriction.

If raw endpoint signals are $M=N\,b$, with $N$ live counts and $b$ signal per cell, the plotted ratio uses both and their vehicle denominators. A purely protective R6 advantage that just disappears can produce $V_R/V_D<1$ without absolute harm only if the raw vehicle ratio $M_{R0}/M_{D0}\ge V_D/V_R$ when $M_R\ge M_D$ on drug. At 10 nM paclitaxel this requires **1.65** and **2.06** for the two derivatives, or at least **1.14** and **1.48** even moving every reading by 0.10 in the favorable direction. A change in signal per cell on drug weakens an inference about counts. Independent matched vehicle counts, per-cell signal and growth over the same time window are essential.

[Mueller Fig. 4E,F](https://doi.org/10.1073/pnas.2024055118) shows normalized R6/deletion ratios around 0.607 and 0.486 at 10 nM paclitaxel, rising to 0.769 and 0.600 at 10 µM. Reading errors of only 0.01434 and 0.01408 per signal can remove the upturn. Indeed for low and high pairs $(a,b),(c,d)$ equate $(a+e)/(b-e)=(c-e)/(d+e)$. These margins are below the inherited 0.05 allowance. The 1 nM D1 ratio around 0.57 has wide plotted dispersion. A single ideal deletion response also fails to account for the difference between D1 and D2 centered at 0.18 at 10 nM. There is no identified trough. The continuous pool and the challenge order are new tests, not inferences of an optimum in these clones.

[Reading sensitivities](../../results/cx007/genotype.tsv) · [turning-point sensitivity](../../results/cx007/upturn.tsv) · [calculation](../../src/cx007_pool.py)
