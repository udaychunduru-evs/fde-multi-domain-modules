# M3-02 KPI Tree

- **Purpose:** Show how a primary outcome metric decomposes into driver metrics, and how data-trust metrics support them.
- **Audience:** FDE team, instructor, sponsor.
- **Decision supported:** Which metrics to define, baseline and track; where leaders look to explain a miss.
- **Status:** DRAFT v0.2 (2026-12-30; see 10_change_log.md). **Structure is RECOMMENDATION. Every driver relationship is a HYPOTHESIS.** No metric has a baseline or target. Definitions are in `03_metric_dictionary.md` and are PROPOSED, not agreed.
- **Owner:** FDE team. Metric owners: UNKNOWN.
- **Evidence references:** E-01, E-04, E-05; loops R1..R3; H-01..H-05; `01_decision_architecture.md`.

```mermaid
flowchart TB
  L0["MET-01 Plan attainment<br/>(primary outcome, RC pending G-01)"]

  subgraph A["Availability"]
    M04["MET-04 Unplanned stop time share"]
    M05["MET-05 Unplanned stop frequency"]
    M06["MET-06 Time to respond"]
    M07["MET-07 Time to restore"]
  end
  subgraph B["Schedule stability"]
    M02["MET-02 On-time run completion"]
    M03["MET-03 Late-start incidence"]
    M09["MET-09 Schedule change rate"]
  end
  subgraph C["Speed and quality"]
    M11["MET-11 Speed ratio"]
    M10["MET-10 First-pass yield (guardrail)"]
  end
  subgraph D["Maintenance effectiveness"]
    M08["MET-08 Reactive maintenance share"]
  end
  subgraph E["Information trust (enabler)"]
    M12["MET-12 Code consistency rate"]
    M13["MET-13 Uncoded or other share"]
    M14["MET-14 Report agreement rate"]
    M15["MET-15 Reporting latency"]
  end
  G["MET-16 Safety and other guardrails (to be defined, G-30)"]

  M04 -.-> L0
  M11 -.-> L0
  M10 -.-> L0
  M03 -.-> M02 -.-> L0
  M09 -.-> M02
  M05 -.-> M04
  M06 -.-> M04
  M07 -.-> M04
  M08 -.-> M05
  M12 -.->|"trust in"| M04
  M13 -.->|"trust in"| M04
  M14 -.->|"trust in"| L0
  M15 -.->|"timeliness of"| L0
  G -.->|"must not worsen"| L0
```

## Tree table
| Level | Metric | Role | Lead / lag | Linked hypothesis or loop | Decision (DEC) | Label |
|---|---|---|---|---|---|---|
| 0 | MET-01 Plan attainment | Primary outcome | Lag | A-01, E-01 | DEC-01, DEC-05, DEC-07 | RECOMMENDATION |
| 1 | MET-04 Unplanned stop time share | Availability driver | Lag | H-01 | DEC-01, DEC-04, DEC-07 | HYPOTHESIS (driver) |
| 1 | MET-02 On-time run completion | Schedule driver | Lag | H-02, R2 | DEC-02 | HYPOTHESIS |
| 1 | MET-11 Speed ratio | Speed driver | Lag | H-01 (slow running) | DEC-01, DEC-05 | HYPOTHESIS |
| 1 | MET-10 First-pass yield | Quality driver and guardrail | Lag | H-02 (rework) | DEC-05, DEC-07 | HYPOTHESIS |
| 2 | MET-05 Unplanned stop frequency | Availability sub-driver | Lag | H-01 | DEC-03, DEC-05 | HYPOTHESIS |
| 2 | MET-06 Time to respond | Availability sub-driver | Lead (for stop duration) | R1, DP-03 | DEC-03 | HYPOTHESIS |
| 2 | MET-07 Time to restore | Availability sub-driver | Lag | R1 | DEC-03 | HYPOTHESIS |
| 2 | MET-03 Late-start incidence | Schedule sub-driver | Lead | H-02, DP-01 | DEC-02, DEC-05 | HYPOTHESIS |
| 2 | MET-09 Schedule change rate | Schedule sub-driver | Lead | R2 | DEC-02 | HYPOTHESIS |
| 2 | MET-08 Reactive maintenance share | Maintenance driver | Lead (for stops) | R1 | DEC-04 | HYPOTHESIS |
| E | MET-12 Code consistency rate | Data-trust enabler | Lead (for trust) | H-03, R3, PQ-3 | DEC-06 | HYPOTHESIS |
| E | MET-13 Uncoded or other share | Data-trust guardrail | Lead | H-03 | DEC-06 | HYPOTHESIS |
| E | MET-14 Report agreement rate | Data-trust enabler | Lag | H-05, PQ-4 | DEC-07 | HYPOTHESIS |
| E | MET-15 Reporting latency | Data-trust enabler | Lag | VS-4 | DEC-07 | HYPOTHESIS |
| G | MET-16 Safety and other guardrails | Guardrail | — | G-30 | all decisions (listed under DEC-07) | UNKNOWN |
| V | MET-17 Reconciliation effort | Value input | — | VH-04 | DEC-08 | HYPOTHESIS |
| V | MET-18 Buffer level | Value input | — | VH-07 | DEC-08 | HYPOTHESIS |
| V | MET-19 Avoidable cost per stop | Value input | — | VH-08 | DEC-08 | HYPOTHESIS |
| V | MET-20 Scheduled hours at limiting resource | Value input | — | VH-01 | DEC-08 | HYPOTHESIS |
| V | MET-21 Good output rate at limiting resource | Value input | — | VH-01 | DEC-08 | HYPOTHESIS |

## How to read
- The decision column here and the "Information needed" column in `01_decision_architecture.md` carry one agreed mapping (reconciled in v0.2). Change both together.
- Value-input metrics (level V, not drawn in the diagram) trace the ROI inputs; they are not performance KPIs.
- An arrow means "is hypothesised to influence", not "causes". No arrow is evidenced.
- Plan attainment is lagging; leading metrics (time to respond, late starts, reactive share) are candidates for early warning only if validated.
- Data-trust metrics are an enabler branch: they do not move output themselves. Their value runs through better decisions (DEC-06, DEC-07), which is why VH-03 is non-financial until a mechanism is evidenced.
- Composite measures such as OEE are deferred until the component definitions are agreed. This is a RECOMMENDATION, not a statement about client practice.
- Guardrails (MET-10, MET-13, MET-16) exist to stop gaming, for example reducing "unplanned" stops by recoding them as "planned".

## Gaps and next action
Primary outcome pending G-01/G-02 (A-01). Whether additional drivers exist (material, quality holds) is UNKNOWN (PC-06, G-20). Validate branches in interviews and with data; prune any branch with no decision or data behind it. Owner: FDE team.
