# INT-05 Capstone Validation Review

- **Purpose:** Validate the capstone pack for evidence quality, accuracy against the six approved modules, completeness and traceability before the capstone gate.
- **Audience:** FDE team, instructor.
- **Status:** DRAFT v0.1 (2026-12-30). Review of commit `9c62495`. No capstone or module artifact was changed by this review ("do not silently repair"); fixes await team approval.
- **Owner:** FDE team (review run by Claude Code). Client owners: UNKNOWN.
- **Method:** Read of the four documents, README and three consolidated registers plus the matrix. Scripted checks: secrets/PII/URLs/emails, figures with units, ID resolution against all modules, count claims (decisions, evidence, open items, ratings, questions, tags), accepted-gap claims against each gate row in the decision logs, matrix coverage of components, metrics, contracts, tasks and blockers, coverage of the 62 gaps by the client questions, and a claim-by-claim read of the executive readout against the evidence labels.
- **Evidence:** All findings are DERIVED from the committed files.
- **Assumptions:** The module reviews were accurate for their own scope.
- **Unknowns:** As in the registers.
- **Next action:** Team decision on fixes, then "Apply the fixes as v0.2 with a change log".

## Verdict
**No BLOCKER. Conditional pass for the capstone gate on the "integrated and traceable" limb only.** Counts, accepted gaps per gate, tags and IDs are accurate. The readout, which is the most quotable artifact, goes beyond the evidence in three places, so it should be corrected before anyone outside the team reads it.

## Checks that passed
| Check | Result |
|---|---|
| Secrets, PII, URLs, emails, figures with units | None. |
| Count claims | 44 decisions (37 confirmed, 6 gate approvals, 1 proposed), 18 evidence entries (10 PROVIDED-FACT, 6 OBSERVED-EVIDENCE, 1 UNKNOWN, 1 HYPOTHESIS), 141 open items (79 UNKNOWN, 44 HYPOTHESIS, 18 ASSUMPTION), 19 questions, 6 tags: all match the source files. |
| Accepted gaps per gate | README table matches each gate row (M1 H-R1, H-R2; M2 H-R3, H-R4; M3 H-R6; M4 H-R7; M5 H-R8; M6 H-R9). |
| ID resolution | Every module ID cited in the pack resolves. No collisions among 141 consolidated items. |
| Registers | Consolidated evidence, assumptions and decisions are complete unions; E-07 status refreshed and disclosed. |
| Matrix | All eight decisions, all contracts DC-01..DC-08, all tasks AT-01..AT-06 present; source owners shown as UNKNOWN, not invented. |
| Value discipline | No benefit, cost, payback or ROI stated anywhere; the readout says so. |
| Privacy | No personal data; operator identity and shift comparison treated as excluded or gated. |
| Honesty about method | The review states that its checks are scripted scans, not a full re-read. |

