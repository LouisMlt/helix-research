"""Original vector figures. The molecular observations and synthetic illustrations are separate."""
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

from .cx006_data import OUT
from .cx006_model import interaction, crossover
from .cx006_stress import read

INK = '#102D40'
TEAL = '#00766D'
BLUE = '#0068A4'
RED = '#B3481D'
GOLD = '#D99A2B'
SLATE = '#496477'
LIGHT = '#DBE5EB'
PALE = '#F0F6F8'
PURPLE = '#765499'


def setup():
    mpl.rcParams.update({
        "font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans",
        "text.color": INK, "axes.labelcolor": INK, "axes.edgecolor": SLATE,
        "xtick.color": SLATE, "ytick.color": SLATE, "axes.linewidth": .65,
        "axes.spines.top": False, "axes.spines.right": False, "font.size": 9,
        "ytick.labelsize": 8.5, "xtick.labelsize": 8.5, "pdf.fonttype": 42,
        "svg.fonttype": "none", "svg.hashsalt": "helix-molecular-6",
        "legend.frameon": False, "legend.fontsize": 8.4,
    })


def save(fig, name):
    for fmt, meta in (("png", {}), ("svg", {"Date": None}), ("pdf", {"CreationDate": None})):
        target = OUT / (name+"."+fmt)
        fig.savefig(target, dpi=300, metadata=meta, facecolor="white")
        if fmt == "svg":
            target.write_text("\n".join(s.rstrip() for s in target.read_text().splitlines())+"\n")
    plt.close(fig)


def head(fig, title, lead, kind):
    fig.text(.04, .953, title, size=16, weight="bold")
    fig.text(.04, .918, lead, color=SLATE, size=9.7)
    fig.text(.96, .957, kind, color=TEAL if kind.startswith("D") else RED,
             ha="right", size=8.5, weight="bold")
    fig.add_artist(Line2D([.04, .96], [.897, .897], color=LIGHT, lw=1.1))


def panel(fig, x, y, letter, title, sub=""):
    fig.text(x, y, letter, size=12, color=BLUE, weight="bold")
    fig.text(x+.031, y, title, size=10.4, weight="bold")
    if sub:
        fig.text(x, y-.028, sub, color=SLATE, size=8.6)


def grid(ax):
    ax.set_axisbelow(True)
    ax.grid(axis="y", color=LIGHT, lw=.65)
    ax.tick_params(length=3)


def scheme(fig):
    panel(fig, .04, .858, "A", "A test of two sequential cuts on the same tubulin tail")
    ax = fig.add_axes([.04, .698, .92, .144])
    ax.set(xlim=(0, 100), ylim=(0, 15))
    ax.axis("off")
    for x, n, label in ((12, 2, "Intact  ·  Y"), (49, 1, "Intermediate  ·  ΔY"),
                        (86, 0, "Product  ·  ΔC2")):
        ax.add_patch(FancyBboxPatch((x-8.5, 6), 9, 4, boxstyle="round,pad=.2,rounding_size=1.4",
                                    edgecolor="none", facecolor=INK))
        ax.text(x-4, 8, "α-tubulin", color="white", ha="center", va="center", size=8.1)
        ax.plot([x+.5, x+2.6+n*3.1], [8, 8], lw=1.5, c=SLATE, zorder=-1)
        for j in range(n):
            pos = x+4.3+j*3.7
            ax.scatter(pos, 8, s=272, c=[TEAL, BLUE][j], zorder=2)
            ax.text(pos, 8, ["E", "Y"][j], va="center", ha="center", size=8.4,
                    weight="bold", color="white")
        ax.text(x, 2.4, label, ha="center", va="center", size=9, weight="bold")
    for left, right, label in [(23, 38, "Remove Tyr"), (58, 75, "Remove Glu")]:
        ax.add_patch(FancyArrowPatch((left, 8), (right, 8), arrowstyle="-|>",
                                     mutation_scale=11, lw=1.2, color=SLATE))
        ax.text((left+right)/2, 10.1, label, ha="center", color=SLATE, size=8.6)
    fig.text(.04, .685, "Prediction   The extra ΔC2 signal after starting at ΔY should follow the shape of the intermediate trace.",
             size=9.25, color=TEAL, weight="bold")


