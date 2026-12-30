# M4-04 Integration Blueprint

- **Purpose:** Define each proposed interface: direction, trigger, frequency and latency, data objects, transformation, ownership, error handling and observability.
- **Audience:** FDE team, instructor, client architects and security.
- **Decision supported:** What must be agreed with owners of each source before data can flow, and what Module 5 must turn into data contracts.
- **Status:** DRAFT v0.2 (2026-12-30; fixes from `06_validation_review.md`, see `07_change_log.md`). **All interfaces are PROPOSED (RECOMMENDATION). None is known to exist.** Frequencies and owners are UNKNOWN. No protocol, product or format is named.
- **Owner:** FDE team. Interface owners: UNKNOWN (G-38).
- **Evidence references:** `01_architecture_requirements.md`, `02_system_context_diagram.md`, `03_application_landscape.md`; G-13, G-31, G-33, G-36, G-40.

## Logical data objects (not client schemas)
Module 5 turns these into data contracts after source discovery. Sensitivity reflects privacy risk, not a classification by the client (UNKNOWN).

| ID | Data object | Content (logical) | Source | Used for | Sensitivity (RC) |
|---|---|---|---|---|---|
| DO-01 | Run | Run id, resource, planned and actual start and end, planned and good quantities, schedule changes, scheduled (available) production time and planned-stop time per resource and period (definition per G-28; UNKNOWN until agreed) | LC-01, LC-02 | MET-01, 02, 03, 09, 11, 20, 21 | Business-confidential |
| DO-02 | Stop event | Stop id, resource, run id, start and end time, planned/unplanned class, reason code, shift | LC-01 | MET-04, 05, 07, 12, 13 | May identify individuals through shift or operator (G-10); **no operator identity by default (AR-08)** |
| DO-03 | Maintenance work record | Work id, related stop id, type (reactive/preventive), request time, start time, end time, hours | LC-03 | MET-06, 07, 08 | Low to medium; technician identity not needed |
| DO-04 | Quality or rework record | Run id, units started and passed first time, rework | LC-04 | MET-10 | Business-confidential |
| DO-05 | Reference data and definitions | Code list, resource list, shift calendar, definition versions (planned/unplanned, scheduled time, good output) | LC-06 | All metrics | Low |
| DO-06 | Metric result | Metric id, period, grain, value, definition version, input counts | LC-09 | Views, baselines, benefits | Business-confidential |
| DO-07 | Coding-consistency sample result | Sampled stop ids, original code, independent code, sampler role | LC-10 | MET-12, 13 | Sensitive: review under G-10 before collection; use roles only |
| DO-08 | Existing report values | Selected metric values from today's reports for one period | LC-05 | MET-14, 15 | Business-confidential |
| DO-09 | Telemetry | Run status of loads, counts, freshness timestamps, alert events | LC-07, 08, 09 | AR-13 | Low |

## Data-flow view
```mermaid
flowchart LR
  LC01["LC-01"] -.->|"IF-01 DO-01, DO-02"| LC07["LC-07 Ingest"]
  LC02["LC-02"] -.->|"IF-02 DO-01"| LC07
  LC03["LC-03"] -.->|"IF-03 DO-03"| LC07
  LC04["LC-04"] -.->|"IF-04 DO-04"| LC07
  LC06["LC-06 Definitions"] -.->|"IF-05 DO-05"| LC07
  LC06 -.->|"IF-05 DO-05"| LC09["LC-09 Metrics"]
  LC07 -.->|"IF-06 conformed objects"| LC08["LC-08 Curated store"]
  LC08 -.->|"IF-07 DO-01 to DO-05"| LC09
  LC09 -.->|"IF-08 DO-06"| LC11["LC-11 Views"]
  LC08 -.->|"IF-09a masked DO-02"| LC10["LC-10 Sampling"]
  LC10 -.->|"IF-09b DO-07"| LC09
  LC05["LC-05 Existing reports"] -.->|"IF-11 DO-08"| LC09
  LC07 -.->|"IF-12 DO-09"| LC13["LC-13 Monitoring"]
  LC08 -.->|"IF-12"| LC13
  LC09 -.->|"IF-12"| LC13
```
All flows are proposed. Arrows show data direction.

## Interface register
Frequency and latency: **scheduled batch is the default (AR-09)**. The interval is UNKNOWN and is set from decision latency (G-36), not from preference. "Batch window" and volumes are UNKNOWN (G-40).

