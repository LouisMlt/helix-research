#!/usr/bin/env bash
# Build both research notes from the root of a clean checkout.
set -euo pipefail
export SOURCE_DATE_EPOCH=1797120000
mkdir -p build/cx006
cd reports/cx006
out=../../build/cx006
for doc in note response-note; do
    for pass in 1 2; do
        log="$out/$doc-pass$pass.log"
        pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" "$doc.tex" \
            > "$log" || { tail -30 "$log"; exit 1; }
    done
    cp "$out/$doc.pdf" .
done
