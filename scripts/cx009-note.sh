#!/usr/bin/env bash
set -euo pipefail
export SOURCE_DATE_EPOCH=1797379200
mkdir -p build/cx009
cd reports/cx009
out=../../build/cx009
for pass in 1 2; do
    log="$out/note-pass$pass.log"
    pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" note.tex \
        > "$log" || { tail -30 "$log"; exit 1; }
done
cp "$out/note.pdf" .
