# Does it matter which mother gets the second error?

Post-score theory and prospective prediction. No observation here is a randomized redistribution experiment.

## A contrast that isolates discrete curvature

Use the measured Cal51 eribulin-alone distribution as reference, $d_0=0.17333$ with 82.51% of mothers at $K=0$. Consider two hypothetical, otherwise matched changes to the anaphase histogram. Move mass $a$ from zero to one misalignment (dispersed) or mass $a/2$ from zero to two (concentrated). In both arms the mean rises by $a$ chromosomes per mother. Preserve the existing upper tail. Match timing, spindle history, cell state, identity distribution and scored daughter weights. Distribution changes alone must be sufficient for the fitted law.

For any monotone trigger $f$ with $f(0)=0$ and $m_0=E_0 f(K)<1$, the frozen forecast gives

$$d_\mathrm{concentrated}-d_\mathrm{dispersed}
=\frac{a(1-d_0)\theta}{2(1-m_0)}[f(2)-2f(1)+f(0)].$$

All positive prefactors cancel for the sign. Any increasing downstream response to the same scalar burden preserves this ordering, with ties under saturation. An additive mean-only rule predicts equality. A threshold at two has curvature $+1$. The independent-loss model $f(k)=1-(1-\pi)^k$ has curvature $-\pi^2$ for every $0<\pi\le1$. Even dependence between losses preserves the weak sign if each opportunity has the same marginal and lethality needs at least one loss. The curvature is then minus the chance that both losses occur. A positive contrast would challenge that entire class under the stated matching, without establishing a particular target.

At $a=0.50$, the two-misalignment model predicts **17.33% vs 29.94%**, dispersed then concentrated. Independent loss at $\pi=1/2$ predicts **30.78% vs 27.42%**. The all-or-none any-misalignment comparator predicts 38.72% vs 28.03%. The two leading models thus differ by 15.97 pp in the contrast. [Simulation](../../results/cx008/discriminator.tsv) · [Deletion and upper-bin sensitivity](../../results/cx008/discriminator_stress.tsv). These are hypothetical consequences of fitted laws. The balanced contrast extrapolates, especially to many exact singlets. No evidence that a specific drug produces the required histograms.

## Can existing data decide the sign?

Use a different observational family. For pair $j$ and inhibitor status $i$, let

$$D_{ji}=\alpha_j+\sum_{k=1}^3 \beta_k \Pr_{ji}(K\ge k),\quad
\alpha_j,\beta_k\ge0,\quad\alpha_j+\sum_k\beta_k\le1.$$

This describes a common monotone, piecewise-constant risk response through the top-coded third bin plus a different baseline per matched pair. It assumes equal effective mother and daughter weights. No independent drug-specific slope. Minimize the maximum absolute error on **both** arms of each pair. The [four drug pairs](../../results/cx008/monotone.tsv) need only 0.95 pp. Including the four corresponding vehicle pairs requires 2.30 pp. This is a retrospective compatibility calculation, with dependent observations.

At uniform tolerance 2.5 pp, constrain every one of the 16 arm errors and optimize the contrast $0.25(\beta_2-\beta_1)$ in both directions. The [sharp range](../../results/cx008/curvature.tsv) is **−9.18 to +4.01 pp**. Endpoints are attained by nonnegative jumps approximately $(0.3673,0,0.1320)$ and $(0.1894,0.3496,0.0589)$. At 5 pp it expands to −13.05 to +16.28 pp. This is a deterministic stress set in another model class, not a confidence interval for the two frozen models. Even accurate arm fits leave both biological signs possible.

## What would break the interpretation?

* If $w$ is the relative number of recorded daughters of triggered mothers, a binary mother fraction $m$ becomes $T_w(m)=wm/(1+(w-1)m)$. Under the same tilt in both arms the extra exposure is multiplied by $w/[1+(w-1)m_1]$. It cannot generally be absorbed into a common coefficient. [Refitting under tilt](../../results/cx008/daughter_tilt.tsv) with $w=2/3$ gives errors of 6.65 and 8.56 pp in the original cancer tests. If the class yields differ across arms even the sign can change.
* The linear transfer is phenomenological. If only newly triggered units can contribute extra death and units have equal weight, monotone nesting requires $d_1-d_0\le m_1-m_0$. Scribano vehicle vs inhibitor gives 11 pp more deaths with only 5 pp more mothers at $K\ge2$. The [required coefficient](../../results/cx008/background.tsv) is 2.24, outside its allowed range. Window, scoring, additional effects or a different trigger matter.
* To test the sign directly, retain mother identifiers, actual misaligned chromosomes and eventual segregation, elapsed time, every daughter and next division. Prespecify independent movies, a common follow-up horizon with competing events, stable drug background and comparable geometry, mitotic duration and lineage. Estimate death and continued outgrowth separately. A standardized contrast between matched records with zero, one and two errors can estimate the descriptive curvature. A causal redistribution claim additionally needs exogenous variation in grouping, overlap, unchanged total burden and no direct difference in death pathways. If these conditions fail, the matched contrast is descriptive only.
