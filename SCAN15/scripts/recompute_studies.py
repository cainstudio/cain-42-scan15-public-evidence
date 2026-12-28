"""python recompute_studies.py ROOT > out.json   All 19 planned results of the four studies, from the raw rows, sharing no code with the published analyses."""
import json,sys,itertools,random
from pathlib import Path
from collections import defaultdict
from scipy import stats
root=Path(sys.argv[1]); rows=lambda s:[json.loads(l) for l in open(next(p for p in (root/f"{s}-2026-12-28/results/rows.jsonl",root/s/"rerun/rows.jsonl",root/s.replace("-study","")/"rerun/rows.jsonl") if p.exists()))]
mean=lambda x:sum(x)/len(x); out={}
def boot(d): r=random.Random(99); b=sorted(mean(r.choices(d,k=len(d))) for _ in range(4000)); return b[100],b[3899]
def tint(d): r=stats.ttest_1samp(d,0); c=r.confidence_interval(.95); return (c.low,c.high),r.pvalue
def holm(P):
    o=sorted(P,key=P.get); m=0; h={}
    for i,k in enumerate(o): m=max(m,min(1,P[k]*(len(o)-i))); h[k]=m
    return h
def study(name,D,kind,n,dup,expect):
    P={}; E={}
    for k,d in D.items():
        if kind=="wilcoxon": ci,p=boot(d),stats.wilcoxon(d).pvalue
        else: ci,p=tint(d)
        P[k]=float(p); E[k]=dict(mean=mean(d),low=ci[0],high=ci[1],better=sum(x>0 for x in d),worse=sum(x<0 for x in d),n=len(d))
    for k,h in holm(P).items(): E[k]["p_holm"]=h
    out[name]=dict(rows=n,rows_expected=expect,duplicates=dup,results=E)
R=rows("feedback-study"); H={(r["arm"],r["line"],y["cycle"],y["world"]):100*y["hidden"] for r in R for y in r["rows"]}; Ls=sorted({r["line"] for r in R})
a=lambda arm,n,cs:mean([H[arm,n,c,"weibull"] for c in cs]); g=lambda x,y,cs:[a(x,n,cs)-a(y,n,cs) for n in Ls]; F,Pg,Q,S="no feedback","programs","programs, results ignored","strategy"
study("feedback",{"F1":g(F,Pg,range(2,9)),"F2":g(Q,Pg,range(2,9)),"F3":[x-y for x,y in zip(g(F,Pg,(6,7,8)),g(F,Pg,(2,3,4)))],"F4":g(F,S,range(2,9)),"F5":[mean([H[F,n,9,w]-H[Pg,n,9,w] for w in("uniform","two sizes")]) for n in Ls]},"wilcoxon",len(R),len(R)-len({(r["arm"],r["line"]) for r in R}),240)
R=rows("scaling-study"); C={}; Sp={}; X={}
for r in R:
    k=(r["world"],r["task"]); lv={y["level"]:y for y in r["levels"]}
    if r["part"]=="compute": C[k]=(r,lv); Sp[k+(0,)]=lv
    elif r["part"]=="split": Sp[k+(r["stream"],)]=lv
    elif r["part"]=="exam": X[k+(r["instances"],)]=r["levels"][0]["hidden"]
W=sorted({k[0] for k in C}); T=sorted({k[1] for k in C}); h=lambda k,l:C[k][1][l]["hidden"]; f=lambda k,l:mean(list(C[k][1][l]["foreign"].values()))
U=lambda fn:[100*mean([fn((w,t)) for w in W]) for t in T]; best8=lambda k:min((Sp[k+(s,)][1000] for s in range(8)),key=lambda y:y["train"])["hidden"]
study("scaling",{"P1":U(lambda k:h(k,1000)-h(k,16000)),"P2":U(lambda k:(h(k,1000)-2*h(k,4000)+h(k,16000))/2),"P3":U(lambda k:mean(list(C[k][0]["best_fit_foreign"].values()))-f(k,16000)),"P4":U(lambda k:f(k,1000)-f(k,16000)),"P5":U(lambda k:h(k,8000)-best8(k)),"P6":U(lambda k:h(k,4000)-X[k+(16,)])},"wilcoxon",len(R),len(R)-len({(r["part"],r["world"],r["task"],r["stream"],r["instances"],r["improver"]) for r in R}),1520)
R=rows("improver-lines"); V={(r["world"],r["name"],r["line"],r["task"]):r["hidden"] for r in R}; Ln=sorted({r["line"] for r in R}); Ta=sorted({r["task"] for r in R})
q=lambda w,new,old:[100*mean([V[w,old,n,t]-V[w,new,n,t] for t in Ta]) for n in Ln]; g3="generation 3"
study("improver-lines",{"Q1":q("weibull",g3,"start"),"Q2":q("weibull",g3,"random changes"),"Q3":q("weibull",g3,"generation 1"),"Q4":q("uniform",g3,"start")},"t",len(R),len(R)-len(V),4320)
R=rows("archive-study"); V={(r["world"],r["name"],r["seed"]):r["hidden"] for r in R}; Se=sorted({r["seed"] for r in R})
q=lambda w,new,old:[V[w,old,s]-V[w,new,s] for s in Se]; A="archive"; Fi="archive, final improver"
study("archive",{"H1":q("weibull",A,"greedy"),"H2":q("weibull",A,"random"),"H3":q("weibull",Fi,A),"H4":q("uniform",Fi,A)},"t",len(R),len(R)-len(V),1600)
pub=Path("WORK/run/studies"); ok=True
for s,d in(("feedback","feedback-study"),("scaling","scaling-study"),("improver-lines","improver-lines"),("archive","archive-study")):
    m=json.load(open(pub/f"{d}-2026-12-28/results/analysis.json"))["main"]
    for k,c in m.items():
        e=out[s]["results"][k[:2]]; z=c.get("mean",c.get("gain_points",c.get("gain"))); w=max(abs(c["high"]-c["low"]),1e-9)
        e["published"]=dict(mean=z,low=c["low"],high=c["high"],p_holm=c["p_holm"],verdict=c["verdict"])
        b=c.get("better",c.get("wins",c.get("lines_better")))
        e["same"]=abs(e["mean"]-z)<1e-4 and e["better"]==b and abs(e["low"]-c["low"])<.05*w and abs(e["high"]-c["high"])<.05*w and abs(e["p_holm"]-c["p_holm"])<1e-3; ok&=e["same"]
out["all_19_same"]=ok; print(json.dumps(out,indent=1))
