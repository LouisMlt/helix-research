"""Original vector artwork. Uses only committed aggregate and synthetic results."""
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch
import numpy as np

from .cx007_data import OUT, result
from .cx006_figure import (INK, SLATE, LIGHT, PALE, TEAL, RED, BLUE, PURPLE,
                           GOLD, setup, grid, panel)

COLORS = (BLUE, RED, TEAL)


def page(title, subtitle, kind):
    fig = plt.figure(figsize=(10.6, 7.65))
    fig.text(.04, .952, title, size=16, weight="bold")
    fig.text(.04, .916, subtitle, color=SLATE, size=9.6)
    fig.text(.96, .953, kind, color=TEAL, weight="bold", ha="right", size=8.6)
    fig.add_artist(Line2D([.04, .96], [.895, .895], color=LIGHT, lw=1.1))
    return fig


def finish(fig, name, foot):
    fig.add_artist(Line2D([.04, .96], [.057, .057], color=LIGHT, lw=.9))
    fig.text(.04, .025, foot, color=SLATE, size=8.6)
    for fmt, meta in (("png", {}), ("svg", {"Date": None}), ("pdf", {"CreationDate": None})):
        target = OUT / (name+"."+fmt)
        fig.savefig(target, dpi=270, metadata=meta, facecolor="white")
        if fmt == "svg":
            target.write_text("\n".join(s.rstrip() for s in target.read_text().splitlines())+"\n")
    plt.close(fig)


def axis(fig, right, bottom, label, title, desc, left_pad=0):
    x = .525 if right else .04
    panel(fig, x, .475 if bottom else .854, label, title, desc)
    ax = fig.add_axes([x+.065+left_pad, .14 if bottom else .536, .36-left_pad,
                       .245 if bottom else .233])
    grid(ax)
    return ax


def vec(records, column):
    return np.array([float(r[column]) for r in records])


