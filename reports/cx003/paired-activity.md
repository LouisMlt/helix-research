# What can two stationary pool measurements say about activity?

## Shared restrictions from R007

R009 supplied the common-exit obstruction and reconstruction. The independent R007 audit established that, at positive fixed assembly, TTL, total and effective TCP, $f(u)$ crosses every target in $(0,1)$ exactly once. It also sharpened feasibility and bounded the activity ratio. We use its results without repeating the proof audit.

For conditions $i=0,1$, write $A_i=a_i p$ (R007's $\alpha_i$), $V=V_{\rm TTL}$, $h=K_{m,\rm TTL}$, $G_i=G_Y(X_i)+G_D(Z_i)$, $\theta_i=G_D(Z_i)/G_i$ and $U_i=u_i/a_i$. To avoid confusion with the soluble fraction $s=d/S$ use $\sigma_i$ for R007's saturation $s_i$. The rate ratio $K=k_1/k_0$ uses condition indices. The constant called k1 in code is $\lambda$, not an indexed multiplier. In particular $q_1/q_0=KX_1/X_0$.

For common exits the per-state condition for *some* positive multipliers is
$$
M_i=S_i\theta_i,\qquad 0<d_i<M_i,\qquad
f_i m_i<b_i<f_i m_i+(1-m_i)\theta_i .
$$
The two inequalities are equivalent for interior $m_i,f_i$. Mere positivity of the pools does not ensure a positive cycle flux. This is R007 Eq. (3). The upper endpoint is precisely the CX-003 singular concentration $d_*$ expressed as a bulk fraction. It does not impose a universal cap on the split-exit family.

Put $C_i=v_i V/A_i$ (µM) and $\sigma_i=q_i/(v_iV)$. The shared-shape balances imply
$$
M_i=C_i\sigma_i+h\frac{\sigma_i}{1-\sigma_i},\qquad
\sigma_C(M)=\frac{2M}{C+h+M+\sqrt{(C+h+M)^2-4CM}} .
$$

At **unchanged assembly and TTL**, one unknown $C$ applies to both conditions. R007 Eqs. (5)–(6) give, with $\Phi(M)=M/(h+M)$,
$$
K=\frac{X_0}{X_1}\frac{\sigma_C(M_1)}{\sigma_C(M_0)},\qquad
\frac{U_1}{U_0}=\frac{S_1G_0}{S_0G_1}.
$$
The closure of admissible $K$ has endpoints
$$
\frac{X_0}{X_1}\frac{M_1}{M_0},\qquad
\frac{X_0}{X_1}\frac{\Phi(M_1)}{\Phi(M_0)}.
$$
Sort these two numbers. Both endpoints are excluded at finite positive $C$ for unequal $M_i$. Equal $M$ gives the singleton $K=X_0/X_1$. If only $C$ is invariant and TTL can change, the right side for $K$ instead measures $(k_1/v_1)/(k_0/v_0)$. Independent nuisance values in the two conditions destroy the restriction.

**Simulated illustration.** With common exit only at restored $f$ and reduced $P$, $M_0=0.989460747$, $M_1=0.836499433$ µM, $X_0/X_1=2.357573656$. We recover
$$
1.993114970<K<2.104523538,\qquad K(V/p)=2.000000000 .
$$
Small last-digit differences from the supplied arithmetic reflect solving with unrounded equilibria. With the same restrictions but *both* $P,f$ restored at the same $T$, $K=1$ exactly. No elevated effective TCP is compatible. Neither example estimates experimental precision.

## Extension for joint exchange with an observed fold

For equal $T,P,f$, fixed shapes, common exits and invariant TTL, suppose $g=J_1/J_0=a_1/a_0=u_1/u_0>1$ is measured but absolute rates and soluble Detyr are unknown. Both states have the same $M$ and $X$. There is still just **one** unknown scale. Now $C_0=C$ and $C_1=C/g$. Thus
$$
K(C)=\frac{\sigma_{C/g}(M)}{\sigma_C(M)},\qquad \boxed{1<K<g}.
$$
This is a CX-003 extension of R007, with sharpness conditional on unrestricted positive $C$ and no other kinetic calibration. To prove it, define
$$
E(C)=-\frac{\partial\log\sigma_C}{\partial\log C}
=\frac{C}{C+h/(1-\sigma_C)^2}.
$$
Since $\sigma_C$ decreases, $E$ increases strictly. Hence $d\log K/d\log C=E(C)-E(C/g)>0$. As $C$ tends to zero both saturations tend to $\Phi(M)$. As $C$ tends to infinity $C\sigma_C\to M$. The limits of $K$ are 1 and $g$. Every interior value is achieved once by continuity. For each such $C$, choose a positive basal assembly scale, set shared TTL from $C$, take $u_i=A_i S/G$, $d_i=h\sigma_i/(1-\sigma_i)$ and $k_i=vV\sigma_i/L(X)$. They realize both equilibria with the required fold. Further measurements such as $d_i$ restrict this set. For the joint example $g=2.995223246$ and the calibrated $C_0=7.907438162$ µM again gives $K=2$. In contrast, raising TTL violates shared $v$ and splitting exits invalidates the common $\theta$ balance. Neither bound should be applied to those cases.

## Using the bounds

Use a joint region for absolute $T_i,P_i,f_i$, assay recovery, shared shape constants, flux ratios and independent effective activity information. Keep calibration, identities and covariances paired. Test whether **any** admissible pair and shared nuisance scale reproduce the activity measurement and the required direction of $U$. Disjoint outer ranges suffice to exclude a family. Overlap need not imply joint feasibility. Even the fixed-rate result can be used with unequal measured $f_i$ or $T_i$, whereas the joint $1<K<g$ result above assumes exactly matched $T,P,f$. Equality of measured means cannot be assumed from an insignificant difference. For departures from exact matching use the general two-state formula with $C_i$ linked by the measured assembly fold and recompute feasibility over the joint region.

R007 also identifies two important controls. First, the stationary relation for $M$ requires adding $(\dot B+\theta\dot P-\dot Z)/A$ in a drifting state. A flat bulk signal alone is inadequate. Second, at an initial equilibrium the slope ratio $\delta\dot Z/\delta\dot P$ is $\theta$ for an isolated common exit step and $d/S$ for an isolated assembly step. It is undefined for the isolated TCP step used here, which leaves $\dot P(0^+)=0$. This motivates the distinct soluble response test. No numerical uncertainty region was invented.

[Paired calculations](../../results/cx003/paired_bounds.tsv) · [Main report](scientific-report.md)
