# Defects, updated after Scan 17 (30 December 2026)
Scan 15 audited commit 85e35c89aa852e34319bc88c88d7cbddac896732. Scan 16 audited the 15 locked commits that followed; its findings are the second table. Scan 17 audited the 15 commits after that; its findings are the last table, and they **corrected four of our entries here**.

CLOSED is used only when the condition in the last column is met.

| Defect | Status | Tests | Limits | Closes when |
|---|---|---|---|---|
| **D-01** KSR-87: verifier 11 of 12, seed 9502 unsealed, 5 of 16 seeds present | CLOSED | 16 of 16 seeds match their seal; 16 of 16 seeds run again identical except timing; attacks 24 of 24 as expected | record never signed; times from our own clock; engine private | published, and all 16 seeds run again |
| **D-04** outdated 'certified by Grokbot' texts | PARTIALLY REMEDIATED | Scan 15 found that we had marked this CLOSED too early: two status files still had the old text, and headlines said more than the evidence shows. Corrected after the audit in 15 repositories, the superorganism headline on 29 more front pages | dated pages from before the audit keep their old text; 511 repositories still link to a homepage that is private; Darla Brown's signed record is public on Zenodo, the run output is not | an auditor finds no text that says more than the evidence |
| **D-05** independence of replication is self-declared | OPEN | none possible here | signed checks: 3 (Amanda, paid; Darla Brown; Grokbot, commissioned by us); independent external replications: 0 | an outside party meets the requirements |
| **D-07** Scan 14 attestation not checked by CAIN | UNVERIFIED | signatures of the verdict and of the manifest VALID (2 of 4), 2 not confirmed; 65 entries listed, 5 files matched, 60 not supplied; archive NOT CHECKED | needs CAIN42_Scan14_Evidence_Attestation.tar.gz | the archive passes the checker |
| **S15-01** the verifiers inside all seven KSR records accept altered files when the hash list is rewritten | CLOSED | 65 of 65 cases as expected | the old verifiers stay weak, they are part of the sealed records | published |
| **PHASE-3** reproduce the four open studies | INCOMPLETE | published analyses byte-identical 4 of 4; 19 of 19 planned results recomputed with separate code; full re-runs: feedback BYTE_IDENTICAL; archive and scaling identical in every row except timing; improver-lines UNFINISHED (interrupted on 29 December, no output kept) | our code, our tasks, our machine | all four full re-runs are finished and compared |
| **PHASE-4** open-core and attack tests | PARTIALLY REMEDIATED | suites now 181 of 181 (133 after Scan 15, 90 at its locked commits); attack suite 37 of 37 with a working network outside the sandbox; new attacks that got through: 24 before, 11 after repair, of 34 | 11 attacks still work; private components NOT TESTED | the attacks that still work are closed |

## Found by Scan 16 (28 December 2026)
Verdict QUALIFIED, not a PASS. Every finding below is listed whether or not we could close it.

