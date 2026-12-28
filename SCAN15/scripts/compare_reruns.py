"""Compares every row and file of the full re-runs with the published ones. Only timing fields are ignored."""
import json,sys
from pathlib import Path
E=Path("WORK/evidence/scientific-reproduction"); P=Path("WORK/run/studies"); T={"cpu_seconds","seconds","wall_seconds"}
strip=lambda x:{k:strip(v) for k,v in x.items() if k not in T} if isinstance(x,dict) else [strip(v) for v in x] if isinstance(x,list) else x
def num(a,b):
    if isinstance(a,dict): return isinstance(b,dict) and a.keys()==b.keys() and all(num(a[k],b[k]) for k in a)
    if isinstance(a,list): return isinstance(b,list) and len(a)==len(b) and all(map(num,a,b))
    return abs(a-b)<=1e-9*max(1,abs(a)) if type(a)==type(b)==float else a==b
def load(p): return [json.loads(l) for l in open(p)] if p.suffix==".jsonl" else [json.load(open(p))]
out={}; LOG=(E/"commands.log").read_text() if (E/"commands.log").exists() else ""
finished=lambda s,n:LOG.count(f"EXIT 0 {s}:")==n
for s,d,fs in(("feedback","feedback-study",["rows.jsonl"]),("archive","archive-study",["improvers.json","rows.jsonl","archives.jsonl"]),("scaling","scaling-study",["rows.jsonl"]),("improver-lines","improver-lines",[f"line_{i:02}.json" for i in range(12)]+["rows.jsonl"])):
    F={}
    for f in fs:
        a,b=P/f"{d}-2026-12-28/results"/f,E/s/"rerun"/f
        if not b.exists(): F[f]={"status":"NOT_RUN"}; continue
        x,y=load(a),load(b); raw=a.read_bytes()==b.read_bytes(); same=[strip(i)==strip(j) for i,j in zip(x,y)]
        F[f]={"published":len(x),"rerun":len(y),"equal_except_timing":sum(same),"status":"BYTE_IDENTICAL" if raw else "FAILED" if len(x)!=len(y) else "NUMERICALLY_EQUIVALENT" if all(num(strip(i),strip(j)) for i,j in zip(x,y)) else "DIVERGENT","exact_except_timing":len(x)==len(y) and all(same)}
    if not finished(s,sum(x in("improvers.json","line_00.json") for x in fs)+1) and "NOT_RUN" not in [v["status"] for v in F.values()] or not finished(s,1) and (E/s/"rerun").exists() and f"EXIT" not in "".join(l for l in LOG.splitlines() if f" {s}:" in l):
        out[s]={"status":"UNFINISHED","files":F}; continue
    S=[v["status"] for v in F.values()]; out[s]={"status":next((k for k in("FAILED","DIVERGENT","NOT_RUN","NUMERICALLY_EQUIVALENT") if k in S),"BYTE_IDENTICAL"),"files":F}
print(json.dumps(out,indent=1))
