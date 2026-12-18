"""Original vector artwork and quantitative figures for the theory paper."""
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle
import numpy as np
from .cx006_figure import setup, INK, SLATE, BLUE, TEAL, RED, PALE, LIGHT
from .cx012_forecast import read,OUT

COL=[TEAL,RED]


def export(fig,name):
    for fmt,meta in [("png",{}),("pdf",{"CreationDate":None}),("svg",{"Date":None})]:
        target=OUT/(name+"."+fmt)
        fig.savefig(target,dpi=320,metadata=meta,facecolor="white")
        if fmt=="svg":
            target.write_text("\n".join(s.rstrip() for s in target.read_text().splitlines())+"\n")
    plt.close(fig)


def sketch():
    fig=plt.figure(figsize=(7.4,4.0))
    a=fig.add_axes([0,0,1,1],xlim=(0,740),ylim=(0,400))
    a.axis("off")
    def label(x,y,t,col=INK,s=9,b=False,ha="center"):
        a.text(x,y,t,color=col,ha=ha,va="center",size=s,weight="bold" if b else "normal")
    label(6,379,"What travels together when a resistant cell divides?",s=13,b=True,ha="left")
    label(6,353,"Two equally frequent divisions  •  Each sister pair receives 12 templates and 9 units of inherited activity.",SLATE,8.7,ha="left")
    a.plot([6,734],[334,334],color=LIGHT)
    label(109,310,"Templates",BLUE,10,True)
    label(109,289,"New activity = ¼ per ring",SLATE,8)
    for m,(x,title) in enumerate([(356,"Wide spread at small gaps"),(608,"Wide spread at large gaps")]):
        label(x,310,title,COL[m],9.5,True)
        label(x,289,"Inherited pulse     →     Activity gap",SLATE,8)
    for i,(l,r) in enumerate([(5,7),(9,3)]):
        y=221-i*112
        for x,n in [(65,l),(151,r)]:
            a.add_patch(Circle((x,y),36,facecolor="#E9F3F9",edgecolor=BLUE,lw=1))
            for j in range(n):
                theta=2*np.pi*j/n
                a.add_patch(Circle((x+22*np.cos(theta),y+22*np.sin(theta)),4.5,
                                    facecolor="white",edgecolor=BLUE,lw=1))
            label(x,y,str(n),BLUE,10,True)
        label(108,y-48,("Small DNA gap","Large DNA gap")[i],s=8.5,b=True)
        for k,x in enumerate([356,608]):
            col=COL[k]
            wide=i==k
            a.add_patch(FancyBboxPatch((x-119,y-45),238,90,boxstyle="round,pad=0,rounding_size=6",
                                       fc=("#E8F5F1" if k==0 else "#FBEFE9") if wide else PALE,ec="none"))
            label(x-54,y+25,"Wide" if wide else "Narrow",col,8.6,True)
            label(x-54,y+1,r"$4.25\ \pm\ "+("1.50" if wide else "0.50")+"$",INK,10)
            label(x-54,y-24,"left sister",SLATE,7.8)
            a.plot([x+11,x+11],[y-32,y+32],color=LIGHT)
            label(x+63,y+22,"Either",SLATE,8)
            label(x+63,y-2,"2  or  4" if wide else "0  or  2",col,10.5,True)
            label(x+63,y-25,"50% each",SLATE,7.8)
    label(370,19,"Both routes give the same total activity gaps. Only the pairing with DNA differs.",INK,9.3,True)
    export(fig,"inheritance")


