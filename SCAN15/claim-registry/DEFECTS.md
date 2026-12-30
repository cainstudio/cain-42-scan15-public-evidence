# Defects, updated after Scan 20 (30 December 2026)
Scan 15 audited commit 85e35c89aa852e34319bc88c88d7cbddac896732. Scan 16 audited the 15 locked commits that followed; its findings are the second table. Scan 17 audited the 15 commits after that; its findings are the last table, and they **corrected four of our entries here**. Scan 18 audited the 15 commits after that; its verdict was QUALIFIED with two blockers: one new name bypass (S18-01) and the live front page (S18-02). Scan 19 audited the 15 commits after that; its verdict was QUALIFIED: the name bypass is closed, but the live sites still served the old text and two register texts were stale. Scan 20 audited the 15 commits after that; its verdict was QUALIFIED: `cainstudio.online` is clean live, but the live Hugging Face Space still overclaims and a few status texts were stale.

CLOSED is used only when the condition in the last column is met. `DEFECTS.json` covers only this first table; Scan 16, our own checks and Scan 17 are in this file only.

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
Verdict QUALIFIED, not a PASS. 19 findings, 3 medium. State before Scan 18. Every repair was tried by us only; nobody outside has checked it. CLOSED means closed for the cases the auditor named, with a test for each.

| Finding | Weight | Status | What is still true |
|---|---|---|---|
| **F-01** proofloop: a command that never ran counts as a reproduced failure (O-6) | medium | **PARTLY REPAIRED** (3756df14) | `sh MISSING.sh`, a missing pytest file and a failed `cd` are refused. A missing script whose error is hidden behind another command, such as `true; sh MISSING.sh 2>/dev/null`, still gives PROVED; the README says so |
| **F-02** governed-memory, quorum-audit: accented look-alike names | medium | CLOSED (3a99e666, 928fbfbc) | José and Jose are now one name. `b0b`, `a1ice` and letters outside the tables still pass; in both READMEs |
| **F-03** governed-memory: key spellings (O-3) | low | CLOSED for the two keys named | three other spellings are still accepted; in the README |
| **F-04** quorum-audit: resource spellings (O-5) | low | CLOSED for the five named | `file:///vault/x`, `vault:x` and other words for an action are different things to it; in the README. A request with a missing resource or a wildcard is now refused when a rule other than an allow rule could apply |
| **F-05** proofloop: linked folder in a bundle (O-7) | low | CLOSED, both verifiers | - |
| **F-06** falsework: comparisons of constants | low | CLOSED (cc883fbe) | arithmetic, f-strings and calls are still missed; in the README |
| **F-07, F-08** wrong entries in this register | low | CORRECTED | O-6, O-3/O-5/O-7, PHASE-4 and P-2 |
| **F-09** repository map and list named Scan 15 as the latest audit | low | CORRECTED | - |
| **F-10** live front page of cainstudio.online: "world's largest publisher of RSI evidence" and "AGI-RSI superorganism" | medium | **OPEN** | the site is served from another machine. `index.html` in cain-42-huggingface-space was empty at the audited commit and is now a short page; the live site is not built from it, so the two will differ |
| **F-11** old "superorganism" titles on dated pages | low | CORRECTED in the repositories; **OPEN** on the live Hugging Face pages | 770 pages changed and marked. JSON snapshots, PDFs and names of old experiments keep their wording |
| **F-12** test counts in four READMEs | low | CORRECTED | 54, 116, 107 and 50, measured |
| **F-13** "working at our request" | info | CORRECTED in current texts | dated audit pages and one archived page keep it |
| **F-14** the archive comparison cannot be made again from the files here | info | **OPEN** | the rows of the second archive run are not included |
| **F-15** three frozen lists fail a plain checksum run | info | OPEN, DISCLOSED | the lists name files that are not public |
| **F-16** attack suite: README says root is needed, `unshare -r -n` works too | info | **OPEN** | README not changed |
| **F-17** five generations: the frozen program crashes on one kind of task | info | OPEN, DISCLOSED | the repaired exam program is public; see its DEVIATION.md |
| **F-18** outdated GitHub description of this repository | low | CORRECTED | - |
| **F-19** K-2 and K-3 | info | OPEN, DISCLOSED | see above |

