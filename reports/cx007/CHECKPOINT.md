# Mechanistic model discovery · working checkpoint

14 December 2026. Branch `cx007/mechanistic-model-discovery` was absent at remote inspection. The verified parent is [3f4fe2a](https://github.com/LouisMlt/helix-research/commit/3f4fe2a826f3dbb104c13aa89c0f3129951305ef). Assignment SHA-256 `1b47f774164969062b09dae6cd89cfd0f02fac7d974e5bb176b7ddaf05cb10eb`. No change to other branches or prior reports.

## Opening protocol

What can give one selected genotype a treatment-specific disadvantage? Investigate both soluble tubulin and a lattice-dependent signal. Compare reversible buffering, turnover and adaptation with alternative chemistry and an observation model. Prune by physical constraints, seek a molecular contrast with real experiment-level measurements, and check PEtab Select against the actual data structure. No choice of survival curve to reproduce known directions. Freeze the prediction, whole-condition split and scoring before extracting any reserved measurements. Treat previous curves and all previously examined studies as prior knowledge.

All 109 parent manifest checks passed with `sha256sum --quiet -c reports/cx006/SHA256SUMS`. The [inherited correction](inherited.md) leaves that manifest intact. No new numerical measurements opened. Next inspect primary sources, metadata and backend support. Verify the last pushed SHA with `git ls-remote origin refs/heads/cx007/mechanistic-model-discovery`. Run `git rev-parse HEAD` and compare. Initial cgroup CPU reading 96.83 s. New scientific transfer zero. Limits 900 additional CPU seconds, 50 MB of scientific traffic, no GPU or incremental spending.

## Source inventory after verified dcaa3f2

Appendix A matches the superseding downloaded CX-006 report verbatim. See [evidence](evidence.tsv) and [access](access.tsv). Deng Fig. 3A–C and published prose have been seen. The Meiring source workbooks for Fig. 2 and Extended Data 2 have only been inspected for sheet and text labels. Numerical data in these sheets remain reserved. Goal is cross-drug prediction of F-actin from earlier RhoA readouts, alongside a separate test of protein turnover physics. PEtab Select 0.4.0, PEtab 0.8.2 and libSBML 5.22 were installed locally in an isolated environment. The base system lacks all three. No AMICI build. Next lock the exact switches, controls, estimands and loss. Approximately 1.4 MB of source traffic and under 60 CPU seconds so far. The public literature searches include unsuccessful queries.

## Analysis freeze after verified d740d82

[Protocol](protocol.md) fixes the eight models, log-normal working calibration on six independent-within-arm nocodazole experiment means and the error on whole paclitaxel conditions. Numeric workbooks remain unopened past text headers. New Deng control plots still reserved. Next implement PEtab v1 and the PEtab Select custom analytical adapter. Verify this freeze on the remote before extracting any reserved value. Environment probe via Python distribution metadata confirmed PEtab Select 0.4.0. Its top-level module lacks __version__.
