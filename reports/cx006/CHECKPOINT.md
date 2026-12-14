# CX-006 · Recovery checkpoint for the extended investigation

**14 December 2026.** The [scientific report](scientific-report.md), [six-page drug-response note](response-note.pdf) and [five-page molecular note](note.pdf) cover distinct evidence. The [research branch](https://github.com/LouisMlt/helix-research/tree/research) and frozen manuscript are unchanged. No merge was made. This checkpoint follows a verified reconstruction of the complete scientific revision [b8554ce2e38a45c14ec8764d5d332d2764dd19a5](https://github.com/LouisMlt/helix-research/commit/b8554ce2e38a45c14ec8764d5d332d2764dd19a5) on [cx006/mechanistic-causality](https://github.com/LouisMlt/helix-research/tree/cx006/mechanistic-causality).

## Findings to preserve

- **One proposed common mechanism faces a quantitative challenge.** For the R6 lineage, consider an arbitrary monotone injury response for each genotype and any nonnegative common cost per condition. With daily negative log signal, the two dose anchors alone require at least 6.36 percentage points of reading allowance. At ten points, a continuous shared mechanism requires an intermediate paclitaxel dose with R6-to-derivative ratios of at least about 1.17 and 1.11 at once. The exploratory [lower-dose check](../../results/cx006/low_dose.pdf) then raises the necessary allowance to 10.72 points. All six orders of the three conditions fail at ten points. The weaker endpoint-scale restrictions admit a fit. The plotted means have no identified joint sampling uncertainty. [Proof](axis.md) · [Figure](../../results/cx006/axis.pdf)
- **Proliferation and mitotic delay.** A stable ordering of division opportunities cannot produce both drug directions under monotone inhibition. An equal-vehicle growth model at the dilution-derived scale needs about 84 and 70 extra minutes per generation for delay alone. The 6.90 min pooled U2OS delay after MATCAP RNAi is only a comparison. Vehicle growth, metabolism, productive yield and cycle variability can change the conclusion. [Growth analysis](growth.md)
- **Acute combinations.** Five cells of one displayed Bliss matrix remain beyond the 25-point static mixture ceiling over 360 image readings plus a five-point allowance. An independent algebraic restriction on two invariant profiles fails away from the peak. The matrix lacks paired deletion arms and sampling variance. Calibration and time dependence matter. [Proof and alternatives](mixture.md) · [Figure](../../results/cx006/response.pdf)
- **Human systems.** Both prespecified paclitaxel directions in Fu et al. are small and positive. The lowest dose, 100 nM, cannot resolve the mouse prediction. In other systems the phenotype of MATCAP loss depends on the VASH background and timing endpoint, and the GEF-H1 redistribution seen with paclitaxel is absent at comparable magnitude after MATCAP overexpression. [Screen](../../results/cx006/human_drugs.tsv) · [Intervention analysis](bridge.md) · [Figure](../../results/cx006/transfer.pdf)
- **Original molecular tests.** Under common exposure, the excess after precleavage obeys $Q-C=(b/a)D$. The frozen Fig. 3D to Fig. 4H comparison gave normalized RMSE 0.0818 at 100 s versus 0.1688 and 0.2183 for fixed comparators. The advantage disappeared at 5 s with last-frame normalization. The Taxol/PelA association ratio 3.798 cannot be assigned directly to catalysis. The renewal prediction depends on two unmeasured timing inequalities. The original 28 result files are byte-identical to the first molecular release. [Demonstrations](derivations.md) · [Substrate](../../results/cx006/substrate.pdf) · [Synthetic renewal examples](../../results/cx006/residence.pdf)

The report corrects the earlier assignment of resazurin to the murine Fig. 4 curves. RealTime-Glo is the Methods default. Two provisional Lopes Fig. 6I bar positions were SD caps. The corrected fill heights and midpoint sensitivity are documented in the [intervention analysis](bridge.md). No experimental validation of compensation, unique mediation or therapeutic benefit follows.

## Sequence of recoverable revisions

The branch began at verified `research` revision `5e578bfa293893bd4817f3987ea4cb9c7e06225e`. The assignment SHA-256 is `4451ef64a74c858e4c17851a178638c487a77ec4b8020fd452170ee6dd0234ed`. The [reuse ledger](reuse.tsv) records verified inputs from earlier branches. Old revisions of this file preserve provisional decisions and open questions at each stage.

| Milestone | Revision |
|---|---|
| Molecular hypotheses, constraints and scoring frozen before numerical product evaluation | [fa26437](https://github.com/LouisMlt/helix-research/commit/fa2643734b0f3db20da7a883f5f7a68ab807b9f9) |
| First numerical molecular evaluation | [2fbc1e4](https://github.com/LouisMlt/helix-research/commit/2fbc1e4c070cc59c50582b61aaa3802d33ac1db2) |
| Original report, two independent replays and molecular checkpoint | [eddb1e4](https://github.com/LouisMlt/helix-research/commit/eddb1e4016571dfcd4ccfe455d4a220e6dbb18cd) |
| Human and mouse comparison rules before numerical screen extraction | [9aff27e](https://github.com/LouisMlt/helix-research/commit/9aff27ec268489fd0488052600a8fdfc5c5a229d) |
| Human screen results and mixture rules before color matching | [af4951f](https://github.com/LouisMlt/helix-research/commit/af4951fc5d0656786f561d8e582b58d70e514e62) |
| Mixture bounds and rank test | [9974da0](https://github.com/LouisMlt/helix-research/commit/9974da094ec328d4bd220bc5d394cafc3f642626) |
| Growth constraints and recovery contrast | [e780c19](https://github.com/LouisMlt/helix-research/commit/e780c194b9d33ae58f6d0daa35782d661873bf41) |
| Rules for independent source measurements | [bd42df7](https://github.com/LouisMlt/helix-research/commit/bd42df761a2d10d14effb9f66e32e36799402a46) |
| Timing, molecular perturbations, midpoint correction and downstream signal | [d816b5b](https://github.com/LouisMlt/helix-research/commit/d816b5bee6c5702e3abec47b9bc8018e3fd2b536) |
| Exploratory shared pathway prediction after seeing the anchors | [84593db](https://github.com/LouisMlt/helix-research/commit/84593db808070e94c4b4e81cac5e68ff3e6326d5) |
| Initial integrated report | [fc2a08f](https://github.com/LouisMlt/helix-research/commit/fc2a08f2fa0446607b5c589bc5a6ac8442e050bf) |
| Additional 1 nM comparison, three-condition proof and independent linear programs | [edb1f74](https://github.com/LouisMlt/helix-research/commit/edb1f74396927d159c815d3a6be86e56f7ad84be) |
| Revised report, vector figure and six-page note | [18064f5](https://github.com/LouisMlt/helix-research/commit/18064f53550fe1373e4c275e855cd859a42e7e27) |

## Resume from GitHub

Read the [reproduction guide](reproduction.md), [source evidence](phenotype-constraints.tsv) and [original molecular ledger](constraints.tsv). From a new directory with the [recorded environment](../../environment/requirements-cx006.txt) and pdfLaTeX, run

```bash
git clone --branch cx006/mechanistic-causality --single-branch https://github.com/LouisMlt/helix-research.git
cd helix-research
git rev-parse HEAD
sha256sum -c reports/cx006/SHA256SUMS
bash scripts/cx006.sh --fetch
bash scripts/cx006-note.sh
python3 -m unittest discover -s tests -v
sha256sum -c reports/cx006/SHA256SUMS
git status --short
```

With all 26 verified cache files, use `bash scripts/cx006.sh --input DIRECTORY` instead of fetching. A fresh retrieval uses 5,415,247 verified source-body bytes. No raw publisher downloads are committed. The ordered injury model and its tests can be replayed directly from committed summaries with `python3 -m src.cx006_axis` and `python3 -m unittest discover -s tests -p 'test_cx006_response.py' -v`. Stop on a changed source digest and compare versions. Preserve [the original protocol](protocol.md) and [the extension rules](phenotype-protocol.md). Further use of previously examined numerical contrasts is exploratory.

**Verification.** A fresh clone from GitHub at `b8554ce` passed all 109 [integrity checks](SHA256SUMS). We moved the entire result directory and both saved notes aside before rebuilding from the digest-verified cache. All 51 tables, six figures in PDF/SVG/PNG and both compiled notes matched exactly. The clean working tree, all 109 hashes and the 36 and 9 inherited manifest entries were verified after rebuilding. All 30 targeted tests and all 49 repository tests including those 30 passed locally. The [workflow](../../.github/workflows/verify.yml) runs automatically on pushes to `research` only. The checkpoint itself and its enclosing manifest are excluded from the hash list.

**Resources.** [Original ledger](access.tsv) plus [extension ledger](additional-access.tsv) account for 19,500,469 and 5,060,562 measured bytes respectively. The total is 24,561,031 against 50 MB, excluding Git and network-layer overhead. No new dependency installation, private data, GPU or incremental spending. This replay used 10.49 CPU seconds for tables, targeted tests and figures, 1.44 for both notes and 1.54 for the full suite. Peak child memory was 182,864 KiB. Earlier workspaces used about 50 CPU seconds combined. The current cgroup counter was about 86 seconds through the fresh replay, including unrelated activity and part of an earlier replay. Even counting the full reading again, combined use through verification was below 150 of the allowed 900 CPU seconds.

## Remaining discriminating evidence

1. Can run-resolved dose data confirm the three contrasts, the time scale and the lower-dose cap reading? Raw controls and per-cell signal would distinguish changed growth or assay gain from a pathway effect. The available print has broad dispersion, and the requested mouse supplement was inaccessible.
2. In matched resistant backgrounds, is there abnormal local catalytic output whose selective normalization restores both alignment and productive outgrowth preferentially and absolutely after STMN2 loss, with recruitment and PRMT5 suppression preserved? The acute combination and human selection screens cannot answer this.
3. Do subunit histories satisfy the renewal inequalities? Can calibrated tail signals preserve the common-exposure shape and order predictions when preparation identity is resolved? Keep the taxane liability separate from the proposed compensation until the two are linked by evidence.
