# External check and analytical consequence · 18 December 2026

[Lock](scale-lock.md) at `7b94f232a6773037f42f38f7a760c6799f8b27ab`. [Fig. 2d](https://pmc-oa-opendata.s3.amazonaws.com/PMC12829991.1/elife-104528-fig2.jpg) from Caudo et al. (2025), CC BY 4.0, estimated daughter fraction CV from cytoplasmic tracer dilution. In the 735 by 521 JPEG the 0 and 20% axis marks are near rows 490 and 344. Read bar tops 358, 401, 382 (Caco2), 487, 463, 487 (HCT116), 411, 412 (CCD18Co), approximately 18, 12, 15%, <1, 4, <1%, 11, 11%. Replicate medians 15%, <1%, 11%. Even +2 points falls below the 19% comparison floor. **Reject** the proposed bulk cytoplasm analogy for 24%. This supports the skeptical forecast. No error-bar or independence assumption required. Source-data ZIP directory and five cytometry fit tables examined via byte ranges. They supply generation-specific fits or original measurements rather than a table of the eight plotted coefficients. Retain the declared graphic readings. Source digest `cafig` in [ledger](access.tsv).

This measurement concerns unequal **amounts** and can reflect volume. It does not show comparable CV of protective activities. A realistic null has nearly equal concentration. Hitomi et al. (2021) Figs. 1–2 document a second boundary, unequal co-enrichment of signalling proteins under particular conditions in glioblastoma. Their 10–15% incidence is not a CV. Neither study identifies the pulse–template association. Explore lower CV, and earlier checkpoints where maternal activity can dominate before substantial synthesis. These are sensitivity analyses after the scale check. No holdout claim.

### Which constraint matters?

Write $z$ for the central activity at fixed total, $\beta=1-r$ for the expression per new copy, and $w=\beta(a+b)/2$. The spread exchange uses $c=\beta(a-b)/2$ in activity units, with $s=-a,b$. Write $F$ for the active offspring function and $V$ for continuation after the daughter's decision, indexed relative to the midpoint. Let
$$
J(z)=\tfrac12[F(z+\ell)+F(z-\ell)-F(z+d)-F(z-d)].
$$
With equal weights, the advantage of putting the wider spread on **small** rather than large gaps is exactly
$$
4\Delta=[V(b)-V(a)]J(z+w)-[V(-a)-V(-b)]J(z-w).
$$
It depends on the marginal value of preserving reproductive output on the two sides. With $V(s)=\exp(us)$, $u>0$, and $F(z)=A-C\exp(-\lambda z)$ with $C,\lambda>0$, the sign is $u-\beta\lambda$. A more saturating response reverses which lineages benefit. At equality the entire pairing drops out because multiplying the missing response by the tilted value cancels the new copies. No small-noise expansion is involved.

Conversely, on an interior continuous range with arbitrary small exchanges and $\beta>0$, invariance for *all* spreads forces $F''(z+w)e^{2uw/\beta}=F''(z-w)$ by taking vanishing widths. Thus $F''$ is proportional to $e^{-uz/\beta}$. A linear term is invisible to this particular comparison, but the first signed exchange detects it through $a\sinh(ub)-b\sinh(ua)$. The exponential plus constant is therefore the exact exceptional family for universal coupling independence with this continuation. Discrete and non-exponential continuations require separate evaluation. The slope $u$ from copy tilting need not equal the slope of actual continuation. Use the actual finite recursion to avoid that substitution.
