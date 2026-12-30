# M1-05 Module 1 Validation Review

- **Purpose:** Validate Module 1 drafts for evidence quality, completeness and traceability before the exit gate.
- **Audience:** FDE team, instructor.
- **Status:** DRAFT v0.1 (2026-12-30). Review of commit `635d334`. No artifact has been changed by this review ("do not silently repair"). Fixes await team approval.
- **Owner:** FDE team (review run by Claude Code). Client owner: UNKNOWN.
- **Method:** Manual read of all seven M1 files against `CLAUDE.md` rules, plus scripted checks: PII/secret/URL scan, numeric-figure scan, label-vocabulary count, ID cross-reference.

## Verdict
**No BLOCKER. Conditional pass for the Module 1 gate**, subject to the HIGH items being accepted as explicit gaps or resolved with the sponsor. Causal links remain hypotheses; no root cause, system, owner, timing or figure is asserted.

## Checks that passed
| Check | Result |
|---|---|
| Invented figures, timings, quotes | None. Scan for %, hours, minutes, units, currency found no matches. No quotes. |
| Derived values | None present, so no formula/source required. |
| Privacy | No emails, URLs, IDs, credentials or PII. Operator/shift data sensitivity is flagged (G-10, one-pager risks). |
| Systems and owners | MES/SCADA/ERP/CMMS appear only as leads. All owners are UNKNOWN. |
| Root-cause claims | None. E-05 is not stated as a cause. |
| ID integrity | Every A-, C-, E-, G-, H- ID referenced in the docs is defined. Canvas hypotheses H-01..H-05 and assumptions A-01..A-04 match `assumptions_unknowns.csv`. |
| Loop polarity | R1, R2, R3 reinforce and B1's two links balance, by negative-link count (see M-02 on B1). |
| CSVs | Both parse with constant column counts (8 and 19 data rows). |
| Required artifacts | Canvas, boundary map, causal loop, one-pager are all present. |

## Findings
| ID | Severity | Finding | File | Remediation |
|---|---|---|---|---|
| H-R1 | HIGH | **Primary user, decision and outcome metric are role-level only.** Sponsor (G-02), target definition (G-01), scope (G-03) and process owner (G-04) are UNKNOWN. The gate wording is "problem, users, outcomes and boundary explicit". They are explicit as gaps, but the boundary is a recommendation on unconfirmed scope. | `01_problem_framing_canvas.md` §3-5; `02_system_boundary_map.md` | Obtain G-01..G-04 from the client, or have the instructor accept them as explicit gaps. Do not start Module 3 metrics until G-01 is answered. |
| H-R2 | HIGH | **Evidence base is one paragraph.** `domain_context.md` is empty (E-08), so every stakeholder role and boundary item rests on the brief plus general reasoning. | `evidence_register.csv` E-08 | Request sponsor context and any existing report or code list. Add as OBSERVED-EVIDENCE. |
| M-01 | MEDIUM | **Solid arrows on the boundary map imply validated flows.** Flows such as targets→runs, runs→operators, maintenance→runs and runs→leaders are not in the brief. The text admits they are unvalidated, but the diagram styles them as solid. Node X4 ("Financial planning and capital decisions") is not in the brief and is not marked UNKNOWN. | `02_system_boundary_map.md` | Draw all edges dashed (HYPOTHESIS) or add a legend entry. Mark X4 UNKNOWN or remove it. |
| M-02 | MEDIUM | **B1 is not a separate closed loop.** Its path (Clarity → Targeted fixes → Stops) does not return to Clarity without passing through the R3 chain. It is the balancing leg of R3. My summary count of "4 loops" is therefore overstated. | `03_causal_loop_diagram.md` loop table | Re-describe as "balancing leg of R3", or add an explicit link that closes B1. Correct the hand-off summary. |
| M-03 | MEDIUM | **Role responsibilities stated without labels.** The stakeholder table says planning "sets schedules and targets", maintenance "responds to and prevents interruptions" and operators "run the lines". The brief gives existence only (E-02). Who sets targets is open (G-01). | `01_problem_framing_canvas.md` §3 | Relabel as HYPOTHESIS or ASSUMPTION, or remove until Module 2 validates. |
| M-04 | MEDIUM | **Label vocabulary drifts from the eight approved labels.** The gap analysis uses "Discovery leads only — NOT facts" and "Not prescribed; Module 6 only". The register labels E-06 as UNKNOWN (reasonable) and E-07 as RECOMMENDATION. E-07 is a facilitator suggestion, not our recommendation. | `00_input_gap_analysis.md` §1; `evidence_register.csv` E-06, E-07 | Align both files. Use UNKNOWN for E-06. For E-07 use HYPOTHESIS ("downtime prediction may be viable") with its source noted, or keep RECOMMENDATION with a note that it is a facilitator direction. Pick one and record the decision. |
| L-01 | LOW | **C-05 wording is wrong.** It says the template and input differ in "title and ordering". The sentences are identical and in the same order; only the heading/title format differs. | `00_input_gap_analysis.md` C-05 | Replace "title and ordering" with "heading/title format". |
| L-02 | LOW | **Link H-C2 is missing from the link register.** The register covers C1 and C3 to C14. | `03_causal_loop_diagram.md` | Add H-C2 (output shortfall widens the target gap; confirming/refuting evidence). |
| L-03 | LOW | **Mermaid not rendered.** Syntax was reviewed by eye only. | `02_system_boundary_map.md`, `03_causal_loop_diagram.md` | Preview both in a Mermaid viewer before the gate. |
| L-04 | LOW | **Registers are incomplete for the capstone.** No decision log or change log yet. The artifact README is unchanged. Contradictions C-01..C-05 are not in a register. The register has no approval field. | `artifacts/module_1_frame/` | Start `decision_log.csv` and a change log from templates once edits begin. Record gate approval there. Optionally add C-items to `assumptions_unknowns.csv`. |
| L-05 | LOW | **Residency/retention not named for M1.** The one-pager flags purpose, access and retention but not residency or consent. | `04_mini_redesign_one_pager.md` risks | Add residency and consent to the data-handling risk line before sampling in Module 2. |

## Traceability (Module 1 scope)
symptom (E-01, E-03) → hypotheses (H-01..H-05) → loops (R1..R3, B1) → mini-redesign test questions. Links to KPI, data element, source, contract and analytical task are intentionally empty until Modules 3 to 6. `templates/traceability_matrix.csv` has not been started and no orphan artifacts exist.

## Critical blockers
None for Module 1. Carry-forward blockers for later modules: target definition (G-01) blocks Module 3; code-list and event access (G-07, G-10) block Module 5.

## Next actions
1. Team decides which findings to fix. Claude Code applies approved fixes as a new version with a change log.
2. Client questions to send: G-01, G-02, G-03, G-04, G-07, G-10 (priority order).
3. Gate approval by instructor or team, then Module 2.
