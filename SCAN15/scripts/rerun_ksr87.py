"""Re-execute KSR-87 seeds for COMPARISON ONLY. Never writes into an original record."""
import sys,json,os,time
sys.path.insert(0,"WORK/rerun/pkg")
from cain.ksr87 import engine as E
OUT="WORK/rerun/out"
ORIG="WORK/private_src/cain42-ksr87-latent-factor-synthesis/KSR87_RAW_RESULTS"
def strip(x):
    if isinstance(x,dict): return {k:strip(v) for k,v in x.items() if k not in("wall_seconds","seed_wall_seconds")}
    if isinstance(x,list): return [strip(v) for v in x]
    return x
for s in map(int,sys.argv[1:]):
    t=time.time(); r=json.loads(json.dumps(E.run_seed_all_arms(s,"ksr87-confirm-v1",gens=5,transfer_gens=2)))
    json.dump(r,open(f"{OUT}/seed_{s}.json","w"),indent=2)
    o=json.load(open(f"{ORIG}/seed_{s}.json"))
    print(json.dumps({"seed":s,"identical_except_timing":strip(r)==strip(o),"seconds":round(time.time()-t,1)}),flush=True)