def empirical():
    fig = plt.figure(figsize=(9, 8.9))
    head(fig, "Does the first cut predict the second?",
         "MATCAP1 on Taxol-stabilized microtubules   /   Time-course prediction and a separate lattice comparison",
         "DEPOSITED DATA")
    scheme(fig)
    panel(fig, .04, .632, "B", "Two starting substrates", "ΔC2 fluorescence change  ·  24 microtubules per arm")
    panel(fig, .527, .632, "C", "Precleavage advantage", "Observed difference and predictions  ·  final bin set to 1")
    x = np.arange(50, 601, 100)
    ax = fig.add_axes([.111, .409, .345, .158])
    for key, label, color, marker in [("primed", "Precleaved", TEAL, "s"),
                                      ("intact", "Intact", INK, "o")]:
        y = [float(t[key]) for t in read("gap")]
        ax.plot(x, y, color=color, lw=1.7, marker=marker, ms=4.5, label=label)
    ax.set(xlim=(0, 600), xticks=[0, 150, 300, 450, 600], ylim=(0, 194),
           yticks=[0, 50, 100, 150], ylabel="ΔC2 change (a.u.)", xlabel="Time (s)")
    grid(ax)
    ax.legend(loc="upper left", handlelength=1.7, borderaxespad=.12)
    ax = fig.add_axes([.602, .409, .35, .158])
    for k, c, ls, z in (("gap_linear", SLATE, ":", 1), ("gap_from_C", RED, "--", 1),
                        ("gap_from_D", BLUE, "-", 2)):
        rows = [t for t in read("shape") if t["bin_s"] == "100" and t["comparison"] == k]
        ax.plot(x, [float(t["predicted_scaled"]) for t in rows], lw=2 if z==2 else 1.6,
                c=c, ls=ls, zorder=z)
    ax.scatter(x, [float(t["observed_scaled"]) for t in rows], c=INK, s=25, zorder=4)
    ax.set(xlim=(0, 600), xticks=[0, 150, 300, 450, 600], ylim=(0, 1.09),
           yticks=[0, .25, .5, .75, 1], ylabel="Scaled excess ΔC2", xlabel="Time (s)")
    grid(ax)
    handles = [Line2D([], [], marker="o", markersize=4.5, color=INK, ls="none", label="Observed")]
    for col, style, value in ((BLUE, "-", "ΔY"), (RED, "--", "ΔC2"), (SLATE, ":", "Ramp")):
        handles.append(Line2D([], [], color=col, ls=style, lw=1.8, label=value))
    ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(-.02, 1.06),
              fontsize=7.8, ncol=2, handlelength=1.35, columnspacing=.7, handletextpad=.4)
    panel(fig, .04, .312, "D", "Prediction error by time resolution",
          "Lower is better  ·  final-bin normalization at each width")
    panel(fig, .527, .312, "E", "Binding and intermediate signal",
          "Mean relative to GDP vehicle  ·  separate assays")
    ax = fig.add_axes([.111, .099, .345, .15])
    scores = read("scores")
    for i, (k, col, name) in enumerate(zip(("gap_from_D", "gap_from_C", "gap_linear"),
                                           (BLUE, RED, SLATE), ("ΔY", "ΔC2", "Ramp"))):
        vals = [float(t["rmse"]) for t in scores if t["comparison"] == k]
        ax.bar(np.arange(3)+(i-1)*.245, vals, color=col, width=.219, label=name)
    ax.set(xticks=[0, 1, 2], xticklabels=["100 s", "50 s", "5 s"], ylim=(0, .34),
           yticks=[0, .10, .20, .30], ylabel="Normalized RMSE")
    grid(ax)
    ax.legend(ncol=3, loc="upper left", borderaxespad=.1, fontsize=8,
              columnspacing=1.25, handlelength=1.3, handletextpad=.55)
    ax = fig.add_axes([.602, .099, .35, .15])
    values = read("lattice")[:3]
    for i, (key, col, label) in enumerate([("binding", BLUE, "MATCAP1 binding"),
                                            ("D", TEAL, "ΔY after 6 min")]):
        y = [float(v[key]) for v in values]
        a = np.arange(3)+(i-.5)*.32
        ax.bar(a, y, color=col, width=.29, label=label)
        for pos, val in zip(a, y):
            ax.text(pos, val+.06, f"{val:.2f}", ha="center", size=7.9, color=col)
    ax.set(xticks=[0, 1, 2], xticklabels=["GDP", "GDP + Taxol", "GMPCPP"],
           ylim=(0, 3.75), yticks=[0, 1, 2, 3], ylabel="Relative signal")
    grid(ax)
    ax.legend(loc="upper left", borderaxespad=.18, fontsize=8, handlelength=1.2)
    fig.text(.04, .044, "B–C   Each point averages a 100 s interval. The assays pool microtubules across experiments with no run identifiers.",
             size=8.25, color=SLATE)
    fig.text(.04, .021, "Source   Yue et al., The EMBO Journal (2026), Figs. 3D, 4H, 5D and 6C. Reanalysis of source workbooks.",
             size=8.25, color=SLATE)
    save(fig, "substrate")


