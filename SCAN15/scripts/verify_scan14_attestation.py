#!/usr/bin/env python3
"""Checks the Scan 14 attestation archive.  python3 -I verify_scan14_attestation.py ARCHIVE OUTPUT_FOLDER
Standard library and openssl. The archive is unpacked in memory only. Every command and exit code is recorded. Exit 0 only if everything holds."""
import hashlib, io, json, re, subprocess, sys, tarfile, tempfile, time
from pathlib import Path, PurePosixPath
ARCHIVE, KEY, ENTRIES, SIGNATURES = "6fdc49d616ea3f1525b9feb5f20b2ecdaa72678fc9a0307ef8fd1095709fffa1", "27afd2b35aa2e9e3358cba51635c9ff57f1cfc26ee99c7f528a9daca9d553ae4", 65, 4
sha = lambda b: hashlib.sha256(b).hexdigest()

def verify(raw, archive=ARCHIVE, key=KEY, entries=ENTRIES, signatures=SIGNATURES):
    C, sigs, man, cmds = [], [], [], []
    def check(n, ok, d=""): C.append({"check": n, "ok": bool(ok), "detail": str(d)[:400]})
    check("archive_digest", sha(raw) == archive, sha(raw)); files, names, odd = {}, [], []
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r:gz") as t:
        for m in t:
            p = PurePosixPath(m.name); names.append(str(p))
            if p.is_absolute() or ".." in p.parts: odd.append("path " + m.name)
            elif m.isfile(): files[str(p)] = t.extractfile(m).read()
            elif not m.isdir(): odd.append("link or device " + m.name)
    check("no_path_leaves_the_folder_and_no_links", not odd, odd); check("no_duplicate_paths", len(names) == len(set(names)), sorted({n for n in names if names.count(n) > 1}))
    mf = [n for n in files if n.endswith("EVIDENCE_MANIFEST.sha256")]; check("one_manifest", len(mf) == 1, mf)
    if len(mf) != 1: return C, sigs, man, cmds
    top = mf[0][:-len("EVIDENCE_MANIFEST.sha256")]; listed = {}
    for l in files[mf[0]].decode().splitlines():
        m = re.fullmatch(r"([0-9a-f]{64}) [ *](?:\./)?(.+)", l)
        if not m or m[2] in listed: check("manifest_line_valid", False, l); continue
        listed[m[2]] = m[1]; b = files.get(top + m[2]); man.append({"file": m[2], "expected": m[1], "actual": sha(b) if b is not None else None, "ok": b is not None and sha(b) == m[1]})
    check("manifest_entry_count", len(man) == entries, len(man)); check("manifest_entries_match", all(x["ok"] for x in man), [x["file"] for x in man if not x["ok"]])
    kf = [n for n in files if n.endswith("auditor_ed25519_public.pem")]; check("public_key_fingerprint", len(kf) == 1 and sha(files[kf[0]]) == key, [sha(files[k]) for k in kf])
    sf = sorted(n for n in files if n.endswith(".sig")); check("signature_count", len(sf) == signatures, sf)
    with tempfile.TemporaryDirectory() as d:
        d = Path(d); (d / "k").write_bytes(files[kf[0]] if len(kf) == 1 else b"")
        for s in sf:
            m = files.get(s[:-4]); r = {"signature": s, "signed_file": s[:-4], "signed_file_present": m is not None}
            if m is not None:
                (d / "m").write_bytes(m); (d / "s").write_bytes(files[s]); c = ["openssl", "pkeyutl", "-verify", "-pubin", "-inkey", "k", "-rawin", "-in", "m", "-sigfile", "s"]
                p = subprocess.run(c, cwd=d, capture_output=True, text=True); r.update(exit=p.returncode, sha256=sha(m)); cmds.append({"command": " ".join(c) + f"   # {s}", "exit": p.returncode, "output": (p.stdout + p.stderr).strip()})
            r["ok"] = r.get("exit") == 0; sigs.append(r)
    check("signatures_valid", sf and all(x["ok"] for x in sigs), [x["signature"] for x in sigs if not x["ok"]])
    extra = sorted(n[len(top):] for n in files if n[len(top):] not in listed and n not in (mf[0], *kf, *sf) and n + ".sig" not in files); check("no_unexpected_files", not extra, extra)
    check("no_private_key", not (x := [n for n, b in files.items() if b"PRIVATE KEY-----" in b]), x)
    check("manifest_is_signed", mf[0] + ".sig" in files or any(sha(files[mf[0]]).encode() in files[s[:-4]] for s in sf if s[:-4] in files), "the manifest is signed, or a signed file states its hash")
    return C, sigs, man, cmds

if __name__ == "__main__":
    raw = Path(sys.argv[1]).read_bytes(); o = Path(sys.argv[2]); o.mkdir(parents=True, exist_ok=True); C, S, M, X = verify(raw); ok = all(c["ok"] for c in C)
    w = lambda n, d: (o / n).write_text(json.dumps(d, indent=1)); when = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    w("SCAN14_ARCHIVE_INTEGRITY.json", {"time": when, "ok": ok, "checks": C, "commands": X}); w("SCAN14_SIGNATURE_RESULTS.json", S); w("SCAN14_MANIFEST_RESULTS.json", M)
    (o / "SCAN14_FULL_ATTESTATION_REVERIFICATION.md").write_text(f"# Scan 14 attestation, checked again\n{when}. **{'All checks hold' if ok else 'NOT all checks hold'}.** Manifest {sum(x['ok'] for x in M)} of {len(M)}, signatures {sum(x['ok'] for x in S)} of {len(S)}.\n\n" + "".join(f"- {'ok' if c['ok'] else '**FAILED**'}: {c['check']} {c['detail'] if not c['ok'] else ''}\n" for c in C))
    print("OK" if ok else "FAILED", [c for c in C if not c["ok"]]); sys.exit(not ok)
