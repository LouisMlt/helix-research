"""Vector figures for the extension. Measurements and derived limits have distinct labels."""
from itertools import product

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
import numpy as np

from scipy.spatial import ConvexHull

from .cx006_axis import signals
from .cx006_budget import duration
from .cx006_figure import (BLUE, GOLD, INK, LIGHT, PALE, PURPLE, RED, SLATE,
                           TEAL, grid, head, panel, save, setup)
from .cx006_mixture import DOSES
from .cx006_stress import read


def frame(title, lead):
    fig = plt.figure(figsize=(10.5, 9.0))
    head(fig, title, lead, "CX-006")
    fig.add_artist(Line2D([.04, .96], [.495, .495], color=LIGHT, lw=1.1))
    fig.add_artist(Line2D([.04, .96], [.065, .065], color=LIGHT, lw=1.1))
    return fig


def legend_handles(labels, colors):
    return [Line2D([], [], lw=0, marker=m, ms=6.5, color=c, label=l)
            for l, c, m in zip(labels, colors, "os^D")]


def response():
    fig = frame("Can a change in cell state explain both drug responses?",
                "Murine lung adenocarcinoma  /  Selected KP1-R6 derivatives and a separate acute combination assay")
    panel(fig, .04, .852, "A", "Opposite responses after STMN2 loss",
          "Approximate plotted means  ·  Whiskers show ±0.05 reading error")
    ax = fig.add_axes([.103, .60, .362, .173])
    grid(ax)
    data = read("mouse_readings")
    for j, (group, color, marker) in enumerate(zip(("R6", "D1", "D2"), (INK, TEAL, BLUE), "os^")):
        vs = [next(float(r["value"]) for r in data if r["role"] == role and
                   r["group"] == group) for role in ("P", "E")]
        ax.errorbar(np.arange(2)+.18*(j-1), vs, fmt=marker, color=color, yerr=.05,
                    ms=7, lw=1.2, capsize=3)
    ax.set(xlim=(-.48, 1.48), ylim=(0, 1.06), xticks=[0, 1], ylabel="Signal / vehicle",
           xticklabels=["Paclitaxel\n10 nM  ·  4 days", "EPZ015666\n10 µM  ·  5 days"])
    ax.legend(handles=legend_handles(["R6", "Deletion 1", "Deletion 2"], [INK, TEAL, BLUE]),
              loc="upper center", bbox_to_anchor=(.50, 1.28), ncol=3, handletextpad=.2)
    panel(fig, .53, .852, "B", "Extra cycle time needed for a delay alone",
          "Conditional five-day calculation  ·  Equal vehicle growth and signal")
    ax = fig.add_axes([.596, .606, .356, .178])
    grid(ax)
    xs = np.linspace(6, 12, 151)
    budget = read("cycle_limits")
    for clone, color in zip(("D1", "D2"), (TEAL, BLUE)):
        items = [r for r in budget if r["clone"] == clone and r["scale"] == "dilution"]
        for j in (0, 2):
            r = items[j]
            ax.plot(xs, [duration(float(r["gap"]), x) for x in xs], c=color,
                    ls="-" if not j else "--", lw=1.8)
            ax.scatter(float(r["n"]), float(r["required_min"]), marker="s" if clone=="D1" else "^",
                       s=42, color=color, zorder=5, edgecolor="white", linewidth=.5)
    reference = next(float(r["control_effect"]) for r in read("mitotic_interaction")
                     if r["endpoint"] == "anaphase" and r["summary"] == "mean")
    ax.axhline(reference, lw=1.45, c=RED)
    ax.axvline(float(items[0]["n"]), zorder=0, lw=1, c=SLATE, ls=":")
    ax.set(xlim=(6, 12), ylim=(0, 200), xlabel="Effective divisions in treated R6",
           ylabel="Added time per cycle (min)")
    ax.text(8.9, 155, "CellTrace scale\n8.72 divisions", color=SLATE, size=8.3)
    ax.legend(handles=[Line2D([], [], color=INK, label="Central"), Line2D([], [], color=INK,
              ls="--", label="Adverse ±0.10"), Line2D([], [], color=RED, label="U2OS comparator")],
              loc="upper center", bbox_to_anchor=(.49, 1.24), ncol=3, columnspacing=.9, fontsize=8)
    fig.text(.53, .52, "Comparator only  ·  6.9 min after MATCAP RNAi in a separate cell system.",
             color=SLATE, size=8.3)
    panel(fig, .04, .45, "C", "Where a static mixture reaches its limit",
          "Reanalysis of one displayed three-day Bliss matrix  ·  196 pairs")
    ax = fig.add_axes([.116, .165, .345, .224])
    z = np.zeros((14, 14), dtype=int)
    for r in read("bliss_cells"):
        z[int(r["row"])-1, int(r["col"])-1] = ((r["display"] == "color")
                                               + int(r["over_25"])+int(r["robust_over_25"]))
    ax.imshow(z, interpolation="none", cmap=mpl.colors.ListedColormap(
        ["#EDF1F3", "#9FCFCB", "#FAC56E", RED]), vmin=0, vmax=3, aspect="auto")
    ticks = np.arange(14)
    labels = [str(d) for d in DOSES]
    ax.set(xticks=ticks, yticks=ticks, yticklabels=labels, xticklabels=labels,
           xlabel="EPZ015666 (µM)", ylabel="Paclitaxel (µM)")
    ax.tick_params(length=0, labelsize=7.4)
    plt.setp(ax.get_xticklabels(), rotation=48, ha="right")
    for loc in ax.spines:
        ax.spines[loc].set_visible(False)
    for i in np.arange(14)-.5:
        ax.axhline(i, lw=.9, c="white")
        ax.axvline(i, lw=.9, c="white")
    for i in (12, 13):
        for j in (2, 10):
            # Two lowest paclitaxel rows, marked for the rank witness.
            ax.add_patch(Rectangle((j-.46, i-.46), .92, .92, fill=False, lw=1.35, ec=INK))
    ax.scatter([1], [11], s=40, marker="*", color="white")
    for x, name, color in zip((.052, .165, .267, .368), ("Censored", "0 to 25", "Above 25", "Robust >25"),
                              ("#EDF1F3", "#9FCFCB", "#FAC56E", RED)):
        fig.add_artist(Rectangle((x, .082), .012, .012, transform=fig.transFigure,
                                 facecolor=color, edgecolor=LIGHT, lw=.5))
        fig.text(x+.016, .083, name, size=7.9)
    panel(fig, .53, .45, "D", "A reversal two fixed profiles cannot fit",
          "Outlined cells in C  ·  Two fixed profiles require proportional columns")
    ax = fig.add_axes([.594, .182, .348, .194])
    grid(ax)
    cells = read("bliss_cells")
    for i, col, mark, name in [(13, PURPLE, "o", "12 nM"), (14, BLUE, "s", "6 nM")]:
        rr = [next(r for r in cells if int(r["row"]) == i and int(r["col"]) == j)
              for j in (11, 3)]
        mid = np.array([float(r["points"]) for r in rr])
        ext = np.array([mid-[float(r["low"]) for r in rr], [float(r["high"]) for r in rr]-mid])+5
        ax.errorbar([0, 1], mid, yerr=ext, color=col, fmt=mark+"-", ms=6, lw=1.6,
                    capsize=3.5, label=name+" paclitaxel")
    ax.set(xlim=(-.18, 1.18), ylim=(-5, 41), ylabel="Bliss score (points)",
           xticks=[0, 1], xticklabels=["0.049 µM", "12.5 µM"], xlabel="EPZ015666")
    ax.axhline(0, color=SLATE, lw=.7)
    ax.legend(loc="upper center", bbox_to_anchor=(.5, 1.21), ncol=2, fontsize=8.1)
    fig.text(.546, .107, "Whiskers include 360 readings plus ±5 points. Lines connect", size=8.4)
    fig.text(.546, .09, "the same paclitaxel dose. The star in C marks the peak.", size=8.4)
    fig.text(.04, .032, "Mueller et al. (2021), Figs. 2G, 4E–F and 5D   /   Girão et al. (2024), Fig. 2c   •   Reading allowances describe the figure only.",
             color=SLATE, size=8.2)
    save(fig, "response")


