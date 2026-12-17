"""Reproduce the informed follow-up with pinned local inputs."""
import argparse
from .cx010_data import Inputs
from . import (cx010_audit, cx010_forecast, cx010_score, cx010_stress, cx010_late,
               cx010_late_score, cx010_transfer, cx010_transfer_score, cx010_profiles,
               cx010_figure, cx010_validate, cx010_overlap)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input",required=True,help="external cache directory")
    parser.add_argument("--fetch",action="store_true",help="retrieve missing pinned data")
    args=parser.parse_args()
    c=Inputs(args.input,args.fetch)
    for k in sorted(c.index):
        c.get(k)
    for fn in (cx010_audit.audit,cx010_forecast.forecast,cx010_score.score,
               cx010_stress.diagnostic,cx010_late.forecast,cx010_late_score.score,
               cx010_transfer.forecast,cx010_transfer_score.score,cx010_profiles.profile,
               cx010_overlap.audit,cx010_validate.verify):
        print(fn.__module__,flush=True)
        fn(c)
    cx010_figure.figures()


if __name__=="__main__":
    main()
