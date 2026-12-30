# M2-01 Discovery Plan

- **Purpose:** Define how the team will validate how work happens and where constraints may sit.
- **Audience:** FDE team, instructor, client sponsor (once identified).
- **Decision supported:** What evidence to collect, from whom, in what order, and when Module 2 is sufficiently validated.
- **Status:** DRAFT v0.2 (2026-12-30; see 13_change_log.md). Plan content is RECOMMENDATION. Dates and durations are not set (UNKNOWN).
- **Owner:** FDE team. Client sponsor: UNKNOWN (G-02).
- **Evidence references:** `00_input_gap_analysis.md`; Module 1 H-01..H-05, G-01..G-10.

## 1. Discovery objectives
| ID | Objective | Resolves |
|---|---|---|
| O-1 | Establish the sponsor, the decision the "clearer view" must support, and the target and its gap | G-01, G-02, G-03, G-04 |
| O-2 | Establish how a production run is planned, released, executed, interrupted, recovered and closed, in practice and on paper | G-12, G-15, C-06 |
| O-3 | Establish how downtime is detected, coded and reported, and how codes differ across shifts | G-07, G-11, G-13, H-03 |
| O-4 | Establish how maintenance is requested, prioritised and recorded | G-14, R1 loop |
| O-5 | Identify off-system work, hand-offs, rework loops and queues | G-16, G-19, G-20 |
| O-6 | Identify confirmed vs suspected dependencies and constraints | `09_`, `11_` |
| O-7 | Confirm access, privacy and labour terms for any primary evidence | G-10, G-18 |

## 2. Questions the discovery must answer
Each links to a Module 1 hypothesis (H-) or a process hypothesis (PH-) in `06_journey_map.md`.
1. Which runs miss plan, and how is "miss" measured? (H-01, H-02, H-04)
2. What fraction of loss is stoppage, slow running, late start or quality loss? Unknown until records are seen. (H-01, H-02)
3. Does the same stop get coded differently by different people or shifts, and why? (H-03)
4. Do reports disagree for the same period? (H-05)
5. What happens between a stop and the next decision? (R1, R3)

## 3. Evidence sources and collection method
| Source type | Examples to request | Method | Label on capture | Constraint |
|---|---|---|---|---|
| Stakeholder interviews | See `03_interview_guides.md` | Semi-structured, role-based | PROVIDED-FACT (attributed by role, not by name) | G-18 access and consent |
| Direct observation | Shift handover, stop response, coding moment, planning meeting | Walk-through at the point of work | OBSERVED-EVIDENCE | Safety and access rules, G-08 |
| Documents | Code list and definitions, work-instruction, schedule samples, KPI reports, org chart | Request and read | OBSERVED-EVIDENCE with file reference | Confidentiality |
| Records (masked) | Stop records with reason codes, run plan vs actual, work orders | Request masked extract or supervised review | OBSERVED-EVIDENCE; derived figures need formula | Privacy, G-10 |
| Process tracing | Follow 3 to 5 sample runs end to end (number is a RECOMMENDATION) | Compare plan, stop, code, work order, report | OBSERVED-EVIDENCE | Selection must include runs that met and missed plan |

## 4. Sequencing (RECOMMENDATION; no dates)
| Phase | Focus | Entry condition | Exit condition |
|---|---|---|---|
| 0. Access | Sponsor, scope, access and consent (O-1, O-7) | M1 approved (met) | G-18 answered |
| 1. Orient | Leader and planning interviews; documents; code list | Phase 0 | Target, scope and decisions stated by owners |
| 2. Trace | Walk-throughs, 3 to 5 sample runs, maintenance and operator interviews across shifts | Phase 1 | Journey steps confirmed, corrected or discarded |
| 3. Test | Code-consistency sample (M1 mini-redesign step 2) on masked records | Phase 2; privacy cleared | Consistency finding recorded |
| 4. Synthesize | Update journey, SIPOC, value stream, dependencies, constraints; harden problem statement | Phases 1 to 3 | Review and gate |

## 5. Data and document request list
| # | Request | Purpose | Owner | Sensitivity |
|---|---|---|---|---|
| DR-1 | Production target definition and recent plan vs actual, masked, at run grain | O-1, O-2 | UNKNOWN | Business-confidential |
| DR-2 | Downtime reason-code list, definitions, training material, if any | O-3 | UNKNOWN | Low to medium |
| DR-3 | Masked stop records with code, line, shift, timestamps | O-3 | UNKNOWN | Operator/shift data may be personal (G-10) |
| DR-4 | Maintenance work-order samples, masked | O-4 | UNKNOWN | Medium |
| DR-5 | Current performance reports used by leaders | H-05, G-09 | UNKNOWN | Business-confidential |
| DR-6 | Organization chart or role list for production, maintenance, planning | Stakeholder map | UNKNOWN | May contain names; use roles |
| DR-7 | Shift calendar and handover practice description | G-11 | UNKNOWN | Low |

## 6. Privacy, access, consent
- Use roles, not names, in notes. Use masked or synthetic records only.
- Raw interview notes and observation records stay outside this repository in client-approved storage. Only anonymised, role-level summaries are committed. Retention of raw notes is UNKNOWN and is agreed in Phase 0.
- Operator- and shift-level observations can identify individuals. Purpose, consent, access, residency and retention are UNKNOWN and need human review before collecting (G-10, G-18).
- Interviews are voluntary; findings are not to be used to evaluate individuals (see guide opening statement).
- The M1 complication says to validate definitions and coding practice **before training or comparing performance**. This plan follows it: no shift or operator comparison until definitions are agreed.

## 7. Risks to discovery
| Risk | Mitigation |
|---|---|
| Interviews are seen as performance audit, so answers are guarded | Non-attribution opening; role-level reporting |
| Only leadership view is gathered | Sample all shifts and the point-of-work walk-through |
| Sampled runs are unrepresentative | Include runs that met and missed plan; record selection rule |
| Documented process hides actual practice | Compare document vs observation (C-06) |
| Access is delayed | Phase 0 first; record blocked items as explicit gaps |

## 8. Module 2 exit criteria (draft)
1. Sponsor, scope and target stated by the client (G-01..G-04), or logged as blocked.
2. Journey steps S-01..S-09 each marked CONFIRMED, CORRECTED, DISCARDED or UNVALIDATED with a source.
3. Code practice described and the consistency test run, or its access blocker documented.
4. Every timing in the value stream backed by evidence or left UNKNOWN.
5. Dependencies and constraints separated into confirmed vs suspected.

## 9. Next action
Approve the plan, send Phase 0 asks (G-18, G-11, G-12, G-13), schedule interviews. Owner: FDE team.
