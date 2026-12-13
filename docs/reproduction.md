# Verifying Helix

[Scientific overview](../README.md) · [CX-003 report](../reports/cx003/analysis.pdf) · [Numerical methods](../reports/cx003/reproduction.md) · [Data provenance](../data/README.md)

Use a Linux checkout at the commit being cited. Record `git rev-parse HEAD`. A successful run demonstrates computational agreement within its scope. It cannot verify experimental independence or the causal hypothesis.

## Check the archive offline

```bash
bash scripts/verify.sh --archive
```

This checks [the original manifest](../reports/checksums) and [the CX-003 manifest](../reports/cx003/SHA256SUMS), including the committed report, LaTeX source, calculations, figure and tables. It also checks the 100 RNA summaries and the RNA rows in the homepage and earlier report, and uses a separate fixed-step RK4 integrator to check the original baseline and 27 sensitivity scenarios. It requires Python 3.12, Git, Bash and GNU coreutils. No third-party Python packages or source downloads are needed.

## Recalculate CX-003

Use the existing environment or create one with Python 3.12.14. Only installation needs network access.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r environment/requirements.txt
bash scripts/verify.sh --cx003
```

The [verifier](../src/verify_cx003.py) checks the two manifests and stages only the code, tests and original inputs in a temporary directory. Nine focused tests and a fresh calculation must regenerate all ten tables and a PDF, SVG and PNG of the same figure. The reference CX-003 outputs are unavailable to the generator. The verifier then compares every table, including row order, labels and columns. Relative and absolute numerical tolerances are $10^{-7}$ and $10^{-9}$. Adaptive solver evaluation counts must be positive integers and may vary across machines.

The automated figure check compares the SVG text, including all five panels, and PNG dimensions and mean absolute RGB channel difference (at most 0.1 on a 0–255 scale). It checks the PDF file signature and end marker. The manifests verify exact committed files. `build/cx003-verification.json` records regenerated hashes and the image difference. This check leaves the reference data untouched.

To rebuild the **typeset paper** as well as the figure, use a clean checkout with pdfLaTeX and the fonts listed in the [calculation notes](../reports/cx003/reproduction.md). The following regeneration command writes to the tracked result paths. The subsequent checksum command tests byte identity in the original environment. Different TeX or numerical libraries can affect bytes. The automated workflow does not install TeX or recompile the paper.

```bash
bash scripts/cx003.sh --tex
sha256sum -c reports/cx003/SHA256SUMS
git status --short
```

## Earlier experimental and model evidence

|Command|Additional checks|Inputs|
|---|---|---|
|`bash scripts/verify.sh --counts`|Recalculate all 100 RNA summaries, including median-ratio sensitivity, plus the archive checks|GEO counts (662,408 bytes), curl, committed gene map and matrix labels|
|`bash scripts/verify.sh`|Unit tests, primary solver baseline and 27 scenarios, expression consistency and earlier figure rendering|Scientific environment|
|`bash scripts/verify.sh --full`|Full RNA analysis including metadata and gene mapping, deposited model parameters, 729 scenarios, supplement screen and five reference tables|Scientific environment and [six inputs](../data/manifest.tsv) (~17 MB)|

The counts and archive modes use standard Python with a 0.01 min RK4 step and the same flux equations as the primary SciPy LSODA solver. Counts replay uses the published ID map and does not independently verify group assignments or gene symbols. The [earlier reference verification](../reports/verification.json) records the five local comparisons at relative tolerance $10^{-7}$ and absolute tolerance $10^{-9}$. The [data guide](../data/README.md) explains how to recover missing input files. Failed downloads and changed inputs stop reproduction.

## Automated checks

[Verification](../.github/workflows/verify.yml) runs the archive audit and explicit CX-003 recalculation on research pushes, pull requests and manual dispatch. Pull requests also run the original primary solver and full test suite. [Reproduction](../.github/workflows/reproduce.yml) offers counts and full modes on [manual dispatch](https://github.com/LouisMlt/helix-research/actions/workflows/reproduce.yml). Published releases run full mode. The modes have distinct scopes. Check the per-commit logs in [Actions](https://github.com/LouisMlt/helix-research/actions) before citing a run.

The workflows upload selected verification outputs from `build/` tagged by commit. Raw source files remain outside Git and these artifacts. Keep the software license and study-specific reuse conditions with any exported results.