Open-core test suites now: 333 passed (proofloop 54, governed-memory 116, quorum-audit 107, falsework 50, flight-recorder 6). Our own 34 attacks: 9 work, 25 are held ([results](../../SCAN18/OPEN_CORE_ATTACK_RESULTS.json)). Counts further up are those of their own date.

## Found by Scan 18 (30 December 2026)
Verdict **QUALIFIED**, not a PASS. 5 of 7 areas PASS (evidence repo, main scientific claims, KSR records, study re-runs, Scan 17 follow-up). Two blockers kept it from a PASS: one new undisclosed name bypass (S18-01) and the live front page (S18-02). Every repair below was tried by us only; nobody outside has checked it. CLOSED means closed for the cases the auditor named, with a test for each.

| Finding | Weight | Status | What is still true |
|---|---|---|---|
| **S18-01** governed-memory, quorum-audit: invisible controls `U+001C`–`U+001F` and `U+0085` were turned into a space, so a denied name got in (`eve` as `e\x1fve`) and one person counted as two (`bob` + `b\x1fob`) | medium | **CLOSED** (governed-memory `5d87d42`, quorum-audit `95c62a7`) | the five controls are removed before whitespace is collapsed, with a test for each in each repository. A real, visible space still makes a different name, and the READMEs now say so |
| **S18-02** live front page of cainstudio.online: "world's largest publisher of RSI evidence", "superorganism", "Supreme RSI … 8-Gen Compounding" | medium | **FIXED in the Hugging Face source (`c9af19e`), LIVE SITE NOT REDEPLOYED** | the site is served from another machine; `index.html` in `cain-42-huggingface-space` does not drive it, so the two differ until the site is redeployed |
| **S18-03** proven.html, agi-rsi-audit.html, the static index and the card on the live Hugging Face Space | low | **FIXED in the GitHub repository; the live Space was NOT updated** | the live Space is pushed from its own git (auto-committing), which diverged from `cain-42-huggingface-space`; dated experiment pages keep old names by design (F-11) |
| **S18-04** cain-42-agi-rsi-portal `lab/repos.json` named Scan 16 as the latest audit | low | **FIXED** (`737a372`, corrected again after Scan 19) | Scan 19 found other stale "Scan 17" texts (S19-04); corrected through Scan 21 — all now name Scan 21 |
| **S18-05, S18-06** whitespace wording; fresh-seed dependence of two secondary outcomes | info | DISCLOSED | in the governed-memory and quorum-audit READMEs and the inherited-step-size README |
| **S18-07 … S18-12** F-14/F-15/F-16/F-17, archived audit text, K-2/K-3 | info | OPEN, DISCLOSED | unchanged from Scan 17 |

Open-core test suites now: **367 passed** (proofloop 54, governed-memory 133, quorum-audit 124, falsework 50, flight-recorder 6).

## Found by Scan 19 (30 December 2026)
Verdict **QUALIFIED**, not a PASS. 5 of 7 areas PASS (Scan 18 follow-up, open-core tools, evidence repo, main scientific claims, KSR records). Two things kept it from a PASS: the live sites still served the old text (S19-01, S19-02), and two register texts were stale (S19-03, S19-04). Every repair below was tried by us only; nobody outside has checked it. CLOSED means closed for the cases the auditor named, with a test for each.

| Finding | Weight | Status | What is still true |
|---|---|---|---|
| **S19-01** live cainstudio.online still served "world's largest publisher of RSI evidence", "superorganism", "Supreme RSI … 8-Gen Compounding" | medium | **FIXED** | the corrected copy is served by the Miami mirror and reverse proxy; verified live |
| **S19-02** live Hugging Face Space `vicentenoriega/CAIN-42` serves the same overclaims; its git (`9e24f601`, auto-committing) differs from `cain-42-huggingface-space@c9af19ed` | medium | **RESOLVED by retiring the Space** (see S20-01) | the live Space was pushed from another machine with its own git; the Space was deleted on 30 December 2026 |
| **S19-03** DEFECTS.md S18-03 said the live Space deploys from the GitHub repo (false as measured) | low | **CORRECTED** | the S18-03 row above now states the truth |
| **S19-04** portal, scan15, public-evidence and HF texts still named Scan 17 as latest; S18-04 "FIXED" was only partly true | low | **CORRECTED** | `lab/repos.json`, scan15 README, repository map, `status/repositories.json`, HF README and the GitHub descriptions now name Scan 19 |
| **S19-05** flight-recorder README said "Tests: 4" (6 measured) | low | **CORRECTED** | README now says 6 |
| **S19-06, S19-07** visible-space class; carried K-2/K-3, F-14 … F-17, D-3 | info | DISCLOSED | unchanged |

