"""Sharp output limits for arbitrary width choices, plus a two-age rival."""
import numpy as np
from .cx012_lineage import hill,save
from .cx012_exchange import pairs,noise,outputs
from .cx012_study import bound,grouping


def extrema(n,p,h=12,r=.75,limit=.24,x=60):
    K=noise(n,p,h=h,r=r,limit=limit)[0][2]
    i,z,a,b,w=pairs(n,p)
    c=(a-b)*(1-r)/2
    d=limit*r*i-abs(c)
    low=1.02*abs(c)
    good=d>low
    i,z,a,b,w,c,d,low=[t[good] for t in (i,z,a,b,w,c,d,low)]
    coeff=[]
    for gap,orient in ((-a,1),(b,-1)):
        for sign in (-1,1):
            j=(z+sign*gap).astype(int)
            v=r*i+(1-r)*j+sign*c
            delta=hill(v+d,50,h)+hill(v-d,50,h)-hill(v+low,50,h)-hill(v-low,50,h)
            coeff.append((np.minimum(j,n),np.where(j>n,0,orient*delta*w/8)))
    out=[]
    for side in (-1,1):
        v=np.ones(n+1)
        vals=[]
        for _ in range(24):
            vals.append(v[x]*hill(x,50,h))
            diff=sum(t*v[j] for j,t in coeff)
            v=K@v+side*np.bincount(i,abs(diff),minlength=n+1)
        out.append(np.array(vals))
    return out


def two_age(theta,n=130,p=.915,h=12,r=.75,limit=.24):
    # Contribution from grandmother is additive, identical in both sisters.
    i,j,l,P,c,d,e=grouping(n,p,r,limit)
    i,j,l=[t.astype(int) for t in (i,j,l)]
    y=np.arange(n+1)
    rows=[]
    for name,q in zip(("small","large"),(d,e)):
        A=np.zeros((n+1,n+1,n+1))
        for col,shift in ((j,c),(l,-c)):
            for a in range(n+1):
                take=(i==a)&(col<=n)
                center=(1-r)*col[take]+r*(1-theta)*a+shift[take]
                width=q[take]
                for sign in (-1,1):
                    # Aggregate identical pulse centres over sisters before
                    # evaluating all grandmother counts.
                    pairs,ix=np.unique(np.stack([col[take],np.round(center+sign*width,9)]),
                                       axis=1,return_inverse=True)
                    v=pairs[1][None,:]+theta*r*y[:,None]
                    B=hill(v,50,h)*np.bincount(ix.ravel(),P[take]/4)
                    idx=pairs[0].astype(int)
                    A[:,a,:]+=scatter(B,idx,n)
        t=np.ones((n+1,n+1))
        for k in range(1,25):
            if k in (2,12,24):
                rows.append(dict(theta=theta,placement=name,T=k,Y=hill(60,50,h)*t[60,60]))
            t=np.einsum("kij,ij->ki",A,t)
    return rows


def scatter(B,idx,n):
    x=np.zeros((len(B),n+1))
    u,e=np.unique(idx,return_index=True)
    if len(e):
        x[:,u]=np.add.reduceat(B,e,axis=1)
    return x


def main():
    rows=[]
    for p in [.9,.905,.91,.915,.92,.925,.93,.95,1.]:
        n=180 if p<1. else 300
        lo,hi=extrema(n,p)
        err=bound(p,n)
        for t in (2,12,24):
            rows.append(dict(p=p,T=t,least=lo[t-1],most=hi[t-1],tail=err[t-1]))
    save("decision",rows)
    save("aging",[row for q in (0.,.25,.5) for row in two_age(q)])
    rows=[]
    for delta in [0,.015,.03,.06]:
        A,B=[noise(150,.915+sign*delta,h=12,r=.75,limit=.24)[0] for sign in (-1,1)]
        for label,a,b in zip(("small","large"),A,B):
            y=outputs((a+b)/2,60,24,50,12)
            rows.append(dict(heterogeneity=delta,placement=label,Y12=y[11],Y24=y[23]))
    save("coverage",rows)


if __name__=="__main__":
    main()
