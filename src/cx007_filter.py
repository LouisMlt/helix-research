"""Post-score tests. Experimental ranges are deterministic envelopes, never CIs."""
from argparse import ArgumentParser
from io import BytesIO
from pathlib import Path
import numpy as np
from openpyxl import load_workbook
from scipy.optimize import brentq

from .cx007_data import CACHE, experiments, require, rho, source, table


def signals(folder, fetch):
    wb = load_workbook(BytesIO(source("g16", folder, fetch)), read_only=True, data_only=True)
    labels = {"Fig 1a": {"Taxol": "WT", "Nocodazole": "WN"},
              "Fig 1c": {"Taxol": "KO", "Nocodazole": "KN"},
              "Fig 1e": {f"{i} µM Taxol": f"dose{i}" for i in [1, 5, 10]}}
    series = {}
    for sheet, names in labels.items():
        data = list(wb[sheet].values)
        headers = data[1]
        a = np.array([row[1:] for row in data[2:]], float)
        t = a[:, 0]
        pre, post = t < 0, (t >= 4) & (t <= 30)
        require(np.array_equal(t[post], np.arange(4, 31, 2)) and pre.sum() == 4, "Time axis")
        starts = [i for i in range(2, len(headers)) if headers[i]] + [len(headers)]
        require(headers[2] == "DMSO", "First control")
        for i, j in zip(starts, starts[1:]):
            if i != 2 and headers[i] not in names:
                continue
            block = a[:, i-1:j-1]
            require(np.isfinite(block[pre | post]).all(), "Incomplete window")
            response = block.mean(axis=1)-block[pre].mean()
            if i == 2:
                vehicle = response
            else:
                series[names[headers[i]]] = response - vehicle
    wb.close()
    require(np.allclose([series[k][post].mean() for k in ("WN", "KN", "WT", "KO")],
                        rho()[:4], atol=1e-10, rtol=0), "Disagreement with earlier reduction")
    extra = (t >= 0) & (t <= 32)
    table("traces", [dict(minute=int(t[i]), primary_window=int(post[i]),
                          **{k: v[i] if np.isfinite(v[i]) else "NA" for k, v in series.items()})
                     for i in np.flatnonzero(extra)])
    return {k: v[post] for k, v in series.items()}


def hill_parameters(n, p, a, peak):
    """Match both WT centers. p is the P/N input ratio, a the output ratio."""
    h = p**n*(1-a)/(a-p**n)
    require(h > 0, "Invalid half activation")
    return peak*(1+h), h**(1/n)


def hill(x, n, p, a, peak):
    amplitude, k = hill_parameters(n, p, a, peak)
    return amplitude/(1+(k/x)**n)


def bounds(w, k, wa, ka, log_scale):
    fw = np.log(wa) if log_scale else wa-1
    fk = np.log(ka) if log_scale else ka-1
    B = fk.max()/fw.min()
    q = (k/w).min()
    require(0 < B < q < 1 and np.all(w > 0), "Ordering changed")
    # Independent +/- additive FRET errors in corrected signals.
    return dict(response="log" if log_scale else "excess", center=fk.mean()/fw.mean(),
                B=B, q=q, q_independent=k.min()/w.max(), q_average=k.mean()/w.mean(),
                worst20=q*2/3, gain_ceiling=B/q, ceiling20=B/(q*2/3),
                missing_WT=1-B/q, min_elasticity=np.log(B)/np.log(q),
                fractional_input_error=(q-B)/(q+B), additive_input_error=min((k-B*w)/(1+B)),
                additive_response_error=(q*fw.min()-fk.max())/(1+q))


def run(folder, fetch):
    data = experiments(folder, fetch)
    tr = signals(folder, fetch)
    w, k = tr["WT"], tr["KO"]
    wp, kp, wn, kn = [data[g, d] for d in "PN" for g in ("WT", "KO")]
    table("filter_bounds", [bounds(w, k, wp, kp, b) for b in (True, False)])

    # Dose series has a separate vehicle. Align its 10 µM mean by a single factor.
    factor = w.mean()/tr["dose10"].mean()
    low = tr["dose1"] * factor
    ratios = low / w
    require(np.all(low <= k) and np.all(low > 0), "Dose ordering")
    min_y, max_y = np.log(wp.min()), np.log(wp.max())
    table("dose_bounds", [dict(alignment=factor, max_low_to_KO=max(low/k),
           min_low_to_WT=min(ratios), max_low_to_WT=max(ratios),
           monotone_max=kp.max(), gate_min=np.exp(min_y*min(ratios)),
           gate_max=np.exp(max_y*max(ratios)), excess_gate_min=1+(wp.min()-1)*min(ratios),
           order_break=(1-max(low/k))/(1+max(low/k)),
           scale_min=np.log(kp.max())/(min(ratios)*min_y), scale_max=min(k/low))])

    # Existence witnesses. No likelihood, no new scores and no fitted test in round 1.
    x = rho()/rho()[0]
    peak, high = np.log(wn).mean(), np.log(wp).mean()
    args = x[2], high/peak, peak
    ns = [brentq(lambda n: hill(x[3], n, *args)-np.log(y), 2, 12)
          for y in (kp.max(), np.exp(np.mean(np.log(kp))), kp.min())]
    examples = []
    for case, n in zip(("KP_max", "KP_center", "KP_min"), ns):
        amp, half = hill_parameters(n, *args)
        y = hill(x, n, *args)
        require(kn.min() <= np.exp(y[1]) <= kn.max(), "KN outside range")
        q = np.array([tr["dose"+i].mean()*factor/rho()[0] for i in ("1", "5", "10")])
        examples.append(dict(anchor=case, n=n, amplitude=amp, half=half,
                             **dict(zip(("WN", "KN", "WP", "KP", "WD"), np.exp(y))),
                             **dict(zip(("fold1", "fold5", "fold10"), np.exp(hill(q, n, *args))))))
    table("hill_examples", examples)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--input", type=Path, default=CACHE)
    args = parser.parse_args()
    run(args.input, args.fetch)
