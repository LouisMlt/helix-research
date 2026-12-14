"""Editable vector figures, built entirely from reduced results and original paths."""
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.path import Path
from matplotlib.patches import Circle, Ellipse, PathPatch
import numpy as np

from .cx008_data import OUT, read
from .cx006_figure import (INK, SLATE, LIGHT, PALE, TEAL, RED, BLUE, PURPLE,
                           GOLD, setup, grid, panel, head)


def finish(fig, name, foot):
    fig.add_artist(Line2D([.04, .96], [.058, .058], color=LIGHT, lw=.9))
    fig.text(.04, .025, foot, color=SLATE, size=8.7)
    for fmt, meta in (("png", {}), ("svg", {"Date": None}), ("pdf", {"CreationDate": None})):
        target = OUT / (name+"."+fmt)
        fig.savefig(target, dpi=300, metadata=meta, facecolor="white")
        if fmt == "svg":
            target.write_text("\n".join(s.rstrip() for s in target.read_text().splitlines())+"\n")
    plt.close(fig)


def key(ax, items, ncol=1):
    handles = [Line2D([], [], marker=m, color=c, linestyle="none", markersize=6.5,
                      markeredgewidth=1.3, label=lab) for m, c, lab in items]
    ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(-.01, 1.03), ncol=ncol,
              columnspacing=1.3, handletextpad=.3, borderaxespad=0)


def observation(ax, x, r, name):
    mid, lo, hi = [100*float(r[k]) for k in (name, "low", "high")]
    ax.errorbar(x, mid, [[mid-lo], [hi-mid]], capsize=4, color=INK, lw=1.4,
                fmt="o", ms=6.3, zorder=5)
    ax.text(x, hi+2.7, f"{mid:.2f}", ha="center", size=8.8, weight="bold")


def dot(ax, x, y, marker, color):
    ax.scatter(x, y, marker=marker, s=52, edgecolor="white", lw=.65, color=color, zorder=4)