## Findings
| ID | Severity | Finding | File | Remediation |
|---|---|---|---|---|
| H-R10 | HIGH | **The executive readout turns unknowns into assertions.** (1) "The first problem is measurement, not prediction" is presented under "What we can say"; the brief supports only inconsistent coding (E-05); that measurement is the first problem is a HYPOTHESIS. (2) "No history we can rely on" asserts that history is unreliable; history existence and quality are UNKNOWN (G-27, G-50). (3) "We do not recommend comparing operators or shifts" (readout and phased plan) is stated as permanent, but shift comparison is only blocked until definitions are agreed and consistency shown (K-02); operator comparison is excluded by design. | `02_executive_readout.md`, `04_phased_recommendation.md` | Move (1) to "What we believe, and why" labelled as a hypothesis; rewrite (2) as "we have not seen any history, so its quality is unknown"; rewrite (3) as "shift comparison only after definitions are agreed and coding consistency is shown; operator-level comparison is not proposed". |
| H-R1..H-R4, H-R6..H-R9 | HIGH (carried; accepted at gates) | Sponsor, target, scope, owner unknown; thin evidence; no workflow evidence; no baselines; feasibility, contracts and analytics unvalidated. | n/a | Carried as accepted gaps. |
| M-01 | MEDIUM | **The matrix understates the architecture.** Components shown are the source records and LC-06, LC-09 only. LC-07 (ingestion), LC-08 (curated store), LC-11 (views), LC-12 (access and audit), LC-13 (monitoring) and LC-14 (deferred) appear in no row. CB-8 (retention and residency) is also absent. | `traceability_matrix.csv` | Add the pipeline components to every row that uses a contract; add CB-8 as a pack-wide blocker for any stored data; note LC-14 as deferred. |
| M-02 | MEDIUM | **Tasks listed without their verdict.** Rows list AT-05 (not justified) and AT-06 (not considered) alongside real candidates, which reads as support. | `traceability_matrix.csv` | Append the verdict to each task (for example "AT-05 not justified"), or list only AT-01..AT-04 and put AT-05 and AT-06 in a separate column. |
| M-03 | MEDIUM | **Internal contradiction on DEC-08.** The review says DEC-08 "reaches offline private inputs only" and has no component; the matrix shows DEC-08 linked to DC-01 (through MET-20 and MET-21) and to LC-01 and LC-02. | `01_cross_module_review.md`, `traceability_matrix.csv` | State that DEC-08 reaches DC-01 through MET-20 and MET-21 and the offline inputs through MET-17..MET-19, or remove DC-01 from the row. |
| M-04 | MEDIUM | **The client questions cover 43 of the 62 gaps.** Uncovered: G-04, G-06, G-07, G-08, G-11, G-12, G-14, G-15, G-16, G-17, G-20, G-27, G-29, G-40, G-49, G-54, G-55, G-56, G-57. Some are workshop topics already in the Module 2 interview guides; some are derived from Phase 1 data (G-56, G-57); some are real client questions (G-04 process owners, G-08 regulatory limits, G-12 definition of a run, G-20 quality records, G-27 history, G-40 volumes). There is also no question on who approves ADR-001 and the architecture. | `03_client_asks.md` | Add a coverage table: each gap marked "asked (Q-n)", "interview guide (reference)", "answered by Phase 1 data" or "later". Add questions for G-04, G-08, G-12, G-20, G-27, G-40 and for the architecture approver. |
| M-05 | MEDIUM | **The accepted-gap ledger is incomplete and reuses review-local IDs.** "L-" numbers restart in every review (L-03 means unrendered Mermaid in Modules 1, 2 and 6 but "one material flow" in Module 5). L-04 / L-06 in the ledger do not match all modules. Omitted: Module 5 L-03 (one material flow) and the closure of Module 4 L-05 (data classification, closed by Module 5 v0.2). | `01_cross_module_review.md` (section 7) | Give each ledger entry a stable pack ID (for example AG-01..), name the source review, and list each as open or closed with evidence. |
| M-06 | MEDIUM | **"BLOCKER" is used in a new way.** X-B1 is a BLOCKER "for any build, model or investment decision", while every module review says "No BLOCKER". The scale is not defined. | `01_`, `README.md` | Define two terms: gate blocker (stops a module gate) and decision blocker (stops a client decision), and use them consistently. |
| L-01 | LOW | **Boilerplate matrix columns.** Baseline, evaluation and monitoring, control and approval are identical in every row; the "sources_kind" column holds SRC and LC identifiers, not kinds. | `traceability_matrix.csv` | Fill baseline and evaluation per decision from the Module 3 and Module 6 files; rename the column "source_ids" or fill it with kinds. |
| L-02 | LOW | **Vague reference.** The phased plan cites "A-01..A-04 family". | `04_phased_recommendation.md` | Cite the specific assumptions (for example A-01, A-02, A-05). |
| L-03 | LOW | **Folder location deviates from `CLAUDE.md`.** The capstone is in `artifacts/capstone_integration/`, not a `module_N` folder. It is documented in the README. | README | Confirm with the team; move if required. |
| L-04 | LOW | **Mermaid not rendered** (14 diagrams across Modules 1 to 6) and registers lack a closure column. | M1 to M6 | Preview before delivery; add "closed by" when answers arrive. |

## Traceability
Complete for the decision, contract, task and blocker links, except M-01 (components), M-03 (DEC-08) and the boilerplate in L-01. Source and owner links remain UNKNOWN by design.

## Critical blockers
None for the capstone gate. Decision blocker (stops any client investment decision): X-B1, unchanged.

## Next actions
1. Team decides which findings to accept or fix (recommend fixing H-R10 and M-01 to M-06, plus L-01 and L-02).
2. Apply as v0.2 with a change log (`06_change_log.md`); keep v0.1 in Git history. Module files are not changed.
3. Record the capstone gate decision with accepted gaps.
