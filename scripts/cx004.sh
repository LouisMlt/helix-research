#!/usr/bin/env bash
# Execute from the repository root, offline by default.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 MPLBACKEND=Agg
python3 -m src.cx004 "$@"
python3 -m unittest discover -s tests -p test_cx004.py -v
python3 -m src.cx004_figure
