# INT-06 Capstone Change Log (v0.1 to v0.2)

- **Purpose:** Record every change made in response to `05_validation_review.md`, so v0.1 (commit `9c62495`) stays reconstructible in Git history.
- **Audience:** FDE team, instructor.
- **Status:** DRAFT v0.2 (2026-12-30). Capstone gate approved with accepted gaps (D-CAP-05, 2026-12-30).
- **Owner:** FDE team.
- **Evidence:** DERIVED from the review findings; no new client evidence. No Module 1 to 6 file was changed.
- **Assumptions:** None added.
- **Unknowns:** None added.
- **Next action:** Team decides the capstone gate.

| Finding | Action | Files |
|---|---|---|
| H-R10 readout overstates | Split "What we can say" into "What the evidence shows" (E-05 and the brief) and "What we believe, and why" (hypotheses). The history statement now says we have not seen any, so existence and quality are unknown. Shift comparison is conditional on K-02; operator comparison is not proposed. Same correction in the phased plan. | `02_`, `04_` |
| M-01 matrix components | Added LC-07, LC-08, LC-11, LC-12, LC-13 to every row, LC-14 (deferred) to AT-03 and AT-04 rows, and CB-8 to every row with a contract. | `traceability_matrix.csv` |
| M-02 task verdicts | Each task now carries its verdict, for example "AT-05 code suggestion (not justified)". | `traceability_matrix.csv` |
| M-03 DEC-08 | Review and matrix now agree: DEC-08 reaches DC-01 through MET-20 and MET-21, offline inputs through MET-17 to MET-19. | `01_` |
| M-04 questions | Added Q20 to Q25 (process owners; regulatory and labour limits; definition of a run; quality records; history and volumes; approver of ADR-001 and ADR-002). Added a coverage table: every gap G-01 to G-62 is asked, covered by an interview guide, answered by Phase 1 data, or deferred. Count is now 25. | `03_`, `02_`, `README.md` |
| M-05 ledger | Stable IDs AG-01 to AG-14, source reviews named, status open or closed, added the omitted Module 5 gap and the closed classification gap and ADR-001. Same ledger as CSV. | `01_`, `accepted_gaps_ledger.csv` |
| M-06 severity terms | Defined gate blocker and decision blocker; X-B1 renamed DECISION BLOCKER. | `01_` |
| L-01 boilerplate | Baseline, evaluation and monitoring, control and approval are now per decision; `sources_kind` split into `source_ids` and `source_kinds`. | `traceability_matrix.csv` |
| L-02 vague reference | Replaced "A-01..A-04 family" with the open gaps G-01, G-02 and G-38. | `04_` |
| L-03 folder location | Unchanged; documented in the README for team confirmation. | none |
| L-04 Mermaid, closure column | Not changed; Mermaid is tracked as AG-10. | none |
| Carried H-R items | Not changed; accepted gaps (AG-01 to AG-09). | none |

Status lines updated to v0.2 in changed files. `05_validation_review.md` is left as the v0.1 record.

## v0.3 note (2026-12-30): Mermaid rendered, AG-10 closed
After approval (tag `capstone-v0.2-approved`), all 14 Mermaid diagrams in Modules 1 to 6 were parsed and rendered (Mermaid 10.9.3, headless Chrome). All parsed without error. Copies are in `rendered_diagrams/` with a README. Changes: `accepted_gaps_ledger.csv` AG-10 set to Closed with evidence, `01_cross_module_review.md` AG-10 row and finding X-M5 updated, decision D-CAP-06 added. Module files were not changed. Residual: the M4 context diagram has a minor label placement flaw (see the rendered README); rendering in the team's own viewer is untested.

## v0.3 note 2 (2026-12-30): stale wording fixed
The action text of finding X-M5 in `01_cross_module_review.md` still said "no renderer is installed here" after the diagrams were rendered. Replaced with the outcome and the residual risk. No other content changed.
