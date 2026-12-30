# M1-04 Mini-Redesign One-Pager

- **Purpose:** Propose one small, testable intervention to learn from, without claiming a root cause or prescribing technology.
- **Audience:** Client sponsor (once confirmed), FDE team, instructor.
- **Decision supported:** Whether to run a bounded diagnostic step in Module 2 before any larger design.
- **Status:** DRAFT v0.2 (2026-12-30; see `06_change_log.md`). Everything here is a RECOMMENDATION or HYPOTHESIS.
- **Owner:** FDE team. Client sponsor/owner: UNKNOWN (G-02, G-04).
- **Evidence references:** E-01..E-05; H-01..H-05; loop R3 in `03_causal_loop_diagram.md`.

## Problem in one line
Production targets are being missed (PF E-01) and leaders cannot clearly see which factors drive output and reliability (PF E-04). Downtime reason codes are used inconsistently across shifts (PF E-05).

## Intervention (RECOMMENDATION)
**Run a downtime definition and coding validation, then produce a first attribution view of missed runs.**
1. Agree a short working definition of a run, a delay, an interruption and planned vs unplanned stop with production, maintenance and planning.
2. Review the existing reason-code list and sample coded stops across shifts against an independent account (for example operator or maintenance recall, work orders, schedule) to measure how consistently the same stop is coded.
3. Using only validated definitions, build a first view of runs that met plan vs did not, splitting delay, interruption and other loss.

Not part of this intervention: training, shift or operator comparison, a predictive model or any tooling purchase (all depend on step 2 results).

## Mechanism (HYPOTHESIS)
If definitions are shared and coding consistency is measured, then downtime can be attributed more reliably (H-03), which allows leaders to see which loss types matter (H-01, H-02, H-05) and to target fixes (loop B1) rather than act on unreliable records (loop R3).

## Testability
| Question | Confirming result | Refuting result |
|---|---|---|
| Are same stops coded differently by shift? | Material disagreement in the re-coding sample | Agreement; E-05 is smaller than stated or coded fields are not the issue |
| Does unplanned stop time line up with missed runs? | Missed runs show more unplanned stop time | No association; look to delays, planning, quality, supply |
| Does the attribution view change leaders' next action? | Sponsor names a decision it would alter | No decision changes, so value is doubtful |

Thresholds for "material" are UNKNOWN and set with the sponsor. No numeric target is proposed.

## Risks
| Risk | Mitigation (RECOMMENDATION) |
|---|---|
| Coding review is seen as auditing operators | Frame as definition quality, not individual performance; no operator-level reporting until purpose and access are agreed |
| Personal or sensitive data in sampled records (operator or shift identifiers) | Use masked or synthetic data; flag purpose, consent, access, residency and retention for human review before any sampling (G-10, all UNKNOWN) |
| Records are too sparse or absent to sample | Record as a finding; use structured interviews and observation in Module 2 |
| Anchoring on downtime and missing planning or supply causes | Keep H-02 and boundary-edge items open |
| Definitions agreed on paper but not used | Check practice on the floor, not only the documented code list |

## Validation plan
| Step | Output | Owner | Evidence label to apply |
|---|---|---|---|
| Confirm sponsor, scope, target definition (G-01..G-04) | Updated canvas | FDE team | PROVIDED-FACT once stated |
| Obtain code list and definitions, if any | Evidence register entry | UNKNOWN (client data owner) | OBSERVED-EVIDENCE |
| Sample re-coding exercise on masked records | Consistency result | FDE team with client SMEs | OBSERVED-EVIDENCE / DERIVED (formula stated) |
| Per-run plan vs actual with loss split | First attribution view | FDE team | DERIVED |

## Open questions
Who is the sponsor and what decision follows? What is "target" and what is the gap? Is a code list documented? Which shifts and lines are in scope? What may be shared and under what access terms?

## Next action
Approve or amend this intervention at the Module 1 gate, then carry it into the Module 2 Discovery Plan. Owner: FDE team.
