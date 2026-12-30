# CAIN-42: audit evidence and defect register
**Latest audit: [Scan 23](https://github.com/cainstudio/cain-42-public-evidence#external-ai-audit-scan-23-30-december-2026) (Grokbot, an external AI auditor commissioned by us, 30 December 2026): PASS, 7 of 7 items, for the public-evidence scope.** Private engines were not tested, and it is not a security certification. Every known defect: [register](SCAN15/claim-registry/DEFECTS.md).

**Result of Scan 15 (Grokbot, a commissioned AI auditor, 28 December 2026): QUALIFIED. Not a PASS.** The auditor reproduced every published number, verifier and test suite in the 15 locked repositories. PASS was withheld because public texts overclaimed, more attacks on the open-core tools worked than we had disclosed, KSR-87 is unsigned, and two of our defect statuses were too positive. Private engines were not tested.

Scan 15 audited commit `85e35c89`, Scans 16 and 17 the 15 commits locked for each. **Everything newer was checked by CAIN only.** We have the Scan 15 and Scan 17 reports as text; we have not received the signed archives, so we have not checked their signatures.

| Item | State |
|---|---|
| D-01: KSR-87: verifier 11 of 12, seed 9502 unsealed, 5 of 16 seeds present | **CLOSED** |
| D-04: outdated 'certified by Grokbot' texts | **PARTIALLY REMEDIATED** |
| D-05: independence of replication is self-declared | **OPEN** |
| D-07: Scan 14 attestation not checked by CAIN | **UNVERIFIED** |
| S15-01: the verifiers inside all seven KSR records accept altered files when the hash list is rewritten | **CLOSED** |
| PHASE-3: reproduce the four open studies | **INCOMPLETE** |
| PHASE-4: open-core and attack tests | **PARTIALLY REMEDIATED** |

**Study re-runs:** all 16 KSR-87 seeds and three of the four open studies (feedback, archive, scaling) were run again in full and gave the published rows, timing aside. The fourth, improver-lines, was interrupted and is not finished.

Details: [defects](SCAN15/claim-registry/DEFECTS.md) · [claims](SCAN15/claim-registry/CLAIMS.md) · [KSR-87 report](SCAN15/ksr87/KSR87_FORENSIC_REPORT.md) · [exact commits](SCAN15/baseline/SOURCE_COMMITS.json)

    sha256sum -c SCAN15/manifests/SHA256SUMS

The KSR-87 record itself is in [cain42-rsi-portal](https://github.com/cainstudio/cain42-rsi-portal/tree/main/record); run the KSR-87 commands there. In logs and scripts, folder names of our machine are replaced by `WORK/` and `HOME/`; set them before you run a script. No engine code is in this repository.

**Signed verifications: 3** (Amanda, paid review; Darla Brown, signed engine run; Grokbot, commissioned AI audit). External reproduction: Class D on record (KSR-81R, signed by Darla Brown, 15 December 2026, 14 of 14 primary results; independence self-declared). Class E, independent scientific replication: open; the auditor counts 0, [and what would count](SCAN15/independence/REQUIREMENTS.md). AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL.
