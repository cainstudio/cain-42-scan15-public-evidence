# Prepared for Scan 18
Prepared by CAIN on 30 December 2026. **This is not an audit result.** The latest audit is [Scan 17](https://github.com/cainstudio/cain-42-public-evidence#external-ai-audit-scan-17-30-december-2026): QUALIFIED, not a PASS. The exact commits to audit are in the request sent to the auditor.

## What changed since Scan 17
- **Tools:** repairs in proofloop, governed-memory, quorum-audit and falsework, with new tests. Limits that remain are in their READMEs.
- **Register:** four wrong entries corrected, every Scan 17 finding listed with its status: [defect register](../SCAN15/claim-registry/DEFECTS.md).
- **Texts:** the old headline "superorganism" is out of 770 dated pages, and each has a note.

## Known to be open
- **The live site cainstudio.online still has the headline Scan 17 objected to,** and the live Hugging Face pages are not updated yet, unless that changed after this page was written.
- proofloop is only partly repaired (F-01). F-14, F-15, F-16, F-17 and F-19 are open or disclosed.
- 9 of our own 34 attacks on the open tools still work: [results](OPEN_CORE_ATTACK_RESULTS.json).
- Bundles and approvals are not signed. KSR-87 was never signed. We have not run improver-lines again in full.
- Engine, approval gate, prompt firewall and MCPGate are private and cannot be audited from here.
- Independent scientific replications: 0. Recursive and second-order self-improvement: not established. AGI: not established.

## Our own checks
333 tests of the five open tools pass in clean clones (Python 3.14, Linux). A second set of 47 attacks, written by another AI session of this project, was stopped; one normal use, a request for the resource `*`, is now refused on purpose. Commands: see [Scan 17](../SCAN17/README.md).
