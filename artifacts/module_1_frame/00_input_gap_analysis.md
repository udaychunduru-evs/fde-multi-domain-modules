# M1-00 Input Gap Analysis (pre-draft check)

- **Purpose:** List missing inputs, contradictions and unsupported claims before any Module 1 artifact is drafted.
- **Audience:** FDE team, instructor.
- **Status:** DRAFT v0.2 (2026-12-30; see `06_change_log.md`) — awaiting team review.
- **Owner:** FDE team (drafted by Claude Code). Client process owner: UNKNOWN.
- **Evidence base:** `inputs/business_problem.md` (only source). `inputs/domain_context.md` is an empty stub, so there is no further client context.

## 1. What is actually established
| ID | Statement | Label | Source |
|---|---|---|---|
| E-01 | A manufacturing organization is missing production targets. | PROVIDED-FACT | business_problem.md, para 1 |
| E-02 | It has established production lines, maintenance teams and planning processes. | PROVIDED-FACT | business_problem.md, para 1 |
| E-03 | Some production runs complete as planned; others experience delays and unexpected interruptions. | PROVIDED-FACT | business_problem.md, para 1 |
| E-04 | Leaders want a clearer view of factors affecting output and reliability. | PROVIDED-FACT | business_problem.md, para 1 |
| E-05 | Operators use inconsistent downtime reason codes across shifts. | PROVIDED-FACT (facilitator disclosure; scope and impact unvalidated) | business_problem.md, "Facilitator complication" |
| E-06 | MES/SCADA/ERP/CMMS, machine/shift identifiers, reason codes, planned vs unplanned stops, quality/rework, work orders, timestamps are possible sources/topics. Not confirmed to exist. | UNKNOWN (discovery leads, NOT facts) | business_problem.md, "Discovery leads" |
| E-07 | Predicting unplanned downtime or forecasting throughput may be viable later candidates (facilitator suggestion, not prescribed; Module 6 only). | HYPOTHESIS (see D-01) | business_problem.md, "Possible Module 6 direction" |

## 2. Missing inputs (all UNKNOWN)
| ID | Missing input | Why it matters | Discovery question | Priority |
|---|---|---|---|---|
| G-01 | Which production target(s) are missed (output volume, schedule adherence, on-time completion) and by how much | "Missing targets" is the core symptom, but it is undefined | Which target, set by whom, at what grain and period, and what is the actual vs target? | HIGH |
| G-02 | Who the leaders are and what decision they need to make | Defines the primary user and the decision the view must support | Who asked for the "clearer view", and what would they do differently with it? | HIGH |
| G-03 | Scope: which plants, lines and products | Sets the system boundary | Is this one site or several? Which lines are affected? | HIGH |
| G-04 | Process owner(s) for production, maintenance and planning | Accountability for any change | Who owns output and reliability end to end? | HIGH |
| G-05 | Time period and trend ("missing targets" since when; stable, worsening?) | Distinguishes chronic from emerging issues | Since when, and how has it moved? | MEDIUM |
| G-06 | What "delays" and "unexpected interruptions" mean operationally | The brief may conflate late starts, slow running and stops | What event ends a run late, and what counts as unexpected? | HIGH |
| G-07 | Extent and nature of reason-code inconsistency (which codes, which shifts, since when, how recorded) | E-05 is stated but unscoped | Is there a code list, a definition document, any training or audit? | HIGH |
| G-08 | Constraints: regulatory, union/shift agreements, safety, change freeze, budget, timeline | Bounds feasible interventions | What cannot change? | MEDIUM |
| G-09 | Existing reports/KPIs leadership uses today | Needed to avoid duplicating or contradicting them | What do leaders look at now to judge output and reliability? | MEDIUM |
| G-10 | Data/privacy constraints (operator identifiers, shift data, access) | Operator-level data may be personal data | Who may see operator- or shift-level data and for what purpose? | MEDIUM |

## 3. Contradictions and ambiguities
| ID | Issue | Handling |
|---|---|---|
| C-01 | The brief says "delays" and "unexpected interruptions" together. These can have different mechanisms (planning vs equipment vs material). | Kept separate in the canvas; not merged. |
| C-02 | The brief names both "output" and "reliability" as outcomes. Reliability is not necessarily the cause of missed output. | Output is the primary outcome candidate; reliability is treated as a hypothesised driver. Needs leader confirmation (G-02). |
| C-03 | "Participant instruction" forbids inferring systems/KPIs, while discovery leads list candidate systems. | Systems appear only as labelled candidates and logical placeholders, never as confirmed. |
| C-04 | The complication is about inconsistent coding, but the brief says nothing on whether codes are recorded manually or automatically. | UNKNOWN (G-07). Only the stated fact is used. |
| C-05 | `templates/domain_scenarios/manufacturing.md` and `inputs/business_problem.md` carry the same sentences in the same order; only the heading/title format differs (no content conflict). | No action. |

## 4. Unsupported claims to avoid (not to be stated as fact)
- Any root cause (e.g. equipment age, maintenance practice, scheduling quality, operator behaviour).
- That inconsistent reason codes **cause** missed targets. They only limit how well downtime can be attributed.
- Any named system as the system of record, any owner, any data-quality result.
- Any target, baseline, downtime hours, OEE or cost figure.
- That downtime is the main driver of the miss (the brief also mentions delays and planning).
- Any benefit of a predictive model; ML is not framed until Module 6.

## 5. Next action
Team review of this list; confirm which G- items can be answered by the client before the gate. Items not answerable become UNKNOWN in the Module 1 registers.
