"""One integrated figure from versioned CX-003 tables. No simulation on import."""
from pathlib import Path
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch
import pandas as pd

OUT = Path("results/cx003")
INK, GRAY, LINE = "#142D40", "#425B6B", "#C9D4DA"
BLUE, RUST, GREEN, VIOLET = "#006D9B", "#B74415", "#187464", "#7B488E"


def table(name):
    return pd.read_csv(OUT / (name+".tsv"), sep="\t")


def panel(fig, x, y, letter, title):
    fig.text(x, y, letter, size=11.2, weight="bold", color=BLUE, va="baseline")
    fig.text(x+.034, y, title, size=9.4, weight="bold", va="baseline")


def axes(fig, box):
    ax = fig.add_axes(box)
    ax.set_axisbelow(True)
    ax.grid(axis='y', color=LINE, lw=.5, alpha=.72)
    ax.tick_params(length=2.6, pad=2.5, width=.65)
    return ax


def cartoon(fig):
    ax = fig.add_axes([.037,.604,.412,.255])
    ax.set_xlim(0, 220)
    ax.set_ylim(0, 126)
    ax.set_aspect('equal')
    ax.axis('off')

    def arrow(a, b, color=GRAY):
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', shrinkA=0, shrinkB=0,
                                     mutation_scale=9, lw=1.1, color=color))

    for x, name, color in [(44,'Tyr',BLUE),(176,'Detyr',RUST)]:
        for y, count, label in [(94,1,'Soluble'), (26,4,'Polymer')]:
            for i in range(count):
                cx = x+(i-.5*(count-1))*11
                for shift, fill in ((-2.7,color),(2.7,'#BDD0D9')):
                    ax.add_patch(Circle((cx+shift,y), 3.7, facecolor=fill, ec='white', lw=.4))
            ax.text(x, y+(13 if count==1 else -17), f"{label} {name}",
                    ha='center', color=INK, fontsize=8.1)
        arrow((x-6,83), (x-6,37))
        arrow((x+6,37), (x+6,83))
        ax.text(x-12, 60, "a", ha='right', va='center', fontstyle='italic', size=9)
        ax.text(x+12, 60, r"$u_Y$" if x<100 else r"$u_D$", va='center', size=8.2, color=GRAY)
    arrow((160,94),(60,94),GREEN)
    arrow((70,26),(150,26),VIOLET)
    ax.text(110,100,"TTL  ·  $v$",ha='center',weight='bold',color=GREEN)
    ax.text(110,33,"TCP  ·  $k$",ha='center',weight='bold',color=VIOLET)
    ax.text(110,60,"Assembly ↓\nExit ↑",va='center',ha='center',size=7.6)
    fig.text(.245,.584,"STMN2 effects on assembly and exit are hypothetical.\nEffective TCP can include MATCAP and VASH.",
             ha='center', va='top', size=7.35, color=GRAY, linespacing=1.36)


def costs(fig, lim):
    data = table("routes")
    ax = axes(fig,[.569,.618,.387,.235])
    for name, key, color, ls in [('enzyme','v',GREEN,'-.'),('disassembly','uY',VIOLET,'--'),
                                 ('joint','a',BLUE,'-')]:
        group = data[data.route == name]
        ax.plot(group.k, group[key], color=color, ls=ls, lw=1.55)
        if name!='enzyme':
            at2=group.loc[group.k == 2, key].iloc[0]
            ax.scatter(2, at2, color=color, s=15, zorder=5, edgecolors="white", linewidths=.5)
    ax.set(yscale='log',xlim=(.95,3.66), ylim=(.73,38000),
           xlabel='Effective TCP multiplier $k$', ylabel="Required multiplier (log scale)")
    ax.set_xticks([1,1.5,2,2.5,3,3.5],["1","1.5","2","2.5","3","3.5"])
    ax.set_yticks([1,10,100,1000,10000],['1','10','100','1,000','10,000'])
    ax.minorticks_off()
    for x, color, offset, ha in [(lim.k_enzyme,GREEN,.05,"left"),(lim.k_joint,BLUE,-.05,"right")]:
        ax.axvline(x,color=color,lw=.8,ls=':',alpha=.85)
        ax.text(x+offset,6600,f'{x:.3f}',color=color,ha=ha,va='center',size=7.3)
        ax.plot(x,26000,marker='^',ms=4,color=color,clip_on=False)
    ax.scatter(1,1,s=14,color=INK,zorder=6)
    ax.text(1.38,360,"TTL only   $v$",color=GREEN,fontsize=7.6,weight='bold')
    ax.text(2.04,49,"Joint   $a=u$",color=BLUE,fontsize=7.6,weight='bold')
    ax.text(2.16,1.01,"Exit only   $u$",color=VIOLET,fontsize=7.6,weight='bold')
    ax.axvline(2,color=GRAY,lw=.6,ls=':',alpha=.7)
    ax.annotate("$k=2$",(2,1500),xytext=(4,0),textcoords="offset points",size=7,color=GRAY)
    ax.annotate('',xy=(1.26,198),xytext=(1.55,263),
                arrowprops=dict(arrowstyle='-',lw=.7,color=GREEN))
    ax.annotate('',xy=(3.13,18),xytext=(2.84,44),
                arrowprops=dict(arrowstyle='-',lw=.7,color=BLUE))


