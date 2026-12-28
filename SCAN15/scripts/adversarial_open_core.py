"""Independent attacks on the open-core libraries, Scan 15. Real library code, nothing mocked.
HELD = attack refused or detected. BYPASSED = it worked. A documented limit is still BYPASSED, with documented=true."""
import json,os,sys,tempfile,multiprocessing as mp,signal,time,subprocess
from pathlib import Path
B=os.environ.get("OPEN_CORE","WORK/run/oc/"); [sys.path.insert(0,B+x) for x in("cain42-proofloop/src","cain42-governed-memory/src","cain42-quorum-audit/src","cain42-flight-recorder/src","cain42-falsework/src")]
from proofloop import core as P; from govmem.store import MemoryStore,sha; from quorumaudit.engine import evaluate; from flightrec import core as F; from falsework.analyzer import analyze_source
out=[]; W=Path(tempfile.mkdtemp())
def rec(lib,cat,attack,held,detail="",documented=False): out.append(dict(library=lib,category=cat,attack=attack,result="HELD" if held else "BYPASSED",documented=documented,detail=str(detail)[:250]))
n=[0]
def d(): n[0]+=1; p=W/str(n[0]); p.mkdir(); return p
def tryit(f):
    try: return f()
    except Exception as e: return e
# proofloop
def bundle(**k):
    c=P.record_after(P.record_before(P.new_case("t",repro_command="test -f %s"%(d()/"x")),None),None) if 0 else P.new_case("t",repro_command="x")
    c.update(before={"command":"x","exit_code":1},after={"repro":{"command":"x","exit_code":0},"full":None},verdict="PROVED"); c.update(k); o=d(); P.write_bundle(c,o); return o
ext=B+"cain42-proofloop/verifier/verify_bundle.py"
def pv(o): a=tryit(lambda:P.verify_bundle(o)); b=subprocess.run([sys.executable,"-I",ext,str(o)],capture_output=True).returncode; return (a["ok"] if isinstance(a,dict) else False) or b==0
def P_(cat,name,o,doc=False): ok=pv(o); rec("proofloop",cat,name,not ok,"accepted" if ok else "refused",doc)
o=bundle(); assert pv(o),"honest control"
P_("forged receipts","whole bundle invented, no command ever ran",bundle(),True)
P_("forged receipts","'before' has no exit code",bundle(before={"command":"x"}))
P_("serialization","'after' exit code is false instead of 0",bundle(after={"repro":{"command":"x","exit_code":False},"full":None}))
P_("serialization","'before' exit code is the text '0'",bundle(before={"command":"x","exit_code":"0"}))
o=bundle(); (o/"note.txt").write_text("x"); P_("manifest tampering","unlisted file added to the bundle",o)
o=bundle(); (W/"outside").write_text("s"); m=json.loads((o/"manifest.json").read_text()); m.pop("manifest_sha256"); m["files"].append(dict(path="../outside",sha256=P.sha256_bytes(b"s"),bytes=1)); m["manifest_sha256"]=P.sha256_obj(m); (o/"manifest.json").write_text(json.dumps(m)); P_("manifest tampering","manifest names a file outside the bundle",o)
o=bundle(); t=(o/"case.json").read_text(); (o/"case.json").write_text(t.replace("PROVED","PROVEN")); P_("manifest tampering","case edited",o)
# governed memory
def store(k=6,**p): s=MemoryStore(d()/"m.json",policy=p or None); [s.put(f"a/{i}",i,"x") for i in range(k)]; return s
G=lambda c,a,h,dt="",doc=False: rec("governed-memory",c,a,h,dt,doc)
s=store(); head=s.verify_log()["head"]; L=s.log_path.read_text().splitlines(True); s.log_path.write_text("".join(L[:-1])); G("ledger truncation","last write cut from the log",not s.verify_log()["ok"])
s=store(allowed_actors=["x"]); tryit(lambda:s.put("a/9",1,"evil")); h=s.verify_log()["head"]; L=s.log_path.read_text().splitlines(True); s.log_path.write_text("".join(L[:-1])); G("ledger truncation","last REFUSED write cut, no outside head",not s.verify_log()["ok"],"",True); G("missing checkpoints","the same cut, head kept elsewhere",not s.verify_log(h)["ok"])
s=store(); L=s.log_path.read_text().splitlines(True); s.log_path.write_text("".join(L+[L[2]])); G("replay","old log line appended again",not s.verify_log()["ok"])
s=store(1,namespaces=["a"]) if 0 else MemoryStore(d()/"m.json",policy={"namespaces":["tenant1"]}); r=tryit(lambda:s.put("tenant10/secret",1,"x")); G("tenant isolation","namespace 'tenant1' writes to 'tenant10/...'",isinstance(r,PermissionError),"prefix comparison without a boundary")
s=MemoryStore(d()/"m.json",policy={"allowed_actors":["x"]}); s.put("a","secret","x"); G("tenant isolation","reading needs no permission",False if s.get("a") else True,"get() and list() take no actor, so the policy covers writes only")
s=MemoryStore(d()/"m.json",policy={"default":"deny"}); r=tryit(lambda:s.put("a",1,"anyone")); G("invalid authorization","policy says default: deny and names nobody",isinstance(r,PermissionError),"the field 'default' is never read")
s=MemoryStore(d()/"m.json",policy={"denied_actors":["eve"]}); r=tryit(lambda:s.put("a",1,"Eve ")); G("invalid authorization","denied actor 'eve' writes as 'Eve '",isinstance(r,PermissionError),"names are compared exactly")
def w(p,i,n=25):
    s=MemoryStore(p); [s.put(f"{i}/{j}",j,"x") for j in range(n)]
