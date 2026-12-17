"""Common cisplatin challenge. Use aggregate predictors, never terminal row multiplicity."""
import numpy as np
from .cx011_data import Cache, check, table
from .cx011_bound import depth

NAMES=["young","middle","old"]


def extract(c,end=241,open_target=False):
    m={s.title:np.array(list(s.iter_rows(max_col=end,values_only=True)),float)
       for s in c.book("chdata").worksheets}
    line,div,dead,p=[m[k] for k in ["Lineage","Divisions","Apoptosis","p53"]]
    root=line[:,0]
    start=line[:,96]
    check(start.min()>0 and np.all(p[:,96]!=-1),"landmark")
    times=np.arange(96,241,24)
    times[-1]=end-1
    live=(line>0)&(p!=-1)&(dead.cumsum(1)==0)
    # Block-zero collects every root whose initial recording was missing.
    roots=np.unique(root)
    idx={v:i for i,v in enumerate(roots)}
    agg=np.zeros((len(idx),3,8),int)
    ages=np.zeros(len(start),int)
    for k in np.unique(start):
        ix=np.flatnonzero(start==k)
        past=[np.flatnonzero(div[i,:97]>0) for i in ix]
        check(all(len(z)>0 for z in past),"observed age")
        age=96-past[0][-1]
        check(all(96-z[-1]==age for z in past),"consistent age")
        ages[ix]=np.searchsorted([12,24],age,side="right")
        check(len(np.unique(root[ix]))==1,"unique root")
    # Verify filmed edges without using a selected age outcome.
    merges=misses=splits=0
    for t in range(96,end-1):
        active=live[:,t]
        nxt=live[:,t+1]
        pairs=np.unique(np.c_[line[active&nxt,t],line[active&nxt,t+1]],axis=0)
        merges+=len(pairs)-len(np.unique(pairs[:,1]))
        ids,cnt=np.unique(pairs[:,0],return_counts=True)
        splits+=(cnt>2).sum()
        misses+=np.sum(nxt&~active)
    status=dict(endpoint=end,paths=len(line),founders=len(np.unique(start)),clusters=len(roots),
                mergers=merges,nonbinary=splits,reappear=misses,
                mismatch=int(((p[:,-1]!=-1)!=(dead.sum(1)==0)).sum()))
    anonymous={}
    for i,r in enumerate(roots):
        for j in range(3):
            use=(root==r)&(ages==j)
            n=agg[i,j]
            # Only anonymous time-specific counts in each initial block.
            for a,t in enumerate(times):
                n[a]=len(np.unique(line[use&live[:,t],t]))
            if not n[0]:
                continue
            mask=use&live[:,-1]
            _,ids=np.unique(line[mask,-1],return_index=True)
            take=np.flatnonzero(mask)[ids]
            g=tuple(sorted(div[take,96:end-1].sum(1).astype(int)))
            anonymous[i,j]=depth(g,int(n[0]))
            if j!=1 or open_target:
                _,counts=np.unique(start[take],return_counts=True)
                n[7]=np.sum(counts>=2)
    check(agg[:,:,0].sum()==277,"distinct founders")
    limits=[]
    for j in range(3):
        q=[(key,v) for key,v in anonymous.items() if key[1]==j]
        # Count-only fallback on any inconsistent tree.
        a=[v if v is not None else (int(agg[i,j,6]>agg[i,j,0]),
                                  min(agg[i,j,0],agg[i,j,6]//2)) for (i,j),v in q]
        limits.append((sum(x for x,y in a),sum(y for x,y in a),sum(v is None for k,v in q)))
    return agg,status,limits


def project(data):
    a=data/data[:,:,:1]
    d=a[:,2,1:7]-a[:,0,1:7]
    norm=(d*d).sum(1)
    delta=a[:,1,1:7]-a[:,0,1:7]
    raw=np.divide((d*delta).sum(1),norm,out=np.full(len(a),.5),where=norm>1e-14)
    last=np.divide(delta[:,-1],d[:,-1],out=np.full(len(a),.5),where=abs(d[:,-1])>1e-14)
    first,second=a[:,0,7],a[:,2,7]
    def blend(w):
        return first+w.clip(0,1)*(second-first)
    return dict(affine=blend(raw),terminal=blend(last),references=(first+second)/2,
                ceiling=np.minimum(1,a[:,1,6]/2)),raw,np.sqrt(norm)


def forecast(c):
    rng=np.random.default_rng(117)
    forecasts=[]
    groups=[]
    qc=[]
    for end in [241,243]:
        a,checklist,limits=extract(c,end)
        qc.append(checklist)
        for j,k in enumerate(NAMES):
            t=a[:,j].sum(0)
            groups.append(dict(endpoint=end,age=k,n=t[0],**{f"n{i*12}":v for i,v in enumerate(t[1:7],1)},
                          reference=t[7]/t[0] if j!=1 else None,bound_low=limits[j][0]/t[0],
                          bound_high=limits[j][1]/t[0],issues=limits[j][2]))
        weights=rng.multinomial(len(a),np.full(len(a),1/len(a)),size=4000)
        sample=np.einsum("sr,rij->sij",weights,a)
        sample=sample[(sample[:,:,0]>0).all(1)]
        pred,w,norm=project(np.concatenate([a.sum(0)[None],sample]))
        for k,y in pred.items():
            forecasts.append(dict(endpoint=end,method=k,pred=y[0],low=np.quantile(y[1:],.025),
                          high=np.quantile(y[1:],.975),coordinate=w[0],distance=norm[0],
                          outside=np.mean((w[1:]<0)|(w[1:]>1)),weak=np.mean(norm[1:]<.1),draws=len(sample)))
    table("movie_inputs",groups)
    table("movie_qc",qc)
    table("movie_predictions",forecasts)


if __name__=="__main__":
    import sys
    forecast(Cache(sys.argv[1]))