def regions(fig, lim):
    boundary = table("sign_boundary")
    ax = axes(fig,[.105,.171,.36,.25])
    ax.grid(False)
    ax.set(xlim=(1,lim.k_joint),ylim=(0,100),xlabel="Starting effective TCP multiplier $k$",
           ylabel="Sustained reduction in $k$ (%)")
    ax.set_xticks([1,1.628,2,2.5,3,lim.k_joint],['1','1.628','2','2.5','3','3.466'])
    ax.set_facecolor('#E3F2F6')
    ax.fill_betweenx(100*boundary.reduction,1,boundary.k,color='#F9E7DC')
    ax.plot(boundary.k,100*boundary.reduction,color=INK,lw=1.15)
    ax.axvline(lim.k_separate,color=GRAY,ls=':',lw=.85)
    ax.text(1.177,87,"Both\nfall",color=RUST,weight='bold',size=7.3,ha='center',va='center')
    ax.text(2.54,64,"Opposite late responses",weight='bold',ha='center',size=8.1)
    ax.text(2.54,49,"Joint rises   /   Split falls",ha='center',color=BLUE,size=7.9)
    ax.scatter([2],[20],marker="o",s=27,color=INK,zorder=4,edgecolors="white",lw=.8)
    ax.text(2.11,20,'Example in D',va='center',size=7.4)
    ax.spines['top'].set_visible(True)
    ax.spines['right'].set_visible(True)
    ax.spines['right'].set_linestyle(':')
    ax.spines['right'].set_linewidth(1.2)


def timing(fig, lim):
    ax = axes(fig,[.591,.171,.365,.25])
    data = table("timecourse")
    ax.set(xlim=(0,120),ylim=(-42,42),ylabel='Change in soluble Tyr (nM)',
           xlabel="Time after decrease (model seconds)")
    ax.set_xticks([0,30,60,90,120])
    ax.axhline(0,color=GRAY,lw=.65)
    for name, ls, color in [('joint','-',BLUE),('split','--',RUST)]:
        g=data[data.route == name]
        ax.plot([0,*g.time_s],[0,*(1000*g.delta_y_uM)],ls=ls,color=color,lw=1.7)
    ax.text(80,26,'Joint',weight='bold',color=BLUE,size=8.3)
    ax.text(80,-27,'Split',weight='bold',color=RUST,size=8.3)
    ax.scatter([lim.split_crossing_s],[0],s=17,color=RUST,zorder=4,ec="white",lw=.5)
    ax.annotate(f"Split crosses zero\nat {lim.split_crossing_s:.1f} s",
                (lim.split_crossing_s,0),xytext=(43,-10),size=7.3,color=GRAY,
                arrowprops=dict(arrowstyle='-',lw=.7,color=GRAY),va='center')