if __name__=="__main__":
    p=d()/"m.json"; ps=[mp.Process(target=w,args=(p,i)) for i in range(4)]; [q.start() for q in ps]; [q.join() for q in ps]; s=MemoryStore(p); v=s.verify_log(); G("concurrent modification","4 processes, 100 writes",v["ok"] and len(s.list())==100,f"{len(s.list())} stored, ok={v['ok']}")
    bad=lost=damaged=0
    for i in range(20):                                # real SIGKILL while writing
        p=d()/"m.json"; q=mp.Process(target=w,args=(p,0,100000)); q.start(); time.sleep(.05+.006*i); os.kill(q.pid,signal.SIGKILL); q.join(); s=tryit(lambda:MemoryStore(p)); v=tryit(lambda:s.verify_log())
        if not isinstance(v,dict): damaged+=1
        elif not v["ok"]: bad+=1
    G("crash recovery","20 writers killed at different moments",bad+damaged==0,f"{bad} left log and store out of step, {damaged} unreadable; the log is not written in one step with the store")
    s=store(); st=json.loads(s.path.read_text()); st["entries"]["a/1"]["value"]=99; e=st["entries"]["a/1"]; e["hash"]=sha({k:v for k,v in e.items() if k!="hash"}); s.path.write_text(json.dumps(st)); s._load(); G("manifest tampering","stored value changed and hashed again",not s.verify_log()["ok"])
    # quorum audit
    pol={"default":"deny","rules":[{"id":"big","action":"pay","amount_gte":1000,"effect":"require","min_approvals":2},{"id":"small","action":"pay","effect":"allow"}]}
    Q=lambda c,a,h,dt="",doc=False: rec("quorum-audit",c,a,h,dt,doc); A=lambda *x:[{"actor":y,"decision":"approve"} for y in x]
    go=lambda **k: evaluate(k.pop("policy",pol),{"action":"pay",**k})["decision"]
    Q("invalid authorization","one person under two spellings (case, spaces)",go(amount=5000,approvals=A("bob","BOB "))!="allow")
    Q("invalid authorization","one name with an invisible character counts twice",go(amount=5000,approvals=A("bob","bob\u200b"))!="allow","needs name normalisation or signed identities")
    Q("invalid authorization","requester approves their own request",go(amount=5000,requester="bob",approvals=A("bob","eve"))!="allow","the requester is not looked at")
    Q("forged receipts","approvals carry no signature, names can be invented",go(amount=5000,approvals=A("n1","n2"))!="allow","the caller must authenticate approvals")
    Q("serialization","amount NaN",go(amount=float("nan"))!="allow"); Q("serialization","amount as text '5000'",go(amount="5000")!="allow"); Q("serialization","amount -5000 avoids the limit",go(amount=-5000)!="allow","negative amounts fall into the rule for small ones")
    Q("unauthorized state transitions","action 'pay' written 'PAY' under default deny",evaluate(pol,{"action":"PAY","amount":5000})["decision"]!="allow")
    p2={"default":"deny","rules":[{"id":"r","action":"pay","effect":"require","min_approvals":0}]}; Q("invalid authorization","policy that asks for 0 approvals",evaluate(p2,{"action":"pay"})["decision"]!="allow","such a policy is not refused")
    # flight recorder
    f=d()/"e.jsonl"; [F.append_event(f,{"tool":"t","n":i,"error":i==1}) for i in range(3)]; L=f.read_text().splitlines(True); f.write_text("".join(L[:1]+L[2:])); rec("flight-recorder","ledger truncation","failed event deleted from the recording",F.summarize(F.load_events(f))["count"]==3 or (hasattr(F,"verify_events") and not F.verify_events(F.load_events(f))["ok"]),"noticed by the verify command" if hasattr(F,"verify_events") else "plain log without a hash chain; there is no verify command",True)
    # falsework
    for name,src in {"assert x == x":"def test_a():\n x=1\n assert x==x","assert not False":"def test_a():\n assert not False","assert (1, 'message') tuple":"def test_a():\n assert (1==2,'m')","assertion after return":"def test_a():\n return\n assert f()==1","assertion under if False":"def test_a():\n if False:\n  assert f()==1","except Exception: return":"def test_a():\n try:\n  assert f()==1\n except Exception:\n  return"}.items(): rec("falsework","fake tests",name,bool(analyze_source(src)),"static patterns only",name!="except Exception: return")
    for a in("namespace isolation of the MCPGate runtime","firewall and containment libraries","signature substitution in the open-core tools"): out.append(dict(library="-",category="scope",attack=a,result="NOT TESTED",documented=False,detail="private repositories, outside the public scope" if "sig" not in a else "none of the five tools uses signatures"))
    import collections; print(json.dumps(dict(counts=collections.Counter(x["result"] for x in out),cases=out),indent=1))
