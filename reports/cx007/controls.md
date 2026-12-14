# Transfer fails within the same paper

[Original question](protocol.md) · [four-hour proof](loss.md) · [transfer](../../results/cx007/control_transfer.tsv) · [shape](../../results/cx007/control_shape.tsv)

After the Fig. 3 analysis was pushed at [d26c3d8](https://github.com/LouisMlt/helix-research/commit/d26c3d88d7ac0b6c6ce81a770ede3bae717ffcdd), the four previously unread CHX-only series were inspected in [Deng et al.](https://doi.org/10.1083/jcb.202502192) Fig. 1. Their 1, 2 and 4 h readings come from the right-hand plots, normalized to time zero. We did not fit to the gel images.

| Target | 1 h | 2 h | 4 h | RMSE using Fig. 3 | RMSE using 2 h half-life | Minimum shape allowance |
|---|---:|---:|---:|---:|---:|---:|
| 1B U2OS | .759 | .475 | .134 | .117 | .075 | .079 |
| 1E induced neurons | .677 | .456 | .218 | .139 | .036 | .002 |
| 1G U2OS | .892 | .637 | .442 | — | — | .058 |
| 1I induced neurons | .849 | .582 | .328 | — | — | .060 |

The paper reports the two-hour summary based on the targets, so this simple reference has prior information. None of these trajectories gives an independently replicated half-life. In 1B, 1G and 1I even the approximate one-SD boxes miss the admissible region. In particular, 1G and 1I have unusually small first-hour losses. For 1G an instantaneous mixture predicts $v\ge m^2=0.796$, versus 0.637 read. The exact SDs at overlapping points are uncertain. A change to the same early shape in untreated chases undermines any attempt to ascribe a lag uniquely to PTX. The main four-hour test retains value as a within-run diagnostic.

## Additional exploratory test using inhibitors on the same image

Figs. 1F–I show CHX plus Autophinib (10 µM), bafilomycin A1 (200 nM), MG132 (5 µM) or TAK-243 (200 nM). These previously unscored arms became visible with the control figure. We read all four endpoints per system at 4 h, $n=3$ per treatment, using one CHX control per plot. The duplicate control lanes are repeat loadings. The analysis below was devised **after** inspection.

If each molecule present at baseline contributes one equal signal unit while retained, let $X,Y,C$ be its binary retention under each of two interventions and CHX alone at that time. A common starting population, no new synthesis and fixed detection are essential. Even allowing harmful effects and arbitrary dependence, the fraction retained by either intervention individually and lost on CHX must obey

$$
P(X=Y=1,C=0)\ge\max(0,E[X]+E[Y]-1-E[C]).
$$

This follows by bounding the complement by a union. It requires no combined arm. With independent absolute allowances $e$, subtract $3e$ inside the maximum and first check whether each signal interval meets $[0,1]$. A disjoint assignment requires allowance at least the largest of zero, the overflow above one and one third of the central excess.

* U2OS MG132, TAK-243 and CHX alone read 0.804, 0.973 and 0.442. At least 0.335 of the initial signal must have overlapping protection in the idealized model. At ±0.05 the bound is 0.185.
* Neuronal readings 1.036, 0.682 and 0.328 include an impossible central retention. We leave the central result undefined. At ±0.05 the lower bound is 0.240. TAK-243 and MG132 also reverse their order between systems, even allowing ±0.05. A single transferable ordering of their effectiveness fails.
* Neuronal bafilomycin A1 and MG132 give a lower bound of 0.065 at ±0.05, zero at ±0.10. Autophinib forces no such overlap. These negative results matter. Separate routes and assay perturbation remain possible.

The known ubiquitin–proteasome pathway makes overlap plausible. These are bounds on potential outcomes over a common initial pool, **not** evidence for simultaneous occupancy, pharmacological synergy, sequence of action or an identified shared substrate. Indirect behavior, inhibitor efficacy and the abundance above one are reasons to test the readout model first. Track a pre-existing, linearly measured cohort and check whether either apparent protection vanishes when synthesis and epitope effects are separated.

[Manual readings](fig1.tsv) · [additional markers](inhibitors.tsv) · [all four-hour signals](../../results/cx007/inhibitors.tsv) · [all pairs](../../results/cx007/shared_loss.tsv)
