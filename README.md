# CAIN-42: evidence prepared for Scan 15
**Prepared by CAIN for an outside auditor. This is not an audit result, and nobody outside has checked it yet.** The latest audit is Scan 14, 28 December 2026: QUALIFIED.

| Item | State |
|---|---|
| D-01: KSR-87: verifier 11 of 12, seed 9502 unsealed, 5 of 16 seeds present | **PARTIALLY REMEDIATED** |
| D-04: outdated 'certified by Grokbot' texts | **CLOSED** |
| D-05: independence of replication is self-declared | **OPEN** |
| D-07: Scan 14 attestation not checked by CAIN | **UNVERIFIED** |
| S15-01: found by CAIN: the verifiers inside all seven KSR records accept altered files when the hash list is rewritten | **CLOSED** |
| PHASE-3: reproduce the four open studies | **INCOMPLETE** |
| PHASE-4: open-core and attack tests | **PARTIALLY REMEDIATED** |

**Not finished yet:** the full re-runs of the four open studies are still running, and 8 of 16 KSR-87 seeds have been run again so far. Their results will be added here, whatever they are.

Details: [defects](SCAN15/claim-registry/DEFECTS.md) · [claims](SCAN15/claim-registry/CLAIMS.md) · [KSR-87 report](SCAN15/ksr87/KSR87_FORENSIC_REPORT.md) · [exact commits](SCAN15/baseline/SOURCE_COMMITS.json)

    sha256sum -c SCAN15/manifests/SHA256SUMS

The KSR-87 record itself is in [cain42-rsi-portal](https://github.com/cainstudio/cain42-rsi-portal/tree/main/record); run the KSR-87 commands there. In logs and scripts, folder names of our machine are replaced by `WORK/` and `HOME/`; set them before you run a script. No engine code is in this repository.

**Signed verifications: 3** (Amanda, paid review; Darla Brown, signed engine run; Grokbot, commissioned AI audit). Independent external replications: 0, [and what would count](SCAN15/independence/REQUIREMENTS.md). AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL.
