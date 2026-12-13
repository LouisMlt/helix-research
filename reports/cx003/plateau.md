# Recovering relative exchange from a single plateau

**Claim.** Compare positive four-pool systems at exactly the same initial equilibrium concentrations. Keep the Michaelis constants of the three saturable laws fixed across systems. Each undergoes the same fractional decrease of effective TCP alone, with all other controls fixed within each system. Across these systems the final soluble Tyr concentration is a strictly increasing function of the initial exchange-to-modification ratio $J/q$. This ordering holds even if the two responses have the same sign. It allows unequal Tyr and Detyr exits. The absolute kinetic clock is still free.

## Normalize by the initial state

Write $\rho=k'/k\in(0,1)$, $r=q'/q$, $\eta=q/A=S/(J/q)$ and $\phi_i(x)=x/(h_i+x)$ for $i=Y,D,H$. Here $H$ denotes TTL. With $A=ap$ and $Ay=u_Y G_Y+q$, positive exits require $0<\eta<y$. Conversely any such $\eta$ is attainable with unrestricted positive split rates. Choose any $A>0$, set $q=A\eta$ and take $k=q/L(X)$, $v=q/H(d)$, $u_Y=A(y-\eta)/G_Y(X)$ and $u_D=A(d+\eta)/G_D(Z)$.

Dividing final by initial balances eliminates all maximal rates. For a trial $r$ the final pools obey

$$
X'=Xr/\rho,\qquad
\phi_H(d')=r\phi_H(d),\qquad
\frac{\phi_D(Z')}{\phi_D(Z)}=\frac{d'+r\eta}{d+\eta},\qquad
y'=(y-\eta)\frac{\phi_Y(X')}{\phi_Y(X)}+r\eta.
$$

The sum increases strictly with $r$. At $r=\rho$, $X'=X$, $y'\le y$, $d'<d$, $Z'<Z$. At $r=1$, $X'>X$, $y'\ge y$ and the other pools are unchanged. Thus a unique root of the total constraint lies in $(\rho,1)$, even for limiting $\eta=0,y$.

## Proof of ordering and sensitivity

Let $F(r,\eta)=y'$ and $N(r,\eta)=X'+Z'+d'$ in the preceding formula. Both increase strictly in $r$. At fixed $r$,

$$
F_\eta=r-\frac{\phi_Y(X')}{\phi_Y(X)}<0,\qquad
\frac{\partial}{\partial\eta}\frac{d'+r\eta}{d+\eta}
=\frac{rd-d'}{(d+\eta)^2}>0 .
$$

Indeed $d'=h_H rd/[h_H+(1-r)d]<rd$, so $N_\eta>0$. Differentiating $F+N=T$ along its root gives

$$
\frac{d y'}{d\eta}=\frac{F_\eta N_r-F_r N_\eta}{F_r+N_r}<0,\qquad
\frac{d\log(J/q)}{d y'}=-\frac{1}{\eta\,d y'/d\eta}>0.
$$

Consequently a plateau strictly between the limiting values at $\eta=y$ and $\eta=0$ determines one $J/q$ by scalar inversion. No other plateau is attainable with finite positive multipliers. Since $q$ is shared by the compared joint and split states at each elevated $k$, the joint plateau must be higher for **every** partial decrease in their overlap. At $k=1.2$ and $\rho=0.1$, both changes are negative, yet $-70.09$ nM exceeds $-187.55$ nM. This ordering is more general than the sign separation for the reference shapes. If $q$ differs across conditions, it orders only $J/q$.

For a proposed common-exit mechanism, compare the inferred $\eta$ with $S\theta-d$. The general initial Detyr share of exit is $(d+\eta)/S$ by flux balance. This gives a direct test of the common-exit share when $\theta$ is independently known. Matching the share cannot establish a molecular cause.

## Numerical scale and limitations

For $k=2$ reduced to 1.6, the unrestricted plateaus at the matched concentrations lie strictly between 3.398314 and 3.607449 µM (rounded limits). At the calculated joint and split plateaus the inversion gives $J/q=7.65326$ and $2.55515$. The local logarithmic sensitivities are 23.78 and 10.81 per µM. Per 1 nM increase in the measured plateau, this is about 2.38% and 1.08% higher inferred ratios, respectively, to first order with everything else fixed. These sensitivities make no assumption about assay precision. They are distinct from the ability to resolve the sign. As $\rho$ approaches one, all plateaus approach $y$ and the inverse becomes ill-conditioned.

The inversion needs absolute concentrations, known $\rho$, the three half-saturation constants, equal linear assembly coefficients within a condition and verified equilibrium before and after the change. It requires no absolute maximum rates. Propagate uncertainty in inputs and in the plateau jointly through the constrained root. If the necessary calibration is absent, a plateau alone cannot estimate the exchange ratio. No KP1-R6 calibration was found. The [12 synthetic checks](../../results/cx003/step_checks.tsv) invert the output of the ODE integration using [normalized equations](../../src/plateau.py), omitting the generating multipliers from the inverse. This numerical agreement tests the calculation within the same model.
