#!/usr/bin/env bash
set -euo pipefail
export SOURCE_DATE_EPOCH=1797206400
mkdir -p build/cx008
cd reports/cx008
out=../../build/cx008
for pass in 1 2; do
    log="$out/note-pass$pass.log"
    pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" note.tex \
        > "$log" || { tail -30 "$log"; exit 1; }
done
cp "$out/note.pdf" .
