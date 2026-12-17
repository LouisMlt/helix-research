#!/usr/bin/env bash
set -euo pipefail
export SOURCE_DATE_EPOCH=1797465600
mkdir -p build/cx011
cd reports/cx011
out=../../build/cx011
for paper in manuscript brief; do
    for pass in 1 2; do
        log="$out/$paper-pass$pass.log"
        pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" "$paper.tex" \
            > "$log" || { tail -30 "$log"; exit 1; }
    done
    cp "$out/$paper.pdf" .
done
