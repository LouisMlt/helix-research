#!/usr/bin/env bash
set -euo pipefail
export SOURCE_DATE_EPOCH=1797552000
mkdir -p build/cx012
cd reports/cx012
out=../../build/cx012
for paper in manuscript brief; do
    for pass in 1 2; do
        log="$out/$paper-pass$pass.log"
        pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" "$paper.tex" \
            > "$log" || { tail -30 "$log"; exit 1; }
    done
    cp "$out/$paper.pdf" .
done