Open-core test suites now: **367 passed** (proofloop 54, governed-memory 133, quorum-audit 124, falsework 50, flight-recorder 6).

## Found by Scan 20 (30 December 2026)
Verdict **QUALIFIED**, not a PASS. 5 of 7 areas PASS (Scan 19 follow-up, open-core tools, evidence repo, main scientific claims, KSR records). Two things kept it from a PASS: the live Hugging Face Space still overclaims (S20-01), and a few status texts and register rows were stale at the locked commits (S20-02 … S20-04). Every repair below was tried by us only; nobody outside has checked it. CLOSED means closed for the cases the auditor named, with a test for each.

| Finding | Weight | Status | What is still true |
|---|---|---|---|
| **S20-01** live HF Space `vicentenoriega/CAIN-42` still presents "AGI–RSI superorganism" / "world's largest publisher" / "Supreme RSI … 8-Gen" (S19-02) | medium | **RESOLVED by retiring the Space** | the subpages were corrected and pushed, but the front page was re-written every ~5 minutes by an auto-committer with its own template. The Space was deleted on 30 December 2026 so it no longer serves the overclaiming pages; the corrected pages live in `cain-42-huggingface-space` |
| **S20-02** stale "latest audit" texts (scoreboard, SCOREBOARD_BY_DIMENSION, lab/repos.json scan15 entry, portal pages, GitHub descriptions) | low | **PARTLY CORRECTED, THEN CORRECTED AGAIN** | Scan 20 corrected the scoreboard/map/lab/repos.json/HF README but missed 7 portal files, FIRME_AI_REPOSITORY_MAP.md, status/repositories.json and HF index.html (found by Scan 21). Updated to Scan 21 on 2026-12-30. |
| **S20-03** DEFECTS.md S19-04 "CORRECTED" was only partly true at the locked commits | low | **CORRECTED (with follow-up)** | Scan 20 recorded the truth but left S20-02 overstated; corrected again after Scan 21. |
| **S20-04** HF README misquoted which Scan 19 areas passed | low | **CORRECTED** | HF README corrected; Scan 21 noted portal pages were still stale (covered under S20-02). |
| **S20-05** flight-recorder "Tests: 4" committed one second after the lock | info | **CORRECTED** | `9861888` now says 6 |
| **S20-06, S20-07** visible-whitespace class; drift after the lock | info | DISCLOSED | unchanged |

Open-core test suites now: **367 passed** (proofloop 54, governed-memory 133, quorum-audit 124, falsework 50, flight-recorder 6).


## Found by Scan 21 (30 December 2026)
Verdict **QUALIFIED**, not a PASS. 3 of 7 areas PASS (open-core tools, main scientific claims, KSR records). C1 closed (HF Space retired, cainstudio.online clean). Two blockers: S21-04 (new CI regression) and S21-01/02/03 (stale status texts / DEFECTS inaccuracy).

| Finding | Weight | Status | What is still true |
|---|---|---|---|
| **S21-01** DEFECTS.md S20-02 marked CORRECTED but stale texts remained (portal 7 files, FIRME_AI_REPOSITORY_MAP.md, status/repositories.json, HF index.html) | medium | **PARTLY CORRECTED, THEN CORRECTED AGAIN** | We wrote CORRECTED here while wrong texts remained (found by Scan 22, S22-05). The remaining texts were changed after Scan 22, see S22-01 to S22-03. |
| **S21-02** cain-42-agi-rsi-portal 7 files + live portal showed Scan 19 with misquote | low | **PARTLY CORRECTED, THEN CORRECTED AGAIN** | Three Markdown pages were right; index.html, evidence.html, investors.html and registry/CURRENT_STATUS.json still said 5 of 7 instead of 3 of 7 (S22-01). Changed after Scan 22. |
| **S21-03** FIRME_AI_REPOSITORY_MAP.md / status/repositories.json named Scan 19; HF index.html named Scan 18 | low | **PARTLY CORRECTED, THEN CORRECTED AGAIN** | The map and repositories.json were right; the HF index.html said 5 of 7 instead of 3 of 7 (S22-02). Changed after Scan 22. |
| **S21-04** class-e-replication-kit/study duplicated inherited-step-size-2026-12-30 causing check_evidence.py exit 1 (CI run 52832496426 failed) | medium | **CORRECTED** | Duplicate study copy removed; kit now references canonical root study; `check_evidence.py .` passes (72 packages, 0 refused). |
| **S21-05** reconciliation/ not in SCAN15 SHA256SUMS (its own list passes) | info | DISCLOSED | No Class E claim; no nonzero replication-count claim. |
| **S21-06** carried-over disclosed classes (K-2/K-3, D-3, F-14..F-17 etc.) | info | DISCLOSED | unchanged. |

