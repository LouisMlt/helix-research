#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLBACKEND=Agg
unset PYTHONOPTIMIZE
mkdir -p build
python -m unittest discover -s tests -v
sha256sum -c reports/checksums
if git ls-files | grep -E '(^build/|/raw/|\.(gz|zip|log|pyc)$)'; then exit 1; fi
if [[ ${1:-} == --full ]]; then bash scripts/fetch_data.sh; fi
python -m src.verify "$@" | tee build/verification.json
python -m src.figure
git rev-parse HEAD >build/commit
python -m pip freeze >build/environment.txt
