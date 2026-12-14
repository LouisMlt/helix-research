# Correction to the residence example

The [earlier report](../cx006/scientific-report.md) gives 0.632 for two equally weighted residence times of $0.1T$ and $1.9T$ at $a=b=1/T$. Integrating the two-step waiting time density $u e^{-u}$ in time units $T$ gives

$$
\frac12\sum_{u\in\{0.1,1.9\}} [1-(1+u)e^{-u}]
=0.2854649222074014.
$$

This matches the [unchanged numerical table](../../results/cx006/synthetic_residence.tsv). The value 0.6321205 belongs to mean $aT=10$ in the next row. The excess over deterministic residence at $aT=1$ is about 0.0212. The qualitative dependence on residence distribution remains, with a much smaller numerical contrast.