def chase():
    fig = page("When does STMN2 loss begin?",
               "Published translation-block chases constrain the first hour, even without transferring rates between cell types.",
               "TURNOVER   /   01")
    a = axis(fig, 0, 0, "A", "A rapid decline followed by a plateau",
             "U2OS, Deng Fig. 3A   •   Approximate means ± SD, n = 4")
    for color, name, lab in zip(COLORS, ("CHX", "PTX", "CA4"), ("CHX only", "+ paclitaxel", "+ CA4")):
        r = next(r for r in result("turnover") if r["condition"] == name)
        y = [float(r[k]) for k in ("m", "v", "w")]
        a.errorbar([0, 1, 2, 4], [1]+y, [0]+[float(r[k]) for k in ("sd1", "sd2", "sd4")],
                   color=color, elinewidth=1, lw=1.6, capsize=3, marker="o", ms=5,
                   markeredgecolor="white", markeredgewidth=.8)
        a.text(4.21, y[-1]-.015, lab, size=8.6, color=color, weight="bold")
    a.set(xlim=(-.12, 5.86), ylim=(0, 1.1), xticks=[0, 1, 2, 4], ylabel="Fraction of starting signal")
    a.text(.95, .88, "Hours after CHX", ha="right", transform=a.transAxes, color=SLATE)

    b = axis(fig, 1, 0, "B", "What can survive to hour four?",
             "Conditional limits at the central one- and two-hour readings", .043)
    sets = [("3A", "PTX"), ("3C", "PTX"), ("3Biii", "4D")]
    for y, (pan, arm) in zip([2, 1, 0], sets):
        z = next(r for r in result("turnover") if r["panel"] == pan and r["condition"] == arm)
        lo, hi, w = [float(z[c]) for c in ("lower", "upper", "w")]
        b.plot([lo, hi], [y, y], lw=7, solid_capstyle="butt", color=TEAL)
        b.plot([hi, w], [y, y], lw=1.1, ls=":", color=SLATE)
        b.scatter(w, y, color=RED, zorder=4, edgecolor="white", s=58)
        b.text(w+.012, y-.054, f"{w:.3f}", size=8.4, color=RED)
    b.set(xlim=(0, .409), ylim=(-.45, 2.92), yticks=[2, 1, 0],
          yticklabels=["U2OS + PTX", "Neurons + PTX", "U2OS 4D"])
    b.legend([Line2D([], [], lw=6, color=TEAL), Line2D([], [], ls="", marker="o", color=RED)],
             ["Stationary bounds", "Read from graph"], loc="upper left", ncol=2, handlelength=1.45)
    b.grid(False)
    b.grid(axis="x", color=LIGHT, lw=.65)

    c = axis(fig, 0, 1, "C", "A ten-minute test in induced neurons",
             "PTX   •   Unmeasured signals allowing ±0.05 at 1, 2 and 4 h")
    r = [r for r in result("early_design") if r["arm"] == "3C_PTX" and r["allowance"] == "0.05"]
    t = vec(r, "minute")
    c.fill_between(t, vec(r, "staged_min"), vec(r, "staged_max"), color=BLUE, alpha=.19)
    for col in ("staged_min", "staged_max"):
        c.plot(t, vec(r, col), color=BLUE, lw=1.3)
    c.plot(t, vec(r, "stationary_cap"), color=TEAL, lw=1.8)
    c.plot([10, 10], [.8554, .9205], color=RED, lw=2.2, marker="_", ms=9)
    c.annotate("0.065 gap", xy=(10, .884), xytext=(13, .976), color=RED, weight="bold",
               size=8.2, arrowprops=dict(arrowstyle="->", color=RED, lw=.8))
    c.text(2.5, .765, "Equilibrium ceiling", color=TEAL, weight="bold", size=8.5)
    c.text(21, .894, "Two stages", color=BLUE, weight="bold", size=8.5)
    c.set(xlim=(0, 32), ylim=(.575, 1.025), xlabel="Time after onset (min)", ylabel="Predicted fraction")

    d = axis(fig, 1, 1, "D", "What if some molecules are already primed?",
             "Ten-minute margin at equal transition rates   •   Numerical grid")
    for i, (name, key) in enumerate([("U2OS + PTX", "3A_PTX"), ("Neurons + PTX", "3C_PTX"),
                                     ("U2OS 4D", "3Biii_4D")]):
        r = [r for r in result("stage_stress") if r["arm"] == key and r["first_over_second"] == "1"]
        d.plot(vec(r, "ready"), vec(r, "separation"), color=COLORS[i], marker="os^"[i],
               ms=4.5, lw=1.5, label=name)
    d.axhline(0, color=INK, lw=1)
    d.set(xlim=(-.02, .77), xticks=[0, .1, .25, .50, .75], ylim=(-.077, .081),
          xlabel="Labile fraction already in the second state", ylabel="Lower limit minus ceiling")
    d.legend(loc="upper right", fontsize=8)
    finish(fig, "turnover", "CHX, cycloheximide   •   PTX, paclitaxel   •   CA4, combretastatin A4   |   Markers in A–B are plot readings. C–D show model predictions.")


