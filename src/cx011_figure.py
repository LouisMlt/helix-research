"""Original vector artwork and quantitative figures linked to saved reductions."""
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle
from matplotlib.ticker import PercentFormatter
import numpy as np
from .cx006_figure import INK, SLATE, LIGHT, PALE, TEAL, RED, BLUE, PURPLE, GOLD, setup, grid, panel, head
from .cx011_data import OUT,read


def save(fig,name):
    for fmt,meta in [("png",{}),("pdf",{"CreationDate":None}),("svg",{"Date":None})]:
        p=OUT/(name+"."+fmt)
        fig.savefig(p,dpi=300,metadata=meta,facecolor="white")
        if fmt=="svg":
            p.write_text("\n".join(s.rstrip() for s in p.read_text().splitlines())+"\n")
    plt.close(fig)


def scheme():
    fig=plt.figure(figsize=(9,3.55))
    a=fig.add_axes([.015,.01,.97,.98])
    a.set(xlim=(0,100),ylim=(0,39.85),aspect="equal")
    a.axis("off")
    def label(x,y,t,col=INK,s=10,w="normal"):
        a.text(x,y,t,color=col,ha="center",va="center",weight=w,size=s)
    def cell(x,y,c,live=True):
        a.add_patch(Circle((x,y),1.37,fc="white",ec=c if live else LIGHT,lw=1.3))
        if live:
            a.add_patch(Circle((x+.08,y+.03),.78,fc=c,ec="none",alpha=.92))
            a.add_patch(Circle((x-.28,y+.29),.20,fc="white",ec="none",alpha=.45))
        else:
            a.plot([x-.8,x+.8],[y-.8,y+.8],color=LIGHT,lw=1.4)
    for x,txt in [(19,"Reference families"),(51,"Lose entire families"),(83,"Lose individual cells")]:
        label(x,37.5,txt,INK,12,"bold")
    for x in [35,67]:
        a.plot([x,x],[2,39],lw=1,c=LIGHT)
    for k,(n,m,u,col) in enumerate([(3,3,2,BLUE),(3,0,1,TEAL),(2,2,1,PURPLE),(2,0,1,RED)]):
        y=31-5.8*k
        label(3,y,format(k,"02b"),col,10,"bold")
        cell(10,y,col)
        for i in range(n):
            a.plot([11.5,17],[y,y+(i-(n-1)/2)*1.6],lw=.95,c=col)
            cell(20+i*4,y,col)
        for x,t in [(51,m),(83,u)]:
            for i in range(n):
                cell(x+(i-(n-1)/2)*4,y,col,i<t)
            label(x+11,y,str(t),INK if t else SLATE,11,"bold")
    for x,qty,sing in [(19,10,0),(51,5,0),(83,5,3)]:
        label(x,7.35,f"{qty} cells",INK,12,"bold")
        label(x,3.35,f"{sing} one-cell families",TEAL if sing else SLATE,10,"bold")
    save(fig,"families")


def horizontal(fig,x,y,w=.339,h=.231):
    a=fig.add_axes([x,y,w,h])
    a.set_axisbelow(True)
    a.grid(axis="x",c=LIGHT,lw=.7)
    a.spines["left"].set_visible(False)
    a.tick_params(axis="y",length=0,pad=5)
    return a


