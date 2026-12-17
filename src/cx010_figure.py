"""Original time lines, hypothetical fates and measured population comparisons."""
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, FancyArrowPatch
import numpy as np

from .cx006_figure import INK, SLATE, LIGHT, PALE, TEAL, RED, BLUE, PURPLE, setup, grid, panel, head
from .cx010_data import OUT, read

COL={"4/2":RED,"3/2":TEAL,"2/2":PURPLE}


def save(fig,name,foot):
    fig.add_artist(Line2D([.04,.96],[.059,.059],color=LIGHT,lw=1))
    fig.text(.04,.024,foot,color=SLATE,size=8.5)
    for fmt,meta in [("png",{}),("pdf",{"CreationDate":None}),("svg",{"Date":None})]:
        p=OUT/(name+"."+fmt)
        fig.savefig(p,dpi=300,metadata=meta,facecolor="white")
        if fmt=="svg":
            p.write_text("\n".join(s.rstrip() for s in p.read_text().splitlines())+"\n")
    plt.close(fig)


def key(ax,items,top=1.025):
    h=[Line2D([],[],marker=m,color=c,linestyle="none",markersize=6,
              markerfacecolor="white" if m=="s" else c,label=lab) for m,c,lab in items]
    ax.legend(handles=h,loc="lower left",bbox_to_anchor=(-.025,top),ncol=len(h),
              columnspacing=1.25,handletextpad=.3,borderaxespad=0)


def axis(fig,x,y,w=.365,h=.233):
    ax=fig.add_axes([x,y,w,h])
    grid(ax)
    return ax


def schedule(fig):
    panel(fig,.04,.852,"A","Only the first treatment date changes",
          "Three 75 nM pulses, each lasting about 24 hours")
    a=fig.add_axes([.047,.582,.418,.213])
    a.set(xlim=(-8.7,1.05),ylim=(-.95,3.8))
    a.axis("off")
    for j in [-6,-5,-4,-2,0]:
        a.text(j,-.13,str(j).replace("-","−"),ha="center",color=SLATE)
        a.axvline(j,.29,.88,color=LIGHT,lw=.8,ls=":")
    for y,(h,c) in zip([3.15,2,.85],COL.items()):
        a.text(-8.6,y,h,weight="bold",va="center",color=c,size=11)
        a.plot([-6.5,.4],[y,y],color=LIGHT,lw=1.6)
        for x in [-int(h[0])-2,-2,0]:
            a.plot(x,y,marker="|",ms=17,mew=5,c=c if x< -2 else INK)
    a.text(-3,-.87,"Weeks relative to the final pulse",ha="center")
    a.text(-8.6,-.54,"Gaps (wk)",size=8.4,color=SLATE)


