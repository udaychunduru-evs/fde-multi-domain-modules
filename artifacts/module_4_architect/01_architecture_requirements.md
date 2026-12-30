# M4-01 Architecture Requirements and Traceability

- **Purpose:** State what the architecture must enable, traced back to decisions, metrics, capabilities and constraints, so every component and interface has a reason.
- **Audience:** FDE team, instructor, architects.
- **Decision supported:** Which components and interfaces are justified, and which are not.
- **Status:** DRAFT v0.1 (2026-12-30). **All requirements are RECOMMENDATION** derived from approved but unvalidated artifacts. Priorities are UNKNOWN until the client ranks them.
- **Owner:** FDE team. Requirement owners: UNKNOWN.
- **Evidence references:** `module_3_quantify/01_decision_architecture.md`, `03_metric_dictionary.md`; `module_2_discover/07_capability_map.md`, `11_constraint_analysis.md`; E-05; G-10, G-18, G-28.

## Requirements
| ID | Requirement | Derived from | Label | Satisfied by (components, `03_`) | Interfaces (`04_`) | Verification (how we will know) |
|---|---|---|---|---|---|---|
| AR-01 | Capture planned and actual data per production run, including start, end, quantities and schedule changes | MET-01, 02, 03, 09, 11, 20, 21; DEC-01, DEC-02; CAP-1, CAP-2, CAP-3 | RECOMMENDATION | LC-01, LC-02, LC-07, LC-08 | IF-01, IF-02, IF-06 | Run counts reconcile between source and curated store |
| AR-02 | Capture stop events with start and end times, resource and planned/unplanned class | MET-04, 05, 06, 07; DEC-03, DEC-04, DEC-05; CAP-3, CAP-6 | RECOMMENDATION | LC-01, LC-07, LC-08 | IF-01, IF-06 | Stop counts and durations reconcile; class values conform to the agreed definition |
| AR-03 | Capture maintenance work with type, timestamps and hours | MET-06, 07, 08; DEC-03, DEC-04; CAP-4 | RECOMMENDATION | LC-03, LC-07, LC-08 | IF-03, IF-06 | Work-order counts reconcile; reactive/preventive class conforms |
| AR-04 | Hold reference data and definitions (codes, resources, shifts, planned/unplanned, scheduled time, good output) as governed, versioned data | CAP-8, CAP-9; DEC-06; G-28; K-02 | RECOMMENDATION | LC-06 | IF-05 | Every metric result cites a definition version |
| AR-05 | Compute metrics only from agreed definitions, reproducibly, with versioned history and baselines preserved when definitions change | MET-01..MET-21; baseline rule 5 (M3); D-M3-02 | RECOMMENDATION | LC-09, LC-08 | IF-07, IF-08 | Re-running a period reproduces the same result; definition change creates a new baseline version |
| AR-06 | Support sampling, independent re-coding and monitoring of code consistency | MET-12, MET-13; DEC-06; PQ-3; H-03 | RECOMMENDATION | LC-10, LC-08 | IF-09a, IF-09b | Sample results recorded and reported as MET-12 |
| AR-07 | Present role-appropriate views to leaders, planners, maintenance and supervisors | Personas P-01..P-04; DEC-01..DEC-07 | RECOMMENDATION | LC-11 | IF-08, IF-10 | Each decision in the register has a view that supplies its listed metrics |
| AR-08 | Minimise personal data: no operator identity by default; shift-level and operator-level analysis blocked until K-02 is met and purpose approved | K-02, K-04; D-M2-03; D-M3-09; G-10 | RECOMMENDATION | LC-07, LC-08, LC-11, LC-12 | IF-06, IF-10, IF-13 | Access tests and data-field review show no operator identifier in the curated store |
| AR-09 | Run extraction as scheduled batch by default; frequency set from decision latency; justify any streaming | Module 5 rule; G-19, G-36 | RECOMMENDATION | LC-07 | IF-01..IF-04 | Documented decision latency per decision before frequency is fixed |
| AR-10 | Provide lineage from any reported value to source records and definition version | H-05; MET-14; PQ-4 | RECOMMENDATION | LC-08, LC-09, LC-13 | IF-06, IF-07, IF-12 | Spot-check traces a report value to source records |
| AR-11 | Enforce role-based access and keep an audit trail | G-18, G-34; CLAUDE.md privacy | RECOMMENDATION | LC-12 | IF-13 | Access review and log sample |
| AR-12 | Tolerate source outages and late or corrected data without data loss or duplicates; allow reprocessing | G-13 (manual timestamps); DP-07, DP-08 | RECOMMENDATION | LC-07, LC-08 | IF-06, IF-12 | Failure-injection and re-run test on a copy |
| AR-13 | Monitor freshness, completeness, volume and reconciliation, and alert the owner | MET-14, MET-15; C-12 | RECOMMENDATION | LC-13 | IF-12 | Alerts raised on seeded faults |
| AR-14 | Never write back to or disturb production systems; extraction is read-only | Safety and availability of operations; G-33 (UNKNOWN) | RECOMMENDATION | LC-07 | IF-01..IF-04 | Access configuration review |
| AR-15 | Meet residency, retention and purpose limits for all stored data | G-10, G-35; K-04 | RECOMMENDATION (limits UNKNOWN) | LC-08, LC-12 | IF-06 | Limits documented and tested once known |

## Out of scope for this architecture (explicit)
- Control or optimisation of production equipment; real-time alarms; predictive models (LC-14 deferred to Module 6).
- Replacement or upgrade of any production, planning or maintenance system (no evidence it is needed).
- Capture of operator-level performance data.
- Financial model inputs: ROI inputs remain offline and private (D-M3-07).

## Gaps and next action
Client to confirm which requirements are true needs, rank them and name owners. Requirements not tied to a validated decision should be removed. Owner: FDE team.
