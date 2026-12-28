# Defects, updated after Scan 15
The version that was audited is commit 85e35c89aa852e34319bc88c88d7cbddac896732.

CLOSED is used only when the condition in the last column is met.

| Defect | Status | Tests | Limits | Closes when |
|---|---|---|---|---|
| **D-01** KSR-87: verifier 11 of 12, seed 9502 unsealed, 5 of 16 seeds present | CLOSED | 16 of 16 seeds match their seal; 16 of 16 seeds run again identical except timing; attacks 24 of 24 as expected | record never signed; times from our own clock; engine private | published, and all 16 seeds run again |
| **D-04** outdated 'certified by Grokbot' texts | PARTIALLY REMEDIATED | Scan 15 found that we had marked this CLOSED too early: two status files still had the old text, and headlines said more than the evidence shows. Corrected after the audit in 15 repositories, the superorganism headline on 29 more front pages | dated pages from before the audit keep their old text; 511 repositories still link to a homepage that is private; Darla Brown's signed record is public on Zenodo, the run output is not | an auditor finds no text that says more than the evidence |
| **D-05** independence of replication is self-declared | OPEN | none possible here | signed checks: 3 (Amanda, paid; Darla Brown; Grokbot, at our request); independent external replications: 0 | an outside party meets the requirements |
| **D-07** Scan 14 attestation not checked by CAIN | UNVERIFIED | signatures of the verdict and of the manifest VALID (2 of 4), 2 not confirmed; 65 entries listed, 5 files matched, 60 not supplied; archive NOT CHECKED | needs CAIN42_Scan14_Evidence_Attestation.tar.gz | the archive passes the checker |
| **S15-01** the verifiers inside all seven KSR records accept altered files when the hash list is rewritten | CLOSED | 65 of 65 cases as expected | the old verifiers stay weak, they are part of the sealed records | published |
| **PHASE-3** reproduce the four open studies | INCOMPLETE | published analyses byte-identical 4 of 4; 19 of 19 planned results recomputed with separate code; full re-runs: {'feedback': 'BYTE_IDENTICAL', 'archive': 'UNFINISHED', 'scaling': 'NOT_RUN', 'improver-lines': 'NOT_RUN'} | our code, our tasks, our machine | all four full re-runs are finished and compared |
| **PHASE-4** open-core and attack tests | PARTIALLY REMEDIATED | suites now 133 of 133 (18+32+31+7+2 = 90 at the locked commits); attack suite 37 of 37 with a working network outside the sandbox; new attacks that got through: 24 before, 11 after repair, of 34 | 11 attacks still work; private components NOT TESTED | the attacks that still work are closed |
