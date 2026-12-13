#!/usr/bin/env bash
# From the repository root, offline unless called with --fetch.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 MPLBACKEND=Agg
python3 - "$@" <<'PY'
from src import cx006, cx006_stress
traces = cx006.run()
cx006_stress.sensitivity(traces)
cx006_stress.main()
PY
python3 -m unittest discover -s tests -p test_cx006.py -v
python3 -m src.cx006_figure
