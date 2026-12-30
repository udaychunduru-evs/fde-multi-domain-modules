# M2-12 Module 2 Validation Review

- **Purpose:** Validate Module 2 drafts for evidence quality, completeness and traceability before the exit gate.
- **Audience:** FDE team, instructor.
- **Status:** DRAFT v0.1 (2026-12-30). Review of commit `c6cedaa`. No Module 2 artifact was changed by this review ("do not silently repair"); fixes await team approval.
- **Owner:** FDE team (review run by Claude Code). Client owner: UNKNOWN.
- **Method:** Read of all 12 content files and 3 registers against `CLAUDE.md` and the workbook Module 2 prompt, plus scripted checks: CONFIRMED/VALIDATED claims, quantities with units, ID resolution against registers, ID collisions, label review of constraint rows, question-wording scan, Mermaid inventory. No Mermaid CLI is installed, so diagrams were not rendered.

## Verdict
**No BLOCKER. Conditional pass for the Module 2 gate on the "gaps explicit" limb only.** The "validated" limb is not met: 0 of 9 journey steps, 0 of 10 dependencies and 0 of 7 suspected constraints have client evidence. The drafts are honest about this (every step is UNVALIDATED, every timing UNKNOWN). The team and instructor should accept that explicitly, or pause for discovery.

## Checks that passed
| Check | Result |
|---|---|
| Invented timings, volumes, rates, quotes | None. No quantity-with-unit found in the process artifacts. Every wait/processing time, queue, volume and rate cell is UNKNOWN. "3 to 5 sample runs" is a labelled RECOMMENDATION, not a client figure. |
| Over-claiming validation | No step, dependency or constraint is marked CONFIRMED or VALIDATED. The only matches for those words are instructions to update status later. |
| Workbook step columns | Journey map has actor, trigger, input, activity, output, system, hand-off, wait/processing time, failure mode and evidence reference for S-01..S-09. |
| Required artifacts | Discovery plan, stakeholder map, role-based interview guides, hardened problem statement, personas, journey, capability map, SIPOC, dependency map, value stream and constraint analysis are present. |
| Systems, owners, names | No system named as used; MES/SCADA/ERP/CMMS not asserted. Stakeholders by role only. Owners UNKNOWN. |
| Complication handling | K-02 and D-M2-03 enforce "validate coding before training or comparing performance". |
| Privacy | Operator/shift data sensitivity, consent, residency, retention flagged (G-10, K-04, SH-09). No PII, secrets, emails or URLs in any file. |
| ID resolution | Every PH-, PC- and G- ID used in the documents exists in a register (M1 for G-01..G-10, M2 for the rest). |
| Traceability | M1 hypotheses and loops (H-, R1..R3) → PH-/PC-/PQ-/VS- → journey steps → interview guides → data requests. |
| CSVs | All three parse with constant column counts. |

