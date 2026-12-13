# STMN2 and MATCAP in PRMT5 inhibitor resistance

**The RNA prerequisite is met off drug. The proposed rescue remains untested.** Resistant derivatives express both transcripts. A large state shift accompanies Stmn2 induction. Neither transcript levels nor the kinetic model establish excess MATCAP catalysis in a resistant spindle.

## A • Observed RNA

GSE157715, GSM4773638–52, mouse KP393T5. All 15 library descriptions matched the matrix by ID. Three libraries per group in order of accession. Parental vehicle, parental 10 µM EPZ015666, R3, R6 and R7. All used 0.1% DMSO for 72 h. Resistant lines survived prior 12-day 10 µM selection and received vehicle at profiling. No exclusions. STAR 2.5.3a, RSEM 1.3.0, mm10 Ensembl 88. All 50,686 unique rows were nonnegative integer counts. Totals 6.81–13.26 million, 16,950–19,297 positive rows per library. See build/qc.tsv for per-library metadata and results/identifiers.tsv for gene IDs.

The prespecified panel including Mki67, Top2a and Ccnb1 (cycling, chromosome topology and mitotic entry) was fixed before outcome analysis. All 20 current MGI stable IDs occurred and had some counts. Historical annotation was checked by ID overlap, without reconstructing the release. MGI:1921606 (4931428F04Rik, Kiaa0895l) maps to ENSMUSG00000014837, distinct from Matcap2 ENSMUSG00000036411.

GEO says replicates without specifying independent cultures. Treating these libraries as independent would require further provenance. Equal-weight library mean CPM, log2 ratios after adding 0.5 CPM to both means. Ranges in results/expression.tsv measure library spread only. No tests, confidence intervals or FDR. No pooling across acquisitions.

|Mean CPM|Vehicle|Drug|R3|R6|R7|
|---|---:|---:|---:|---:|---:|
|Stmn2|2.48|7.51|194.34|129.93|122.98|
|Matcap1|14.64|16.28|21.50|17.13|18.69|

Stmn2 log2 contrasts were +1.43, +6.03, +5.45 and +5.37. Matcap1 was modest at +0.15, +0.54, +0.22 and +0.34. Median-ratio normalization on universally positive rows preserved both signs throughout (changes below 0.05 log2). R6 Matcap1 ranged 15.84–18.61 CPM versus vehicle 14.33–15.10. R7 varied from 15.42 to 22.70. Resistant Sox11 rose 4.87–5.59 log2 while Hnf4a fell 3.22–4.85. Stmn1 also increased and low-count Vash1 tracked it. Mki67 did not consistently rise. This pattern allows broad state compensation and alternative enzymes. Near-zero Stmn3/4 estimates depend heavily on the offset.

Fowler PMC12889434 promises deposition and offers data on request. GEO Fowler[Author] AND PRMT5 returned the original series and GSE296394/294247 on other splicing questions. No verified KP Late R1 KO matrix in this search. No independent replication or direct on-drug knockout contrast.

## B • Simulated kinetics

PLOS Comput Biol 10.1371/journal.pcbi.1010236 Fig 2, Zenodo 6405774 models.zip (2,214 bytes, deposit MD5 matched). Implemented the deposited CDTP XPP equations in SciPy. Concentrations in µM and time in minutes. Initially 5 soluble Tyr, other tubulin pools zero, TCP and TTL fixed at 1. Assembly is first order, disassembly and retyrosination Michaelis–Menten, detyrosination proportional to polymer Tyr times TCP. Exact constants in data/cdtp.json. LSODA relative/absolute tolerances 1e-10/1e-12. Published Tyr/(Detyr + 1e-6) target 10 by minute 5 reproduced at 9.99996036 (difference −0.00003964), 9.99999975 at 60. All sampled states nonnegative, mass error below 1e-8 µM and final maximum absolute derivative below 1e-7 µM/min.

Only after reproduction, varied MATCAP share s over 0, 0.5, 1 and five multipliers independently over 0.5, 1, 2. Effective TCP multiplier = s × MATCAP + (1 − s) × other (e.g. VASH/SVBP). Remaining factors scale both disassembly maxima, TTL maximum and both assembly rates. The 729 scenarios include identical effective rates by design. No KP calibration.

At 60 min, 24.43% of polymer was detyrosinated at baseline. Doubling TCP raised this to 40.56%. Halving disassembly alone gave 43.87%, doubling it gave 13.00%, and doubling both TCP and disassembly gave 23.40%. Thus either sign of a putative STMN2 turnover effect matters. A particularly misleading bulk match occurs with half TTL versus double TCP (14.03% versus 13.90% of all tubulin detyrosinated, yet 29.08% versus 40.56% of polymer). Polymer mass itself rose from 20.16% to 38.12% with half disassembly.

At zero share, MATCAP changes do nothing. Even perfect time courses cannot separate enzyme contributions entering only as their weighted sum. Independent enzyme-specific activity, polymer residence times and spatially resolved spindle PTM at matched mitotic stage would distinguish alternatives. If both extremes impair congression, lowering activity can overshoot an optimum. No error or survival curve was fitted.

## C • Protein reconnaissance

PMC8968030 Table 5 is ontology, Table 6 the consolidated list. Tables 3–6 had 307, 57, 29 and 177 nonheader rows. No MATCAP, TMCP1, KIAA0895L, 4931428F04Rik, MACA1 or Q68EN5 string match. Human UniProt Q68EN5 has R at 74, 99 and 104. Gene labels and selected differential hits provide no isoform-specific coverage denominator. PXD019991, PXD009070 and PXD013611 project metadata only. Individual processed file sizes and suitability unresolved. No localized peptide, SDMA versus unresolved DMA comparison, protein adjustment or quantified site denominator established. This cannot exclude methylation.

## Interpretation and limits

The strongest contrary evidence remains impaired congression after MATCAP depletion (Yang et al., https://doi.org/10.1038/s41467-026-75440-8). A catalytic reduction could worsen alignment. Fowler’s reported preservation of resistant transcription after Stmn2 loss weakens simple state maintenance but leaves splicing compensation open. Under maintained PRMT5 suppression, require both lower error frequency and better viable outgrowth in deficient cells with preferential narrowing of both genotype gaps after spatially verified normalization. Harm to intact controls alone cannot qualify. Failure of either endpoint after verified correction challenges the joint claim. No patient inference.

## Sources and scope

[Mueller et al.](https://doi.org/10.1073/pnas.2024055118) describe the resistance phenotype. [Yang et al.](https://doi.org/10.1093/jmcb/mjag008) report the biochemical link in separate systems. [Fowler et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12889434/) provide state context. Literature and accession searches reflect the December 2026 review and are outside the automated rerun. [Data provenance](../data/README.md) lists the computational sources.