def validation():
    fig = plt.figure(figsize=(11.4, 7.85))
    head(fig, "Predicting daughter death after spindle perturbation",
         "Black dots show means across movies. Whiskers span the reported replicate range. Colored markers are conditional forecasts.",
         "EVIDENCE   /   01")
    panel(fig, .04, .853, "A", "Breast cancer cells after addition of a CENP-E inhibitor",
          "Two reserved 72 h combinations and a separately locked 48 h test")
    ax = fig.add_axes([.103, .505, .455, .264])
    grid(ax)
    ax.axvspan(1.5, 2.5, color=PALE, zorder=-3)
    ax.set(xlim=(-.5, 2.5), ylim=(0, 87), yticks=range(0, 81, 20),
           ylabel="Daughter death (%)", xticks=range(3),
           xticklabels=["Cal51  ·  eribulin\n3 movies", "MDA-MB-231  ·  paclitaxel\n4 movies",
                        "Cal51  ·  paclitaxel\n3 movies  ·  48 h"])
    kinds = [("two", "D", BLUE, "K ≥ 2"), ("one_loss", "^", RED, "One loss"),
             ("additive", "s", PURPLE, "Additive")]
    key(ax, [("o", INK, "Observed")]+[k[1:] for k in kinds], 4)
    for i, r in enumerate(read("combination_outcomes")[1:]+read("short_outcome")):
        observation(ax, i-.225, r, "observed" if i < 2 else "mean")
        for j, (m, glyph, col, _) in enumerate(kinds):
            if i < 2:
                p = next(a for a in read("combination_predictions")
                         if a["block"] == r["block"] and a["model"] == m)
            else:
                p = next(a for a in read("short_predictions")
                         if a["input"] == r["block"] and a["model"] == m)
            dot(ax, i-.065+j*.155, 100*float(p["prediction"]), glyph, col)
    panel(fig, .612, .853, "B", "Vinorelbine in MCF10A",
          "Three 72 h movies per arm, scored daughters only")
    ax = fig.add_axes([.661, .505, .295, .264])
    grid(ax)
    ax.set(xlim=(-.45, 1.45), ylim=(-2, 63), yticks=range(0, 61, 15),
           ylabel="Daughter death (%)", xticks=[0, 1],
           xticklabels=["No induction\n155 daughters", "Plk4 induction\n149 daughters"])
    key(ax, [("o", INK, "Observed"), ("D", TEAL, "Early"), ("^", GOLD, "Deviation²")], 3)
    for i, r in enumerate(read("daughter_audit")[-2:]):
        observation(ax, i-.17, r, "mean")
        for j, (m, mk, c) in enumerate([("early", "D", TEAL), ("absolute2", "^", GOLD)]):
            p = next(a for a in read("inheritance_predictions")
                     if a["arm"] == r["arm"] and a["model"] == m)
            dot(ax, i+.02+j*.17, 100*float(p["mean"]), mk, c)
    panel(fig, .04, .389, "C", "Can the change in early multipolarity alone explain the increase?",
          "Maximum combination death under stable class risks and arbitrary stable daughter yields, evaluated on arm means")
    ax = fig.add_axes([.103, .145, .544, .177])
    grid(ax)
    ax.set(ylim=(0, 69), xlim=(-.5, 3.5), xticks=range(4), yticks=[0, 20, 40, 60],
           ylabel="Daughter death (%)",
           xticklabels=["Cal51\nvinorelbine", "Cal51\neribulin", "MDA-MB-231\npaclitaxel",
                        "Cal51\npaclitaxel, 48 h"])
    for i, r in enumerate(a for a in read("geometry_limits") if a["partition"] == "early"):
        y, h = [100*float(r[k]) for k in ("d1", "ceiling")]
        ax.plot([i, i], [y, h], color=LIGHT, lw=5)
        ax.plot(i, y, "o", ms=6.3, color=INK)
        ax.plot(i, h, marker="_", ms=18, mew=2.7, color=RED)
        ax.text(i+.12, h-2.2, f"{h:.1f}", color=RED, weight="bold", size=8.8)
        ax.text(i+.12, y-2.2, f"{y:.2f}", color=INK, weight="bold", size=8.8)
    fig.text(.696, .29, "Observed death", weight="bold", size=10)
    fig.text(.696, .253, "Composition ceiling", color=RED, weight="bold", size=10)
    fig.text(.696, .208, "The ceiling allows unequal numbers\nof daughters per spindle class. It requires\nstable scoring within each class.",
             color=SLATE, linespacing=1.5, va="top", size=9.1)
    finish(fig, "prediction", "Sources  •  Zhou et al. (2023), Tucker et al. (2024), Scribano et al. (2021).    K counts misaligned chromosomes at anaphase onset.")


def curve(ax, points, color, width, opacity=1):
    codes = [Path.MOVETO]+[Path.CURVE3]*(len(points)-1)
    ax.add_patch(PathPatch(Path(points, codes), fill=False, lw=width, edgecolor=color,
                           capstyle="round", alpha=opacity))


def mother(ax, x, y, errors):
    """Schematic of the anaphase spindle. Positions in drawing units only."""
    ax.add_patch(Ellipse((x, y), 2.62, 1.67, fc="#E8F4F2", ec="#3F8C8B", lw=1.3))
    for sign in (-1, 1):
        cx = x+.87*sign
        for b in np.linspace(-.9, .9, 7):
            curve(ax, [(cx, y), (x+.53*sign, y+b*.79), (x, y+b*.67)], "#69B2A9", .74)
            ax.plot([cx, cx+.24*sign*np.cos(b)], [y, y+.32*np.sin(b)],
                    color="#69B2A9", lw=.72)
        for t in range(5):
            cy = y+(t-2)*.195
            u = x+sign*(.20+.035*(t%2))
            curve(ax, [(cx, y), ((cx+u)/2, cy), (u, cy)], TEAL, .84)
            curve(ax, [(u-sign*.14, cy-.071), (u+sign*.17, cy),
                       (u-sign*.14, cy+.067)], PURPLE, 2.7)
        ax.add_patch(Circle((cx, y), .072, ec=INK, fc=GOLD, lw=.72))
    for i in range(errors):
        sign = (-1, 1)[i]
        u, v = x+.73*sign, y+.345*sign
        for z in (-1, 1):
            curve(ax, [(u-.076, v+z*.092), (u, v-z*.018),
                       (u+.076, v-z*.092)], RED, 2.4)
        ax.add_patch(Circle((u, v), .037, fc=GOLD, ec=RED, lw=.7))


