#!/usr/bin/env bash
set -euo pipefail
mkdir -p build/raw
while IFS=$'\t' read -r name size hash url; do
    dest="build/raw/$name"
    if [[ ! -f $dest ]]; then
        curl -fsS --max-time 90 --max-filesize "$size" -o "$dest.part" "$url"
        echo "$hash  $dest.part" | sha256sum -c -
        mv "$dest.part" "$dest"
    fi
    echo "$hash  $dest" | sha256sum -c -
done < <(tail -n +2 data/manifest.tsv)