def quantitative():
    fig=plt.figure(figsize=(7.5,6.8))
    def panel(x,y,s,t):
        fig.text(x,y,s,color=BLUE,size=11,weight='bold')
        fig.text(x+.034,y,t,size=10,weight='bold')
    def axis(x,y):
        a=fig.add_axes([x,y,.353,.278])
        a.grid(axis='y',color=LIGHT,lw=.6)
        a.set_axisbelow(True)
        return a
    fig.text(.028,.958,"Inherited activity and lineage replacement",weight="bold",size=14)
    fig.text(.97,.959,"MODEL PREDICTIONS",size=8,ha="right",color=SLATE,weight="bold")
    for x,c,l,k in zip([.03,.39,.75],COL+[SLATE],["Wide at small DNA gaps","Wide at large DNA gaps","Random choice"],["-","--",":"]):
        fig.add_artist(Line2D([x,x+.045],[.918,.918],color=c,lw=2,ls=k))
        fig.text(x+.056,.912,l,size=8.7,color=c)
    panel(.023,.856,"A","Equal early output, different futures")
    panel(.518,.856,"B","The cost of an unknown pairing")
    a=axis(.097,.535)
    b=axis(.595,.535)
    v=read("challenge")
    for j,key in enumerate(["small","large","shuffle"]):
        t=v[v.placement==key]
        a.plot(t["T"],t.Y,color=(COL+[SLATE])[j],lw=2 if j<2 else 1.4,ls=["-","--",":"][j])
    a.set(xlim=(1,24.4),ylim=(0,3.55),xticks=[1,6,12,18,24],xlabel="Generation",ylabel="Active cells per founder")
    a.axhline(1,color=INK,lw=.8,ls=":")
    a.text(3,.72,"Replacement",color=SLATE,size=7.6)
    a.text(23.6,3,"91.5% retained",ha="right",size=8.3,color=SLATE)
    s=read("decision").query("T==12 and p<=.925")
    b.fill_between(s.p*100,s.least,s.most,color="#BFDAEB",alpha=.85)
    b.plot(s.p*100,s.least,"o-",color=BLUE,lw=1,ms=3)
    b.plot(s.p*100,s.most,"o-",color=BLUE,lw=1,ms=3)
    b.axhline(1,ls=":",color=INK,lw=1)
    b.set(xlabel="Templates retained (%)",ylabel="Generation 12 output",ylim=(0,4.8),
          xticks=[90,90.5,91,91.5,92,92.5],xticklabels=["90","90.5","91","91.5","92","92.5"])
    b.text(90,4.26,"All allowed placements",size=8.3,color=BLUE)
    b.annotate("0.74–1.09",xy=(91,.94),xytext=(90.1,2.4),size=8.4,
               arrowprops=dict(arrowstyle="->",color=SLATE,lw=1))
    panel(.023,.415,"C","How many families remain active?")
    panel(.518,.415,"D","When does the pairing matter?")
    a=axis(.097,.095)
    b=axis(.595,.095)
    t=read("families")
    for j,key in enumerate(["small","large"]):
        z=t[t.placement==key]
        a.plot(z["T"],100*z.any_active,lw=2,color=COL[j],ls=["-","--"][j])
        a.scatter([12],100*z.loc[z["T"]==12,"any_active"],s=15,color=COL[j])
    a.set(xlabel="Generation",xlim=(1,24),ylim=(0,94),ylabel="Founders with active progeny (%)",xticks=[1,6,12,18,24])
    a.text(23.5,80,"91.5% retained",ha="right",color=SLATE,size=8.3)
    a.text(23.5,66,"17.3% vs 13.5% at 12",ha="right",size=8.3)
    t=read("sensitivity").query("test=='r' or test=='example'")
    q=t.pivot(index="r",columns="placement",values=["Y12","Y24"])
    for j,key in enumerate(["Y12","Y24"]):
        ratio=q[key].small/q[key].large
        b.plot(ratio.index,ratio,["o-","s-"][j],color=[BLUE,INK][j],ms=3.5,lw=1.6)
    b.set(ylim=(.75,4.6),xticks=[.25,.5,.75,1],xlabel="Inherited fraction at decision",ylabel="Output ratio, small / large")
    b.axhline(1,color=SLATE,lw=.8,ls=":")
    b.text(.55,3.5,"24 generations",color=INK,size=8.1)
    b.text(.29,1.77,"12 generations",color=BLUE,size=8.1)
    export(fig,"replacement")


if __name__=="__main__":
    setup()
    sketch()
    quantitative()
