"""One figure of factual summaries from two studies. Synthetic models are excluded."""
import csv
from pathlib import Path
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

OUT = Path('results/cx005')
INK, GRAY, BLUE, GREEN, RUST = '#132e42','#435e71','#0069a3','#007769','#ac4817'


def read(name):
    with (OUT / (name+'.tsv')).open() as f:
        return list(csv.DictReader(f, delimiter='\t'))


def panel(fig, x, y, letter, title, sub):
    fig.text(x,y,letter,color=BLUE,weight='bold',size=13)
    fig.text(x+.034,y,title,weight='bold',size=10.4)
    fig.text(x,y-.033,sub,size=8.6,color=GRAY)


def main():
    mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'text.color':INK,
        'axes.spines.top':False, 'axes.spines.right':False,'axes.spines.left':False,
        'axes.labelcolor':INK,'axes.edgecolor':GRAY,'xtick.color':GRAY,'ytick.color':INK,
        'ytick.major.size':0, 'axes.linewidth':.7, 'svg.fonttype':'none',
        'svg.hashsalt':'helix-CX005','pdf.fonttype':42})
    fig=plt.figure(figsize=(8.65,7.3),facecolor='white')
    fig.text(.028,.946,'What do existing interventions tell us about compensation?',weight='bold',size=14)
    fig.text(.028,.905,'Published experiments in separate systems   /   None jointly varies STMN2 and MATCAP in resistant lung cells',size=9.1,color=GRAY)
    panel(fig,.028,.837,'A','Relative guide abundance after PRMT5 inhibition',
          'DU145 prostate cells   ·   One deposited sample per condition   ·   Six guides per gene')
    ax=fig.add_axes([.19,.593,.756,.174])
    ax.set(xlim=(-.71,.84),ylim=(-.53,1.53),yticks=[1,0],
           yticklabels=['STMN2','MATCAP1\n(KIAA0895L)'],xlabel=r'Guide abundance, $\log_2$(EPZ015666 / DMSO)')
    control=read('du145')[-1]
    ax.axvspan(float(control['q25']),float(control['q75']),color='#dfeaf1',zorder=-3)
    ax.axvline(0,color=GRAY,ls=':',lw=.9)
    for i,g in enumerate(('STMN2','KIAA0895L')):
        points=[r for r in read('guide_effects') if r['label']==g]
        for j,r in enumerate(points):
            half=r['library_half']
            ax.scatter(float(r['drug_vs_vehicle']),1-i+[.19,.13,.07,-.07,-.13,-.19][j],
                       color=BLUE if half=='A' else GREEN,marker='o' if half=='A' else '^',s=33,zorder=4,edgecolors='white',linewidths=.5)
        med=float(read('du145')[i]['median_drug_vs_vehicle'])
        ax.plot([med]*2,[1-i-.27,1-i+.27],lw=2.2,c=INK)
        ax.text(.82,1-i,f'{med:+.3f}'.replace('-','−'),ha='right',va='center',weight='bold')
    legend=[Line2D([],[],marker=m,color=c,ls='none',markersize=s,label=l)
            for m,c,s,l in [('o',BLUE,5,'Library A'),('^',GREEN,6,'Library B'),('|',INK,10,'Median')]]
    legend.append(mpl.patches.Patch(color='#dfeaf1',label='Middle 50% of 1,000 non-targeting controls'))
    fig.legend(handles=legend,loc='center',bbox_to_anchor=(.515,.489),ncol=4,frameon=False,
               handlelength=1,handletextpad=.45,columnspacing=1.6,fontsize=8.4)
    panel(fig,.028,.409,'B','CENP-E recruitment',
          'In vitro   ·   15 microtubules per group')
    panel(fig,.525,.409,'C','Chromosome misalignment',
          'U2OS cells   ·   Three experiments per group')
    left=fig.add_axes([.148,.156,.286,.174])
    right=fig.add_axes([.618,.156,.326,.174])
    left.set(ylim=(-.6,3.55),xlim=(0,3.15),yticks=[3,2,1,0],
             yticklabels=['CENP-E alone','WT',r'$\Delta$IDR','E281Q'],
             xlabel='Normalized intensity (a.u.)')
    right.set(ylim=(-.5,2.5),xlim=(0,60),yticks=[2,1,0],
              yticklabels=['WT',r'$\Delta$IDR','8A'],xlabel='Misaligned cells (%)')
    for ax,code in [(left,'2i'),(right,'6b')]:
        ax.set_axisbelow(True)
        ax.grid(axis='x',lw=.6,color='#dce6ed')
        vals=[r for r in read('matcap') if r['panel']==code][::-1]
        for j,row in enumerate(vals):
            mu,sd=float(row['mean']),float(row['sd'])
            ax.errorbar(mu,j,xerr=sd,capsize=3,linewidth=1.25,fmt='o',ms=5,color=BLUE if code=='2i' else RUST)
    fig.text(.028,.067,'B–C   Points show means ± one sample SD. In B, measurements are pooled across three experiments.',color=GRAY,size=8.55)
    fig.text(.028,.029,'Sources   A  GSE222018, day 21.    B–C  Yang et al., Nature Communications (2026), source data for Figs. 2i and 6b.',color=GRAY,size=8.3)
    for ext,meta in [('pdf',{'CreationDate':None}),('svg',{'Date':None}),('png',{})]:
        fig.savefig(OUT/('evidence.'+ext),metadata=meta,dpi=300)
    name=OUT/'evidence.svg'
    name.write_text('\n'.join(r.rstrip() for r in name.read_text().splitlines())+'\n')
    plt.close(fig)


if __name__ == '__main__':
    main()
