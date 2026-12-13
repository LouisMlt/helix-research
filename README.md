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

## Verify a commit

Use Linux with Python 3.12.14, Git, Bash, curl and GNU coreutils.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r environment/requirements.txt
bash scripts/verify.sh
```

The [quick check](.github/workflows/verify.yml) runs on pull requests. After setup it works offline. It tests mass balance, the published tenfold baseline, 27 sensitivity scenarios, library normalization, table consistency and checksum integrity.

```bash
bash scripts/verify.sh --full
```

[Full reproduction](.github/workflows/reproduce.yml) runs manually or on published releases. It verifies six inputs (~17 MB), repeats the analyses and compares five tables against the [reference check](reports/verification.json). Numeric tolerances are 1e-7 relative and 1e-9 absolute. Source rows and labels must match. A failed download or changed input blocks verification. Check the [manifest](data/manifest.tsv) before interpreting a failure.

Fresh logs, compact tables and the full 729-scenario sweep remain in build/ or commit-labelled CI artifacts. Raw inputs stay outside Git and CI artifacts. Review any change in the reference results alongside the code that produced it. A passing run establishes computational agreement only.

## Reuse

Original software is licensed under [Apache 2.0](LICENSE). Original writing, aggregate results and figures are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party materials retain their own terms. Cite the [repository](CITATION.cff) and exact commit used.