def schematic(fig):
    panel(fig,.525,.852,"B","Equal counts can hide different fates",
          "Hypothesis   •   differing fractions of productive founders")
    a=fig.add_axes([.525,.57,.44,.227])
    a.set(xlim=(0,52),ylim=(0,19),aspect="equal")
    a.axis("off")

    def cell(x,y,active,r=.98):
        c=TEAL if active else SLATE
        a.add_patch(Circle((x,y),r,fc=PALE,ec=c,lw=.95))
        a.add_patch(Circle((x,y),.51*r,fc=c if active else "white",ec=c,lw=.75))
    a.text(8,17,"At release",weight="bold",ha="center")
    a.text(40,17,"Later families",weight="bold",ha="center")
    for y,n in [(13,3),(6.3,1)]:
        for i in range(5):
            cell(2.2+i*2.9,y,i<n)
        a.add_patch(FancyArrowPatch((16.5,y),(29,y),arrowstyle="-|>",mutation_scale=12,
                                   lw=1.15,color=SLATE))
        for k in range(n):
            for i in range(4):
                cell(33+k*6+i%2*2.1,y-1.05+i//2*2.1,True,.89)
    cell(2,1.6,True)
    cell(28,1.6,False)
    a.text(4,1.6,"Forms a family",va="center",color=TEAL)
    a.text(30,1.6,"No sustained family",va="center",color=SLATE)


def profiles():
    fig=plt.figure(figsize=(10.2,7.15))
    head(fig,"Similar counts at release, different regrowth",
         "MCF7 breast cancer cells after doxorubicin removal   /   Six wells in one physical column per history",
         "DATA + HYPOTHESIS")
    schedule(fig)
    schematic(fig)
    panel(fig,.04,.514,"C","Nuclear counts diverge in the second week",
          "Thin lines show wells. Shading marks the late holdout.")
    a=axis(fig,.105,.15,.36,.276)
    q=read("trajectories")
    a.axhline(0,color=SLATE,lw=.8)
    a.axvspan(21,28,color=PALE)
    for h,c in COL.items():
        w=q[(q.history==h)&(q.day<=28)].pivot(index="day",columns="row",values="log_ratio")
        a.plot(w.index,w,color=c,lw=.82,alpha=.43)
        a.plot(w.index,w.mean(axis=1),color=c,lw=2.3)
        a.text(28.55,w.mean(axis=1).iloc[-1]+{"4/2":.18,"2/2":-.20,"3/2":0}[h],h,color=c,va="center",weight="bold")
    a.set(xlim=(0,31.8),ylim=(-4,4),xticks=[0,7,14,21,28],yticks=[-4,-2,0,2,4],
          xlabel="Days after release",ylabel=r"$\log_2$ change from release")
    panel(fig,.525,.514,"D","What two shared fates would require",
          "Position of 4/2 between 2/2 and 3/2   •   ±0.10 log₂ error")
    a=axis(fig,.62,.15,.335,.276)
    a.grid(False)
    a.grid(axis="x",color=LIGHT,lw=.7)
    d=read("profiles").query("middle=='4/2' & setting=='raw' & allowance==0.1")
    for i,r in enumerate(d[d.omit=="-"].itertuples()):
        y=4-i
        if not r.feasible:
            a.text(.025,y,"No common mixture fits",va="center",color=RED,weight="bold")
            continue
        if r.through==21:
            for j,u in enumerate(d[(d.through==21)&(d.omit!="-")].itertuples()):
                a.plot([u.low,u.high],[y-.4+.05*j]*2,color=SLATE,lw=.9)
        a.plot([r.low,r.high],[y]*2,c=RED if y==2 else BLUE,lw=3.1,solid_capstyle="butt")
        a.plot([r.low,r.high],[y]*2,ls="",marker="|",ms=9,c=INK)
        if y in [1,2]:
            a.text(.40,y,f"{r.low:.3f} – {r.high:.3f}",va="center",size=8.6)
    a.text(.40,1.62,"Row deletions",va="center",color=SLATE,size=8)
    a.set(xlim=(-.018,1.02),ylim=(-.5,4.5),yticks=range(5),
          yticklabels=["Day 33","Day 28","Day 21","Day 14","Day 7"],xlabel=r"Compatible mixture coordinate  $w$")
    save(fig,"regrowth","Observed counts in C track population size. D uses pooled counts. Its intervals describe compatibility under a specified error allowance.")


def endpoints(a,x,y1,y2,c1,c2):
    a.vlines(x,y1,y2,color="#A9BDC8",lw=1.55)
    a.plot(x,y1,"s",color=c1,markerfacecolor="white",mew=1.4,ms=5.8)
    a.plot(x,y2,"o",color=c2,ms=5.5)


def evidence():
    fig=plt.figure(figsize=(10.2,7.75))
    head(fig,"What did the forecasts get right?",
         "Forecasts were saved before scoring. Panels C and D include one new plate (1815) and six reused experiments.",
         "DATA + FORECASTS")
    panel(fig,.04,.852,"A","The last interval did not transfer reliably",
          "Day 21   •   two weeks minus one week between pulses")
    a=axis(fig,.104,.573,.354,.193)
    d=read("contrast_scores").query("landmark==0 & day==21 & model=='gate'")
    d=d.set_index(["plate","other"]).loc[[(1831,8),(1830,9),(1830,5),(1835,9)]]
    x=np.arange(4)
    a.axhline(0,lw=.8,color=SLATE)
    endpoints(a,x,d.pred,d.observed,BLUE,RED)
    key(a,[("s",BLUE,"One-week rule"),("o",RED,"Observed")])
    a.set(xticks=x,xticklabels=["MCF7\n2 vs 1","MCF7\n2/2 vs 2/1","MCF7\n4/2 vs 2/1","BT474\n2 vs 1"],
          ylim=(-.55,4.7),yticks=[0,1,2,3,4],xlim=(-.44,3.44),ylabel=r"Difference in $\log_2$ change")
    panel(fig,.525,.852,"B","A short trajectory gave a better forecast",
          "Day 28   •   24 MCF7 wells in four selected histories")
    a=axis(fig,.597,.573,.355,.193)
    d=read("late_scores").query("day==28 & scope=='focus'").set_index("model")
    names=["release","snapshot","both","slope","direct","limited"]
    v=d.loc[names].mae
    a.bar(np.arange(6),v,color=[SLATE,SLATE,BLUE,BLUE,TEAL,TEAL],width=.69)
    for j,y in enumerate(v):
        a.text(j,y+.06,f"{y:.2f}",size=8.2,ha="center")
    a.set(xticks=range(6),xticklabels=["Release\nmodel","Snapshot","Slope +\nhistory","Slope","Direct","Limited"],
          ylabel=r"Mean absolute error ($\log_2$)",ylim=(0,2.88),yticks=[0,1,2])
    a.text(.98,.95,"All but release use day 21",ha="right",va="top",size=8.5,color=SLATE,transform=a.transAxes)
    panel(fig,.04,.44,"C","Direct slope beat count on four plates",
          "Next seven days   •   60 new and 324 reused well records")
    panel(fig,.525,.44,"D","Matching on count reduced the gain",
          "Mean extra error after exchanging slopes within schedule")
    p=[1815,1910,1911,1919,1920,1907,1908]
    a=axis(fig,.104,.161,.354,.19)
    d=read("transfer_scores").query("scope=='all'").pivot(index="plate",columns="model",values="mae").loc[p]
    endpoints(a,range(7),d.snapshot,d.direct,SLATE,TEAL)
    key(a,[("s",SLATE,"Snapshot"),("o",TEAL,"Direct extrapolation")])
    a.set(ylabel=r"Mean absolute error ($\log_2$)",ylim=(0,1.05))
    b=axis(fig,.597,.161,.355,.19)
    q=read("transfer_control")
    v=(q.swapped-q.linked).groupby([q.plate,q.kind]).mean().unstack().loc[p]
    b.axhline(0,lw=.8,color=SLATE)
    endpoints(b,range(7),v.block,v.close,BLUE,RED)
    key(b,[("s",BLUE,"Same schedule"),("o",RED,"Also close in count")])
    b.set(ylabel=r"Change in error ($\log_2$)",ylim=(-.055,.46),yticks=np.arange(0,.5,.1))
    for ax in [a,b]:
        ax.set(xticks=range(7),xticklabels=list(map(str,p)),xlim=(-.48,6.48))
        for j in [2.5,4.5]:
            ax.axvline(j,color=LIGHT,lw=1.2)
        for j,label in [(1,"MCF7"),(3.5,"BT474"),(5.5,"MDA-MB-231")]:
            ax.text(j,-.285,label,transform=ax.get_xaxis_transform(),ha="center",size=8.2,weight="bold")
    save(fig,"forecasts","Plate numbers omit GH. In D each eligible well has equal weight within a plate. Positive values favor its own slope. Wells share a plate.")


def figures():
    setup()
    mpl.rcParams.update({"svg.hashsalt":"helix-regrowth-10"})
    profiles()
    evidence()


if __name__=="__main__":
    figures()