def signaling():
    fig = page("Does residual RhoA explain the actin response?",
               "HT1080   •   Nocodazole calibration and reserved paclitaxel responses in Meiring et al., followed by an exploratory dose contrast.",
               "SIGNALING   /   02")
    a = axis(fig, 0, 0, "A", "Forecasts for the withheld drug",
             "F-actin relative to vehicle at 1 h   •   Bar spans 3 experiment means", .031)
    preds = result("predictions")
    for x, lab, color, marker in [("WT", "WT", BLUE, "o"), ("KO", "GEF-H1 KO", RED, "s")]:
        z = next(r for r in result("observed_arms") if r["line"] == x and r["arm"] == "P")
        a.plot([float(z["min"]), float(z["max"])], [5, 5], lw=3, color=color)
        a.scatter(np.exp(float(z["mean_log"])), 5, s=48, marker=marker, edgecolor="white",
                  color=color, label=lab, zorder=3)
        for i, key in enumerate(("gate", "switch", "bulk", "difference", "loss")):
            z = next(r for r in preds if r["model"] == key and r["arm"] == x+"_P")
            a.scatter(float(z["fold"]), 4-i+((.10 if x == "WT" else -.10) if key == "loss" else 0),
                      s=39, marker=marker, facecolors="white",
                      edgecolors=color, lw=1.5, zorder=3)
    a.set(xlim=(.92, 2.32), ylim=(-.52, 5.54), yticks=range(6),
          yticklabels=["Loss alone", "Difference", "Bulk", "Switch", "Gate", "Observed"])
    a.axhline(4.5, color=SLATE, lw=.9, ls=":")
    a.legend(loc="lower right", ncol=2, fontsize=8.2, handletextpad=.1, columnspacing=.7)

    b = axis(fig, 1, 0, "B", "Small residual output despite a large input",
             "KO / WT ratios of changes at 10 µM   •   Different readouts")
    r = [v for v in result("traces") if v["primary_window"] == "1"]
    t, ratio = vec(r, "minute"), vec(r, "KO")/vec(r, "WT")
    b.plot(t, ratio, color=BLUE, marker="o", ms=4.3)
    b.axhline(ratio.min(), color=BLUE, lw=1.1, ls="--")
    b.axhspan(0, .110639, color=RED, alpha=.1)
    b.axhline(.110639, color=RED, lw=1.2)
    b.text(5, .284, "RhoA2G minimum   0.354", weight="bold", size=8.6, color=BLUE)
    b.text(5, .035, "Log actin upper ratio   0.111", weight="bold", size=8.6, color=RED)
    b.text(29.5, .566, "Time (min)", ha="right", size=8.6, color=SLATE)
    b.set(ylim=(0, .655), xlim=(3.3, 30.7), ylabel="Response ratio", xticks=[4, 10, 15, 20, 25, 30])

    c = axis(fig, 0, 1, "C", "A steep shared response also survives",
             "Illustrative Hill curves use the test drug   •   Ranges of run means")
    x = np.linspace(.001, 1.05, 230)
    for i, row in enumerate(result("hill_examples")):
        z = float(row["amplitude"])/(1+(float(row["half"])/x)**float(row["n"]))
        c.plot(x, np.exp(z), color=PURPLE, lw=1.8 if i == 1 else .9, ls="-" if i == 1 else "--")
    for g, drug, where in [("WT", "N", (.78, 2.245)), ("WT", "P", (.445, 1.855)),
                           ("KO", "N", (.015, 1.21)), ("KO", "P", (.245, 1.32))]:
        r = next(s for s in result("observed_arms") if s["line"] == g and s["arm"] == drug)
        pos = float(next(s for s in preds if s["model"] == "bulk" and
                         s["arm"] == g+"_"+drug)["signal"])
        color = BLUE if g == "WT" else RED
        c.plot([pos]*2, [float(r["min"]), float(r["max"])], lw=1.5, color=color)
        c.scatter(pos, np.exp(float(r["mean_log"])), marker="o" if g == "WT" else "s",
                  color=color, edgecolor="white", s=44, zorder=5)
        c.text(*where, g+" · "+drug, color=color, weight="bold", size=8.5)
    c.set(xlim=(-.02, 1.085), ylim=(.88, 2.46), ylabel="F-actin fold", xlabel="Pooled RhoA2G change / WT nocodazole")

    d = axis(fig, 1, 1, "D", "A lower-dose prediction in WT",
             "1 µM paclitaxel   •   Requires alignment of the two imaging panels", .025)
    d.grid(False)
    d.grid(axis="x", color=LIGHT, lw=.7)
    for i, (low, high, color, txt) in enumerate([(1, 1.051776, PURPLE, "≤ 1.052"),
                                                (1.000078, 1.26972, SLATE, "1.000 – 1.270"),
                                                (1.097227, 1.340855, BLUE, "1.097 – 1.341")]):
        d.plot([low, high], [2-i]*2, color=color, lw=9, solid_capstyle="butt")
        d.text((low+high)/2, 2.18-i, txt, color=color, weight="bold", ha="center", size=8.8)
    d.axvspan(1.051776, 1.097227, color=GOLD, alpha=.2)
    d.set(yticks=[0, 1, 2], yticklabels=["WT linear", "Per cell", "Pooled"], ylim=(-.42, 2.64),
          xlim=(.965, 1.37), xlabel="Predicted F-actin fold at 1 h")
    finish(fig, "signaling", "N, nocodazole   •   P, paclitaxel   |   A shows five forecasts. D compares pooled monotonicity, signed per-cell monotonicity and a linear WT law.")


