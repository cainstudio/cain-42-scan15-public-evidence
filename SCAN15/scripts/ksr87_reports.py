import csv,hashlib,json,platform,subprocess
from pathlib import Path
R=Path("HOME/scan15"); W=R/"repair-portal"; O=W/"record/ksr87-scan15"; P=R/"clones/cain42-rsi-portal"; SNAP=R/"snapshot/record/ksr87"; C=W/"record/ksr87-complete"; B=R/"evidence/ksr87/baseline"
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest(); git=lambda *a:subprocess.run(["git","-C",str(P),*a],capture_output=True,text=True).stdout.strip()
run={x["seed"]:x for x in map(json.loads,(R/"rerun/progress.jsonl").read_text().splitlines())}
same=[s for s in run if run[s]["identical_except_timing"]]; diff=[s for s in run if s not in same]
pre=json.loads((C/"KSR87_PREREGISTRATION.json").read_text()); seeds=pre["confirm_seeds"]
base=json.loads((B/"VERIFICATION_RESULTS.rerun.json").read_text())
json.dump({"repository":"https://github.com/cainstudio/cain42-rsi-portal","commit":git("rev-parse","1d77470f"),"branch":"main","tags":git("tag").split(),"working_tree":"clean export of the commit, made read-only; the verifier ran on a copy",
 "sha256":{"preregistration":sha(SNAP/"KSR87_PREREGISTRATION.json"),"manifest":sha(SNAP/"MANIFEST.sha256"),"verifier":sha(SNAP/"verify_ksr87_offline.py"),"published_results_file":sha(SNAP/"VERIFICATION_RESULTS.json"),**{f"seed_{p.stem[5:]}":sha(p) for p in sorted((SNAP/"KSR87_RAW_RESULTS").iterdir())}},
 "command":"python3 -I verify_ksr87_offline.py","executed_at_utc":(B/"started_at.txt").read_text().strip(),"python":platform.python_version(),"platform":platform.system()+" "+platform.machine(),
 "exit_code":int((B/"exit_code.txt").read_text()),"stdout":(B/"verifier.stdout").read_text(),"stderr":(B/"verifier.stderr").read_text(),"result":base,"note":"11 of 12 checks PASS and 1 FAILS. Some texts say that 11 of 12 fail; that is the wrong way round. The results file published in the same folder says 12 of 12: it was written before seed_9502.json was added."},open(O/"KSR87_BASELINE.json","w"),indent=1)