| IF | From → To | Direction | Data objects | Trigger | Frequency / latency | Transformation | Owner | Error handling (proposed) | Observability (proposed) | Boundary crossed | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| IF-01 | LC-01 → LC-07 | One-way, read-only | DO-01 (actuals), DO-02 | Schedule | Scheduled batch; interval UNKNOWN | Validate required fields and time order; conform units and time zone; map codes to definition version; operator identity is not extracted (ADR-002); if a source cannot omit it, drop it at load in LC-07 (hashing only with recorded approval) | UNKNOWN (source), UNKNOWN (integration) | Reject-and-quarantine invalid records; retry on failure; partial load flagged, never silent; idempotent re-run | Counts in/out, rejects, freshness per source | TB-A → TB-B | PROPOSED |
| IF-02 | LC-02 → LC-07 | One-way, read-only | DO-01 (plan, changes) | Schedule | Scheduled batch; UNKNOWN | Conform run identifiers to LC-01 runs; keep change history (retention period UNKNOWN, for human review, G-35) | UNKNOWN | As IF-01; unmatched run ids reported | Match rate between plan and actual runs | TB-A → TB-B | PROPOSED |
| IF-03 | LC-03 → LC-07 | One-way, read-only | DO-03 | Schedule | Scheduled batch; UNKNOWN | Link to stop id where possible; classify reactive/preventive per agreed taxonomy | UNKNOWN | As IF-01; unlinked work orders flagged | Link rate to stops | TB-A → TB-B | PROPOSED |
| IF-04 | LC-04 → LC-07 | One-way, read-only | DO-04 | Schedule | Scheduled batch; UNKNOWN | Link to run id | UNKNOWN | As IF-01 | Link rate to runs | TB-A → TB-B | PROPOSED (optional; lead only) |
| IF-05 | LC-06 → LC-07, LC-09 | One-way | DO-05 | On approved change; and at each load | Event on change plus per-load check | Version stamp; no in-place edit | Definition approver UNKNOWN (G-28) | Loads use the latest approved version; unknown code values quarantined; a change never rewrites past results | Version in use per load and per result | TB-D → TB-B | PROPOSED |
| IF-06 | LC-07 → LC-08 | Internal | Conformed DO-01..DO-04 | After a successful load | Same as IF-01..IF-04 | Merge by key; history retained for a period that is UNKNOWN (G-35, for human review) | UNKNOWN | Transactional load; rollback on failure; duplicates prevented | Reconciliation: source count vs stored count | within TB-B | PROPOSED |
| IF-07 | LC-08 → LC-09 | Internal | DO-01..DO-05 | After load or on re-run | Per load; ad hoc re-run | Metric formulas from `03_metric_dictionary.md`; ratio of sums; percentiles for durations | UNKNOWN | Metric withheld if inputs fail checks; shows reason | Input counts and definition version recorded with each result | within TB-B | PROPOSED |
| IF-08 | LC-09 → LC-11 | One-way | DO-06 | After metric run | Per metric cadence (UNKNOWN) | Aggregate to the grain the role may see; **shift-level hidden until K-02 met** | UNKNOWN | Stale or withheld metrics visibly marked | View freshness shown to users | TB-B → TB-C | PROPOSED |
| IF-09a | LC-08 → LC-10 | One-way | DO-02 (masked sample) | Per sampling round | Occasional; round-based | Random sample by agreed rule; remove operator identity; use roles only | UNKNOWN | Sample refused if privacy approval absent | Sample size and selection rule logged | within TB-B | PROPOSED (needs G-10, G-18 cleared) |
| IF-09b | LC-10 → LC-09 | One-way | DO-07 | After a round | Occasional | Agreement rate computed with chance correction | UNKNOWN | Incomplete rounds not reported | Round id, coverage, coders by role | within TB-B | PROPOSED |
| IF-10 | LC-11 → users | One-way | Views of DO-06 | On request | Interactive | Role and purpose filter | UNKNOWN | Access denied is logged | Access and usage logs | TB-C → users | PROPOSED |
| IF-11 | LC-05 → LC-09 | One-way (sample) | DO-08 | Per comparison period | Occasional | Align definitions and periods before comparison | UNKNOWN | Mismatch reported, not corrected | Comparison log | TB-A → TB-B | PROPOSED (optional) |
| IF-12 | LC-07, 08, 09 → LC-13 | One-way | DO-09 | Each run and on fault | Each run | None | UNKNOWN | Failures raise alert to owner; no alert is silent | Dashboard of freshness, completeness, rejects | within TB-B | PROPOSED |
| IF-13 | LC-12 → LC-11 and other components | Request-response | Identity and role claims | Each access | Interactive | None | UNKNOWN | Deny by default | Audit log | TB-D → all | PROPOSED |
| IF-14 | People → LC-06 | Human workflow | DO-05 changes | Definition review | As needed | Approval and versioning | Definition approver UNKNOWN | Unapproved changes rejected | Change history | TB-D | PROPOSED |
| IF-15 | Privacy, safety, labour roles → LC-12 | Human workflow | Access and purpose approvals | Before any operator- or shift-level access | As needed | None | UNKNOWN | No access without approval | Approvals recorded | TB-D | PROPOSED |

## Cross-cutting rules (RECOMMENDATION)
| Rule | Rationale | Trace |
|---|---|---|
| Read-only extraction; nothing writes to LC-01..LC-04 | Protect operations and safety | AR-14 |
| No operator identity in TB-B by default | Privacy; K-02 | AR-08, ADR-002 |
| Definitions are data, versioned; results cite the version | Reproducibility; baseline integrity | AR-04, AR-05 |
| Quarantine, never silently correct | Trust in numbers (H-05) | AR-10, AR-12 |
| Idempotent loads and re-run capability | Late or corrected records (G-13) | AR-12 |
| Batch by default; evidence needed for faster | Module 5 rule | AR-09 |

## Gaps
Source system names, formats, access methods and volumes are UNKNOWN. Whether stop records carry reliable timestamps is UNKNOWN (C-12, G-13). Latency per decision is UNKNOWN (G-36). Owners of every interface are UNKNOWN.

## Next action
Take IF-01 to IF-05 to source owners; confirm feasibility, read-only access and extraction windows (G-31, G-33, G-40). Owner: FDE team.
