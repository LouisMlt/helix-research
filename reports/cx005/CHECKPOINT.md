# CX-005 · Causal identification checkpoint

**Evidence and calculations complete for review, 13 December 2026.** [Scientific report](scientific-report.md) · [Figure](../../results/cx005/evidence.pdf) · [Source ledger](access.tsv) · [Reproduction guide](reproduction.md) · [SHA-256 manifest](SHA256SUMS)

## Scientific status

The proposed STMN2-dependent correction of mitotic errors and outgrowth remains unidentified. Two derived knockout clones support STMN2 dependence of the resistance phenotype in their native MATCAP setting. Two causal models agree on available interventions yet disagree on a selective correction in deficient cells. The DU145 counts and separate human MATCAP source measurements answer narrower questions. The countermodels are synthetic. Collateral paclitaxel sensitivity remains separate.

The key missing evidence is matched outgrowth and error data for both STMN2 states and both MATCAP policies in an established resistant background with equivalent PRMT5 suppression. The status of a public Fowler knockout RNA accession and candidate scores for the A549 and pancreatic screens remains unresolved. Those files alone would leave the joint contrast unidentified. See the report for scope, assumptions and falsification criteria.

## Recover the work

```bash
git clone --branch cx005/causal-identification --single-branch https://github.com/LouisMlt/helix-research.git
cd helix-research
git rev-parse HEAD
sha256sum -c reports/cx005/SHA256SUMS
python3 -m unittest discover -s tests -p test_cx005.py -v
```

The tests use the published summaries and NumPy. To rebuild with the environment in the [guide](reproduction.md), run `bash scripts/cx005.sh --input DIRECTORY` on a verified cache, then check the manifest again. A new copy without the cache can use `bash scripts/cx005.sh --fetch` with 17.39 MB of source responses in a fresh budget. The original source budget has insufficient headroom for a second complete download. Keep any raw inputs outside the tracked tree. Source inventories are date-specific.

## Recovery history

The branch was created after checking the remote for collisions, from the then-current public research commit `5e578bfa293893bd4817f3987ea4cb9c7e06225e`. Assignment SHA-256 `7cda3394bb1e978d2ece092641b3ad2a01e0616bc79f4fdc02e1a8027b30f593`. The chronology is recoverable from the remote branch.

| Revision | Preserved evidence |
|---|---|
| `d38612f` | Target population, effect scale and four sign conditions before source screening |
| `7a63043` | Intervention inventory and normalization specification before extracting the DU145 responses |
| `8b4bdfe` | Reproducible coverage checks, relative guide effects and source workbook summaries |
| `7259613` | Exact counterexample, tests and extended access ledger |
| `43e8814` | Complete calculations, driver and three renderings of the original evidence figure |
| `75987f4` | Source-level assessment and outcome definitions |
| `817fd22` | Quantitative synthesis, causal models, selection diagram and criteria for falsification |
| `41423caa2c5c86b06a7f1d87b9c426191a27a0bb` | Complete scientific files, tests and integrity manifest used for the clean replay |

## Verification

A fresh Git archive of the last scientific revision passed all 19 CX-005 digest checks before and after the offline rebuild. The five targeted tests passed. The driver took 3.59 CPU seconds with peak child resident memory of 125,868 KiB. All 24 tests on this branch passed in the full unit suite. Both prior result manifests were unchanged and passed their checks. No assets from the separate drug-response branch were imported. See the [transfer accounting](reproduction.md) for measured source bytes and the limits of cumulative CPU measurement.
