# M2-11 Constraint Analysis

- **Purpose:** Separate confirmed constraints from suspected ones and define how a limiting constraint on output would be identified.
- **Audience:** FDE team, instructor, sponsor.
- **Decision supported:** What limits feasible interventions (constraints on the project) and what may limit output (constraints in the process).
- **Status:** DRAFT v0.2 (2026-12-30; see 13_change_log.md). **No process bottleneck is identified or claimed.**
- **Owner:** FDE team. Constraint owners: UNKNOWN.
- **Evidence references:** business_problem.md instructions; E-05; G-08, G-10, G-18.

## A. Engagement constraints (limit what the project may do)
| ID | Constraint | Label | Source | Effect |
|---|---|---|---|---|
| K-01 | Do not infer root causes, systems, owners, data quality, KPIs or architecture from the brief | PROVIDED-FACT | business_problem.md, participant instruction | Evidence must come from discovery |
| K-02 | Validate definitions and coding practices before training or comparing performance | PROVIDED-FACT | business_problem.md, E-05 text | No shift or operator comparison, no training design, before coding is validated |
| K-03 | Synthetic or masked data only; no PII, credentials or confidential data in the repo | PROVIDED-FACT | project instruction (CLAUDE.md) | Record-level work needs masked extracts |
| K-04 | Purpose, consent, access, residency and retention for operator/shift data need human review | PROVIDED-FACT | project instruction (CLAUDE.md privacy rule); open items G-10 | Gate before sampling records |
| K-05 | Safety, labour, regulatory, budget, timeline and change-freeze limits | UNKNOWN | G-08 | May restrict observation and interventions |
| K-06 | Access to people and shifts for interviews and observation | UNKNOWN | G-18 | Blocks primary evidence |

## B. Suspected process constraints (HYPOTHESES to test)
| ID | Suspected constraint | Category | Linked | Evidence that would confirm | Evidence that would refute |
|---|---|---|---|---|---|
| PC-01 | Equipment reliability on a limiting machine or line | Capacity / physical | H-01, H-04 | Output loss concentrated at one resource, queues upstream | Loss spread evenly |
| PC-02 | Maintenance response capacity | Resource | R1, DP-03 | Stops wait for repair; reactive backlog | Repair starts promptly |
| PC-03 | Schedule rigidity or frequent re-planning | Policy / planning | R2, DP-04 | Re-plans precede loss | Stable schedules with loss |
| PC-04 | Ambiguous definitions and code list | Information / policy | H-03, DP-06 | Re-coding disagreement; unclear definitions | Codes applied consistently |
| PC-05 | Reporting latency or reconciliation burden | Information | H-05, DP-08 | Reports late or in conflict | Timely, agreeing reports |
| PC-06 | Material availability | Supply | DP-01 | Starts blocked by material | No material-related waits |
| PC-07 | Shift handover practice | Process | PH-05 | Differences at handover | None |

## C. How a limiting constraint on output would be identified (method; RECOMMENDATION)
1. Define output and its target at run grain (G-01).
2. Measure loss per step and resource with validated definitions (after K-02 is met).
3. Look for the resource where lost time most affects total output (utilisation, queue upstream, starved downstream). Do not choose by opinion.
4. Test sensitivity: would output rise if this resource were relieved? Only a measurement or trial can show it.
5. Only then name it in Module 3 as DERIVED with formula.

## D. Constraint vs symptom
| Observation | Could be a constraint | Could be a symptom |
|---|---|---|
| Missed targets | Limiting resource | Unrealistic target, schedule or demand shifts |
| Inconsistent codes | Weak definitions or training (PC-04) | Time pressure from stops |
| Re-plans | Policy (PC-03) | Response to unreliable equipment |

## Gaps
Whether any limiting resource exists, and which, is UNKNOWN. Machine, line and shift structure are unknown (G-03, G-11). No capacities, utilisations or queues are known.

## Next action
Resolve K-05 and K-06 with the sponsor, then gather evidence for PC-01 to PC-07 in Phases 2 and 3. Owner: FDE team.