def results():
    fig=plt.figure(figsize=(10.2,8.2))
    head(fig,"What does a smaller culture lose?",
         "OCI-8227 and primary AML   /   four recorded family codes per represented well at 72 hours","MEASUREMENT STUDY")
    panel(fig,.04,.848,"A","How many wells need joint labels?","OCI-8227    •    220 wells in seven treatment blocks")
    a=horizontal(fig,.164,.53,.285,.237)
    raw=read("family_scores").query("source=='OCI'").groupby("model").reviews.sum()
    sn=read("singleton_reads").query("source=='OCI' and width_goal==0").groupby("method").reads.sum()
    for i,(r,col,l) in enumerate([(raw,BLUE,"Multicell width ≤ 0.05"),(sn,TEAL,"Singleton exact")]):
        x=r[["count","pooled","by_gen"]].values
        y=np.arange(3)[::-1]+.17-.34*i
        a.barh(y,x,color=col,height=.27,label=l)
        for j,k in zip(y,x):
            a.text(k+4,j,str(k),color=col,va="center",size=9,weight="bold")
    a.set(yticks=[2,1,0],yticklabels=["Total only","Two margins","By generation"],xlim=(0,202),
          xlabel="Joint reads (wells)",xticks=[0,50,100,150,200])
    a.legend(ncol=2,loc="lower left",bbox_to_anchor=(-.47,1.005),columnspacing=1.1,handlelength=1)
    panel(fig,.525,.848,"B","Which arm has more multicell codes?","Sealed ranges and observed differences    •    JQ-1 minus PBS")
    a=horizontal(fig,.632,.53,.324,.247)
    z=read("comparisons")
    a.axvline(0,c=SLATE,lw=1,ls="--")
    a.axhline(1.5,c=LIGHT,lw=1)
    for i,row in enumerate(z.itertuples()):
        col=BLUE if i<3 else RED
        a.plot([row.lo*100,row.hi*100],[4-i]*2,color=col,lw=3,solid_capstyle="round")
        a.plot(row.difference*100,4-i,"o",mec="white",mfc=col,ms=8)
    a.set(yticks=range(5),yticklabels=["AML  S9o","AML  S9k","OCI  0406","OCI  0331","OCI  0109"],
          xticks=range(-15,16,5),ylim=(-.5,4.5),xlim=(-16,16),xlabel="Difference per four slots (percentage points)")
    panel(fig,.04,.416,"C","Which losses can match the data?","Range under size-selective family deletion at matched counts")
    a=horizontal(fig,.127,.106,.332,.223)
    z=read("selective_loss").query("labels=='four'")
    a.axvline(1,c=SLATE,ls="--",lw=1)
    for i,row in enumerate(z.itertuples()):
        a.plot([row.minimum,row.maximum],[2-i]*2,lw=6,c=LIGHT,solid_capstyle="round")
        a.plot(row.observed,2-i,"o",color=BLUE,ms=8,label=None if i else "Observed")
        a.plot(row.d,2-i,"|",mew=2.1,ms=15,color=RED,label=None if i else "Independent loss")
    a.legend(ncol=2,loc="lower left",bbox_to_anchor=(-.17,1.01),columnspacing=1,handletextpad=.3)
    a.set(yticks=range(3),yticklabels=["OCI  0406","OCI  0331","OCI  0109"],ylim=(-.5,2.5),xlim=(.17,1.8),
          xticks=[.25,.5,.75,1,1.25,1.5,1.75],xlabel="Relatives per cell (JQ-1 / PBS)")
    panel(fig,.525,.416,"D","A sharper test at 65% retention","Illustration using four PBS profiles    •    assigned wells required")
    a=horizontal(fig,.632,.106,.324,.223)
    z=read("singletons").query("labels=='four' and q==.65")
    a.axvspan(-.35,0,facecolor=PALE)
    a.axvline(0,ls="--",c=SLATE,lw=1)
    a.text(-.155,3.57,"Deletion only",size=8.5,ha="center",color=SLATE)
    for i,row in enumerate(z.itertuples()):
        a.plot([row.whole-row.control,row.excess],[3-i]*2,c=LIGHT,lw=1.4)
        a.plot(row.whole-row.control,3-i,"s",ms=6,c=SLATE,label=None if i else "Whole families")
        a.plot(row.excess,3-i,"o",ms=7,c=TEAL,label=None if i else "Individual cells")
    a.legend(ncol=2,loc="lower left",bbox_to_anchor=(-.30,1.01),columnspacing=1,handletextpad=.2)
    a.set(yticks=range(4),yticklabels=["OCI  0406","OCI  0331","OCI  0313","OCI  0109"],ylim=(-.5,3.92),
          xlim=(-.34,.235),xlabel="Predicted change in one-cell families per well")
    fig.text(.04,.018,"A–B   Retrospective masking        C   Empirical moment constraints        D   Conditional predictions, not treatment outcomes",
             size=8.7,color=SLATE)
    save(fig,"evidence")


def power():
    fig=plt.figure(figsize=(10,3.65))
    for j,title in enumerate(["Detection of a singleton excess","Empty wells protect the test"]):
        panel(fig,[.03,.52][j],.935,"AB"[j],title)
    d=read("trial").query("retained==0.65")
    for j in [0,1]:
        a=fig.add_axes([.093+.49*j,.17,.365,.60])
        grid(a)
        for i in range(2):
            v=(d.query("scenario=='cell' and drop_blank==0 and wells_per_arm==@w",
                       local_dict={"w":[96,32][i]}) if not j else
               d.query("scenario=='selective' and wells_per_arm==96 and drop_blank==@i"))
            a.plot(np.log2(v.pairs/6),v.positive,["o-","s--"][i],color=[TEAL,RED][i],ms=6,
                   label=[["96 wells per arm","32 wells per arm"],["All wells","Blanks omitted"]][j][i])
        a.set(xticks=range(4),xticklabels=[6,12,24,48],ylim=(-.025,1.025),
              xlabel="Independent paired preparations",ylabel=["Positive decision","False biological signal"][j])
        a.yaxis.set_major_formatter(PercentFormatter(1))
        a.legend(ncol=2,loc="lower left",bbox_to_anchor=(-.075,1.015))
    save(fig,"precision")


def figures():
    setup()
    mpl.rcParams.update({"svg.hashsalt":"helix-11"})
    scheme()
    results()
    power()


if __name__=="__main__":
    figures()
