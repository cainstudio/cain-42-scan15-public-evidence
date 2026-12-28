"""Builds small signed archives with a throwaway key and checks that every manipulation is found."""
import importlib.util,io,subprocess,tarfile,tempfile,hashlib,json
from pathlib import Path
s=importlib.util.spec_from_file_location("v",Path(__file__).with_name("verify_scan14_attestation.py")); v=importlib.util.module_from_spec(s); s.loader.exec_module(v)
T=Path(tempfile.mkdtemp()); ssl=lambda *a:subprocess.run(["openssl",*a],check=True,capture_output=True)
for k in "ab": ssl("genpkey","-algorithm","ed25519","-out",str(T/k)); ssl("pkey","-in",str(T/k),"-pubout","-out",str(T/(k+"p")))
def sign(b,k="a"): (T/"m").write_bytes(b); ssl("pkeyutl","-sign","-inkey",str(T/k),"-rawin","-in",str(T/"m"),"-out",str(T/"s")); return (T/"s").read_bytes()
def base():
    f={"a.txt":b"one","b.txt":b"two"}; m="".join(f"{v.sha(x)}  {n}\n" for n,x in f.items()).encode()
    verdict=b"QUALIFIED manifest "+v.sha(m).encode(); f.update({"EVIDENCE_MANIFEST.sha256":m,"VERDICT.txt":verdict,"VERDICT.txt.sig":sign(verdict),"auditor_ed25519_public.pem":(T/"ap").read_bytes()}); return f
def pack(f,extra=()):
    b=io.BytesIO()
    with tarfile.open(fileobj=b,mode="w:gz") as t:
        for n,x in [*(("bundle/"+n,x) for n,x in f.items()),*extra]:
            i=tarfile.TarInfo(n); i.size=len(x) if x is not None else 0
            if x is None: i.type=tarfile.SYMTYPE; i.linkname="/etc/passwd"
            t.addfile(i,io.BytesIO(x or b""))
    return b.getvalue()
key=v.sha((T/"ap").read_bytes()); out=[]
def case(name,want,raw,digest=None):
    C,*_=v.verify(raw,digest or v.sha(raw),key,2,1); bad=[c["check"] for c in C if not c["ok"]]; out.append({"case":name,"failed_checks":bad,"as_expected":(want is None and not bad) or want in bad})
def ch(**k): f=base(); [f.pop(n) if x is None else f.__setitem__(n,x) for n,x in k.pop("d",{}).items()]; return pack(f,k.get("extra",()))
case("untouched",None,ch()); case("other archive digest","archive_digest",ch(),"0"*64); case("file changed","manifest_entries_match",ch(d={"a.txt":b"x"})); case("file missing","manifest_entries_match",ch(d={"a.txt":None}))
case("signed text changed","signatures_valid",ch(d={"VERDICT.txt":b"PASS"})); case("signature by another key","signatures_valid",ch(d={"VERDICT.txt.sig":sign(base()["VERDICT.txt"],"b")})); case("signature missing","signature_count",ch(d={"VERDICT.txt.sig":None}))
case("key replaced","public_key_fingerprint",ch(d={"auditor_ed25519_public.pem":(T/"bp").read_bytes()})); case("extra file","no_unexpected_files",ch(d={"note.txt":b"x"})); case("private key inside","no_private_key",ch(d={"k.pem":(T/"a").read_bytes()}))
case("same path twice","no_duplicate_paths",ch(extra=[("bundle/a.txt",b"one")])); case("path leaves the folder","no_path_leaves_the_folder_and_no_links",ch(extra=[("bundle/../../x",b"x")])); case("link","no_path_leaves_the_folder_and_no_links",ch(extra=[("bundle/l",None)]))
f=base(); f["a.txt"]=b"new"; f["EVIDENCE_MANIFEST.sha256"]="".join(f"{v.sha(f[n])}  {n}\n" for n in("a.txt","b.txt")).encode(); case("file and manifest both rewritten","manifest_is_signed",pack(f))
print(json.dumps({"as_expected":sum(o["as_expected"] for o in out),"total":len(out),"cases":out},indent=1))
