"""Original vector artwork and quantitative figures for the CX-009 note."""
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch
import pandas as pd
import numpy as np
from .cx006_figure import (INK, SLATE, LIGHT, PALE, TEAL, RED, BLUE, PURPLE,
                           GOLD, setup, grid, panel, head)
from .cx009_data import OUT

COL = {"Lap100":BLUE, "Palbo50":RED, "Dox20":TEAL}
NAMES = ["Lapatinib", "Palbociclib", "Doxorubicin"]
LAB = ["L + 17", "L + 30", "P + 17", "P + 30"]


def frame(name):
    return pd.read_csv(OUT/(name+".tsv"),sep="\t")


def finish(fig, name, foot):
    fig.add_artist(Line2D([.04,.96],[.059,.059],color=LIGHT,lw=1))
    fig.text(.04,.024,foot,color=SLATE,size=8.6)
    for fmt,meta in [("png",{}),("pdf",{"CreationDate":None}),("svg",{"Date":None})]:
        p = OUT/(name+"."+fmt)
        fig.savefig(p,dpi=300,metadata=meta,facecolor="white")
        if fmt == "svg":
            p.write_text("\n".join(s.rstrip() for s in p.read_text().splitlines())+"\n")
    plt.close(fig)


def key(ax, items, y=1.03):
    h = [Line2D([],[],marker=m,color=c,linestyle="none",markersize=6,
                markerfacecolor="white" if m=="s" else c,label=lab) for m,c,lab in items]
    ax.legend(handles=h,loc="lower left",bbox_to_anchor=(-.015,y),ncol=len(h),
              columnspacing=1.15,handletextpad=.3,borderaxespad=0)


def axis(fig, x, y, w=.36, h=.229):
    ax = fig.add_axes([x,y,w,h])
    grid(ax)
    return ax


def cartoon(fig):
    panel(fig,.04,.852,"A","Two ways to account for excess cells at 96 hours",
          "Hypotheses for a G1 blocker plus gemcitabine")
    a = fig.add_axes([.042,.538,.401,.264])
    a.set(xlim=(0,45),ylim=(0,21))
    a.set_aspect("equal")
    a.axis("off")
    def cell(x,y,c,dup=False):
        a.add_patch(Circle((x,y),1.46,fc=PALE,ec=c,lw=1.2))
        if dup:
            for z in [-.48,.48]:
                a.add_patch(Ellipse((x+z,y),.7,1.42,angle=-12,fc=c))
        else:
            a.add_patch(Circle((x,y),.75,fc=c))
    def arrow(x,y,x1,y1):
        a.add_patch(FancyArrowPatch((x,y),(x1,y1),arrowstyle="-|>",mutation_scale=10,
                                   lw=1.1,color=SLATE))
    for j in range(3):
        cell(3.4+3.5*j,10.5,TEAL)
    a.text(6.9,14,"G1 population",ha="center",weight="bold",size=9.4)
    a.text(6.9,6.8,"Under blocker",ha="center",color=SLATE,size=8.8)
    for y in [16,5]:
        arrow(12.7,10.5,19,y)
        cell(21.3,y,TEAL)
        arrow(23.4,y,28.1,y)
    cell(30.4,16,TEAL)
    cell(30.4,5,PURPLE,True)
    a.text(33,16,"Stays in G1",va="center",weight="bold",size=9.2,color=TEAL)
    a.text(33,5,"Leaves G1",va="center",weight="bold",size=9.2,color=PURPLE)
    a.text(20.1,12.1,"Persistent arrest sets a lower G1 bound.",size=8.4)
    a.text(20.1,1,"Release or altered drug response can break it.",size=8.4)


def groups(t):
    for i,(name,dose) in enumerate([("Lap100",17),("Lap100",30),("Palbo50",17),("Palbo50",30)]):
        a = t[(t.hour==96)&(t.agent==name)&(t.dose==dose)].sort_values("run")
        for r in a.itertuples():
            yield i+(r.run-10)*.22,r


