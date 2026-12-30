# M2-10 Current-State Value Stream

- **Purpose:** Frame the run's value stream so waiting, processing, rework and information delays can be measured, without asserting any value.
- **Audience:** FDE team, instructor.
- **Decision supported:** What to measure in Module 3 and where delay or waste may sit.
- **Status:** DRAFT v0.2 (2026-12-30; see 13_change_log.md). **Structure only. Every time, volume, queue and rate is UNKNOWN.** Value-added classification is not assigned.
- **Owner:** FDE team. Process owner: UNKNOWN.
- **Evidence references:** `06_journey_map.md` (steps S-01..S-09, all UNVALIDATED); E-03, E-05.

Two flows are tracked: the **physical flow** of a run (S-02 to S-07) and the **information flow** from stop to decision (S-04 to S-09). The information flow is where E-05 sits.

## Value stream diagram
```mermaid
flowchart LR
  A["S-02 Schedule and release<br/>PT UNKNOWN / WT UNKNOWN"] --> B["S-03 Start and run<br/>PT UNKNOWN / WT UNKNOWN"]
  B --> C["S-07 Close run<br/>PT UNKNOWN / WT UNKNOWN"]
  B -.->|"stop"| D["S-04/S-05 Stop and repair<br/>PT UNKNOWN / WT UNKNOWN"]
  D -.->|"restart"| B
  D -.->|"information"| E["S-06 Code and record<br/>PT UNKNOWN / WT UNKNOWN"]
  E -.-> F["S-08 Report<br/>latency UNKNOWN"]
  F -.-> G["S-09 Decide and act<br/>latency UNKNOWN"]
  G -.->|"re-plan"| A
```
PT = processing time, WT = waiting time, both UNKNOWN.

## Step data sheet (to be filled from evidence)
| Step | Process time | Wait time | Queue / WIP | Volume | Failure / rework | % complete and accurate | Value-added? | Evidence source |
|---|---|---|---|---|---|---|---|---|
| S-02 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | none yet |
| S-03 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | none yet |
| S-04/S-05 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | none yet |
| S-06 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | Inconsistent codes across shifts (E-05, extent UNKNOWN) | UNKNOWN | UNKNOWN | E-05 (qualitative) |
| S-07 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | none yet |
| S-08 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | none yet |
| S-09 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | none yet |

## Candidate waste and delay locations (HYPOTHESIS, to test)
| ID | Candidate | Where | How it would be evidenced |
|---|---|---|---|
| VS-1 | Waiting for repair | S-04 to S-05 | Stop-to-response intervals from records |
| VS-2 | Waiting for schedule or material | S-02, S-03 | Late-start intervals |
| VS-3 | Re-coding, correcting or reconciling records | S-06, S-08 | Observed corrections; reconciliation effort |
| VS-4 | Reporting latency | S-06 to S-08 | Timestamp of event vs availability in report |
| VS-5 | Rework | S-07 | Rework records linked to run |

## Measurement plan (RECOMMENDATION)
1. Define each time interval with start and end events agreed with owners (links to the downtime definitions in the M1 mini-redesign).
2. Compute from masked records, show formula and sources (DERIVED), for example `wait = response_time − stop_time` once both timestamps are validated.
3. Where records are absent, ask for stated estimates and label them PROVIDED-FACT (estimate) with the person's role.
4. Do not total lead time until each interval is measured or marked UNKNOWN.

## Interpretation and gaps
This is a template with structure. It supports no conclusion about speed, waste or capacity. Lead time, takt time and value-added ratio cannot be computed.

## Next action
Collect evidence per step in Phases 2 and 3 of the plan. Owner: FDE team.