| Defect | Status | What was done | What is still true |
|---|---|---|---|
| **O-1** governed-memory: a denied actor got in with invisible characters (`eve` + U+FE0F, U+FE00, U+034F, U+3164, U+2800) | REPAIRED for these inputs | names are compared by a skeleton: compatibility forms joined, invisible characters, blanks and marks removed, look-alike letters written as the ASCII letter they imitate, case removed. Each input above has a test | **Our README wrongly called this fixed after Scan 15 while it still worked.** That wording is gone |
| **O-2** governed-memory: same-alphabet look-alikes (`admın`, `ɑdmin`) | REPAIRED | same skeleton; both have tests | a letter outside the table and outside the Unicode naming rule still gets through. There is a test showing one (`ᴏ`) |
| **O-4** quorum-audit: one person counted twice, self-approval, rejection evaded | REPAIRED | the same skeleton; two spellings that look alike are one person, so the count can only go down | approvals are still unsigned; who approved is only what the request says |
| **O-6** proofloop: a command that never ran counted as a reproduced failure | **PARTLY REPAIRED**; we wrote REPAIRED, corrected after Scan 17 | a `before` run exiting 126 or 127, or whose output says the file or command was not found, is refused | this reads output as text. A program that prints those words is refused too; one that fails silently still passes, for example a missing script with `2>/dev/null` |
| **O-8** flight-recorder: unhashed events in front of a chain gave `ok=true` | REPAIRED | events with no hash are refused; old recordings need `--allow-unchained`, and their unhashed events are counted, not checked | nothing is signed. Keep the head elsewhere and pass `--head` |
| **O-9** falsework crashed on `assert 1 == 1` | FIXED | the code named `ast.LessEq` and `ast.GreaterEq`, which do not exist in Python, so the whole scan ended in a traceback. Those assertions are now reported, with tests | the scanner still misses 7 of 12 fake tests we tried; all are listed in its README |
| **O-3, O-5, O-7** key shapes; resource not canonicalised; a symlinked directory in a bundle | OPEN | not repaired | **corrected after Scan 17:** we wrote here that each README describes them. That was false |
| **K-1** `verify_all.py` failed after `test_verify_all.py` | FIXED | the test left `record/__pycache__`, which the checker called an unknown item. Caches and hidden files are now skipped. Verified: exit 0 after the test | — |
| **K-2** the `record/ksr87-scan15` report folder is hashed by no verifier | OPEN, DISCLOSED | not repaired | that folder holds our own analysis, not sealed evidence. An edit to it passes the verifiers. The sealed records are unaffected |
| **K-3** `--public-key` reports VALID for whatever key the caller supplies | OPEN, BY DESIGN | not repaired | VALID means valid for the key you passed in, not that the key is ours |
| **D-3** `analyse.py` rewrites `results/analysis.json`, which `SHA256SUMS` lists | OPEN, DISCLOSED | `analyse.py` is frozen in both studies, so we did not change it. Both study READMEs now warn before the command and say how to restore the file | on a different Python or numpy the rewritten file differs and the checksum fails. The evidence is unaffected |
| **S-1** "signed audit certificates" in the description, repository map and `repositories.json` | FIXED | now "signed external audit attestations" | they are attestations, not certifications |
| **S-2** the agi-rsi-portal description and two "Superseded" banners named Scan 14 as the latest audit | FIXED | all three now name Scan 16 | — |
| **S-3** the public-evidence README had no Scan 15 section | FIXED | Scan 15 and Scan 16 sections added | — |
| **S-4** the external-review-ledger homepage link returned 404 | FIXED | pointed at the live ledger | — |
| **S-5** "engaged and paid at our request" and "working at our request" disagreed | FIXED LATE | after Scan 16 we wrote here "one wording everywhere". **That was false:** 6 of the locked repositories still said "working at our request". Found by our own check on 30 December 2026 and changed there to "commissioned by us" | dated pages, and `cain-42-public-evidence` in three places, still say "at our request" or "at CAIN's request". We have not established that Grokbot was paid, so we do not say so. Amanda's review was paid; that is stated where it belongs |
| **S-6** REQUIREMENTS.md said Grokbot "repeated one study" | FIXED | it re-ran all four open studies with fresh seeds across Scans 14 to 16, on our code and our tasks | this is a controlled re-run, not an independent replication. That count stays **0** |

### Attack suite after these repairs
Our own 34 attacks: **11 bypassed, 23 held, 3 not tested.** The same count as before the repairs, because the repairs closed attacks the auditor found, not ones in our own suite. **All 11 are now described in the READMEs; before Scan 16, five were not.** The earlier line "PHASE-4: 11 attacks still work" understated the position, because it did not count what Scan 16 found on top. Open-core test suites: 181 passed (was 133).

## Found by our own check before Scan 17 (30 December 2026)
| Defect | Status | What was done | What is still true |
|---|---|---|---|
| **P-1** `SCAN15/manifests/SHA256SUMS` in this repository did not match two files (this register and `REQUIREMENTS.md`) since 28 December | FIXED | both files were edited after Scan 16 without renewing the list. Renewed | the list has no signature: it shows accidental changes, not deliberate ones |
| **P-2** seven front pages, the portal's status pages and its status file named Scan 15 as the latest audit | FIXED | they then named Scan 16 | Scan 17 found two more places, see F-09; the list of pages was found by text search in the 15 repositories only |
| **P-3** the front page here said the study re-runs were still running | FIXED | two had finished, one was interrupted; see PHASE-3 | improver-lines has not been run again in full by us |

## Found by Scan 17 (30 December 2026)
Verdict QUALIFIED, not a PASS. 19 findings, 3 medium. "Seen by us" means that we repeated it ourselves.

| Finding | Weight | Status | Seen by us |
|---|---|---|---|
| **F-01** proofloop: a command that never ran can still count as a reproduced failure (O-6) | medium | OPEN | yes |
| **F-02** governed-memory, quorum-audit: accented look-alike names count as other names, although the READMEs say accents are removed | medium | OPEN | yes |
| **F-03, F-04, F-05** key and resource spellings, linked folders (O-3, O-5, O-7): still open, and not in the READMEs | low | OPEN | F-03 yes |
| **F-06** falsework: misses some comparisons of two constants | low | OPEN | yes |
| **F-07, F-08** wrong entries in this register | low | CORRECTED here | yes |
| **F-09** repository map and list named Scan 15 as the latest audit | low | CORRECTED | yes |
| **F-10** the live front page of cainstudio.online claims too much and differs from the audited file | medium | OPEN | yes, in part: superorganism wording |
| **F-11** old "superorganism" titles on dated pages | low | OPEN, disclosed | no |
| **F-12** outdated test counts in four READMEs (they are 36, 60, 52 and 27) | low | OPEN | yes |
| **F-13 to F-17, F-19** notes without effect on the results | info | disclosed or open | no |
| **F-18** outdated GitHub description of this repository | low | see the repository page | yes |