def discriminator():
    fig = plt.figure(figsize=(11.4, 7.85))
    head(fig, "Does the second error land in the same mother?",
         "Two hypothetical changes to the Cal51 eribulin background hold the added mean count fixed. Only the distribution changes.",
         "PREDICTION   /   02")
    panel(fig, .04, .85, "A", "Dispersed errors", "Two mothers acquire one misaligned chromosome each")
    panel(fig, .53, .85, "B", "Concentrated errors", "One mother acquires two, the other acquires none")
    for left, errors in [(.041, [1, 1]), (.53, [2, 0])]:
        ax = fig.add_axes([left, .567, .421, .232])
        ax.set(xlim=(-1.5, 4.65), ylim=(-1.18, 1.01), aspect="equal")
        ax.axis("off")
        for x, k in zip((0, 3.15), errors):
            mother(ax, x, 0, k)
            ax.text(x, -1.085, f"K = {k}", color=INK, size=9.6, weight="bold", ha="center")
    for x, c, txt in [(.17, TEAL, "Spindle fibers"), (.387, PURPLE, "Segregating DNA"),
                      (.625, RED, "Misaligned chromosomes")]:
        fig.add_artist(Line2D([x-.031, x-.009], [.541, .541], lw=3, color=c))
        fig.text(x, .535, txt, size=9.3, color=SLATE)
    fig.add_artist(Line2D([.04, .96], [.505, .505], color=LIGHT))
    panel(fig, .04, .456, "C", "Competing death predictions",
          "Concentrated minus dispersed, in percentage points")
    ax = fig.add_axes([.11, .143, .395, .246])
    grid(ax)
    ax.set(xlim=(0, .61), ylim=(-15, 17), yticks=[-12, -6, 0, 6, 12],
           xticks=[0, .1, .2, .3, .4, .5, .6], ylabel="Difference in death (pp)",
           xlabel="Added misalignments per mother")
    ax.axhline(0, lw=1., color=SLATE)
    ax.axvline(.5, color=SLATE, lw=1., ls=":")
    for k, color, label, y in [("two", BLUE, "At least two", 12.2),
                               ("one_loss", RED, "One loss", -6),
                               ("any", PURPLE, "Any misalignment", -12.7)]:
        rows = [r for r in read("discriminator") if r["model"] == k]
        ax.plot([float(r["load"]) for r in rows], [float(r["contrast_pp"]) for r in rows],
                lw=2., color=color, ls="--" if k == "any" else "-")
        ax.text(.018, y, label, color=color, size=9, weight="bold")
        dot(ax, .5, float(rows[25]["contrast_pp"]), "o", color)
    panel(fig, .56, .456, "D", "At 0.50 extra misalignments per mother",
          "Predicted death among scored daughters, by hypothesis")
    ax = fig.add_axes([.617, .143, .333, .246])
    grid(ax)
    ax.set(xlim=(-.33, 1.47), ylim=(10, 40), yticks=[10, 20, 30, 40],
           xticks=[0, 1], xticklabels=["Dispersed", "Concentrated"], ylabel="Daughter death (%)")
    for k, col, dy, marker in [("two", BLUE, 1.65, "D"), ("one_loss", RED, -3.2, "^")]:
        r = next(v for v in read("discriminator") if v["model"] == k and v["load"] == "0.5")
        a, b = [float(r[u])*100 for u in ["single", "double"]]
        ax.plot([0, 1], [a, b], marker=marker, lw=2., color=col, ms=7)
        ax.text(-.06, a-.9, f"{a:.1f}", color=col, weight="bold", ha="right")
        ax.text(1.06, b+dy/2, f"{b:.1f}", color=col, weight="bold")
    key(ax, [("D", BLUE, "At least two"), ("^", RED, "One loss")], 2)
    finish(fig, "grouping", "Synthetic comparison  •  No matched intervention was observed. The two cartoons show the mothers affected by redistribution, not all cells.")


def render():
    setup()
    mpl.rcParams.update({"svg.hashsalt": "cx008"})
    validation()
    discriminator()


if __name__ == "__main__":
    render()
