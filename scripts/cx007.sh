#!/usr/bin/env bash
# Run from repository root with the pinned CX-007 environment.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 MPLBACKEND=Agg
export MPLCONFIGDIR="${MPLCONFIGDIR:-$PWD/build/cx007/mpl}"
mkdir -p "$MPLCONFIGDIR"
for module in select score filter population turnover; do
    python3 -m "src.cx007_$module" "$@"
done
for module in stages pool figure; do
    python3 -m "src.cx007_$module"
done
python3 -m unittest discover -s tests -p 'test_cx007*.py' -v