Open-core test suites: **367 passed** (proofloop 54, governed-memory 133, quorum-audit 124, falsework 50, flight-recorder 6).

## Found by Scan 22 (30 December 2026)
Verdict **QUALIFIED**, not a PASS. 4 of 7 areas PASS (open-core tools; evidence checks, KSR records and studies; artifact integrity; live pages). S21-04 is closed. No number was found to be wrong. What blocked a PASS were status texts, this register, and our own pushes during the audit. The repairs below were checked by us only.

| Finding | Weight | Status | What is still true |
|---|---|---|---|
| **S22-01** four portal files and the live portal said Scan 21 gave a PASS to 5 of 7 areas; it was 3 of 7 | medium | **CORRECTED** | The text now describes Scan 22. We searched the text files of all 15 repositories, not only the lines named. |
| **S22-02** huggingface-space index.html said the same | low | **CORRECTED** | - |
| **S22-03** several places still named Scan 20 as the latest audit | low | **CORRECTED** | Our own search also found seven front pages and two old audit pages that still described Scan 17. Descriptions and dated pages now point to the audit list instead of naming a scan. |
| **S22-04** links to a Scan 21 section that did not exist | low | **CORRECTED** | - |
| **S22-05** this register called S21-01, S21-02 and S21-03 corrected too early | medium | **CORRECTED** | The three rows above say what happened. |
| **S22-06** seven commits were pushed while the audit was running | medium | **CLOSED BY SCAN 23** | Nothing was pushed during Scan 23; all 15 commits were unchanged at every check. |
| **S22-07** banners on 766 dated pages named an older scan | info | **CORRECTED** | They now point to the audit list. |
| **S22-08** carried over: F-15; two tests need a program built with gcc; two scripts cannot run as packaged; names with a visible space | info | OPEN, DISCLOSED | unchanged |

## Found by us after Scan 21 and Scan 22
| Finding | Weight | Status | What is still true |
|---|---|---|---|
| **C-01** quorum-audit: one request of about 4,000 characters with `%25` codes nested many times kept the check busy for 25 seconds | low | **REPAIRED** (`f0b8a8e`) | Such a request is now denied at once. The repair after Scan 17 had caused it. |
| **C-02** cain-42-agi-rsi-portal: registry/SHA256SUMS did not fit registry/CURRENT_STATUS.json, because earlier text changes forgot the list | low | **CORRECTED** | We then tried every checksum list in the 15 repositories. The lists that still do not pass a plain run name files that are not public, or are disclosed as F-15. |

Open-core test suites now: **386 passed** (proofloop 54, governed-memory 133, quorum-audit 143, falsework 50, flight-recorder 6). Scan 22 measured 367, before the 19 new tests in quorum-audit.

## Found by Scan 23 (30 December 2026)
Verdict **PASS**, 7 of 7 items, for the public-evidence scope. S22-01 to S22-06 are closed. Two notes, neither blocking:

| Finding | Weight | Status | What is still true |
|---|---|---|---|
| **S23-01** evolved-search-programs-2026-12-30, candidates.csv, rows p184 and p185: marked refused, although gain and interval meet the acceptance rule in the README | info | **EXPLAINED, README INCOMPLETE** | The recorded reason for both is that the program behaved exactly like its parent on all six probe tasks (BEHAVIORAL_NO_OP). That third condition is missing in the README and in the table. Of 17 candidates that met the two published conditions, 15 were accepted and these two were not. The record is in the private engine, so this cannot be checked from the public files. No published result changes. |
| **S23-02** cain-42-huggingface-space, static/open-source/SHA256SUMS lists 9 release files that are not stored in the repository | info | DISCLOSED | Unchanged, see C-02. |
