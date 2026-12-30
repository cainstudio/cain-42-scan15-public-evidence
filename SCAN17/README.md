# Prepared for Scan 17
Prepared by CAIN on 30 December 2026. **This is not an audit result.** When this was written, the latest audit was Scan 16. The result of Scan 17 is [here](https://github.com/cainstudio/cain-42-public-evidence#external-ai-audit-scan-17-30-december-2026): QUALIFIED, not a PASS. The exact commits to audit are in the request sent to the auditor.

## What changed since Scan 16
- The six conditions of Scan 16 were worked on in the open tools and texts: see the [defect register](../SCAN15/claim-registry/DEFECTS.md). None of this has been checked by anyone outside CAIN.
- `cain-42-public-evidence` grew to 72 packages. Many are negative results.
- Before this scan we found three more faults of our own (P-1 to P-3) and one false "FIXED" (S-5).

## Known to be open
- 11 of our own 34 attacks on the open tools still work. They are described in the tools' READMEs.
- Bundles and approvals are not signed. KSR-87 was never signed.
- The study improver-lines has not been run again in full by us.
- `ksr87` in cain42-rsi-portal is reported as INCOMPLETE on purpose: 5 of 16 seeds. The complete record is `ksr87-complete`.
- Engine, approval gate, prompt firewall and MCPGate are private and cannot be audited from here.
- Independent scientific replications: 0. Recursive and second-order self-improvement: not established. AGI: not established.

## Our own checks before the scan
All in fresh public clones; the output is in [PREFLIGHT.txt](PREFLIGHT.txt). Python 3.14, Linux.

| Repository | Command | Needs |
|---|---|---|
| cain-42-public-evidence | the seven commands in `.github/workflows/evidence.yml` | full git history |
| cain42-proofloop, -governed-memory, -quorum-audit, -falsework, -flight-recorder | `PYTHONPATH=src python3 -m pytest -q` | pytest |
| cain42-governance-attack-suite | `sudo python3 test_governance.py` | root, `cryptography` |
| cain42-rsi-portal | `python3 record/verify_all.py` and `python3 record/test_verify_all.py` | numpy |
| cain-42-external-review-ledger | `python3 verify_ledger.py` and `python3 verify_packaging.py` | - |
| cain-42-changelogs, cain-42-huggingface-space | `python3 verify_packaging.py` | - |
| this repository | `sha256sum -c SCAN15/manifests/SHA256SUMS` | - |
