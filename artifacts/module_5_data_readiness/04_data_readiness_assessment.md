# M5-04 Data Readiness Assessment

- **Purpose:** Rate each data contract's readiness, show the blockers that stop each metric, and define what evidence would change a rating.
- **Audience:** FDE team, instructor, client sponsor and data owners.
- **Decision supported:** Whether any feed can be built or any metric computed now, and what must be obtained first.
- **Status:** DRAFT v0.2 (2026-12-30; fixes from `05_validation_review.md`, see `06_change_log.md`). **Result: 0 READY, 0 PARTIALLY READY, 4 NOT READY, 4 UNKNOWN.** No source has been seen, so UNKNOWN is the honest default.
- **Owner:** FDE team. Rating approvers: UNKNOWN (G-38).
- **Evidence:** E-05 (PROVIDED-FACT) and Module 3 definition status (DERIVED: all MET definitions PROPOSED) support the only NOT READY ratings that rest on evidence. Absence of approvals for G-10 and G-47 is OBSERVED-EVIDENCE (E-14, E-16).
- **Assumptions:** A-13, A-14, A-15.
- **Unknowns:** Every UNKNOWN cell below; G-41..G-50.
- **Next action:** Obtain DR-1..DR-10 (masked), re-rate with evidence, record the date and rater in this file's change log. Owner: FDE team.

## Rating rules (RECOMMENDATION)
| Rating | Meaning | Evidence needed |
|---|---|---|
| READY | Source confirmed, owner named, access agreed, quality measured within contract rules, definitions agreed, sensitivity approved | A measured sample plus owner and privacy sign-off |
| PARTIALLY READY | Usable for a named subset of metrics with stated limits | As READY, for the subset |
| NOT READY | A critical dimension is known to fail | Evidence of the failure |
| UNKNOWN | Not enough evidence to rate | None; the default |

1. **Dimensions rated:** existence, owner, access, freshness, quality, semantics (definitions and codes), sensitivity and approval, residency and retention, keys and lineage.
2. **Critical dimensions:** existence, access, quality, semantics, sensitivity and approval, keys and lineage.
3. **No averaging.** Overall rating is the weakest critical dimension: any NOT READY gives NOT READY; otherwise any UNKNOWN gives UNKNOWN. A strong dimension never offsets a weak one.
4. A metric is computable only if every contract it needs is at least PARTIALLY READY for it.
5. Batch is the default. Freshness is not rated until decision latency is known (G-36).
6. **Pending critical approval counts as NOT READY (basis stated).** An approval not yet sought or not yet given is a pending critical dimension, not a failed check. Such ratings are marked "(pending)" and move as soon as the approval is recorded.

## Readiness matrix
NR = NOT READY, U = UNKNOWN. Evidence for each NR is stated under the table.

| Contract | Source | Exist | Owner | Access | Fresh | Quality | Semantics | Sensitivity and approval | Residency, retention | Keys, lineage | **Overall** |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DC-01 Run | SRC-01, SRC-02 | U | U | U | U | U | U | U | U | U | **UNKNOWN** |
| DC-02 Stop event | SRC-01 | U | U | U | U | U | **NR** (1) | U | U | U | **NOT READY** |
| DC-03 Maintenance | SRC-03 | U | U | U | U | U | U | U | U | U | **UNKNOWN** |
| DC-04 Quality (optional) | SRC-04 | U (assumed) | U | U | U | U | U | U | U | U | **UNKNOWN** |
| DC-05 Reference and definitions | SRC-06 | U | U | U (code lists, calendar); n/a (definitions created in LC-06) | n/a | U | **NR** (2) | U | U | U | **NOT READY** |
| DC-06 Coding sample | SRC-07 | not yet created | U | n/a | n/a | n/a | U | **NR (pending)** (3) | U | U | **NOT READY** |
| DC-07 Existing reports (optional) | SRC-05 | U (assumed) | U | U | U | U | U | U | U | U | **UNKNOWN** |
| DC-08 Metric result (output) | LC-09 | not yet created | U | n/a | n/a | n/a | **NR** (4) | U | U | U | **NOT READY** |

1. **DC-02 semantics NOT READY.** Operators use inconsistent downtime reason codes across shifts (E-05, PROVIDED-FACT). The code meaning is not stable enough to compare stops until definitions and guidance are agreed and consistency is measured (MET-12).
2. **DC-05 semantics NOT READY.** All metric definitions are PROPOSED and none agreed (Module 3; definition approver UNKNOWN, G-28). Planned/unplanned, scheduled time and good output are open (G-44).
3. **DC-06 approval NOT READY (pending).** The approval has not been requested or given, so this is a pending critical dimension (rule 6), not a failed check. Sampling stop records for re-coding needs recorded purpose, access and privacy approval (G-10, G-18, G-47). None exists.
4. **DC-08 semantics NOT READY (dependency).** A metric result cannot cite an agreed definition version while DC-05 has none (QR-05-2, QR-08-1).