def transfer():
    fig = frame("How far do the molecular and drug effects travel?",
                "Distinct human cell systems  /  Each panel retains its own intervention, units and comparator")
    panel(fig, .04, .852, "A", "MATCAP loss and mitotic timing",
          "U2OS  ·  Added time from nuclear envelope breakdown")
    ax = fig.add_axes([.106, .602, .352, .18])
    grid(ax)
    timing = [r for r in read("mitotic_interaction") if r["summary"] == "mean"][:2]
    for j, (key, col, marker) in enumerate(zip(("control_effect", "VASH_KO_effect"),
                                                (BLUE, PURPLE), "os")):
        vs = [float(r[key]) for r in timing]
        xx = np.arange(2)+.13*(2*j-1)
        ax.vlines(xx, 0, vs, color=col, lw=1.7)
        ax.scatter(xx, vs, s=55, c=col, marker=marker, zorder=3)
        for x, v in zip(xx, vs):
            ax.text(x, v+(.6 if v > 0 else -.95), f"{v:+.1f}", size=8.7, ha="center",
                    weight="bold", color=col)
    ax.axhline(0, color=INK, lw=.9)
    ax.set(xlim=(-.5, 1.5), ylim=(-2, 8.6), xticks=[0, 1], xticklabels=["To metaphase", "To anaphase"],
           ylabel="RNAi − reference (min)")
    ax.legend(handles=legend_handles(["Control", "VASH1/2 knockout"], [BLUE, PURPLE]),
              ncol=2, loc="upper center", bbox_to_anchor=(.5, 1.23))
    fig.text(.04, .524, "Pooled cell means. Experiment assignments are unavailable.", color=SLATE, size=8.3)
    panel(fig, .53, .852, "B", "GEF-H1 release after paclitaxel",
          "U2OS  ·  Microtubule / cytoplasm ratio relative to each control")
    ax = fig.add_axes([.683, .603, .263, .192])
    ax.axvline(1, color=SLATE, lw=.85)
    sensors = [r for r in read("gef_changes") if r["endpoint"] == "MT_cytoplasm"]
    for row, y in zip([sensors[i] for i in [0, 1, 5, 4]], (3, 2, 1, 0)):
        col = TEAL if y >= 2 else BLUE
        lo, mid, hi = [float(row[k]) for k in ("min_ratio","ratio","max_ratio")]
        ax.hlines(y, lo, hi, color=col, lw=1.65)
        ax.scatter(mid, y, color=col, s=45, zorder=3)
    ax.axhline(1.5, color=LIGHT, lw=1)
    ax.set(xticks=[.7, .8, .9, 1, 1.1, 1.2], yticks=[3, 2, 1, 0], ylim=(-.6, 3.6), xlim=(.65, 1.21),
           yticklabels=["Paclitaxel", "Discodermolide", "MATCAP", "VASH2 / SVBP"],
           xlabel="Ratio of experiment means")
    ax.tick_params(axis="y", length=0)
    fig.text(.53, .524, "Ranges cover all pairings of means from three experiments per arm.", color=SLATE, size=8.1)
    panel(fig, .04, .45, "C", "Taxane response after MRTX1719 selection",
          "Human lung cancer  ·  Published six-day differences")
    ax = fig.add_axes([.16, .15, .3, .226])
    ax.axvline(0, color=SLATE, lw=1)
    ax.axhline(2.5, color=LIGHT)
    ax.axhline(3.5, color=LIGHT)
    for j, (line, col, sym) in enumerate(zip(("H838", "H1437"), (INK, GOLD), "os")):
        rows = [r for r in read("human_drugs") if r["line"] == line][:7]
        ax.scatter([float(r["difference"]) for r in rows], np.arange(6, -1, -1)+.12*(1-2*j),
                   c=col, marker=sym, s=31, label=line, zorder=3)
    ax.set(yticks=np.arange(6, -1, -1), yticklabels=[r["label"].split()[0].title() for r in rows],
           ylim=(-.55, 6.55), xlim=(-.016, .056), xticks=[-.01, 0, .01, .02, .03, .04, .05],
           xlabel="Selected − control (published units)")
    ax.tick_params(axis="y", length=0)
    ax.legend(loc="upper center", bbox_to_anchor=(.5,1.2), ncol=2)
    fig.text(.04, .085, "Sensitization required a difference below −0.25 and adjusted P < 0.05.", color=SLATE, size=8.3)
    panel(fig, .53, .45, "D", "Opposite shifts in paclitaxel midpoint",
          "Distinct enzymes and cell types  ·  Within-study controls")
    ax = fig.add_axes([.694, .15, .252, .226])
    ax.axvline(1, color=SLATE, lw=.9)
    v = {(r["panel"], r["arm"]): float(r["taxol_IC50_nM"]) for r in read("taxane_interventions")}
    labels = []
    for i, (tab, drug, ref, name) in enumerate([
            ("6F","TTL","ctrl50","HCT-116  /  TTL ↓"), ("6F","MCAK","ctrl50","HCT-116  /  MCAK ↓"),
            ("7E","TTL","control","T-47D  /  TTL ↓"), ("7E","MCAK","control","T-47D  /  MCAK ↓"),
            ("3A","VASH2","control","H520  /  VASH2 ↑")]):
        ratio = v[tab, drug]/v[tab, ref]
        color = TEAL if ratio < 1 else RED
        ax.hlines(4-i, 1, ratio, color=color, lw=1.6)
        ax.scatter(ratio, 4-i, s=42, c=color, zorder=4)
        labels.append(name)
    ax.set_xscale("log", base=2)
    ax.set(xlim=(.215,4.35), ylim=(-.5,4.5), yticks=range(4,-1,-1), yticklabels=labels,
           xticks=[.25,.5,1,2,4], xticklabels=["¼","½","1","2","4"], xlabel="Paclitaxel IC$_{50}$ ratio")
    ax.tick_params(axis="y", length=0)
    fig.text(.53, .085, "↓ depletion   ↑ overexpression     •     A lower ratio indicates sensitization.",
             color=SLATE, size=8.15)
    fig.text(.04, .032, "Girão et al., Fig. 2   /   Meiring et al., Fig. 3 and Extended Data 4   /   Fu et al., S2–S3   /   Lopes et al., Figs. 6–7   /   Wang et al., Fig. 3",
             color=SLATE, size=8.2)
    save(fig, "transfer")