def paired_panel(fig):
    # Keep the first four panels at their original print scale.
    scale = 7.2 / 8.72
    fig.set_size_inches(7.55, 8.72)
    for ax in fig.axes:
        x, y, w, h = ax.get_position(original=True).bounds
        ax.set_position([x, 1-scale*(1-y), w, h*scale])
    for text in fig.texts:
        x, y = text.get_position()
        text.set_position((x, 1-scale*(1-y)))

    panel(fig, .037, .172, 'E', 'Allowed activity ratios under different measurement constraints')
    ax = axes(fig, [.457,.081,.485,.077])
    ax.grid(False)
    ax.set(xlim=(.95,3.05),ylim=(-.5,2.5),yticks=[],xticks=[1,1.5,2,2.5,3])
    ax.set_xticklabels(['1', '1.5', '2', '2.5', '3'])
    ax.spines['left'].set_visible(False)
    ax.axvline(2,color=GRAY,lw=.7,ls=':',alpha=.75)
    data = table('paired_bounds')
    labels = ['Fixed assembly, restored mass', 'Fixed assembly, lower mass', 'Joint, measured exchange']
    for i, row in data.iterrows():
        y = 2-i
        lower, upper = row.lower_K, row.upper_K
        color = [GRAY,VIOLET,BLUE][i]
        interval = ('$K = 1$' if i == 0 else
                    f'$\\,({lower:.3f}, {upper:.3f})$' if i == 1 else f'$(1, {upper:.3f})$')
        ax.text(-.865,y,labels[i],transform=ax.get_yaxis_transform(),va='center',size=7.25)
        ax.text(-.045,y,interval,transform=ax.get_yaxis_transform(),ha='right',va='center',
                size=7.3,color=color)
        if lower != upper:
            ax.plot([lower,upper],[y,y],color=color,lw=1.6,marker='o',ms=4.2,mfc='white',mew=.95)
        # Raise the example marker to resolve K = 2 from the lower limit 1.993.
        marker_y = y + .38 if lower != upper else y
        ax.scatter(row.reconstructed_K,marker_y,marker='D',s=9,color=INK,zorder=4)
    fig.text(.037,.013,r'All rows restore $f$ with fixed TTL.   ○  Excluded limit     ◆  CDTP example',size=7.2,color=GRAY)
    fig.text(.705,.031,r'Effective activity ratio $K = k_1/k_0$',size=8,ha='center')


def main():
    mpl.rcParams.update({"font.family":"DejaVu Sans", "font.size":8., "axes.labelsize":8.,
                         "axes.spines.right":False,"axes.spines.top":False,"axes.linewidth":.65,
                         "axes.edgecolor":GRAY,"axes.labelcolor":INK,"text.color":INK,
                         "xtick.color":GRAY,"ytick.color":GRAY,"xtick.labelsize":7.4,"ytick.labelsize":7.4,
                         "svg.fonttype":"none","svg.hashsalt":"paired-exit","pdf.fonttype":42})
    fig=plt.figure(figsize=(7.55,7.2),facecolor='white')
    fig.text(.037,.954,"Identical tubulin pools can conceal different exchange rates",
             weight="bold",size=12.25)
    fig.text(.037,.922,"Conditional predictions of the four-pool CDTP model   /   No measured cell responses",
             size=8.4,color=GRAY)
    panel(fig,.037,.877,'A','Four pools and their fluxes')
    panel(fig,.515,.877,'B','Restoring polymer composition')
    panel(fig,.037,.45,'C','Sign of the late soluble Tyr change')
    panel(fig,.515,.45,'D','A step from $k=2$ to $1.6$')
    lim=table('limits').iloc[0]
    cartoon(fig)
    costs(fig,lim)
    regions(fig,lim)
    timing(fig,lim)
    j=table('matched').query("route=='joint' and k==2").iloc[0]
    s=table('matched').query("route=='split' and k==2").iloc[0]
    fig.text(.037,.513,f"Starting at $k=2$     |     Both routes have {j.m:.1%} polymer, {j.f:.1%} Detyr in polymer and {j.b:.1%} bulk Detyr.",
             weight="bold",size=8.05)
    fig.text(.037,.487,f"Gross exchange relative to reference      Joint  {j.J_uM_min/s.J_uM_min:.3f}×       /       Split  1.000×",
             color=GRAY,size=8.05)
    fig.text(.037,.072,"Joint     Assembly and both exit rates scale together.       Split     Tyr and Detyr exit rates change separately.",
             color=INK,size=7.6)
    fig.text(.037,.043,"C–D     Each compensated state starts at fixed polymer mass and composition. Only effective TCP then changes.",
             color=GRAY,size=7.5)
    paired_panel(fig)
    for ext,meta in [('svg',dict(Date=None)),('pdf',dict(CreationDate=None)),('png',{})]:
        fig.savefig(OUT/('compensation.'+ext),dpi=300,metadata=meta)
    # Matplotlib splits SVG paths with trailing spaces. Keep diffs stable.
    path = OUT / 'compensation.svg'
    path.write_text(''.join(line.rstrip()+'\n' for line in path.read_text().splitlines()))
    plt.close(fig)


if __name__ == '__main__':
    main()
