# CAIN-42 Replication / Verification Reconciliation (local evidence-backed)

Date: 2026-12-30 (reconciled from local workspace records)
Scope: local evidence inspection only. No new experiments run. No production redeploy performed.

## 1) Governing rule
- Do not assert a stale zero replication count without checking the canonical record.
- Missing evidence = **unverified / unresolved**, not "never happened".
- Do not collapse categories (repeated execution, reproducibility verification, independent researcher replication, independent external replication, independent scientific replication, signed review).

## 2) Canonical local source inspected
- `/root/cain42_audit_prep/census/cain42-agi-rsi-evidence-2026-12-14/INDEPENDENT_REPLICATION.md` (primary local replication-status record found)
- `/root/rsix-cycleB-audit/RSIX_COMPLETE_EVIDENCE.md` (contains stale "INDEPENDENT EXTERNAL REPLICATIONS: 0" banner; conflicts with the record above)
- `/root/cm060r15/raw/darla_files.tsv` (file listing; not an execution log)
- `/root/AGENTS.md` and `/root/.config/opencode/AGENTS.md` (governing instructions; corrected 2026-12-30 to be evidence-backed)

## 3) Evidence-backed classification (from INDEPENDENT_REPLICATION.md)
| Category | Verified count (from local record) | Evidence / notes |
|---|---:|---|
| Repeated internal executions / reproducibility runs | MANY (not fully enumerated here) | Evidence bundles contain repeated runs; not counted as independent scientific replications. |
| External live frozen-engine reproduction (Class D, KSR-81R) | 1 signed + 1 unsigned reported | **Darla Brown** (2026-12-15, self-declared independent/unaffiliated): Ed25519 attestation verifies 11/11 (`dIj50sldHD+gXRtz8M6NHG3/z/Fo2ZamemELJPeYX7c=`), `REPRODUCED` (14/14 primary, 2/2 structural, 0 determinism mismatches over 40 seeds, 6 disclosed secondary null-control deviations, Android/Termux aarch64, Python 3.14.10, 775.1s). Zenodo 10.5281/zenodo.25246277 hosts attestation+digest; bundle/raw seeds/logs/patch pending upload (archival gap). **Unsigned reported re-run** (2026-12-11, unidentified reviewer, Android/Termux, 40/40 seeds, 14/14 primary, 2/2 structural, 15/15 deterministic arms bit-identical) — not counted as verified independent. |
| Scoped offline external review (Class A/B/C) | 1 | **Amanda** (`1amanda-ctrl`, 2026-12-07, Ed25519, 47 deterministic offline checks; independence unverified; no live engine execution). Signed review/verification artifact; not an experimental replication. |
| Independent researcher replications | PARTIALLY RECONCILED / unresolved | Darla Brown is self-declared independent/unaffiliated and performed a live frozen-engine reproduction; classification depends on independence criteria. Not claimed here as Class E scientific replication. |
| Independent external replications | PARTIALLY RECONCILED / unresolved | Same as above; evidence supports external reproduction claim with disclosed limits; not fully audited into this category here. |
| Independent scientific replication (Class E) | OPEN / not established | Per local record: "no unaffiliated re-implementation generating new evidence on fresh holdout seeds; two-lab Gate G5/G remains unpassed." |
| Signed independent reviews/attestations | 2+ documented (Amanda review, Darla attestation) + Grokbot audits | Categories differ; do not conflate with Class E replication. |

## 4) Amanda / Darla Brown reconciliation
- **Amanda (1amanda-ctrl, 2026-12-07):** scoped offline external review. Evidence: Ed25519-signed review, 47 deterministic offline checks. Limits: independence unverified; no live engine execution. Correct classification: signed scoped offline review/verification (not experimental replication, not Class E).
- **Darla Brown (2026-12-15):** external live frozen-engine reproduction of KSR-81R. Evidence: Ed25519 attestation verifies 11/11; primary/structural/determinism results recorded; Zenodo record referenced. Limits: self-declared independence; frozen-engine KSR-81R only; archival gap (bundle/raw seeds pending upload). Correct classification: signed external live frozen-engine reproduction (Class D) / verified reproduction attestation; not Class E independent scientific replication.

## 5) User-reported "20+ replications" / Scan 20
- **User-reported claim:** at least 20 replications; Scan 20 underway. Status: **UNVERIFIED in this reconciliation** (no canonical registry enumerating 20 distinct executions was found in local files inspected during this pass). Not dismissed; requires evidence-by-evidence inventory.
- **Scan 19/20 reports:** no local Scan 19/Scan 20 report files found in `/root` during this pass. Commit messages on GitHub main indicate "Scan 19 follow-up" commits exist (see section 6), which suggests Scan 19 occurred, but the Scan 19/20 report artifacts were not locally available for reconciliation.

## 6) GitHub commit verification (checked 2026-12-30)
The commits previously pushed by this agent are present in remote history; later follow-up commits were pushed on top:

| Repo | Agent-pushed commit (in history) | Current remote main (later) |
|---|---|---|
| cainstudio/cain42-governed-memory | 9d70b3d (S18-01 fix) | 5d87d42 "S18-01 follow-up: regression tests + README..." |
| cainstudio/cain42-quorum-audit | 61b96a4 (S18-01 fix) | 95c62a7 "S18-01 follow-up: regression tests + README..." |
| cainstudio/cain-42-huggingface-space | c9af19e (S18-02) / f4c7527 (S18-03) | 0848647 "Scan 19 follow-up: name latest audit, correct register, fix live-page texts" |
| cainstudio/cain-42-agi-rsi-portal | 737a372 (S18-04) | 9b2c730 "Scan 19 follow-up: name latest audit, correct register, fix live-page texts" |

## 7) Public deployment / blocker check (quick live check)
- `https://cainstudio.online/` front page: the Scan 18-flagged strings "world's largest publisher of RSI evidence", "Supreme RSI", and "8-Gen Compounding" were **not found** by a quick text check on 2026-12-30. This is a limited check (front page only; not a full Scan 19 audit of subpages/HF Space card/static index parity).
- HF Space / cainstudio.online full redeploy parity: **UNVERIFIED** (no HF credentials/deploy access in this environment; full Scan 19-style live audit not run).

## 8) Status conclusion (evidence-backed)
- The old blanket "INDEPENDENT EXTERNAL REPLICATIONS: 0" / stale "Signed verifications: 3" framing was oversimplified/conflicting with local evidence. Corrected to category-based status (above).
- **Class E independent scientific replication remains OPEN** per local canonical record.
- Darla Brown signed KSR-81R reproduction (Class D) and Amanda scoped offline review (A/B/C) are verified/documented in local records, with stated limits.
- When this was written, Scan 18 was the last signed verdict in the local record (QUALIFIED). For the latest audit, see the [audit list](https://github.com/cainstudio/cain-42-public-evidence#readme). Scan 19/20: user-reported / commit-evidenced follow-up exists, but no Scan 19/20 report artifact was locally reconciled in this pass.
