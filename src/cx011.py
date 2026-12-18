"""Replay all stages. Frozen historical predictions remain available in Git."""
import argparse
from .cx011_data import Cache
from . import (cx011_bound, cx011_margin, cx011_review, cx011_score, cx011_movie,
               cx011_movie_score, cx011_mixtures, cx011_mixture_score, cx011_siblings,
               cx011_loss, cx011_plate, cx011_selection, cx011_trial, cx011_mask_stress,
               cx011_transfer, cx011_figure, cx011_calibration, cx011_control, cx011_sensitivity, cx011_augmented)

STAGES = {
    "anonymous":cx011_bound.masked, "margins":cx011_margin.plan, "review":cx011_review.review,
    "score":cx011_score.score, "movie":cx011_movie.forecast, "movie_score":cx011_movie_score.score,
    "mixtures":cx011_mixtures.forecast, "mixture_score":cx011_mixture_score.score,
    "siblings":cx011_siblings.siblings, "loss":cx011_loss.loss, "plate":cx011_plate.plate,
    "selection":cx011_selection.select, "trial":cx011_trial.trial, "masks":cx011_mask_stress.stress,
    "transfer":cx011_transfer.transfer, "recovery":cx011_calibration.forecast,
    "control":cx011_control.calibration, "sensitivity":cx011_sensitivity.sensitivity,
    "auxiliary":cx011_augmented.augmented,
    "figures":lambda _:cx011_figure.figures()
}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",required=True)
    p.add_argument("--fetch",action="store_true",help="Fetch missing inputs by ledger, verify each hash")
    p.add_argument("--start",choices=STAGES,default="anonymous",help="Resume with earlier tables present")
    p.add_argument("--through",choices=STAGES,default="figures")
    args=p.parse_args()
    c=Cache(args.input,args.fetch)
    steps=list(STAGES)
    if steps.index(args.start)>steps.index(args.through):
        p.error("start follows through")
    for k in steps[steps.index(args.start):]:
        print(k,flush=True)
        STAGES[k](c)
        if k==args.through:
            break


if __name__=="__main__":
    main()
