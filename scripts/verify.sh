#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLBACKEND=Agg
unset PYTHONOPTIMIZE
if [[ $# -gt 1 ]]; then echo "Specify only one verification mode" >&2; exit 2; fi
case "${1:-}" in
    ""|--archive|--counts|--cx003|--full) ;;
    *) echo "Usage: $0 [--archive|--counts|--cx003|--full]" >&2; exit 2 ;;
esac
mkdir -p build
git rev-parse HEAD >build/commit
python3 -V >build/environment.txt
sha256sum -c reports/checksums
sha256sum -c reports/cx003/SHA256SUMS
if git ls-files | grep -E '(^build/|(^|/)raw/|\.(gz|zip|log|pyc)$)'; then exit 1; fi

case "${1:-}" in
    --cx003)
        python3 -m src.verify_cx003
        exit 0 ;;
    --archive)
        python3 -S -m src.audit | tee build/verification.json
        exit 0 ;;
    --counts)
        bash scripts/fetch_data.sh --counts-only
        python3 -S -m src.audit --counts | tee build/verification.json
        exit 0 ;;
esac

python3 -m pip freeze >>build/environment.txt
python3 -m unittest discover -s tests -v
if [[ ${1:-} == --full ]]; then bash scripts/fetch_data.sh; fi
python3 -m src.verify "$@" | tee build/verification.json
python3 -m src.figure
