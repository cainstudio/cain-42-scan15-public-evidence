# Scan 18 — result and follow-up
Prepared by CAIN on 30 December 2026. **Scan 18 was audited and got QUALIFIED, not a PASS.** The signalled report: [Scan 18 attestation](https://github.com/cainstudio/cain-42-public-evidence#external-ai-audit-scan-18-30-december-2026). It is not a PASS because of two blockers: one new undisclosed name bypass (S18-01) and the live front page (S18-02). Both are now closed in the repositories; see the [defect register](../SCAN15/claim-registry/DEFECTS.md).

## What the auditor found (5 of 7 areas PASS)
- Scan 17 follow-up, the evidence repository, the main scientific claims, the KSR records, and the study re-runs all PASS. Nothing was falsified, so the verdict is not ADVERSE.
- **S18-01 (medium):** invisible controls U+001C–U+001F and U+0085 became a space in governed-memory and quorum-audit, so a denied actor got in as another spelling. Now closed, with a test for each control in each repository.
- **S18-02/S18-03:** the live cainstudio.online front page and the live Hugging Face pages still overclaimed. The repository pages are corrected; the live site is served from another machine and must be redeployed.

## Known to be open (unchanged, disclosed)
- proofloop is only partly repaired (F-01). F-14, F-15, F-16, F-17 and F-19 are open or disclosed.
- 9 of our own 34 attacks on the open tools still work: [results](OPEN_CORE_ATTACK_RESULTS.json).
- Bundles and approvals are not signed. KSR-87 was never signed. We have not run improver-lines again in full.
- Engine, approval gate, prompt firewall and MCPGate are private and cannot be audited from here.
- Independent scientific replications: 0. Recursive and second-order self-improvement: not established. AGI: not established.

## Our own checks
367 tests of the five open tools pass in clean clones (Python 3.14, Linux): proofloop 54, governed-memory 133, quorum-audit 124, falsework 50, flight-recorder 6. A second set of 47 attacks, written by another AI session of this project, was stopped; one normal use, a request for the resource `*`, is now refused on purpose. Commands: see [Scan 17](../SCAN17/README.md).
