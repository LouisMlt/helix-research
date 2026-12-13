> **Historical record.** The text below records the CX-003 review checkpoint at [76b160f](https://github.com/LouisMlt/helix-research/tree/76b160f42749b4ec25c511a271e92acffd82c6bf). The analysis has since been integrated into the public research branch. For the current verification commands use the [reproduction guide](../../docs/reproduction.md).

# CX-003 research checkpoint

**State** — Scientific analysis complete for independent review. The calculation is reproducible offline. The parent STMN2–MATCAP causal claim remains open. Work is isolated on `cx003/compensation-discrimination` in [Helix](https://github.com/LouisMlt/helix-research), based on `e76c94c790623c46cb79bc1fc3994c602c1c2caa`. Do not merge before scientific review. Preserve `research` and the frozen manuscript. Public material excludes the briefing files and raw data.

## Completed

- [Report](analysis.pdf) and [LaTeX](analysis.tex), [online paper](scientific-report.md), [Figure 1](../../results/cx003/compensation.pdf) and [all tables](../../results/cx003). The supplied joint proposal was verified independently by the flux-share calculation and numerically from the pinned laws.
- [Sign theorem](sign-rule.md) for all strictly partial isolated decreases in the stated initial interval. Selective exits match all four joint pools and modification flux. The late soluble Tyr changes at $2\to1.6$ are $+36.82$ and $-35.10$ nM. Early sampling can reverse the interpretation.
- [Single-plateau inversion](plateau.md) orders $J/q$ even when the changes have the same sign. The result requires known fractional step, starting concentrations and half-saturation constants. An absolute clock remains unidentified.
- [Paired bounds](paired-activity.md) reproduce R007 and extend the linked-scale argument to measured joint exchange. [Measurement audit](measurement-audit.md) records why the three targeted studies do not test the prediction. No repeat RNA analysis, earlier simulation sweep or data fitting.

## Clean reproduction on 13 December 2026

A fresh local clone at `8c7bb27901e3dc6bd6ae9ce8fd466111aa38a069`, with new Matplotlib and TeX caches, rebuilt all ten tables, all three representations of the figure and the nine-page PDF byte for byte. All 36 file checksums passed before and after the build. Nine focused tests, the original nine-file checksum check and the original flux-conservation and drift-rejection tests passed. No tracked changes resulted. The build used 8.79 CPU seconds and peak child RSS of about 125 MiB. The binary patch applied in check-only mode against the pinned base. This confirms computational reproducibility in the same software environment. Empirical validation remains outstanding.

## Resume in a fresh checkout

```bash
git clone --branch cx003/compensation-discrimination --single-branch https://github.com/LouisMlt/helix-research.git
cd helix-research
git rev-parse HEAD
sha256sum -c reports/cx003/SHA256SUMS
bash scripts/cx003.sh --tex
sha256sum -c reports/cx003/SHA256SUMS
git status --short
```

Use the [recorded environment and numerical checks](reproduction.md). Omit `--tex` to skip only PDF compilation. No external files are required for recalculation. The analysis uses the same cumulative resource allowance across sessions. Measured response bytes, solver tolerances and CPU estimates are in the notes. No further searches or repeat analyses are needed for this assignment.

Relative to the base the changes are the README entry, `src/{compensation,compensation_figure,cx003,paired_bounds,plateau}.py`, `tests/test_compensation.py`, `scripts/cx003.sh`, `reports/cx003/` and `results/cx003/`. The feature branch includes the full cumulative diff. Inspect it using `git diff --stat e76c94c HEAD`. For an exported patch, check applicability against the pinned base using `git apply --check CX003.patch` in a clean checkout. Existing verification modes are unchanged.

## Open scientific questions

1. Can the available soluble pools, kinetic shapes and effective TCP change be calibrated independently in matched on-drug resistant cells? The reference model is uncalibrated in that setting.
2. Does the post-change plateau resolve the sign after allowing for shared measurement uncertainty, drift, sequestration and changes in other rates? If those assumptions fail, a disagreement need not identify the responsible mechanism.
3. Is the change attributable to MATCAP and STMN2, and does selective normalization preferentially improve both mitotic fidelity and outgrowth in deficient cells? That causal comparison remains missing. No global mathematical priority claim is made.

For further authorized scientific work, continue from the remote tip. Record intermediate results and unresolved questions here, push incremental commits to this branch only and compare the remote head with local HEAD before ending. Do not force-push.
