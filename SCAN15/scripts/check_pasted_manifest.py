"""Checks the pasted Scan 14 manifest: its signature, its line count, and every listed file we hold. Args: transcript, folder with the confirmed files."""
import base64,hashlib,importlib.util,json,re,sys
from pathlib import Path
spec=importlib.util.spec_from_file_location("c",Path(__file__).with_name("check_pasted_signatures.py")); argv=sys.argv; import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): c=importlib.util.module_from_spec(spec); sys.argv=[argv[0],argv[1]]; spec.loader.exec_module(c)
out=Path(argv[2]); S=set()
def walk(x):
    if isinstance(x,str): S.update(re.findall(r"2f736f84[0-9a-f]{56}  SCAN_14_ATTESTATION_VERDICT\.txt\n(?:[0-9a-f]{64}  \S+\n)+[0-9a-f]{64}  scripts/sign\.sh",x))
    elif isinstance(x,(dict,list)): [walk(v) for v in (x.values() if isinstance(x,dict) else x)]
for l in open(argv[1]):
    if "scripts/sign.sh" in l:
        try: walk(json.loads(l))
        except ValueError: pass
hit=next(((t+e).encode() for t in S for e in("\n","") if c.ok((t+e).encode(),c.SIG["EVIDENCE_MANIFEST.sha256"])),None)
r={"texts_found":len(S),"manifest_signature":"VALID" if hit else "NOT CONFIRMED","manifest_sha256":hashlib.sha256(hit).hexdigest() if hit else None}
if hit:
    (out/"EVIDENCE_MANIFEST.sha256").write_bytes(hit); (out/"EVIDENCE_MANIFEST.sha256.sig").write_bytes(base64.b64decode(c.SIG["EVIDENCE_MANIFEST.sha256"]))
    L=[(x[66:],x[:64]) for x in hit.decode().splitlines()]; r["entries"]=len(L); r["duplicate_paths"]=len(L)-len(dict(L))
    for t in c.Q:                                     # the protocol and summary, by their signed hashes
        for f in c.forms(t):
            if hashlib.sha256(f).hexdigest()==dict(L)["SCAN_14_PROTOCOL.txt"]: (out/"SCAN_14_PROTOCOL.txt").write_bytes(f)
    held={n:(out/n).read_bytes() for n,_ in L if (out/n).is_file()}; held|={n+".sig":base64.b64decode(b) for n,b in c.SIG.items()}
    r["files_checked"]={n:("OK" if hashlib.sha256(held[n]).hexdigest()==h else "DIFFERENT") for n,h in L if n in held}
    r["files_not_supplied"]=sum(n not in held for n,_ in L)
r["signatures"]={n:x["result"] for n,x in c.out["signatures"].items() if n!="EVIDENCE_MANIFEST.sha256"}|{"EVIDENCE_MANIFEST.sha256":r["manifest_signature"]}
print(json.dumps(r,indent=1))