def cartoon(fig):
    panel(fig, .04, .854, "A", "A reversible buffer can retain a record of past tubulin availability",
          "One possible molecular interpretation   •   Stoichiometry idealized, membrane and degradation steps unresolved")
    a = fig.add_axes([.04, .516, .92, .284])
    a.set(xlim=(0, 100), ylim=(0, 22), aspect="equal")
    a.axis("off")

    def arrow(x, y, x1, y1, two=False):
        a.add_patch(FancyArrowPatch((x, y), (x1, y1), arrowstyle="<->" if two else "->",
                                    lw=1.35, color=SLATE, mutation_scale=11))

    def bead(x, y, color, size=1, angle=0, opacity=1):
        a.add_patch(Ellipse((x, y), size*2.7, size*2.15, angle=angle, lw=.5, ec="white",
                            fc=color, alpha=opacity))
        a.add_patch(Ellipse((x-.3*size, y+.41*size), size*1.17, size*.47,
                            angle=angle+10, color="white", alpha=.22, lw=0))

    def protein(x, y, n=11.4, angle=0):
        t = np.linspace(0, n, 230)
        q = np.radians(angle)
        d = np.sin(t*5.7)*.5
        a.plot(x+t*np.cos(q)-d*np.sin(q), y+t*np.sin(q)+d*np.cos(q), color=RED, lw=2.2)
        a.add_patch(Circle((x, y), .5, color=GOLD, ec=RED, lw=.75))

    # Microtubule with staggered protofilaments and an open end.
    for theta in sorted(2*np.pi*np.arange(13)/13, key=np.cos):
        for j in range(6):
            x = 4.4+2.42*j+np.cos(theta)*2.1-.13*np.sin(theta)*j+.08*theta
            y = 9.2+np.sin(theta)*4.3+.21*j
            bead(x, y, (BLUE, TEAL)[j % 2], .96, 5, .82+.17*np.cos(theta))
    arrow(20.8, 10.1, 26.4, 10.1, True)
    for x, y, slope in [(29, 13, .44), (31, 8, -.47)]:
        for i, col in enumerate((BLUE, TEAL)):
            bead(x+np.cos(slope)*2.4*i, y+np.sin(slope)*2.4*i, col, 1.16, np.degrees(slope))
    arrow(37, 10.1, 43, 10.1, True)
    for i, col in enumerate((BLUE, TEAL)*2):
        bead(46.4+3.06*i, 11+.11*(i-1.6)**2, col, 1.32, 7*(i-1.6))
    protein(45.2, 9.1)
    a.plot([45.2, 44.6, 44.2, 44.3, 45.4], [9.1, 9.3, 10.4, 11.7, 12.6], color=RED, lw=1.8)
    arrow(59.3, 10.1, 65.2, 10.1, True)
    protein(67.7, 10.1, n=10.4)
    for i in range(15):
        x = 65.5+1.01*i
        y = 5.15+.02*(i-7)**2
        for sign in (-1, 1):
            a.add_patch(Circle((x, y+sign*1.05), .43, color="#93B6C5", lw=0))
            for dx in (-.18, .18):
                a.plot([x+dx, x+dx+.10, x+dx-.06], [y+sign*.78, y+sign*.4, y+sign*.07],
                       lw=.75, color=SLATE)
    for x in (67.5, 68):
        a.plot([x, x-.25, x-.15, x-.46], [9.8, 8.6, 7.7, 6.7], lw=1.25, color=GOLD)
    arrow(80.7, 10.1, 85.7, 10.1)
    # Proteolysis illustrated by a barrel and peptide fragments.
    for j in range(4):
        for i in range(4):
            bead(88+j*1.7, 8+i*1.38, (SLATE, PURPLE, PURPLE, SLATE)[j], .79, 90)
    for j in range(4):
        x = 96+j%2*1.9
        y = 8.3+(j//2)*3.2-.45*(j%2)
        a.plot([x-.48, x, x+.54], [y+.12, y-.34, y+.46], color=RED, lw=1.6)
    for x, label, sub in [(10.5, "Lattice", "Polymerized dimers"),
                          (31.2, "Free tubulin", "Available pool  F"),
                          (50.6, "Protected complex", "Two dimers per STMN2"),
                          (72.5, "Released STMN2", "Possible membrane binding"),
                          (91.6, "Clearance", "Loss rate varies")]:
        a.text(x, 18.5, label, weight="bold", ha="center", size=9.6)
        a.text(x, .92, sub, color=SLATE, ha="center", size=8.5)
    a.text(51, 14.6, "STMN2", ha="center", color=RED, size=8.8, weight="bold")
    a.plot([54.5, 57.35, 56.9], [14.9, 14.9, 9.15], color=RED, lw=.7)


def buffer():
    fig = page("How a tubulin buffer could change the sign of a growth effect",
               "The model predicts a turning point and a recovery signal. Neither has been measured in resistant KP1-R6 cells.",
               "HYPOTHESIS   /   03")
    cartoon(fig)
    b = axis(fig, 0, 1, "B", "One minimum as the soluble pool changes",
             "Synthetic log growth contrast   •   Quadratic cost, p = 0.75")
    c = axis(fig, 1, 1, "C", "Free STMN2 briefly undershoots after return",
             "Synthetic downward step of the available pool from 2 to 0.6")
    for a in (b, c):
        a.axhline(0, color=SLATE, lw=.85, ls="--")
    c.axvspan(0, 2, color=PALE)
    c.text(.19, -.323, "Low pool", color=SLATE, size=8.7)
    c.text(2.28, .355, "Pool restored", color=SLATE, size=8.7)
    for r, col, style in [(0., BLUE, "-"), (.2, RED, "-"), (1., SLATE, ":")]:
        z = [v for v in result("synthetic_steady") if float(v["r"]) == r]
        b.plot(vec(z, "U"), vec(z, "gap"), color=col, ls=style, lw=1.9,
               label=rf"$\rho={r:g}$")
        z = [v for v in result("synthetic_memory") if float(v["r"]) == r and float(v["time"]) <= 8]
        c.plot(vec(z, "time"), vec(z, "delta_A"), color=col, ls=style, lw=2,
               label=rf"$\rho={r:g}$")
    b.set(xlim=(0, 2.04), ylim=(-.36, 1.13), xlabel="Soluble tubulin, U / K",
          ylabel="STMN2 advantage / cost scale")
    b.scatter(.76111, -.23615, edgecolor="white", color=RED, zorder=5, s=52)
    b.annotate("Minimum", xy=(.76111, -.215), xytext=(.17, .219), size=8.7,
               color=RED, arrowprops=dict(arrowstyle="->", color=RED, lw=.8))
    b.legend(loc="upper left", handlelength=2.2)
    c.set(xlim=(-.05, 8), ylim=(-.39, .48), ylabel="Change in unbound STMN2",
          xlabel=r"Dimensionless time, $d_A t$")
    c.legend(loc="upper right", ncol=1)
    finish(fig, "buffer", "Schematic and calculations only   •   ρ is the ratio of bound to unbound clearance rates. At ρ = 0 the positive and negative signed areas cancel.")


if __name__ == "__main__":
    setup()
    mpl.rcParams.update({"svg.hashsalt": "helix-seven"})
    chase()
    signaling()
    buffer()
