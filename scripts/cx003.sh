#!/usr/bin/env bash
# Run from the root of a Helix checkout or extracted source archive.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 MPLBACKEND=Agg
export SOURCE_DATE_EPOCH=0
unset PYTHONOPTIMIZE
sha256sum -c reports/checksums
python3 -m unittest discover -s tests -p test_compensation.py -v
python3 -m src.cx003
python3 -m src.compensation_figure
if [[ ${1:-} == --tex ]]; then
    export SOURCE_DATE_EPOCH=1797120000
    mkdir -p build/cx003
    cd reports/cx003
    out=../../build/cx003
    for pass in 1 2; do
        pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" analysis.tex \
            > "$out/pass$pass.log" || { tail -35 "$out/pass$pass.log"; exit 1; }
    done
    cp "$out/analysis.pdf" .
fi