def joint():
    """Feasibility and the simultaneous crossing on a common four-day scale."""
    fig = plt.figure(figsize=(10.5, 6.85))
    head(fig, "Could one harmful process explain the two drug responses?",
         "KP1-R6 and two deletion clones  /  Daily log inhibition with arbitrary monotone clone responses", "CX-006")
    panel(fig, .04, .84, "A", "A shortfall in either order")
    fig.text(.04, .800, "Allow ±0.05 in each normalized signal. A lower injury must",
             size=8.7, color=SLATE)
    fig.text(.04, .773, "leave a clone contrast no larger than the higher total cost.", size=8.7, color=SLATE)
    ax = fig.add_axes([.155, .574, .285, .131])
    rows = [r for r in read("axis_limits") if r["group"] == "R6+D1+D2" and r["allowance"] == "0.05"]
    for i, row in enumerate(rows):
        need, have = [float(row[k]) for k in ("min_excess_per_day", "max_later_per_day")]
        ax.hlines(1-i, have, need, color=SLATE, lw=1.6)
        for x, color, sym, align in ((need, RED, "D", "left"), (have, BLUE, "o", "right")):
            ax.scatter(x, 1-i, marker=sym, color=color, s=48, zorder=3)
            ax.text(x+(.006 if align == "left" else -.006), 1-i-.09, f"{x:.3f}",
                    color=color, size=8.4, ha=align, weight="bold")
    ax.set(xlim=(0, .182), ylim=(-.55, 1.65), xticks=[0, .05, .1, .15],
           yticks=[1, 0], yticklabels=["EPZ lower\nDeletion 2", "Paclitaxel lower\nR6"],
           xlabel="Inhibitory cost per day")
    ax.tick_params(axis="y", length=0)
    ax.legend(handles=[Line2D([], [], lw=0, marker=m, ms=6, color=c, label=l)
                       for m, c, l in (("o", BLUE, "Available maximum"), ("D", RED, "Required minimum"))],
              loc="upper center", bbox_to_anchor=(.39, 1.45), ncol=2, handletextpad=.2,
              columnspacing=1.2, fontsize=8.2)
    panel(fig, .04, .415, "B", "What size change permits a fit?")
    fig.text(.04, .376, "Smallest uniform reading allowance across all three clones", color=SLATE, size=8.5)
    ax = fig.add_axes([.158, .185, .286, .142])
    ax.axvspan(5, 10, color=PALE)
    for x in (5, 10):
        ax.axvline(x, lw=1, c=SLATE, ls=":")
    for j, order in enumerate(("E<P", "P<E")):
        thresholds = [100*float(r["min_reading_change"]) for r in read("axis_orders")
                      if r["order"] == order and r["group"] == "R6+D1+D2"]
        col = (TEAL, PURPLE)[j]
        ax.scatter(thresholds, [2, 1, 0], color=col, s=44, marker="os"[j], zorder=3,
                   label=("EPZ lower", "Paclitaxel lower")[j])
    ax.tick_params(axis="y", length=0)
    ax.set(xlim=(0, 12), ylim=(-.55, 2.55), xticks=[0, 2.5, 5, 7.5, 10, 12],
           yticks=[2, 1, 0], yticklabels=["Daily log", "Terminal log", "Linear"],
           xlabel="Signal change (percentage points)")
    ax.legend(loc="upper center", bbox_to_anchor=(.40, 1.34), ncol=2, handletextpad=.2, fontsize=8.2)

    panel(fig, .505, .84, "C", "A joint reversal at an intermediate dose")
    fig.text(.505, .800, "Four-day equivalent R6 / deletion ratios from the two anchors", color=SLATE, size=8.7)
    ax = fig.add_axes([.581, .338, .339, .42])
    ax.axhline(0, c=SLATE, lw=.9, ls=":")
    ax.axvline(0, c=SLATE, lw=.9, ls=":")
    for cond, t, col, mark in (("E", 5, TEAL, "s"), ("P", 4, PURPLE, "o")):
        lo, hi = signals(("R6", "D1", "D2"), (cond,))
        for e, alpha in ((.1, .10), (.05, .22)):
            # Convex hull is exact in log space. Both ratios share the R6 numerator.
            cloud = np.array([4/t*np.log(r/np.array([a, b]))
                              for r, a, b in product(*zip(lo[0]-e, hi[0]+e))])
            pts = cloud[ConvexHull(cloud).vertices]
            ax.fill(*pts.T, color=col, alpha=alpha, lw=0)
            ax.plot(*np.vstack((pts, pts[0])).T, color=col, lw=.8)
        m = (lo[0]+hi[0])/2
        ax.scatter(*(4/t*np.log(m[0]/m[1:])), s=52, color=col, marker=mark, zorder=4)
    ax.scatter(0, 0, c=INK, s=51, marker="D", zorder=5)
    ax.text(-.06, .06, "Vehicle", ha="right", color=INK, size=8.5, weight="bold")
    ax.text(-1.07, -.25, "Paclitaxel\n10 nM", color=PURPLE, size=8.4, weight="bold")
    ax.text(.08, .74, "EPZ015666   10 µM", color=TEAL, size=8.4, weight="bold")
    tick = [.4, .6, 1, 1.5, 2]
    ax.set(xlim=(-1.13, .97), ylim=(-1.25, .92), xticks=np.log(tick), yticks=np.log(tick),
           xticklabels=tick, yticklabels=tick, xlabel="R6 / deletion 1", ylabel="R6 / deletion 2")
    fig.text(.513, .241, "Inner and outer regions show ±0.05 and ±0.10 reading allowances.",
             color=SLATE, size=8.2)
    fig.add_artist(Rectangle((.504, .093), .456, .12, transform=fig.transFigure, fc=PALE))
    fig.text(.519, .178, "If EPZ gives the lower injury, a continuous paclitaxel response", size=8.6)
    fig.text(.519, .15, "must reach the green region at a dose below 10 nM.", size=8.6)
    fig.text(.519, .119, "At ±0.10, both ratios must reach at least about 1.17 and 1.11.",
             color=TEAL, weight="bold", size=8.5)
    fig.add_artist(Line2D([.04, .96], [.071, .071], color=LIGHT, lw=1.1))
    fig.text(.04, .033, "Mueller et al. (2021), Fig. 4E–F   /   Estimated plotted means. Regions describe reading uncertainty only. The reversal is a prediction.",
             color=SLATE, size=8.3)
    save(fig, "axis")


