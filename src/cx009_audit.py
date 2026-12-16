"""Independent measurement summaries for interpretation after scoring."""
from io import BytesIO
from itertools import combinations
import numpy as np
import pandas as pd
from scipy.signal import savgol_filter
from .cx009_data import read, table, Cache, check
from .cx009_pair import layout, RUNS
from .cx009_memory import dominance
from .cx009_shelter import lower, AGENTS


def smoothing(cache):
    # Reconstruct the article code's 41-frame local cubic edge fit without Julia.
    # This sensitivity uses raw T0-normalized counts, no vehicle correction.
    m = layout(cache)
    singles = {f"{a[0]}{a[1]}": j for j, (_, _, a, b) in m.items() if not b[0]}
    out = []
    for run in RUNS:
        def endpoint(key):
            x = np.loadtxt(BytesIO(cache.get(key+str(run))),delimiter=",",skiprows=1)
            return savgol_filter(x,41,3,axis=0,mode="interp")[-1]
        y, f = endpoint("G"), endpoint("X")/100
        for j,(pl,well,a,b) in m.items():
            name = f"{a[0]}{a[1]}"
            if pl != 2 or name not in AGENTS or b[0] != "Gem" or (run == 9 and well == "D1"):
                continue
            ag, g = singles[name], singles[f"Gem{b[1]}"]
            ratio, x = y[j]/y[ag], y[g]/y[1]
            d = y[j]/y[g]
            check(x>0 and ratio>0, "positive")
            gap = lower(x,ratio)-f[j] if x<1 else np.nan
            out.append(dict(run=run,agent=name,dose=b[1],log2_change=np.log2(d),
                            gap=gap, minimum=min(dominance(d, f[j], f[g]))))
    table("smooth_check", out)


def order():
    # Held-out schedule-level discordances in the independent proposal.
    t = pd.DataFrame(read("wash_schedules"))
    t = t[(t.day=="14") & (t.model=="linear")]
    q = []
    for (line,plate), a in t.groupby(["line","plate"]):
        pairs = list(combinations(a.itertuples(),2))
        flip = restored = wrong = 0
        for u,v in pairs:
            diff = float(u.observed)-float(v.observed)
            early = float(u.early)-float(v.early)
            pred = float(u.predicted)-float(v.predicted)
            flip += diff*early < 0
            restored += diff*early < 0 and pred*diff > 0
            wrong += diff*early > 0 and pred*diff < 0
        q.append(dict(line=line,plate=plate,pairs=len(pairs),inverted=flip,corrected=restored,
                      introduced=wrong))
    table("wash_order",q)


if __name__ == "__main__":
    import sys
    smoothing(Cache(sys.argv[1]))
    order()
