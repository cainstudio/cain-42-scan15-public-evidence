"""Checks the Scan 14 signatures against the texts pasted into the session. Input: a transcript file. Output: JSON."""
import base64,hashlib,itertools,json,re,subprocess,sys,tempfile
from pathlib import Path
KEY="-----BEGIN PUBLIC KEY-----\nMCowBQYDK2VwAyEAb1U/bThpe/L3Gb/ilquo7p/9UFBiuO/fKYn5PEGmQ2A=\n-----END PUBLIC KEY-----\n"
SIG={"SCAN_14_ATTESTATION_VERDICT.txt":"ZvGdvkExN1GZTU3z30EXg5BmG5k3mU4jDSOzX7lSfkui7BPRB2Ab+qGJvPjfakFXxc+ROCuLv3da445FGS6GBg==","SCAN_14_EVIDENCE_SUMMARY.json":"Nb6vvdTZth3Mcwb6z92jjTlBe0bVZhjEdDsjZgndiH3Y2RFjDIfVHgxLJ4g6gGDnOEeRwfhRPfwwhqTV9mx/Ag==",
"SCAN_14_PROTOCOL.txt":"5xdaCL+VikZZV8enE5AJap5TD+IbJMj0BbB3m+Goas9r/PArXRqa7a0biQ5LHRohzmzsA/jwxK6de3MfJyB4Bw==","EVIDENCE_MANIFEST.sha256":"jPe7aBjV/n9sFN331GHglggzovY2WIamdM8BzLp+sT9T3vxGpY9b8KhohUzXLlD4NKF4oZxSdyCAU8BXb4O2Dw=="}
T=Path(tempfile.mkdtemp()); (T/"k").write_text(KEY)
def ok(b,s):
    (T/"m").write_bytes(b); (T/"s").write_bytes(base64.b64decode(s)); return subprocess.run(["openssl","pkeyutl","-verify","-pubin","-inkey","k","-rawin","-in","m","-sigfile","s"],cwd=T,capture_output=True).returncode==0
strings=set()
def walk(x):
    if isinstance(x,str): strings.add(x)
    elif isinstance(x,dict): [walk(v) for v in x.values()]
    elif isinstance(x,list): [walk(v) for v in x]
for l in open(sys.argv[1]):
    if "SCAN 14 - SIGNED ATTESTATION" in l or "census_utc" in l or "PRE-REGISTERED INDEPENDENT REPLICATION PROTOCOL" in l:
        try: walk(json.loads(l))
        except ValueError: pass
V=set(); J=set(); Q=set()
for s in strings:
    s=s.replace("\r\n","\n")
    for m in re.finditer(r"CAIN-42 SCAN 14 - SIGNED ATTESTATION VERDICT\nDate.*?prior-art not checked\.",s,re.S): V.add(m[0])
    for m in re.finditer(r"CAIN-42 SCAN 14 - PRE-REGISTERED INDEPENDENT REPLICATION PROTOCOL\nAuditor.*?not independent replication\.",s,re.S): Q.add(m[0])
    for m in re.finditer(r'\{\n  "scan": 14,.*?exec_results\.tsv"\n\}',s,re.S): J.add(m[0])
def forms(t):
    for a in {t,"\n".join(x.rstrip() for x in t.split("\n"))}:
        for u in {a,a.replace("->","\u2192"),a.replace("0.00005","5e-05"),a.replace(" - "," \u2014 "),a.replace(" - "," \u2013 ")}:
            for e in ("\n","","\n\n"): yield (u+e).encode()
def jforms(t):
    yield from forms(t)
    try: d=json.loads(t)
    except ValueError: return
    for ind,asc,sk in itertools.product((None,1,2,4),(True,False),(True,False)):
        for e in ("\n",""): yield (json.dumps(d,indent=ind,ensure_ascii=asc,sort_keys=sk)+e).encode()
out={"public_key_sha256":hashlib.sha256(KEY.encode()).hexdigest(),"found":{"verdict texts":len(V),"summary texts":len(J),"protocol texts":len(Q)},"signatures":{}}
for n,texts,f in(("SCAN_14_ATTESTATION_VERDICT.txt",V,forms),("SCAN_14_EVIDENCE_SUMMARY.json",J,jforms),("SCAN_14_PROTOCOL.txt",Q,forms)):
    hit=next((b for t in texts for b in f(t) if ok(b,SIG[n])),None)
    out["signatures"][n]={"result":"VALID" if hit else "NOT CONFIRMED: no form of the pasted text matches; copying may have changed it","sha256":hashlib.sha256(hit).hexdigest() if hit else None,"sha256_of_pasted_text":[hashlib.sha256((t+"\n").encode()).hexdigest() for t in texts]}
    if hit and len(sys.argv)>2: Path(sys.argv[2],n).write_bytes(hit); Path(sys.argv[2],n+".sig").write_bytes(base64.b64decode(SIG[n]))
for n in("EVIDENCE_MANIFEST.sha256",): out["signatures"][n]={"result":"NOT CHECKED: the signed file was not supplied"}
print(json.dumps(out,indent=1))
