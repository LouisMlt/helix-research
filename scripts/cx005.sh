#!/usr/bin/env bash
# From the repository root. --fetch retrieves only digest-checked numerical inputs.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 MPLBACKEND=Agg
python3 -m src.cx005 "$@"
python3 -m src.cx005_witness
python3 -m unittest discover -s tests -p test_cx005.py -v
python3 -m src.cx005_figure
