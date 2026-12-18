#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLBACKEND=Agg
data=build/cx012/data
while (( $# )); do
    case "$1" in
        --input) data="$2"; shift 2 ;;
        --fetch) python -c 'from src.cx012_forecast import Data
import sys
for key in ("regdat2","pldat2"):
    Data(sys.argv[1],True).book(key).close()' "$data"; shift ;;
        *) echo "Use --input directory followed by optional --fetch" >&2; exit 2 ;;
    esac
done
for stage in forecast score detach robust; do
    python -m "src.cx012_$stage" "$data"
done
for stage in lineage study checks decision timing exact figure; do
    python -m "src.cx012_$stage"
done
python -m unittest discover -s tests -p test_cx012.py
