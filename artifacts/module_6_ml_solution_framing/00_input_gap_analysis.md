# M6-00 Input Gap Analysis (pre-draft check)

- **Purpose:** Before framing any analytical task, state what evidence exists for a prediction, forecast or optimisation, and what must not be claimed.
- **Audience:** FDE team, instructor.
- **Status:** DRAFT v0.1 (2026-12-30).
- **Owner:** FDE team (drafted by Claude Code). Client analytics, process and maintenance owners: UNKNOWN.
- **Evidence:** OBSERVED-EVIDENCE for absence of data (E-12, E-16, E-18). HYPOTHESIS E-07 for the downtime-prediction idea. PROVIDED-FACT E-05 for code inconsistency.
- **Assumptions:** A-16, A-17 (below).
- **Unknowns:** G-52 to G-62 (below), plus G-36 and G-46 carried.
- **Next action:** Team confirms scope; drafts follow in `01_` to `04_`.
- **Inputs used:** Approved Modules 1 to 5 (each approved with accepted gaps), `inputs/business_problem.md`, `prompts/module_6_ml_solution_framing.md`.

## 1. Critical limitation
**There is no event history, no label, no baseline, no base rate, no cost of a false alarm or a miss, no named intervention and no data contract at better than UNKNOWN or NOT READY** (Module 5: 0 READY, 0 PARTIALLY READY). The brief calls prediction a possible direction "not prescribed" and asks that horizon, event logic, intervention window, false-alarm cost and baseline be defined first (E-07).

Consequences:
1. This module **frames** analytical tasks and states entry criteria. It **builds no model, runs no experiment and reports no performance**. Any figure in these files would be invented.
2. Whether ML is justified is answered as a **conditional recommendation**: not justified now; justified later only if the entry criteria in `01_` are met.
3. All parameters (horizon, label window, minimum event duration, thresholds, costs) are **UNKNOWN** and listed as questions for named roles.
4. Hypotheses about features and labels are labelled HYPOTHESIS; none is a finding.

## 2. Tension to resolve
**C-20: DEC-05 ("intervene when a run is at risk") says trigger "in-run signal".** The architecture is batch-first (AR-09, ADR-001) and streaming needs decision-latency evidence (G-36). An in-run prediction would need fresher data than batch provides. Handling: the framing prefers **prediction times that batch can support** (for example at run release or at a daily cut-off). In-run prediction stays out of scope until latency evidence exists.

## 3. Carried forward
| Item | Source |
|---|---|
| Decisions DEC-01..DEC-08, metrics MET-01..MET-21, baselines all UNKNOWN | Module 3 |
| Batch default, read-only extraction, no write-back (alerts are views for humans), ML deferred (ADR-001 O5) | Module 4 |
| Contracts DC-01..DC-08, readiness matrix, blockers CB-1..CB-8, classification C1 to C3, small-group rule | Module 5 |
| Constraints: definitions before comparison (K-02), no operator identity (ADR-002), shift analysis blocked, private financial inputs (D-M3-07) | Modules 2 to 5 |
| Accepted gaps: H-R1..H-R4, H-R6, H-R7, H-R8; L-04 (Mermaid), L-06 (registers) | Review reports |

## 4. New unknowns specific to analytical framing
| ID | Unknown | Why it matters | Priority |
|---|---|---|---|
| G-52 | Intervention window: what action is possible after a warning, by whom, and how long it takes (extends DEC-05) | A prediction without a usable action is worthless | HIGH |
| G-53 | Cost of a false alarm and of a missed event, in the client's terms (extends G-23, G-25) | Threshold choice and business-linked metrics | HIGH |
| G-54 | What counts as an event worth predicting: minimum duration, resource, planned or unplanned, cause | Target definition | HIGH |
| G-55 | Prediction horizon each decision needs | Horizon and prediction time | HIGH |
| G-56 | Event base rate and number of labelled examples available | Whether any model is feasible | HIGH |
| G-57 | Label reliability: stop times (G-42) and cause codes (E-05) | Noisy label limits what can be learned | HIGH |
| G-58 | Who acts on alerts, with what capacity; tolerance for false alarms | Alert fatigue; operational acceptance | HIGH |
| G-59 | Model governance: approver, owner, retraining owner, safety and regulatory constraints | Operational acceptance | HIGH |
| G-60 | Whether process or condition signals exist and may be used (SCADA is a lead only, E-06) | Feature availability | MEDIUM |
| G-61 | Regime changes in history (product mix, maintenance policy, equipment changes) | Stationarity; validation split design | MEDIUM |
| G-62 | Entry time of each record (when it was recorded, not only when the event happened) | Rebuild what was known at prediction time; without it features leak. **Module 5 contracts have no such field (DC-01..DC-03).** | HIGH |

## 5. Contradictions and ambiguities
| ID | Issue | Handling |
|---|---|---|
| C-20 | DEC-05 implies in-run signals; batch is the default. | Prefer batch-compatible prediction times; defer in-run. |
| C-21 | The facilitator suggests prediction, but the brief says "not prescribed". | Frame prediction as one candidate among several, including rules and no-ML options. |
| C-22 | Cause-of-stop labels depend on codes that are inconsistent (E-05); predicting "which cause" would learn the inconsistency. | Prefer targets that do not depend on cause codes (event occurrence); treat cause prediction as not justified. |
| C-23 | A model could be proposed to "fix" coding inconsistency, a process problem. | Process first (ADR-001 O2); no model on labels not yet made consistent. |

## 6. Claims not to make
- That any model, accuracy, lift or cost saving is achievable or measured.
- That data exists to train or test.
- That a threshold, horizon or window value is right.
- That prediction will reduce downtime; value depends on an action that is not yet defined.
- That shift or operator is a usable feature or comparison.

## 7. Assumptions and hypotheses introduced
| ID | Type | Statement | Validation |
|---|---|---|---|
| A-16 | ASSUMPTION | A usable action exists between a warning and the event (inspection, re-sequencing, dispatching) | Interviews with supervisors and maintenance planners (G-52) |
| A-17 | ASSUMPTION | History long enough for temporal validation exists (extends A-15) | G-50, G-56 |
| AH-06 | HYPOTHESIS | Unplanned stops at a resource are partly predictable from recent stop history, maintenance state and schedule load | Offline test against baselines once entry criteria are met |
| AH-07 | HYPOTHESIS | A pre-run or daily risk list is actionable even if in-run prediction is not | Review with supervisors (G-52, G-58) |
| AH-08 | HYPOTHESIS | Simple rules from agreed definitions capture most of the usable signal | Compare rules baseline with any later model |