def shelter():
    fig = plt.figure(figsize=(11.4,8.05))
    head(fig,"Can persistent G1 arrest explain the excess cell count?",
         "AU565 breast cancer cells   /   Concurrent exposure for 96 h   /   Lapatinib (L) 100 nM, palbociclib (P) 50 nM or doxorubicin 20 nM",
         "MECHANISM   /   01")
    cartoon(fig)
    panel(fig,.51,.852,"B","The direction depends on gemcitabine dose",
          "Change after adding a second drug, relative to gemcitabine alone")
    a = axis(fig,.576,.574,.377,.193)
    a.axhline(0,color=SLATE,lw=1)
    t = frame("pair_rank").query("hour == 96")
    for j,(k,c) in enumerate(zip(["lap","palbo","dox"],COL.values())):
        v = t.groupby("gem")[k].agg(["mean","min","max"])
        x = np.arange(4)+(j-1)*.09
        a.vlines(x,v["min"],v["max"],lw=1.5,color=c)
        a.plot(x,v["mean"],marker=["o","^","D"][j],ms=5,color=c,lw=1.45)
    a.set(xticks=range(4),xticklabels=["5","10","17","30"],xlabel="Gemcitabine (nM)",
          yticks=[-1,0,1,2],ylim=(-1.34,2.24),ylabel=r"$\log_2$ count ratio")
    key(a,list(zip(["o","^","D"],COL.values(),NAMES)),1.065)
    panel(fig,.04,.463,"C","Every measured G1 fraction falls below its bound",
          "Vertical segments connect one prediction and observation per run")
    a = axis(fig,.104,.146,.351,.231)
    for x,r in groups(frame("shelter_test")):
        a.vlines(x,100*r.observed,100*r.lower,color=SLATE,lw=1.15)
        a.scatter(x,100*r.lower,marker="s",s=33,facecolor="white",edgecolor=RED,lw=1.35,zorder=4)
        a.scatter(x,100*r.observed,s=28,color=INK,zorder=4)
    a.set(ylim=(20,96),yticks=[20,40,60,80],xticks=range(4),xticklabels=LAB,
          ylabel="G1 fraction (%)",xlabel="Blocker + gemcitabine (nM)",xlim=(-.48,3.52))
    key(a,[("s",RED,"Minimum under persistent arrest"),("o",INK,"Observed")])
    panel(fig,.51,.463,"D","Both phase groups exceed the single-drug yield",
          "Count in each phase divided by its yield on gemcitabine alone")
    a = axis(fig,.576,.146,.377,.231)
    a.axhspan(0,1,fc=PALE)
    a.axhline(1,lw=1,color=SLATE,ls="--")
    for x,r in groups(frame("memory")):
        a.plot([x,x],[r.g1,r.other],color=SLATE,lw=1.1)
        a.scatter(x,r.g1,color=TEAL,s=31,zorder=4)
        a.scatter(x,r.other,marker="^",color=PURPLE,s=36,zorder=4)
    a.set(ylim=(0,6.2),yticks=[0,1,2,3,4,5,6],xticks=range(4),xticklabels=LAB,
          ylabel="Phase yield ratio",xlabel="Blocker + gemcitabine (nM)",xlim=(-.48,3.52))
    key(a,[("o",TEAL,"G1"),("^",PURPLE,"Outside G1")])
    finish(fig,"shelter","B shows run means and ranges. C and D show AU009–011 from left to right. L + 30 lacks AU009. Future colony formation was not measured.")


