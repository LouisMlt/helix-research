"""Positive witnesses beyond any truncation, uncertainty and challenge comparison."""
from itertools import product
import numpy as np
from scipy.stats import binom
from .cx012_lineage import tilt,hill,interval,save
from .cx012_exchange import noise,outputs


def witness(n=180,p=.915,h=12,r=.75,limit=.24):
    Ms=noise(n,p,h=h,r=r,limit=limit)[0]
    u,c=tilt(p)
    x=np.arange(n+1)
    K=Ms[1]*np.exp(u*(x-x[:,None]))
    b=1.9*np.exp(-c*x)*binom.sf(n,2*x,.5)
    v=np.ones(n+1)
    for _ in range(1200):
        v=np.maximum(1,(K@v+b)/.993)
    ratio=(K@v+b)/v
    tail=1.9*np.exp(-c*(n+1))*(1+binom.pmf(x,2*(n+1),.5)@(v-1))
    # For growth use a lower witness on an interior band alone
    lo=40
    A=Ms[0][lo:,lo:]*np.exp(u*(x[lo:]-x[lo:,None]))
    w=np.ones(len(A))
    for _ in range(1000):
        w=A@w
        w/=max(w)
    return [dict(i=i,decline_v=v[i],upper_ratio=ratio[i],outer_upper=tail,
                 growth_w=w[i-lo] if i>=lo else 0,
                 lower_ratio=(A@w)[i-lo]/w[i-lo] if i>=lo else 0)
            for i in x]


def challenge():
    rows=[]
    for p,n in [(.915,180),(1.,300)]:
        M=noise(n,p,h=12,r=.75,limit=.24)[0]
        for j in (0,1,2):
            for t,y in enumerate(outputs(M[j],60,24,50,12),1):
                rows.append(dict(p=p,placement=("small","large","shuffle")[j],T=t,Y=y))
    for a,b in zip(rows[:72],rows[72:]):
        assert a['placement']==b['placement'] and a['T']==b['T']
        a.update(reference=b['Y'],V=np.log(b['Y']/a['Y']),parent=.1**a['T'],
                 bypass=hill(60,50,12)**a["T"],
                 with_one_in_10000=.9999*a['Y']+.0001*hill(60,50,12)**a["T"])
    save("challenge",rows[:72])


def uncertainty():
    out=[]
    for p in [.91,.915,.92]:
        for h,r,e,center in product([9,12],[.65,.75],[.2,.24],[0.,1.]):
            Ms,_,v=noise(130,p,h=h,r=r,limit=e,center=center)
            a,b=[outputs(M,60,24,50,h) for M in Ms[:2]]
            out.append(dict(p=p,h=h,r=r,limit=e,center=center,cv=v[60],acute_ratio=a[1]/b[1],
                            ratio12=a[11]/b[11],ratio24=a[23]/b[23],small12=a[11],large12=b[11]))
    save("uncertainty",out)


if __name__=="__main__":
    save("witness",witness())
    challenge()
    uncertainty()
