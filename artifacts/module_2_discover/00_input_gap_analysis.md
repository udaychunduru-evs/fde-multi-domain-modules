# M2-00 Input Gap Analysis (pre-draft check)

- **Purpose:** Before drafting Module 2, list what is available, what is missing, contradictions and claims that must not be made.
- **Audience:** FDE team, instructor.
- **Status:** DRAFT v0.1 (2026-12-30).
- **Owner:** FDE team (drafted by Claude Code). Client process owner: UNKNOWN.
- **Inputs used:** Approved Module 1 v0.2 (`artifacts/module_1_frame/`, decision D-05), `inputs/business_problem.md`. `inputs/domain_context.md` is still empty. No interview notes, process documents, records or system extracts have been supplied.

## 1. Critical limitation
**No workflow evidence exists yet.** The brief says only that production lines, maintenance teams and planning processes exist, that runs vary, and that operators code downtime inconsistently. Nothing in the repository documents who does what, in what order, with which system or how long anything takes.

Consequence for this module: the journey, SIPOC, value stream, dependency map, capability map and personas are **working hypotheses for discovery**, not validated descriptions. Their value is to structure interviews and data requests. The Module 2 gate ("validated or gaps explicit") can currently be met only through **explicit gaps**. Validation requires client interviews and observation.

## 2. Carried forward from Module 1
| Item | Source |
|---|---|
| Facts E-01..E-05 | `module_1_frame/evidence_register.csv` |
| Hypotheses H-01..H-05, assumptions A-01..A-04 | `module_1_frame/assumptions_unknowns.csv` |
| Open unknowns G-01..G-10 | same; HIGH ones G-01..G-04 accepted as gaps at the M1 gate |
| Mini-redesign: define downtime terms, test code consistency, build first attribution view | `04_mini_redesign_one_pager.md` |
| Boundary and loops (all hypotheses) | `02_`, `03_` in Module 1 |

## 3. New unknowns specific to workflow discovery
| ID | Unknown | Why it matters | Priority |
|---|---|---|---|
| G-11 | Shift pattern: number of shifts, handover practice, supervisors | E-05 is "across shifts"; handover may drive coding differences | HIGH |
| G-12 | Definition and cadence of a "production run" and how it is scheduled and released | Grain for all later metrics | HIGH |
| G-13 | How downtime is captured: manual entry, automatic detection or both; who enters; when; with what pick-list | Determines the failure mode behind E-05 | HIGH |
| G-14 | Maintenance practice: request, dispatch, work-order, preventive vs reactive mix | Tests loop R1 | HIGH |
| G-15 | Changeover and start-up practice | Tests H-02 (delays vs interruptions) | MEDIUM |
| G-16 | Where work happens outside formal systems (paper, spreadsheets, messaging, verbal) | Workbook discovery question; hidden data and rework | MEDIUM |
| G-17 | Existing improvement initiatives, audits or training on downtime coding | Avoid duplicating or contradicting current work | MEDIUM |
| G-18 | Who may be interviewed or observed, and under what labour, safety and privacy terms | Gate for any primary evidence | HIGH |
| G-19 | Escalation and decision routes when a run is at risk | Decision architecture in Module 3 | MEDIUM |
| G-20 | Quality/rework: how rejects and rework are recorded and attributed to runs | Edge item from the boundary map | MEDIUM |

## 4. Contradictions and ambiguities
| ID | Issue | Handling |
|---|---|---|
| C-06 | The brief says "established" planning and maintenance processes, yet runs still vary. Whether a process is followed in practice is unknown. | Capture documented process vs actual practice separately in the journey and interview guides. |
| C-07 | "Across shifts" (E-05) suggests a shift effect, but shifts may also differ in product, line or staffing. | Do not attribute coding differences to shifts until confounders are checked (H-04). |
| C-08 | Module 1 treats "run" as the unit of analysis (A-02), unverified. | Test in discovery (G-12). |

## 5. Claims not to make in Module 2
- Any process duration, wait time, queue size, volume, failure rate or utilization.
- Any stakeholder quote, opinion or pain point as if it were heard from a person.
- Any bottleneck, root cause or constraint as confirmed.
- Any system, tool or form as the actual one used.
- Any named person, job title or headcount.
- That operators are at fault for the coding inconsistency.

## 6. Handling of unsupported content
Role names, steps and dependencies drawn here are **RECOMMENDATION or HYPOTHESIS**, built from the generic wording of the brief. Each row carries a validation action. Cells for timings and rates are filled **UNKNOWN**.

## 7. Next action
Team reviews this check. Priority client asks before interviews: G-18 (access), G-11, G-12, G-13, plus the open M1 items G-01..G-04.
