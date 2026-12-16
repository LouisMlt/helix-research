"""Conditional washout order and exposure-shape restrictions, after P2."""
import numpy as np
import pandas as pd
from .cx009_data import read, table, Cache, check
from .cx009_pair import layout, plate, RUNS
from .cx009_shelter import AGENTS

KEY = ["hour","run","dose","agent"]


def dominance(d, f, g):
    return d*f/g, d*(1-f)/(1-g)


def adverse(d, f, g):
    # Minimize each term separately over a reading allowance. Bounds the smaller ratio.
    return d/2**.1*min(max(0,f-.05)/min(1,g+.05), max(0,1-f-.05)/min(1,1-g+.05))


def frame_check(cache):
    # Repeat with actual simultaneous phase yields at each of the nine readings.
    from io import BytesIO
    m = layout(cache)
    ids = {f"{a[0]}{a[1]}": j for j, (_, _, a, b) in m.items() if a[0] and not b[0]}
    for run in RUNS:
        total, _ = plate(cache,run)
        total.update(plate(cache,run,pairs=True))
        phase = np.loadtxt(BytesIO(cache.get("X"+str(run))),delimiter=",",skiprows=1).T/100
        for j,(pl,well,a,b) in m.items():
            name = f"{a[0]}{a[1]}"
            if pl != 2 or name not in AGENTS or b[0] != "Gem" or (run == 9 and well == "D1"):
                continue
            k = ids[f"Gem{b[1]}"]
            for h in [72,96]:
                t = slice(2*h-8,2*h+1)
                def rel(u,v):
                    return (total[u][t]/total[u][0])/(total[v][t]/total[v][0])
                d = rel(j,26)/rel(k,1)
                ratios = np.array(dominance(d,phase[j,t],phase[k,t]))
                yield dict(hour=h,run=run,dose=b[1],agent=name,sim_min=ratios.min(),
                           sim_median=np.median(ratios,axis=1).min(),sim_last=ratios[:,-1].min())


def analyze(cache):
    def take(name):
        g = pd.DataFrame(read(name))
        for k in g.columns.difference(["agent","well"]):
            g[k] = pd.to_numeric(g[k])
        return g
    x = take("shelter_test").merge(take("shelter_predictions")[KEY+["fold_vs_gem","gem_phase",
        "shifted","s","access_lo","access_hi"]],on=KEY,validate="one_to_one")
    x = x.merge(pd.DataFrame(frame_check(cache)),on=KEY,validate="one_to_one")
    check(len(x)==70,"time alignment")
    out = []
    for r in x.itertuples():
        d,f,g = r.fold_vs_gem,r.observed,r.gem_phase
        a,b = dominance(d,f,g)
        z = min(a,b)
        out.append(dict(hour=r.hour,run=r.run,agent=r.agent,dose=r.dose,total=d,g1=a,other=b,
                        low=z, high=max(a,b), reduction=max(0.,1-1/z), adverse=adverse(d,f,g),
                        common=z*r.shifted/r.R, simultaneous=r.sim_min, last=r.sim_last,
                        med=r.sim_median, delta_min=max(0.,r.s-r.access_hi,r.access_lo-r.s)))
    table("memory",out)
    rows = []
    # Negative controls for selectivity of the pattern. All arms on the same second plate.
    for (hour,run,dose), w in pd.DataFrame(out).groupby(KEY[:3]):
        d = w[w.agent=="Dox20"].iloc[0]
        for r in w[w.agent != "Dox20"].itertuples():
            rows.append(dict(hour=hour,run=run,dose=dose,agent=r.agent,total=r.total/d.total,
                             g1=r.g1/d.g1,other=r.other/d.other,low=min(r.g1/d.g1,r.other/d.other)))
    table("memory_dox", rows)
    checks = []
    for (h,run,agent),w in x.groupby(["hour","run","agent"]):
        # A fixed distribution has nonincreasing log response elasticity.
        v = w.sort_values("dose")
        q = np.r_[0.,-np.log2(v.x)]
        y = np.r_[0.,-np.log2(v.R)]
        check((np.diff(q)>0).all(),"monotone single response")
        m = np.diff(y)/np.diff(q)
        checks.append(dict(hour=h,run=run,agent=agent,n=len(v),s=v.s.iloc[0],
                           min_access=max(0.,v.access_lo.max()),max_access=min(1.,v.access_hi.min()),
                           min_slope=m.min(),max_slope=m.max(),max_upstep=np.diff(m).max(),
                           slope=(y[-1]-y[1])/(q[-1]-q[1]),last_dose=v.dose.max()))
    table("static_access",checks)


if __name__ == "__main__":
    import sys
    analyze(Cache(sys.argv[1]))
