"""Independent recount of terminal descendants from the movie."""
import numpy as np
from .cx011_data import read, table, Cache, check
from .cx011_movie import extract,NAMES


def score(c):
    m={s.title:np.array(list(s.values),float) for s in c.book("chdata")}
    l,d,a,p=[m[i] for i in ["Lineage","Divisions","Apoptosis","p53"]]
    live=(l>0)&(p!=-1)&(a.cumsum(1)==0)
    q=read("movie_predictions")
    rows=[]
    for end in [241,243]:
        truth=extract(c,end,True)[0].sum(0)
        for k,r in enumerate(truth):
            ids={}
            for i,v in enumerate(l[:,96]):
                j=(96-np.where(d[i,:97]>0)[0][-1])//12
                if min(2,j)==k:
                    ids.setdefault(v,[]).append(i)
            check(len(ids)==r[0],"age recount")
            for rule,mask in [("primary",live[:,end-1]),("include_death_frame",a[:,:end-1].sum(1)==0),
                              ("marker_only",p[:,end-1]!=-1)]:
                sizes=np.array([len(set(l[i,end-1] for i in ix if mask[i] and l[i,end-1]>0))
                                for ix in ids.values()])
                if rule=="primary":
                    check((sizes>=2).sum()==r[7] and sizes.sum()==r[6],"lineage recount")
                rows.append(dict(endpoint=end,age=NAMES[k],rule=rule,n=len(ids),zero=sum(sizes==0),
                                 single=sum(sizes==1),two=sum(sizes==2),larger=sum(sizes>2),
                                 fraction=np.mean(sizes>=2),output=sizes.sum(),
                                 per_success=sizes[sizes>=2].mean()))
        q.loc[q.endpoint==end,"observed"]=truth[1,7]/truth[1,0]
    q["covered"]=q.observed.between(q.low,q.high)
    q["error"]=abs(q.pred-q.observed)
    table("movie_scores",q)
    table("movie_fates",rows)


if __name__=="__main__":
    import sys
    score(Cache(sys.argv[1]))