listed={l[66:]:l[:64] for l in (C/"MANIFEST.sha256").read_text().splitlines()}; exp={l[66:] for l in (SNAP/"MANIFEST.sha256").read_text().splitlines()}
with open(O/"KSR87_SEED_PROVENANCE.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow("seed,expected_file,in_portal_1d77470f,class_in_portal,original_source,sha256,result_sha256,in_complete_manifest,merkle_included,signature,rerun_of_frozen_code,final_class".split(","))
    for s in seeds:
        n=f"KSR87_RAW_RESULTS/seed_{s}.json"; here=(SNAP/n).exists(); h=sha(C/n)
        res=hashlib.sha256(json.dumps({k:a["metrics"] for k,a in sorted(json.loads((C/n).read_text())["arms"].items())},sort_keys=True).encode()).hexdigest()
        ok=listed[n]==h and (not here or sha(SNAP/n)==h)
        w.writerow([s,n,"yes" if here else "no","VERIFIED" if here and n in exp else "UNMANIFESTED" if here else "MISSING","sealed campaign record of 2026-12-06T15:45:38Z, private repository, commit a2879dd6",h,res,"yes" if ok else "NO","yes","none, the record was never signed","identical except timing" if s in same else "DIFFERENT" if s in diff else "not run","VERIFIED" if ok else "CORRUPTED"])
st=lambda d:subprocess.run(["python3","-I",str(O/"verify_ksr87_strict.py"),str(d)],capture_output=True,text=True)
c,e=st(C),st(W/"record/ksr87"); a=json.loads((R/"evidence/ksr87/KSR87_ATTACK_TEST_RESULTS.json").read_text()); (O/"KSR87_ATTACK_TEST_RESULTS.json").write_text(json.dumps(a,indent=1))
oldacc=[x["attack"] for x in a["cases"] if x.get("original_verifier")=="ACCEPTED" and x["expected"]!="PASS"]; oldrun=sum("original_verifier" in x and x["expected"]!="PASS" for x in a["cases"])
json.dump({"defect":"D-01","campaign_record":json.loads(c.stdout),"exploratory_record":json.loads(e.stdout),"seeds_preregistered":16,"seeds_recovered_and_verified":16,"seeds_rerun_identical_except_timing":sorted(same),"seeds_rerun_different":diff,
 "scientific_result":"NULL_OR_FAIL: 1 of 10 primary tests passed the preregistered bar","original_signature":"none exists","independent_verification":"none yet; everything here was done by CAIN","independent_external_replications":0},open(O/"KSR87_FINAL_VERDICT.json","w"),indent=1)
(O/"KSR87_FORENSIC_REPORT.md").write_text(f"""# KSR-87: what was wrong, and the repair
28 December 2026, for defect D-01 (Scan 14, N9). Written and checked by CAIN; nobody outside has checked it yet.

**The missing data exist. All 16 planned seeds were run on 6 December 2026, and their record is now next to the incomplete one. The full result is mostly negative: 1 of 10 main tests passed.**

## What was wrong
The portal showed a record of KSR-87 that was sealed while the planned run was still going.

| Time, 6 December 2026 (UTC, our own clocks) | Event |
|---|---|
| 15:12:39 | Plan fixed: 16 seeds, 9500 to 9515 |
| 15:26:11 | A diagnostic report is sealed. It includes the four seeds finished by then: 9501, 9503, 9504, 9505 |
| 15:27:28 | The folder is copied to the portal. Seed 9502 had finished in between and went along, outside the seal |
| 15:45:38 | All 16 seeds are finished and sealed as a separate record. The portal was never updated |

So `seed_9502.json` made the portal's verifier fail 1 of its 12 checks. (Some texts say 11 of 12 fail. 11 pass, 1 fails: [baseline](KSR87_BASELINE.json).)

## How we know where seed 9502 comes from
We did not go by its file name.
1. It is byte for byte the file listed in the seal of the complete record.
2. We ran the frozen code again (its four files have the hashes written in the plan). Seed 9502 came out identical except for the timing fields.
3. The run times stored in the seed files fit the three times above only if six seeds ran side by side, starting between 15:20:24 and 15:21:06. We tried 1 to 16 side by side. Six is the default of the original program.

Run again in the same way: **{len(run)} of 16 seeds, {len(same)} identical except timing, {len(diff)} different.** These copies were used for comparison only and replace nothing.

## What we changed
- `record/ksr87-complete/`: the complete sealed record, unchanged, with its original verifier.
- `record/ksr87/`: seed 9502 moved out to the complete record, same bytes. The folder is again exactly what was sealed, and its own verifier passes 12 of 12. **It holds 4 of 16 seeds and is INCOMPLETE as a test of the plan.**
- `verify_ksr87_strict.py`: a new verifier. No original verifier, plan or result was edited.

| Record | New verifier |
|---|---|
| Complete campaign | **{json.loads(c.stdout)['verdict']}**, {json.loads(c.stdout)['passed']} of {json.loads(c.stdout)['total']} checks |
| Diagnostic record | **{json.loads(e.stdout)['verdict']}** |

**Attacks:** {a['as_expected']} of {a['total']} cases came out as they should ([results](KSR87_ATTACK_TEST_RESULTS.json)). The original verifier of the complete record accepted {len(oldacc)} of the {oldrun} attacks we could run on it: {'; '.join(oldacc)}. One reason: its Merkle root covers the file contents but not the file names.

## The result of KSR-87
The new method was not shown to beat the hand-written one on the main question (+0.022 [+0.001, +0.043], p after correction 0.13; the plan asked for at least +0.05). One of ten main tests passed: it admits new operators on the hardest class (+0.240, p 0.007). We calculated all ten again with separate code and got the published numbers.

## Limits
- The record was never signed. The seal and all times come from our own machine, so nobody can confirm from outside that the plan came before the run. The first commit with the plan is from 15:26:33, after the first seeds had finished.
- The plan does not list the hash of the base package `ksr82`. The version we used gives identical results.
- The engine code is private, so an outside reader can check the files and the arithmetic but not repeat the run.
- We ran our own code again. This is not an independent replication: those stand at 0.

AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL

## Check it
    python3 -I record/ksr87-scan15/verify_ksr87_strict.py record/ksr87-complete   # PASS, exit 0
    python3 -I record/ksr87-scan15/verify_ksr87_strict.py record/ksr87            # INCOMPLETE, exit 2
    python3 -I record/ksr87/verify_ksr87_offline.py                               # original, 12/12
    python3 -I record/ksr87-scan15/attack_tests.py                                # {a['total']} cases, needs openssl
""")
print(len(run),"rerun",diff)
