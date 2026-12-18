# Reproduce the inheritance study

Use the repository root in a fresh checkout. No GPU, paid service or raw data in Git. Equations use LaTeX. Python with NumPy and SciPy supplies the finite kernels and optimizations, pandas and openpyxl preserve spreadsheet row structure, Matplotlib emits vector figures and pdfLaTeX typesets the articles. A separate exact verifier uses standard-library integer arithmetic and the decimal witness vectors only. An independent algorithm with exact integer operations is more valuable here than running a second numerical eigensolver.

## Environment

The verified runtime used CPython 3.12.14, NumPy 2.3.5, SciPy 1.17.0, pandas 2.2.3, openpyxl 3.1.5, Matplotlib 3.10.8 and pdfTeX 1.40.26 (TeX Live 2025/dev Debian). Use the pinned inherited requirements. The typesetting needs Latin Modern and standard LaTeX packages listed in [style.tex](style.tex). Figure rendering and PDF equality can depend on fonts, FreeType and TeX versions.

```bash
git clone --branch cx012/theory-of-acquired-vulnerability --single-branch https://github.com/LouisMlt/helix-research.git
cd helix-research
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r environment/requirements-cx012.txt
sha256sum --quiet -c reports/cx012/SHA256SUMS
sha256sum --quiet -c reports/cx011/SHA256SUMS
```

With the supplied source archive, start inside the extracted `helix-research` directory and omit the first two commands.

## Inputs and commands

The two publisher files, 15,747,383 bytes together, are [Shibata source data](https://pmc-oa-opendata.s3.amazonaws.com/PMC13547322.1/41467_2026_76566_MOESM13_ESM.xlsx) and [Xie source data](https://pmc-oa-opendata.s3.amazonaws.com/PMC13364683.1/41556_2026_1982_MOESM3_ESM.xlsx). Keys `pldat2` and `regdat2`, respectively, in [access.tsv](access.tsv) supply URL, size and digest. Place these under their key names with no extension. The fetch option uses curl over HTTPS for missing files only and verifies each before use. If a link changes, recover the original workbook from the article's source-data section and check its hash. Never accept a silent change.

```bash
scripts/cx012.sh --input build/cx012/data --fetch
scripts/cx012-paper.sh
python -m unittest discover -s tests
sha256sum --quiet -c reports/cx012/SHA256SUMS
git status --short
```

Omit `--fetch` and give the directory containing both keys for an offline run. Do not incur another transfer in a budgeted session that already has the source files. The [manual tracer check](scale.md) is a figure reading with coordinates and tolerance, not a third numerical input. Neither literature queries nor reserve decisions are rerun.

For a **data-independent** replay of all theoretical outputs and artwork under Bash,

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLBACKEND=Agg
for stage in lineage study checks decision timing exact figure; do
    python -m "src.cx012_$stage"
done
scripts/cx012-paper.sh
python -m unittest discover -s tests -p test_cx012.py
```

To verify the strongest inequality alone, `python -m src.cx012_exact` from a checkout with the published `results/cx012/witness.tsv` needs no third-party package. The unit test of the locks requires the committed observational summaries. The full script fits the baseline, recreates forecasts and then scores the already opened observations. It cannot reproduce historical masking. Inspect [chronology](iterations.md) and remote commits at the three locks.

## What was independently checked

A separate clone at `55239ea99a61c3c5a829804ae6eb4b3dc6ccc4a3` was used. All 31 result files and both PDFs were moved aside before running the full workflow with the verified cache. The entire result tree matched recursively, both PDFs passed `cmp` and no tracked differences remained. The inherited manifest passed, as did 9 dedicated and 120 total tests. The analysis script took about 78 seconds elapsed on that host. This is measured usage, not a required duration or ceiling.

```bash
mkdir -p build/reference
mv results/cx012 build/reference/
mv reports/cx012/{manuscript,brief}.pdf build/reference/
export MPLCONFIGDIR="$PWD/build/mpl"
scripts/cx012.sh --input build/cx012/data
scripts/cx012-paper.sh
diff -qr build/reference/cx012 results/cx012
cmp build/reference/manuscript.pdf reports/cx012/manuscript.pdf
cmp build/reference/brief.pdf reports/cx012/brief.pdf
```

Run the comparison block once in a new checkout after populating the cache. [Supplement](supplement.md) maps outputs to proofs and uncertainty. All deliberate changes are under `reports/cx012`, `results/cx012` and names including `cx012` in `scripts`, `environment`, `src` or `tests`. Published result hashes exclude the manifest itself and the final handoff metadata so the checkpoint can link to the immutable science commit.