Result count: READY 0; PARTIALLY READY 0; NOT READY 4 (DC-02, DC-05, DC-06, DC-08); UNKNOWN 4 (DC-01, DC-03, DC-04, DC-07).

## Critical blockers (not averaged away)
| ID | Blocker | Blocks | Evidence | Needed to clear | Owner |
|---|---|---|---|---|---|
| CB-1 | No source system or system of record is confirmed (G-31) | Every contract | OBSERVED-EVIDENCE E-14 | Source walkthrough with the data owners | UNKNOWN |
| CB-2 | No data owner named for any source (G-38) | Every contract | OBSERVED-EVIDENCE E-14 | Owner per source recorded in `01_` | Sponsor (UNKNOWN) |
| CB-3 | Reason-code semantics inconsistent (E-05); list and versions unknown (G-43) | MET-04, 05, 12, 13 | PROVIDED-FACT E-05 | Code list and definitions (DR-2); MET-12 pilot | Process owner (UNKNOWN) |
| CB-4 | No agreed definitions for planned/unplanned, scheduled time, good output (G-28, G-44) | MET-01, 04, 05, 11, 20 | DERIVED from M3 | Agreed and versioned definitions in DC-05 | Definition approver (UNKNOWN) |
| CB-5 | Read-only, one-way extraction not confirmed permitted (G-33) | Every feed | UNKNOWN | IT/OT security confirmation | IT/OT owner (UNKNOWN) |
| CB-6 | Timestamp provenance and reliability unknown (G-13, G-42) | MET-04..07 | UNKNOWN (AH-04) | Compare sample with an independent record | Source owner (UNKNOWN) |
| CB-7 | Purpose, consent and approval route for any shift- or role-level data not set (G-10, G-47); no minimum group size set for grouped shift or role results (G-51) | DC-06, any shift analysis | OBSERVED-EVIDENCE: no approval exists | Recorded approval from privacy, labour and legal roles | Privacy owner (UNKNOWN) |
| CB-8 | Retention, residency and hosting rules unknown (G-35, G-48) | Any stored data | UNKNOWN | Policy confirmation before any store exists | Security/legal (UNKNOWN) |

## Metrics versus readiness
| Metric group | Needs | Computable now? | Blocked by |
|---|---|---|---|
| MET-01 to 03, 09, 11 (plan versus actual, speed) | DC-01, DC-05 | No | CB-1, 2, 4, 5 |
| MET-04, 05 (stop share, frequency) | DC-01, DC-02, DC-05 | No | CB-1 to 6 |
| MET-06 to 08 (response, repair, mix) | DC-02, DC-03, DC-05 | No | CB-1 to 6; G-45 link |
| MET-10 (first-pass yield) | DC-04, DC-01 | No | CB-1, 2; source is an assumption (A-11) |
| MET-12, 13 (coding consistency) | DC-02, DC-06, DC-05 | No | CB-3, CB-7 |
| MET-14, 15 (report agreement) | DC-07 | No | Source is an assumption (A-12) |
| MET-16 to 19 | offline inputs | No | MET-16 undefined (G-30); others offline and private |
| MET-20, 21 | DC-01, DC-05 | No | CB-4 |

## Decision latency and batch
No decision's latency is evidenced (G-36), so no feed is rated for streaming. Hypothesis AH-03 (batch is enough for all eight decisions) stands until latency evidence exists. A faster feed needs: decision, cost of delay, and an owner's confirmation that the source can supply it without disturbing operations.

## Smallest sequence to change the ratings (RECOMMENDATION)
1. Name owners and confirm access route (CB-1, 2, 5).
2. Get the reason-code list and definitions (DR-2, DR-8); draft agreed definitions in DC-05 (CB-4).
3. Obtain a small masked extract of runs, stops and maintenance (DR-1, DR-3, DR-4) with no operator identity, under recorded approval (CB-7).
4. Measure against the quality rules in `03_`: key uniqueness, time order, link rates, share of other/uncoded stops, timestamp comparison (CB-6).
5. Re-rate each contract and record the evidence. Only then discuss PARTIALLY READY.

## Gaps
Everything except the four ratings above is UNKNOWN. These ratings are a plan for evidence, not a finding about client data.