def conditional():
    fig = plt.figure(figsize=(9, 7.7))
    head(fig, "How shorter residence can reverse a response",
         "Two sequential cuts   /   Product per newly incorporated dimer, measured at first exit or the end of a window",
         "MODEL ONLY")
    panel(fig, .04, .845, "A", "Equal counts can hide different ages",
          "Illustration with two complete resets in each film")
    panel(fig, .528, .845, "B", "A bound for any spacing of resets",
          "Uniform incorporation and complete resets assumed")
    ax = fig.add_axes([.092, .576, .365, .177])
    for i, (w, c, title) in enumerate([([1/3]*3, BLUE, "Even"), ([.96, .02, .02], RED, "Clustered")]):
        base = 1.19-i*1.17
        for start, end in zip(np.cumsum([0]+w)[:-1], np.cumsum(w)):
            ax.fill_between([start, end], [base, base], [base+end-start, base],
                            alpha=.22, color=c)
            ax.plot([start, end], [base+end-start, base], lw=1.8, color=c)
            if end < .999:
                ax.plot([end, end], [base, base+.87], color=SLATE, lw=.75, ls=":")
        ax.text(.99, base+.74, title, ha="right", fontsize=8.4, color=c, weight="bold",
                bbox=dict(facecolor="white", edgecolor="none", pad=1))
        ax.hlines(base, 0, 1, color=SLATE, lw=.65)
    ax.set(xlim=(0, 1), xticks=[0, .25, .50, .75, 1], ylim=(0, 2.15), yticks=[],
           xlabel="Incorporation time / window length", ylabel="Time until exit or end")
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax = fig.add_axes([.598, .576, .349, .177])
    n = np.linspace(1, 5, 100)
    ax.fill_between(n, n, 5.2, color="#DCEFEA")
    ax.plot(n, n, color=TEAL, lw=1.8)
    ax.set(xlim=(1, 5), ylim=(1, 5), xticks=range(1, 6), yticks=range(1, 6),
           xlabel="Mean segments in high-activity arm", ylabel="Activity multiplier  $r$")
    ax.text(1.17, 4.12, "ΔC2 cannot be lower", color=TEAL, size=8.8, weight="bold")
    ax.text(4.85, 1.58, "Ordering unresolved", color=SLATE, size=8.6, ha="right")
    ax.tick_params(length=3)
    panel(fig, .04, .452, "C", "The sign of the STMN2 contrast depends on exposure",
          "Equal intervals within each film   ·   Assumed activity multiplier 3.80   ·   Both rates scale together")
    ax = fig.add_axes([.11, .16, .833, .213])
    xs = np.logspace(-1, 2.5, 400)
    r = float(read("exposure_bounds")[0]["binding_ratio"])
    ax.axhline(0, color=SLATE, lw=.85)
    for rho, col, ls in [(.3, PURPLE, "--"), (1., BLUE, "-"), (3., TEAL, "-.")]:
        ys = [interaction(x, rho, r) for x in xs]
        ax.semilogx(xs, ys, color=col, lw=2, ls=ls, label=f"$b/a={rho:g}$")
        ax.scatter(crossover(rho, r), 0, s=29, zorder=5, color=col, edgecolors="white", lw=.65)
    ax.set(xlim=(.1, 316), ylim=(-.082, .082), ylabel="Difference in ΔC2 gain",
           yticks=[-.06, -.03, 0, .03, .06], xlabel="Baseline first-cut exposure  $aT$  (dimensionless)")
    ax.legend(ncol=3, loc="upper left", columnspacing=1.1, handlelength=2.3)
    grid(ax)
    ax.text(.12, .024, "Larger gain with more STMN2", size=8.5, color=SLATE)
    ax.text(295, -.054, "Smaller gain with more STMN2", ha="right", size=8.5, color=SLATE)
    fig.text(.04, .064, "C   The curves illustrate a conditional interaction. The markers show zeros for three different ratios of second to first hazard.",
             size=8.35, color=SLATE)
    fig.text(.04, .036, "Inputs   Approximate count weights from Matson et al., Fig. 1H, and a binding ratio from Yue et al., Fig. 5F, used as scenarios.",
             size=8.35, color=SLATE)
    save(fig, "residence")


if __name__ == "__main__":
    setup()
    empirical()
    conditional()
