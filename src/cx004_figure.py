"""One panel per human background. Each symbol is one published aggregate."""
import csv
from pathlib import Path
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

OUT = Path("results/cx004")
INK, SLATE, BLUE, TEAL = "#142D43", "#496075", "#075D98", "#00776D"


def main():
    mpl.rcParams.update({'font.family':'DejaVu Sans', 'font.size':9, 'text.color':INK,
                         'axes.edgecolor':SLATE, 'xtick.color':SLATE, 'axes.linewidth':.6,
                         'svg.fonttype':'none', 'svg.hashsalt':'Fu-S2-S3', 'pdf.fonttype':42})
    with open(OUT/'cdk46.tsv') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    fig = plt.figure(figsize=(9.0,4.7), facecolor='white')
    fig.text(.028,.922,'Palbociclib falls short of the published effect cutoff in H838',
             weight='bold',size=14)
    fig.text(.028,.863,'Six-day drug screen in human lung cancer cells selected for MRTX1719 resistance',size=10,color=SLATE)
    fig.add_artist(Rectangle((.019,.571),.962,.094,transform=fig.transFigure,
                              fc='#E7F2FA',ec='none',zorder=-1))
    for j,line in enumerate(('H838','H1437')):
        offset=.177+.414*j
        ax=fig.add_axes([offset,.245,.224,.426],facecolor='none')
        subset=[r for r in rows if r['background']==line]
        ax.set(xlim=(-.405,.012),ylim=(-.5,3.5),yticks=[],xticks=[-.4,-.3,-.2,-.1,0])
        ax.set_xticklabels(['−0.4','−0.3','−0.2','−0.1','0'])
        ax.tick_params(length=2.5,pad=4,labelsize=8.5)
        for side in ['top','left','right']:
            ax.spines[side].set_visible(False)
        fig.text(offset,.766,line,weight='bold',size=12)
        fig.text(offset+.075,.768,f'Table S{j+2}',size=8.5,color=SLATE)
        fig.text(offset+.274,.70,'Difference',size=8.4,ha='center',color=SLATE)
        fig.text(offset+.362,.70,r'Adj. $p$',size=8.4,ha='center',color=SLATE)
        ax.axvline(-.25,ls=(0,(3,2)),lw=1,color='#A34F22')
        ax.text(-.25,3.78,'−0.25',color='#A34F22',size=8.2,ha='center')
        ax.axvline(0,color=SLATE,lw=.75)
        for i,r in enumerate(subset):
            y=3-i
            fy=.245+.426*(y+.5)/4
            if j==0:
                fig.text(.028,fy,r['compound'].capitalize(),va='center',
                         weight='bold' if i==0 else 'normal',size=9.6)
            val,p=float(r['difference']),float(r['p_adjust'])
            hit=r['published_rule']=='sensitizing'
            color=TEAL if hit else (BLUE if i==0 else SLATE)
            weight='bold' if hit or i==0 else 'normal'
            ax.hlines(y,val,0,lw=1.5,color=color,alpha=.64)
            ax.plot(val,y,marker='D' if hit else 'o',ms=7.5 if hit else 7,
                    mfc=color if hit else 'white',mec=color,mew=1.5)
            fig.text(offset+.301,fy,f'{val:.4f}'.replace('-','−'),ha='right',va='center',
                     color=color,size=9,weight=weight)
            fig.text(offset+.388,fy,f'{p:.4f}' if p>=.001 else f'{p:.6f}',ha='right',
                     va='center',color=color,size=9,weight=weight)
    fig.text(.028,.700,'CDK4/6 inhibitor',size=8.4,color=SLATE)
    fig.text(.5,.126,'Published response difference  ·  resistant minus matched DMSO control  (unitless)',ha='center',size=9.4)
    fig.text(.028,.071,'More negative indicates greater inhibition in the resistant population.   ◆  Difference < −0.25 and adjusted p < 0.05.',size=8.3,color=SLATE)
    fig.text(.028,.022,'Fu et al. (2026)  ·  One aggregate per compound and background. Run and dose estimates are unavailable.',size=8.3,color=SLATE)
    for ext,meta in [('pdf',{'CreationDate':None}),('svg',{'Date':None}),('png',{})]:
        fig.savefig(OUT/('cdk46.'+ext),metadata=meta,dpi=300)
    name=OUT/'cdk46.svg'
    name.write_text('\n'.join(r.rstrip() for r in name.read_text().splitlines())+'\n')
    plt.close(fig)


if __name__ == '__main__':
    main()
