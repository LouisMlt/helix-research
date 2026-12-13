# STMN2 and MATCAP in PRMT5 inhibitor resistance

**Does STMN2 help resistant lung cancer cells tolerate altered spindle detyrosination?** Three resistant mouse cell derivatives expressed much more Stmn2 and modestly more Matcap1 than parental cells. These measurements were made off drug. Whether MATCAP mediates resistance during treatment remains open.

|Mean RNA counts per million|Vehicle|Drug|R3|R6|R7|
|---|---:|---:|---:|---:|---:|
|Stmn2|2.48|7.51|194.34|129.93|122.98|
|Matcap1|14.64|16.28|21.50|17.13|18.69|

Each mean summarizes three libraries. Biological independence is unresolved, so comparisons are descriptive. Drug denotes parental cells exposed to EPZ015666. R3, R6 and R7 received vehicle.

![Observed RNA contrasts and simulated detyrosination at three turnover rates](results/figures/summary.svg)

The model gives a reason to measure turnover. Doubling detyrosination raised the simulated detyrosinated polymer fraction from 24% to 41%. Halving disassembly alone raised it to 44%. Similar observations can therefore arise through different mechanisms.

[Scientific report](reports/scientific-report.md) · [RNA panel](results/expression.tsv) · [Baseline](results/model_baseline.tsv) · [Sensitivity](results/sensitivity.tsv) · [Protein screen](results/supplements.tsv) · [Sources](data/README.md)

## Can equal tubulin pools hide unequal exchange?

**CX-003 model prediction.** The CX-002 RNA measurements above establish off-drug expression. The new calculation asks how to distinguish two mechanisms that restore the same polymer mass and composition. With the published model constants and a doubled initial detyrosination multiplier, a sustained 20% reduction raises soluble tyrosinated tubulin by 36.8 nM under joint acceleration and lowers it by 35.1 nM under selective exit changes. These are calculated late responses. No matched resistant-cell test establishes either mechanism or an STMN2-dependent rescue.

[Report (PDF)](reports/cx003/analysis.pdf) · [Quantitative report and supplements](reports/cx003/scientific-report.md) · [Figure](results/cx003/compensation.pdf) · [Sign proof](reports/cx003/sign-rule.md) · [Measurement limits](reports/cx003/measurement-audit.md)

Reproduce the extension offline with `bash scripts/cx003.sh` in the scientific environment below.

## Verify a commit

[![Archive checks](https://github.com/LouisMlt/helix-research/actions/workflows/verify.yml/badge.svg?branch=research)](https://github.com/LouisMlt/helix-research/actions/workflows/verify.yml) · [Run a reproduction](https://github.com/LouisMlt/helix-research/actions/workflows/reproduce.yml)

From a Git checkout on Linux, choose one command. The first two need only Python 3.12, Git, Bash, curl and GNU coreutils.

|Command|What it verifies|Inputs|
|---|---|---|
|`bash scripts/verify.sh --archive`|Checksums, reported RNA effects and headline tables, both baseline times and 27 sensitivity scenarios|Committed files only|
|`bash scripts/verify.sh --counts`|Archive checks plus recalculation of all 100 RNA summaries, including median-ratio sensitivity|GEO counts (662,408 bytes), committed gene map and library labels in the matrix|
|`bash scripts/verify.sh`|Unit tests, primary solver baseline and 27 scenarios, expression consistency, figure rendering|Scientific environment below|
|`bash scripts/verify.sh --full`|Full RNA analysis including metadata and gene mapping, deposited model parameters, 729 scenarios, supplement screen and five reference tables|Scientific environment and [six inputs](data/manifest.tsv) (~17 MB)|

The first two modes use a separate fixed-step RK4 integrator (0.01 min) with the same flux equations as the primary SciPy LSODA solver. Agreement checks numerical consistency. The counts mode uses the published ID map and does not independently verify assignment of treatments or gene symbols.

For the scientific environment use Python 3.12.14 and install dependencies once.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r environment/requirements.txt
bash scripts/verify.sh --full
```

[Verification](.github/workflows/verify.yml) audits each push to research, manual run and pull request. Pull requests also run the scientific tests. [Reproduction](.github/workflows/reproduce.yml) offers **counts** and **full** on manual dispatch. Published releases run **full**. Check the scope in each run before citing it.

[Reference verification](reports/verification.json) records the five tables checked locally. Numeric tolerances are 1e-7 relative and 1e-9 absolute. Source rows and labels must match. A failed download or changed input blocks that reproduction. See [data provenance](data/README.md) for recovery.

Each run writes evidence to build/ and CI uploads selected files tagged by commit. Raw inputs stay outside Git and CI artifacts. Review any change in the reference results alongside the code that produced it. A passing run establishes computational agreement only.

## Reuse

Original software is licensed under [Apache 2.0](LICENSE). Original writing, aggregate results and figures are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party materials retain their own terms. Cite the [repository](CITATION.cff) and exact commit used.
