# Helix · Mechanisms of PRMT5 inhibitor resistance

**Can resistant cells restore the same microtubule composition by different routes?** In a four-pool model, two mechanisms produce identical tubulin concentrations. A small change in detyrosination reveals the difference. One mechanism increases the amount of soluble tyrosinated tubulin at the new steady state. The other decreases it.

[Research paper (PDF)](reports/cx003/analysis.pdf) · [LaTeX source](reports/cx003/analysis.tex) · [Read online](reports/cx003/scientific-report.md) · [Numerical results](results/cx003/) · [Reproduce the study](docs/reproduction.md)

## A prediction from the model

Microtubules continually exchange tubulin subunits with a soluble pool. An enzyme can remove the terminal tyrosine from a subunit in a microtubule. A second enzyme, TTL, can restore it after the subunit returns to solution. A snapshot of these four pools can conceal how quickly the subunits move between them.

[![Five panels show the four tubulin pools, compensation limits, the region of opposite responses, a transient reversal and the activity ratios consistent with three measurement designs.](results/cx003/compensation.png)](results/cx003/compensation.pdf)

**Figure 1 · Calculated responses in the published proliferative-cell model.** [Vector PDF](results/cx003/compensation.pdf) · [Editable SVG](results/cx003/compensation.svg) · [Data behind the figure](results/cx003/) · [Full caption](reports/cx003/scientific-report.md)

- **A–B · How can composition recover?** On the *joint* route, assembly and both forms of disassembly accelerate together. On the *split* route, tyrosinated subunits leave the polymer more slowly and detyrosinated subunits leave faster. Both routes can restore polymer mass and composition. Adjusting TTL alone reaches a limit at a much smaller increase in detyrosination.
- **C–D · Which measurement distinguishes them?** Start with twice the reference effective detyrosination rate per substrate and lower it by 20% while holding all other rates fixed. From the same $3.524\,\mu\mathrm M$ soluble tyrosinated pool, the predicted late changes are **$+36.82\,\mathrm{nM}$ for joint acceleration** and **$-35.10\,\mathrm{nM}$ for split exits**. Both initially rise. An early observation can therefore give the wrong answer.
- **E · What if the soluble pools are unavailable?** Two stationary measurements can bound the change in effective activity. The answer depends on whether assembly stayed fixed or accelerated with disassembly. Open circles are mathematical limits. There are no experimental error bars.

The starting multiplier $k$ represents total effective detyrosination. Several enzymes and changes in substrate accessibility can contribute. The numerical interval and time scale come from the [Grignard et al. model](https://doi.org/10.1371/journal.pcbi.1010236) and remain uncalibrated in resistant lung cancer cells.

### What the mathematics adds

|Question|Deduction and assumptions|Inspect|
|---|---|---|
|Can every stationary pool and the modification flux agree?|Yes. At $k=2$ the two routes still differ almost threefold in gross polymer exchange.|[Matched states](results/cx003/matched.tsv) · [Derivation](reports/cx003/scientific-report.md)|
|Is the sign contrast specific to a 20% decrease?|For the reference shapes it holds for every strictly partial decrease starting in $[k_{\rm sep},k_J)$, approximately $[1.628,3.466)$. Below this interval the size of the change can matter.|[Sign proof](reports/cx003/sign-rule.md) · [Boundary](results/cx003/sign_boundary.tsv)|
|Can a single late response estimate exchange?|Given the initial pools, kinetic shapes and fractional change, it identifies the ratio of exchange to modification flux $J/q$. An absolute time scale still requires another measurement.|[Proof and sensitivity](reports/cx003/plateau.md) · [Numerical checks](results/cx003/step_checks.tsv)|
|How tightly can activity be bounded?|For matched polymer pools and total tubulin, common exits, fixed TTL and an exchange fold $g>1$, the effective activity fold satisfies $1<K<g$.|[Paired bounds](reports/cx003/paired-activity.md) · [Examples](results/cx003/paired_bounds.tsv)|

## What was measured in resistant cells?

In [GSE157715](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE157715), three mouse lung cancer derivatives selected for resistance to EPZ015666 had much higher *Stmn2* RNA and modestly higher *Matcap1* RNA than the parental vehicle group. **The resistant derivatives were profiled off drug.** Only the parental drug group received EPZ015666 during profiling.

|Mean RNA counts per million|Vehicle|Drug|R3|R6|R7|
|---|---:|---:|---:|---:|---:|
|Stmn2|2.48|7.51|194.34|129.93|122.98|
|Matcap1|14.64|16.28|21.50|17.13|18.69|

Each mean summarizes three libraries. Their biological independence is unresolved. The transcripts establish an expression pattern. They cannot establish protein activity, spindle location or an effect on tubulin exchange.

[RNA and kinetic report](reports/scientific-report.md) · [Observed RNA panel](results/expression.tsv) · [Earlier figure](results/figures/summary.svg) · [Model baseline](results/model_baseline.tsv) · [Sensitivity analysis](results/sensitivity.tsv) · [Protein evidence screen](results/supplements.tsv) · [Data provenance](data/README.md)

## What would establish the biological hypothesis?

**STMN2 and MATCAP.** One hypothesis is that STMN2 helps resistant cells tolerate altered spindle detyrosination during PRMT5 inhibition. Testing it requires attributing the catalytic change to MATCAP and separating its other functions. Under sustained treatment, selectively normalizing that activity would need to reduce mitotic errors **and** improve viable outgrowth preferentially in STMN2-deficient cells. A kinetic response alone cannot establish rescue. The [measurement audit](reports/cx003/measurement-audit.md) explains why existing imaging and neuronal measurements leave this question open.

**Therapeutic response.** Whether selection for resistance creates sensitivity to a second drug is a separate empirical question. It requires drug-response measurements in matched selected and control populations. Neither a transcript shift nor the kinetic sign test establishes a therapeutic vulnerability, durable response or patient benefit.

## Reproducibility and citation

[![Verify archived evidence and CX-003 calculations](https://github.com/LouisMlt/helix-research/actions/workflows/verify.yml/badge.svg?branch=research)](https://github.com/LouisMlt/helix-research/actions/workflows/verify.yml)

[Verification guide](docs/reproduction.md) · [CX-003 methods and tolerances](reports/cx003/reproduction.md) · [Source files and access limits](reports/cx003/sources.tsv) · [Citation](CITATION.cff)

Cite the exact commit used. Original software is licensed under [Apache 2.0](LICENSE). Original writing, aggregate results and figures are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party materials retain their own terms.
