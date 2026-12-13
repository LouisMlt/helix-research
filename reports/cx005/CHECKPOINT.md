# CX-005 · Provisional causal identification

Started from the verified default research branch at 5e578bfa293893bd4817f3987ea4cb9c7e06225e on 13 December 2026. Branch cx005/causal-identification was absent at the starting ref check. Preserve all prior evidence and keep therapeutic screen work separate. The brief's SHA-256 is 7cda3394bb1e978d2ece092641b3ad2a01e0616bc79f4fdc02e1a8027b30f593.

**Target fixed before source screening.** Restrict to established resistant KP1-R6 cells under sustained, verified PRMT5 suppression. Compare native versus selectively normalized local MATCAP catalytic output at intact and deficient STMN2. Use an additive contrast on expected viable descendant count per starting cell at a common fixed follow-up, and separately the fraction of tracked first mitoses with a prespecified congression error. Report mitotic entry separately because survival and entry can change the risk set. Require absolute improvement in deficient cells as well as a positive differential outgrowth effect and a negative differential error effect. Taxane response is separate. Whole-gene deletion cannot stand in for selective normalization.

**Next.** Check public intervention coverage, publication status, guide labels, comparator and usable effect estimates before any quantitative extraction. A missing target, hit-list omission, or inaccessible table is never a measured null. Do not rank genes or estimate the interaction from single-gene screens. Construct time-indexed causal alternatives and explicit nonidentification witnesses if the required joint intervention is absent. Preserve the 50 MB and 900 CPU second cumulative caps, no raw source redistribution or paid resources. Push provisional changes and verify the feature ref after each checkpoint.

## Provisional intervention inventory

The H2171 EpiC annotated library in Supplementary Table 1 covers neither candidate. The DU145 annotation (GSE222018) covers STMN2 and KIAA0895L with six guides each. GSE222018 lists three processed guide-count tables (day 0, DMSO, EPZ015666), one sample per condition, no replicate dispersion. These are counts, not raw reads. Before extraction, fix the endpoint as the median within-guide log2 normalized drug/vehicle count ratio, with a one-count offset and median-of-ratios scaling in the style of the stated MAGeCK analysis. Show individual counts, direction concordance, library halves and depth-normalization sensitivity. Check non-targeting controls and a common essential marker against day zero. No inferential test of gene significance. The three samples cannot identify an interaction of the two genes. Do not mix the vehicle versus day-zero fitness comparison with the drug contrast.

The public AACR records for the two Paralog tables are located. Confirm coverage from both files before using any score. The three pancreatic workbooks instead cover PDX characteristics, antibody panels and splicing. The Yang article and supplementary PDF and current GEO/Fowler metadata are available for intervention mapping. No target response has been inspected in the DU145 or Paralog data at this checkpoint.

## Provisional quantitative results

Run python3 -m src.cx005 --fetch in a fresh scientific environment with openpyxl to reproduce the five tables. The targeted annotation and count files are digest checked. DU145 normalized median drug versus vehicle changes were +0.146 for STMN2 and −0.144 for KIAA0895L. Both fall inside the middle half of the 1,000 non-targeting controls. There is only one deposited count column per condition. No STMN2 or MATCAP1 intervention was found among the Paralog single or pair labels. Yang et al. source workbooks show robust CENP-E recruitment with an inactive MATCAP mutant and increased misalignment under two different condensation perturbations. These contrasts come from different contexts. Next complete the explicit causal models and test their agreement on measured contrasts, document source boundaries, produce the figure and verify a clean reproduction.

## Provisional identification proof

The finite witness in src/cx005_witness.py is synthetic and separate from the five measured-data summaries. Both models agree at native MATCAP output in both STMN2 conditions and even under intact-cell normalization. They disagree on normalization in deficient cells. All four targeted tests passed. The October 2026 Fowler revision exists in bioRxiv metadata, but publisher access to the revision failed. Neither targeted GEO nor BioProject searches identified a corresponding public knockout series. The TNG908 methods and supplement give no usable two-gene effect table. The current ledger records 41,365,947 new body bytes including capped responses, apart from cached Mueller records. No further source acquisition is needed for the identification proof.

## Provisional quantitative figure and offline replay

The original three-panel figure separates public DU145 counts, in vitro CENP-E recruitment and U2OS misalignment. It contains no synthetic outcomes. Run `bash scripts/cx005.sh --fetch` with the dependencies in environment/requirements-cx005.txt or supply the nine cached input files with `--input DIRECTORY`. All four tests passed and all six tables and three renderings reproduced byte for byte in a second offline run (4.05 CPU seconds, peak child RSS 125,916 KiB). The scientific report, source limitations, provenance guide and final archive check remain to be recorded.

## Provisional source-level report

The report records the intervention definitions, source classifications, target identity checks and access limits. The calculations and figure are pinned at 43e8814df311ae4fb4c7114e63b8dacece66d6d6. Remaining sections summarize results, derive identification limits, specify falsification criteria and record clean replay.

## Provisional causal analysis and source synthesis

The report now includes both structural models, the transport diagram, the nonidentification proof, measured results, limits and falsification criteria. The knockout derivative evidence is specific to the tested resistant background. A full joint intervention remains absent. Finish the reproducibility guide and hash manifest, then replay an isolated archive with verified inputs.

## Provisional integrity check

The reproduction guide, input map and SHA-256 manifest are complete. A fifth test checks that the units, sample sizes and descriptive results match the MATCAP source panel summaries. Replay the committed archive with the nine verified cache entries to complete the handoff.
