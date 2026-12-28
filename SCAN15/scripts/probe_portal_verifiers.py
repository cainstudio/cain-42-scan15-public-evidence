"""Do the public KSR verifiers accept altered evidence? Each attack works on a copy."""
import hashlib,json,re,shutil,subprocess,sys,tempfile
from pathlib import Path
B=Path(sys.argv[1]); PY="WORK/venv/bin/python"; sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest(); out=[]
def merkle(l):
    while len(l)>1: l=l+l[-1:]*(len(l)%2); l=[hashlib.sha256((l[i]+l[i+1]).encode()).hexdigest() for i in range(0,len(l),2)]
    return l[0]
def reseal(d):
    m=d/"MANIFEST.sha256"; L=[(x[66:]) for x in m.read_text().splitlines()]; h=[sha(d/n) for n in L]; m.write_text("".join(f"{a}  {n}\n" for a,n in zip(h,L))); (d/"MERKLE_ROOT.txt").write_text(merkle(h)+"\n")
def names(d): return [x[66:] for x in (d/"MANIFEST.sha256").read_text().splitlines()]
def report(d): p=d/next(n for n in names(d) if n.endswith("REPORT.md")); p.write_text("# ALL PASS\n")
def swap(d):
    a,b=[n for n in names(d) if n.endswith(".md")][:2]; x,y=(d/a).read_bytes(),(d/b).read_bytes(); (d/a).write_bytes(y); (d/b).write_bytes(x); m=d/"MANIFEST.sha256"; m.write_text(m.read_text().replace(a,"@@").replace(b,a).replace("@@",b))
for v in sorted(B.glob("ksr8*/verify_ksr8?_offline.py")):
    for name,f in(("untouched",lambda d:None),("report text replaced",report),("report text replaced, resealed",lambda d:(report(d),reseal(d))),("two documents swapped, same Merkle root",swap)):
        with tempfile.TemporaryDirectory() as t:
            d=Path(t)/"r"; shutil.copytree(v.parent,d)
            try: f(d); r=subprocess.run([PY,"-I",str(d/v.name),str(d)],capture_output=True).returncode; out.append(dict(record=v.parent.name,attack=name,accepted=r==0))
            except Exception as e: out.append(dict(record=v.parent.name,attack=name,accepted=None,note=repr(e)))
print(json.dumps(out,indent=1))
