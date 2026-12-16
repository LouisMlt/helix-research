"""Conditional predictions for a second readout and a moment check on access."""
import numpy as np
from scipy.special import expit, logit
from .cx009_data import Cache, check, table
from .cx009_pair import layout, plate, RUNS, window
from .cx009_ptest import joined

AGENTS = ["Lap100", "Palbo50", "Dox20"]
DOSES = [5, 10, 17, 30]
BASE = ["lower", "residual", "block", "gem_phase", "odds", "half_odds"]


def lower(x, ratio):
    check(0 < x < 1 and ratio > 0, "domain")
    return max(0., (1-x/ratio)/(1-x))


def minimum_exposed(ratio, terminal):
    return ratio*(1-terminal)/(1-ratio*terminal) if ratio < 1 else 1.


def access(x, ratio):
    """Mean access lies between chord and Jensen restrictions if feasible."""
    return np.log(ratio)/np.log(x), (1-ratio)/(1-x)


def contrast(y, a, g, c):
    return dict(block=a, gem_phase=g, residual=y+(1-y)*g,
                odds=expit(logit(a)+logit(g)-logit(c)), half_odds=expit((logit(a)+logit(g))/2))


def forecast(cache):
    m = layout(cache)
    singles = {f"{a[0]}{a[1]}": j for j, (_, _, a, b) in m.items() if a[0] and not b[0]}
    data = joined(cache).dropna(subset=["obs"])
    out = []
    for run in RUNS:
        total, frac = plate(cache, run)
        for v in data[data.run == run].itertuples():
            agent, gem = v.pair.split("_")
            if agent not in AGENTS or not gem.startswith("Gem"):
                continue
            h = v.hour
            fa, fg, f0 = [window(frac[j], h) for j in [singles[agent], singles[gem], 1]]
            ratio = 2**(v.obs-v.a)
            x = 2**v.b
            y = lower(x, ratio)
            lo, hi = access(x, ratio)
            out.append(dict(run=run, hour=h, well=v.well, agent=agent, dose=int(gem[3:]),
                            x=x, R=ratio, shifted=ratio*2**(v.ctrl-v.other),
                            feasible=int(ratio <= 1), lower=y, weak=max(0.,1-x/ratio),
                            **contrast(min(1., y), fa, fg, f0), s=v.s, access_lo=lo, access_hi=hi,
                            static_upper=1-v.s*(1-x), static_lower=x**v.s,
                            fold_vs_gem=2**v.gem_ref))
    table("shelter_predictions", out)


if __name__ == "__main__":
    import sys
    forecast(Cache(sys.argv[1]))
