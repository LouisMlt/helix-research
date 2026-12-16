"""Replay complete CX-009 from a hash-verified input directory."""
import argparse
from pathlib import Path
from .cx009_data import Cache
from . import (cx009_washout, cx009_wscore, cx009_late, cx009_lscore, cx009_w3,
               cx009_family, cx009_ltest, cx009_early, cx009_etest, cx009_pair,
               cx009_ptest, cx009_shelter, cx009_shtest, cx009_memory, cx009_audit,
               cx009_figure)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True, help="Local input cache")
    parser.add_argument("--fetch", action="store_true", help="Fetch missing inputs from pinned URLs")
    args = parser.parse_args()
    c = Cache(args.input, args.fetch)
    for k in c.entries:
        c.get(k)
    print(f"Verified {len(c.entries)} input files", flush=True)
    for task in [cx009_washout.forecast, cx009_wscore.evaluation, cx009_late.forecast,
                 cx009_lscore.evaluate, cx009_w3.predict, cx009_w3.score,
                 cx009_family.forecast, cx009_ltest.evaluate, cx009_pair.forecast,
                 cx009_ptest.evaluate, cx009_shelter.forecast, cx009_shtest.evaluate,
                 cx009_early.predict, cx009_etest.evaluate, cx009_memory.analyze,
                 cx009_audit.smoothing]:
        print(task.__module__,task.__name__,flush=True)
        task(c)
    cx009_audit.order()
    cx009_figure.main()


if __name__ == "__main__":
    main()
