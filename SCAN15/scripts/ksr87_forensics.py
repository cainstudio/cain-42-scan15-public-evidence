import json,heapq,datetime as D,sys
from scipy import stats
F="WORK/private_src/cain42-ksr87-latent-factor-synthesis"
pre=json.load(open(F+"/KSR87_PREREGISTRATION.json")); S=pre["confirm_seeds"]
d={s:json.load(open(f"{F}/KSR87_RAW_RESULTS/seed_{s}.json")) for s in S}
w={s:d[s]["seed_wall_seconds"] for s in S}
T=lambda h,m,s:h*3600+m*60+s
SEAL,PORTAL,FULL=T(15,26,11.23),T(15,27,28),T(15,45,38.3)
sealed={9501,9503,9504,9505}; portal=sealed|{9502}
def finish(start,k):
    q=[start]*k; heapq.heapify(q); f={}
    for s in S: t=heapq.heappop(q); f[s]=t+w[s]; heapq.heappush(q,f[s])
    return f
print("wall",w); res={}
for k in range(1,17):
    ok=[]
    for x in range(T(15,12,39),SEAL.__int__()):
        f=finish(x,k)
        if {s for s in S if f[s]<=SEAL}==sealed and {s for s in S if f[s]<=PORTAL}==portal and max(f.values())<=FULL: ok.append(x)
    if ok: res[k]=[str(D.timedelta(seconds=ok[0])),str(D.timedelta(seconds=ok[-1]))]
print("workers -> start window that fits all three times:",res)
rep=json.load(open(F+"/KSR87_STATISTICS.json")); rows=[]
for c in pre["primary_contrasts"]:
    x,y=([d[s]["arms"][c[a]]["metrics"][c["metric"]] for s in S] for a in("treatment","control"))
    r=stats.ttest_rel(x,y); ci=r.confidence_interval(.95); rows.append([c["id"],sum(x)/16-sum(y)/16,ci.low,ci.high,r.pvalue])
o=sorted(range(10),key=lambda i:rows[i][4]); m=0; h=[0]*10
for i,j in enumerate(o): m=max(m,min(1,(10-i)*rows[j][4])); h[j]=m
for r,hp,c,q in zip(rows,h,pre["primary_contrasts"],rep["primary_contrasts"]):
    g=r[1]>=.05 and hp<.05
    print(r[0],*[round(v,5) for v in r[1:]],"holm",round(hp,5),"PASS" if g else "-","published",q["gate"],"match",abs(hp-q["holm_p"])<1e-6 and abs(r[1]-q["mean_diff"])<1e-5 and g==(q["gate"]=="PASS"))
