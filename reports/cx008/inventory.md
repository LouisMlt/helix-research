# Phenotype evidence and analysis plan

14 December 2026 · before opening numerical endpoints. [Access ledger](access.tsv) gives keys, stable URLs, access status and SHA-256. Only schema, captions, study context and methods were needed for selection. Published directions and category sample sizes are known. Numeric cells have not been displayed. A file hash covers the unopened test columns too.

| Ledger keys | Source and record | Resolution and decision |
|---|---|---|
| div, Z, Zs | [Zhou et al. 2023](https://doi.org/10.1371/journal.pbio.3002339), PMC10602348.1, S1 Data, CC BY | Fig. 4A reports daughter early-G1 H2B by treatment, fate and replicate. Fig. 2E reports division classes and 2C daughter death. Model conditional death in 72 h MCF10A movies. Reserve vinorelbine with and without Plk4. Fig. 6E,F supplies anaphase misalignment and daughter death in Cal51 breast cancer cells with vinorelbine and GSK923295. |
| cenpe, C | [Tucker et al. 2024](https://doi.org/10.1158/0008-5472.CAN-23-3332), PMC11326998.1, BioStudies S-EPMC11326998 supplement 14 | Fig. 6D,E and L,M report burden of misalignment and daughter death for Cal51 with eribulin and MDA-MB-231 with paclitaxel ± GSK923295. Reserve combination phenotypes for transport from Cal51 vinorelbine. Shared investigators, cell models and possible common controls require explicit checks. Movie-level percentages only. |
| cin.xml, cinpdf, cinpm | [Scribano et al. 2021](https://doi.org/10.1126/scitranslmed.abd4811), PMC8612166.1, BioStudies S-EPMC8612166 S1 | Candidate lineage overlap and shorter follow-up. Figs. 3 and 6O concern Plk4 and Cal51. Exclude from fitting. Do not equate late trypan-blue fractions or MTT with daughter death. |
| pancr, cdc.xml, race, bia | [PRMT5 adaptation](https://doi.org/10.1158/2767-9764.CRC-25-0670), [CDC20](https://doi.org/10.1038/s41586-023-05943-7), [mitotic competition](https://doi.org/10.1371/journal.pone.0015724), S-BIAD2474 | Molecular tables, figures or film archives offered less direct access to an intervention–fate link at this scale. No screen-wide or movie download. |

PMC author manuscripts and associated files are treated as copyrighted material for analysis only. No raw publisher assets or patient-level analyses. The per-request ledger includes failed retrievals and alternate routes. OpenAlex and bibliographic queries are discovery aids only.

## Why these two tests

An adaptive state could promote survival by focusing a multipolar spindle, yet leave daughters exposed to a second segregation error. KP1-R6 vehicle-normalized signals cannot identify that process. The selected studies allow a first test of whether *how much* DNA a daughter inherits predicts observed death across interventions, and a distinct test of whether an earlier event, misalignment at anaphase, predicts the incremental killing associated with inhibiting CENP-E in cancer. These two levels are complementary. The second requires no conversion of fluorescence into a literal chromosome count. No assumption of the same mechanism in PRMT5-selected cells.

The first test will compare directional and symmetric dosage damage with ordinary arm-transfer predictions. The second will compare size-dependent segregation models with direct treatment and independent-action baselines. Both use a finite observation window. Censoring, daughter weighting, possible shared experiments and the distinction between death and clonal loss are central. The next checkpoint will specify formulas, splits, constraints and scores before any numerical calibration or test outcomes are opened.