def lower():
    """Stress the two-anchor consequence against a sub-anchor paclitaxel reading."""
    fig = plt.figure(figsize=(10.5, 4.65))
    fig.text(.04, .918, "A lower paclitaxel dose challenges the shared mechanism", size=15, weight="bold")
    fig.text(.96, .923, "CX-006", color=RED, ha="right", size=8.5, weight="bold")
    fig.add_artist(Line2D([.04, .96], [.87, .87], color=LIGHT, lw=1.1))
    panel(fig, .04, .796, "D", "Signals used in the three-condition test")
    panel(fig, .525, .796, "E", "Minimum allowance for any fit")
    fig.text(.04, .733, "Approximate means  ·  Whiskers show ±0.10 per signal", color=SLATE, size=8.7)
    fig.text(.525, .733, "All six orders tested separately on each response scale", color=SLATE, size=8.7)
    ax = fig.add_axes([.103, .278, .348, .351])
    grid(ax)
    a, b = signals(("R6", "D1", "D2"), ("P_low", "E", "P"))
    for j, (marker, col) in enumerate(zip("os^", (INK, TEAL, BLUE))):
        x = np.arange(3) if j != 2 else np.arange(1, 3)
        ax.errorbar(x+.21*(j-1), (a[x, j]+b[x, j])/2, yerr=.10, ms=6.7, lw=1.3,
                    capsize=3, fmt=marker, color=col)
    ax.set(xlim=(-.48, 2.48), ylim=(0, 1.18), xticks=[0, 1, 2], ylabel="Signal / vehicle",
           xticklabels=["Paclitaxel\n1 nM  (L)", "EPZ015666\n10 µM  (E)", "Paclitaxel\n10 nM  (P)"])
    ax.legend(handles=legend_handles(["R6", "Deletion 1", "Deletion 2"], [INK, TEAL, BLUE]),
              loc="upper center", bbox_to_anchor=(.50, 1.24), ncol=3, handletextpad=.2)
    ax = fig.add_axes([.656, .278, .27, .351])
    ax.axvspan(0, 10, color=PALE)
    ax.axvline(10, c=SLATE, lw=1.1, ls=":")
    series = read("low_dose_orders")
    for j, scale in enumerate(("log_day", "log", "linear")):
        v = 100*min(float(r["min_allowance"]) for r in series if r["scale"] == scale)
        color = RED if v > 10 else TEAL
        ax.hlines(2-j, 0, v, color=color, lw=2)
        ax.scatter(v, 2-j, s=51, color=color, zorder=3)
        ax.text(v+.42, 2-j-.075, f"{v:.2f}", color=color, weight="bold", size=8.8)
    ax.text(9.8, 2.55, "10 points", color=SLATE, size=8.2, ha="right")
    ax.set(xlim=(0, 13.7), ylim=(-.55, 2.72), xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[2, 1, 0],
           yticklabels=["Daily log", "Terminal log", "Linear"], xlabel="Signal change (percentage points)")
    ax.tick_params(axis="y", length=0)
    fig.text(.04, .129, "Deletion 2 at 1 nM is left unrestricted. Both drawings of R6 define a single reading interval.", color=SLATE, size=8.5)
    fig.add_artist(Line2D([.04, .96], [.092, .092], color=LIGHT, lw=1.1))
    fig.text(.04, .036, "Mueller et al. (2021), Fig. 4E–F   /   Paclitaxel at four days and EPZ015666 at five days. Thresholds concern the plotted signals only.",
             color=SLATE, size=8.2)
    save(fig, "low_dose")



if __name__ == "__main__":
    setup()
    response()
    transfer()
    joint()
    lower()
