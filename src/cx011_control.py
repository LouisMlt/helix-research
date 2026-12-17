"""Score calibration and test conditional sorted-cell denominators without asserting a crosswalk."""
import numpy as np
from .cx011_data import check,table,read,Cache
from .cx011_bound import records
from .cx011_margin import CODES
from .cx011_loss import pool


def calibration(c):
    w=c.book("amldat")
    v=read("recovery_lock")
    raw=list(w.worksheets[13].values)
    n=v.microscope.values
    y=np.array([raw[i-1][1] for i in v.row])
    out=[]
    for keep in [np.ones(len(n),bool),y<=n]:
        a,b=n[keep],y[keep]
        q=b.sum()/a.sum()
        small=a<=10
        def stat(z):
            p=z.sum(axis=1,keepdims=True)/a.sum()
            def pearson(t):
                return (((z-a*t)**2)/(a*t*(1-t))).sum(1)
            gap=z[:,small].sum(1)/a[small].sum()-z[:,~small].sum(1)/a[~small].sum()
            return np.array([pearson(.60),pearson(p),abs(gap)]).T
        obs=stat(b[None,:])[0]
        null=stat(np.random.default_rng(1160).binomial(a,.6,(10000,len(a))))
        probs=((null>=obs).sum(0)+1)/10001
        loo=(b.sum()-b)/(a.sum()-a)
        out.append(dict(n=len(a),inadmissible=(b>a).sum(),total=b.sum(),counted=a.sum(),
           rate=q,small=b[small].sum()/a[small].sum(),large=b[~small].sum()/a[~small].sum(),
           coverage=
                    np.mean((v.low.values[keep]<=b)&(b<=v.high.values[keep])),
           singleton_pred=v.single.values[keep].sum(),singleton_obs=(b==1).sum(),blank_obs=(b==0).sum(),
           mae=abs(.6*a-b).mean(),loo_mae=abs(loo*a-b).mean(),
           fixed=obs[0],refit=obs[1],gap=obs[2],p_fixed=probs[0],p_refit=probs[1],p_gap=probs[2]))
    table("recovery_score",out)
    records9=list(w.worksheets[9].values)
    w=records(c,True)
    oci=w[w.source=="OCI"]
    x=read("family_truth").query("source=='OCI'")
    codes=oci[~oci.color.isin(CODES)]
    check(codes.groupby(["experiment","well"]).family.nunique().max()==1,"auxiliary code")
    out=[]
    for k,npbs,fp,njq,fj,pp,pj in list(zip(*records9))[1:]:
        check(abs(fp/npbs-pp)<1e-8 and abs(fj/njq-pj)<1e-8,"clonogenicity")
        r=dict(sheet=k,assigned_PBS=npbs,assigned_JQ=njq,recovered_PBS=fp,recovered_JQ=fj,
               observed_difference=pj-pp)
        for e,v in x.groupby("experiment"):
            if len(v)!=2:
                continue
            j=v[v.arm=="JQ-1"].iloc[0]
            p=v[v.arm=="PBS"].iloc[0]
            if j.all_families!=fj or p.all_families!=fp:
                continue
            check("candidate" not in r and njq>=5*j.wells and npbs>=5*p.wells,"candidate")
            block=oci[oci.experiment==e]
            a,b=[pool(block,arm,True)[1] for arm in ["JQ-1","PBS"]]
            d=j.all_n*npbs/(p.all_n*njq)
            b=b[b>0]
            pred=np.sum(b*d*(1-d)**(b-1))/npbs
            r.update(candidate=e,extra_wells_PBS=npbs//5-p.wells,extra_wells_JQ=njq//5-j.wells,
                     success_p=p.all_success/npbs,success_j=j.all_success/njq,
                     success_delta=j.all_success/njq-p.all_success/npbs,
                     single_p=(b==1).sum()/npbs,single_j=(a==1).sum()/njq,
                     single_delta=(a==1).sum()/njq-(b==1).sum()/npbs,cell_ratio=d,
                     single_cell_model=pred,single_whole_model=(b==1).sum()/npbs*d)
        out.append(r)
    table("crosswalk",out)


if __name__=="__main__":
    import sys
    calibration(Cache(sys.argv[1]))