def comparisons():
    fig = plt.figure(figsize=(11.4,8.05))
    head(fig,"When does a distribution improve a forecast?",
         "Two separate tests   /   Doxorubicin washout in three breast lines and tracked families in AU565   /   Smaller absolute errors are better",
         "TRANSFER   /   02")
    panel(fig,.04,.852,"A","Later rebound is harder to predict",
          "300 reserved wells, using only the first week after washout")
    a = axis(fig,.1,.567,.35,.211)
    w = frame("wash_scores").query("case=='primary'")
    fields = ["persist","linear","slope","bend","mixture"]
    for i,d in enumerate([14,21]):
        y = w[w.day==d].set_index("model").loc[fields].mae
        a.bar(np.arange(5)+(i-.5)*.37,y,width=.35,color=[TEAL,INK][i],label=f"Day {d}")
    a.set(ylim=(0,1.48),yticks=[0,.4,.8,1.2],xticks=range(5),
          xticklabels=["Constant","Linear","Ridge\nslope","Ridge\ncurvature","Static\nmixture"],
          ylabel=r"MAE ($\log_2$ count)")
    a.legend(ncol=2,loc="upper left",borderaxespad=.3)
    panel(fig,.51,.852,"B","Retaining wells changes the schedule forecast",
          "Day 28 after washout, with counts known through day 21")
    a = axis(fig,.576,.567,.377,.211)
    a.plot([0,1.5],[0,1.5],ls="--",color=SLATE,lw=1.1)
    t = frame("late_schedules")
    for j,(k,c) in enumerate(zip(["BT474","MCF7","MDA-MB-231"],[BLUE,RED,TEAL])):
        y = t[t.line==k]
        a.scatter(abs(y.single-y.obs),abs(y.distributed-y.obs),s=40,c=c,edgecolor="white",
                  lw=.5,marker=["o","^","D"][j],zorder=4)
    a.set(xlim=(-.05,1.55),ylim=(-.05,1.55),xticks=[0,.5,1,1.5],yticks=[0,.5,1,1.5],
          xlabel=r"Error from pooled counts ($\log_2$)",ylabel=r"Error retaining wells ($\log_2$)")
    key(a,[("o",BLUE,"BT474"),("^",RED,"MCF7"),("D",TEAL,"MDA-MB-231")],1.025)
    panel(fig,.04,.448,"C","A phase-dependent drug choice fails to transfer",
          "Lapatinib 250 nM minus gemcitabine 10 nM, by starting phase")
    a = axis(fig,.105,.15,.346,.215)
    a.axvspan(1.5,2.45,color=PALE)
    a.axhline(0,lw=1,color=SLATE)
    u = frame("state_interactions").query("frame==180 and lap=='D5' and gem=='C4'")
    for j,k in enumerate(["g1","sg"]):
        a.scatter(np.arange(3)+.075*(j-.5),u[k]*100,color=[TEAL,PURPLE][j],
                  s=52,marker=["o","^"][j],zorder=4)
    a.set(ylim=(-30,30),yticks=range(-30,31,15),xticks=[0,1,2],xlim=(-.45,2.45),
          xticklabels=["AU006","AU007","AU008\nheld out"],ylabel="Family loss difference (pp)")
    key(a,[("o",TEAL,"G1"),("^",PURPLE,"S/G2")])
    panel(fig,.51,.448,"D","Family survival in 11 additional conditions",
          "Predict complete loss near 90 h from a census near 48 h")
    a = axis(fig,.58,.15,.37,.215)
    t = frame("early_wells").query("case=='all'")
    order = ["hazard","maxdep","phase","hist","iid","mean"]
    for j,k in enumerate(order):
        w = t[t.model==k].groupby("run").mae.mean()*100
        x = np.array([j-.15,j+.095,j+.19])
        a.vlines(j,w.min(),w.max(),color=SLATE,lw=1.05)
        a.scatter(x,w,s=20,color=SLATE,alpha=.7)
        a.scatter(j,w.mean(),color=RED if j==0 else BLUE,
                  edgecolor="white",lw=.6,s=50,zorder=4,marker="D")
    a.set(xlim=(-.5,5.5),ylim=(0,16),yticks=range(0,17,4),xticks=range(6),
          xticklabels=["Hazard","Shared\nphase","Indep.\nphase","Count\nlaw","Indep.\ncells","Mean\ncount"],
          ylabel="Family loss MAE (pp)")
    key(a,[("o",SLATE,"Run"),("D",RED,"Hazard mean"),("D",BLUE,"Alternative mean")])
    finish(fig,"transfer","B shows one point per schedule. Points below the diagonal favor separate wells. C and D use distinct plates. Loss means no living family member.")


def main():
    setup()
    mpl.rcParams.update({"svg.hashsalt":"helix-population-9"})
    shelter()
    comparisons()


if __name__ == "__main__":
    main()
