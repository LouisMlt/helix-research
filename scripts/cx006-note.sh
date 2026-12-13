#!/usr/bin/env bash
# Build the optional note from the root of a clean checkout.
set -euo pipefail
export SOURCE_DATE_EPOCH=1797120000
mkdir -p build/cx006
cd reports/cx006
out=../../build/cx006
for pass in 1 2; do
    pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" note.tex \
        > "$out/pass$pass.log" || { tail -30 "$out/pass$pass.log"; exit 1; }
done
cp "$out/note.pdf" .
