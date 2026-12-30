# M2-09 Dependency Map

- **Purpose:** Show what the process depends on (information, decisions, resources, data) and separate confirmed from suspected dependencies.
- **Audience:** FDE team, instructor.
- **Decision supported:** Which dependencies could break reliability or the leaders' view, and which to validate first.
- **Status:** DRAFT v0.1 (2026-12-30). **Confirmed dependencies: none.** All rows are SUSPECTED (HYPOTHESIS).
- **Owner:** FDE team. Dependency owners: UNKNOWN.
- **Evidence references:** E-02, E-04, E-05; `06_journey_map.md`; M1 loops R1..R3.

```mermaid
flowchart LR
  PLN["Planning"]
  PRD["Production lines"]
  MNT["Maintenance"]
  CODE["Downtime code list and definitions<br/>(existence implied by E-05)"]
  REC["Downtime and run records"]
  RPT["Reports for leaders"]
  LDR["Leaders' decisions"]
  MAT["Materials availability<br/>(outside boundary)"]
  EQP["Equipment availability"]

  MAT -.->|"DP-01"| PRD
  EQP -.->|"DP-02"| PLN
  MNT -.->|"DP-03"| EQP
  PLN -.->|"DP-04"| PRD
  PRD -.->|"DP-05 stop info"| MNT
  CODE -.->|"DP-06"| REC
  PRD -.->|"DP-07 coded stops"| REC
  REC -.->|"DP-08"| RPT
  RPT -.->|"DP-09"| LDR
  LDR -.->|"DP-10 targets, re-plans"| PLN
```

## Dependency register
| ID | From (depended on) | To (depends) | Type | Status | Impact if weak (HY) | Validation | Linked |
|---|---|---|---|---|---|---|---|
| DP-01 | Materials availability | Production lines | Material | SUSPECTED | Late starts, stoppages | Ask whether material delays runs | H-02 |
| DP-02 | Equipment availability | Planning | Information | SUSPECTED | Plans assume capacity that is absent | Compare plan basis with actual availability | H-01, R2 |
| DP-03 | Maintenance | Equipment availability | Resource | SUSPECTED | Slow repair prolongs stops | Work-order sample | R1 |
| DP-04 | Planning | Production lines | Decision / schedule | SUSPECTED | Re-plans destabilise runs | Schedule change history | R2 |
| DP-05 | Production lines (stop information) | Maintenance | Information | SUSPECTED | Poor stop information slows diagnosis | Trace of sample stops | R1 |
| DP-06 | Code list and definitions | Downtime records | Reference data | SUSPECTED (existence implied, E-05) | Ambiguous definitions cause inconsistent codes | Obtain code list; observe coding | H-03 |
| DP-07 | Production lines / operators | Downtime records | Information | SUSPECTED | Late or missing entries | Observe and compare to events | H-03 |
| DP-08 | Downtime and run records | Reports | Data | SUSPECTED | Poor records, poor reports | Compare reports to records | H-05 |
| DP-09 | Reports | Leaders' decisions | Information | SUSPECTED | Decisions on unreliable views | Ask what leaders use today | H-05 |
| DP-10 | Leaders' decisions | Planning | Decision | SUSPECTED | Target and plan changes reshape pressure | Decision examples | R2 |

## Critical-path hypothesis (not a finding)
The chain DP-07 → DP-08 → DP-09 means the leaders' view depends on the quality of coding at the line. This is consistent with the stated complication (E-05), but the chain itself is unvalidated.

## Gaps
Cross-team dependencies on IT/OT, quality and supply are not mapped (roles unconfirmed). External dependencies (customers, regulators) are outside the boundary.

## Next action
Mark each dependency CONFIRMED, REJECTED or UNCERTAIN after discovery; add owners. Owner: FDE team.