## Findings
| ID | Severity | Finding | File | Remediation |
|---|---|---|---|---|
| H-R3 | HIGH | **No workflow evidence; the module's own exit criteria (plan section 8, items 1 to 5) are unmet.** Sponsor, scope and target are still unanswered, no step is confirmed, no code-consistency test has run, and `domain_context.md` is still empty (E-10). Carry-over HIGH items H-R1 and H-R2 from Module 1 remain open. | `01_discovery_plan.md` §8; `00_input_gap_analysis.md` §1 | Either run Phases 0 to 2 and re-version, or have the instructor accept the gaps explicitly in the decision log (D-M2-02, D-M2-05). Do not present the journey, value stream or capability map as the current state. |
| H-R4 | HIGH (forward risk) | **Module 3 will be blocked on baselines.** The Module 3 gate needs credible baselines; today every baseline is UNKNOWN and no record has been seen. This is a forward blocker, not a Module 2 defect. | `10_current_state_value_stream.md`; M1 G-01 | Obtain R-1 (target and plan vs actual, masked) and R-3 (stop records) before baselines are claimed. Otherwise Module 3 must register baselines as UNKNOWN and value as hypothesis only. |
| M-01 | MEDIUM | **"Supersedes" conflicts with an approved artifact, and the statement overstates E-04.** The hardened statement says it "supersedes the informal problem in M1 canvas" although Module 1 is approved and must be preserved. It also says leaders "cannot see clearly" the drivers; E-04 says leaders "want a clearer view". | `04_hardened_problem_statement.md` header and statement | Say "refines; Module 1 canvas is unchanged". Reword to "leaders want a clearer view of the factors affecting output and reliability (E-04); the extent of the current visibility gap is UNKNOWN". |
| M-02 | MEDIUM | **ID overloads create ambiguity.** Data requests `R-1..R-7` vs causal loops `R1..R3`; capabilities `C1..C10` vs contradictions `C-01..C-08`; M1 decision IDs `D-01..D-05` vs dependency IDs (already renamed `DP-`). | `01_discovery_plan.md` §5; `07_capability_map.md` | Rename requests to `DR-n` and capabilities to `CAP-n`; update cross-references. |
| M-03 | MEDIUM | **Two interview questions lead the witness.** "Where do those views disagree?" presupposes disagreement (H-05). "Do you ever record later?" suggests a behaviour. | `03_interview_guides.md` Guide A Q3, Guide C Q3 | Reword: "How do the views you look at compare with each other, if at all?" and "When, in relation to the stop, do you record it?" |
| M-04 | MEDIUM | **No rule for where interview notes and observation records live.** The plan says roles not names and masked data, but not that raw notes stay outside the repository and only role-level summaries are committed. Retention of notes is unstated. | `01_discovery_plan.md` §6; `03_interview_guides.md` conduct rules | Add: raw notes held outside the repo under client-approved storage; only anonymised, role-level summaries committed; retention per client policy (UNKNOWN). |
| M-05 | MEDIUM | **Persona P-01 goal is labelled PF but inferred.** "Meet production targets" cites E-01, which only says targets are missed. | `05_personas.md` P-01 | Relabel as HYPOTHESIS (or RECOMMENDATION inferred from E-01). |
| M-06 | MEDIUM | **Scope inconsistency on supply.** The statement puts supply and demand out of scope, while SH-10, PC-06 and DP-01 investigate material availability. | `04_hardened_problem_statement.md` scope; `11_constraint_analysis.md` PC-06 | State: "out of scope as a workstream; examined only as a possible cause of late starts." |
| M-07 | MEDIUM | **Hand-off summary error (not a file error).** I reported "6 confirmed engagement constraints". The file shows K-01 to K-03 as PROVIDED-FACT, K-04 as RECOMMENDATION and K-05 and K-06 as UNKNOWN. | `11_constraint_analysis.md` §A | Correction recorded here. No file change needed. |
| L-01 | LOW | **Label source for K-03 and K-04.** They come from `CLAUDE.md` (project rules), not the scenario or a stakeholder. K-04 is a rule, not a recommendation. | `11_constraint_analysis.md` K-03, K-04 | Label both PROVIDED-FACT with source "project instruction (CLAUDE.md)". |
| L-02 | LOW | **VS-1..5 and PQ-1..5 are not in the assumptions register.** | `assumptions_unknowns.csv` | Add them as HYPOTHESIS rows with confirming evidence. |
| L-03 | LOW | **Mermaid not rendered** (5 diagrams). The value-stream node labels contain `|` inside quoted text. | `02_`, `06_`, `07_`, `09_`, `10_` | Preview in a Mermaid viewer; replace `|` with `/` in node text if it fails. |
| L-04 | LOW | **Two copies of E-01..E-08.** The Module 2 register duplicates Module 1's rows and could drift. E-07's "see D-01" refers to the Module 1 decision log. | `evidence_register.csv` | Name Module 1's file as source of truth until changed, or consolidate in the capstone register. Qualify as "M1 D-01". |
| L-05 | LOW | **Capability map C6 maturity cell** says "Weakness stated" while the document says no maturity is assessed. | `07_capability_map.md` | Reword to "Inconsistent coding stated (E-05); maturity UNKNOWN". |
| L-06 | LOW | **Interview guides lack a closing and follow-up consent step.** | `03_interview_guides.md` | Add: thank, restate use of notes, offer to correct. |

## Traceability (Module 2 scope)
M1 H-01..H-05 and R1..R3 → PH-01..PH-05, PC-01..PC-07, PQ-1..PQ-5, VS-1..VS-5 → S-01..S-09 → Guides A to G → DR requests. KPI, decision and data-element links start in Modules 3 and 5. There are no orphan artifacts. Interviews for SH-10 and SH-11 are deliberately deferred.

## Critical blockers
None for Module 2. Forward: baselines (H-R4) for Module 3; operator-level data access and consent (G-10, G-18) for Module 5.

## Next actions
1. Team decides which findings to fix; Claude Code applies them as v0.2 with a change log.
2. Client asks in priority order: G-18, G-01 to G-04, G-11, G-12, G-13, G-07, G-10.
3. Gate decision (D-M2-05): approve with accepted gaps, or hold for discovery.
