# M1-02 System Boundary Map

- **Purpose:** Make explicit what is inside, at the edge of, and outside the system under investigation.
- **Audience:** FDE team, instructor, client sponsor.
- **Decision supported:** What Module 2 discovery will and will not cover.
- **Status:** DRAFT v0.2 (2026-12-30; see `06_change_log.md`). The boundary is a RECOMMENDATION pending scope confirmation (G-03).
- **Owner:** FDE team. Client owner: UNKNOWN.
- **Evidence references:** E-01..E-07, `00_input_gap_analysis.md`.

Legend: **solid box** = named in the brief (PROVIDED-FACT); **dashed box** = candidate from discovery leads or logical placeholder (not confirmed, UNKNOWN). No system listed here is confirmed to exist, to be a system of record, or to be in scope. **All arrows are dashed: no flow or hand-off is validated, so every interaction is a HYPOTHESIS** (the brief names roles, not flows).

```mermaid
flowchart LR
  subgraph EXT["Outside boundary (context, not investigated)"]
    direction TB
    X1["Customers / demand<br/>(UNKNOWN)"]:::cand
    X2["Suppliers and material supply<br/>(UNKNOWN)"]:::cand
    X3["Regulators, safety rules<br/>(UNKNOWN, G-08)"]:::cand
    X4["Financial planning and<br/>capital decisions<br/>(not in brief, UNKNOWN)"]:::cand
  end

  subgraph SYS["Inside boundary (hypothesised scope, RC)"]
    direction TB
    P["Production lines and runs<br/>(PF E-02, E-03)"]:::fact
    M["Maintenance teams<br/>(PF E-02)"]:::fact
    PL["Planning processes and targets<br/>(PF E-01, E-02)"]:::fact
    OP["Operators and shifts<br/>record downtime, reason codes<br/>(PF E-05)"]:::fact
    L["Leadership view of<br/>output and reliability<br/>(PF E-04)"]:::fact
  end

  subgraph EDGE["Boundary edge (inclusion to be decided in Module 2)"]
    direction TB
    Q["Quality and rework<br/>(lead E-06)"]:::cand
    D["Data and records:<br/>machine events, downtime log,<br/>work orders, schedules<br/>(candidate sources, UNKNOWN)"]:::cand
  end

  PL -.->|"targets, schedule (HY)"| P
  P -.->|"stops, events (HY)"| OP
  OP -.->|"coded downtime (HY)"| D
  M -.->|"repairs, prevention (HY)"| P
  P -.->|"output, delays (HY)"| L
  D -.->|"information (HY, quality UNKNOWN)"| L
  L -.->|"decisions, targets"| PL
  Q -.-> P
  X2 -.->|"material availability (HY)"| P
  X1 -.->|"demand, orders (HY)"| PL
  X3 -.-> P

  classDef fact fill:#e8f1fb,stroke:#1f4e79,stroke-width:1.5px;
  classDef cand fill:#fff,stroke:#777,stroke-dasharray:4 3;
```

## Boundary decisions (all RECOMMENDATION unless stated)
| Element | Placement | Rationale | Status |
|---|---|---|---|
| Production lines/runs | Inside | Where targets are missed (PF E-01, E-03) | Scope pending G-03 |
| Maintenance, planning, operators/shifts | Inside | Named in brief; E-05 implicates operators and shifts | Roles UNKNOWN |
| Leadership information needs | Inside | The stated request (PF E-04) | Decision-maker UNKNOWN (G-02) |
| Quality/rework | Edge | Lead only (E-06); may explain delays | Decide in Module 2 |
| Data and records | Edge | Needed to answer questions, but sources, owners and quality are unknown | Module 5 confirms |
| Customers, suppliers, regulators, capital planning | Outside | Not mentioned in the brief; could influence output but not investigated first. Supply and demand effects are not ruled out | UNKNOWN |

## Interactions at the boundary
All arrows are hypothesised, unvalidated flows (HY). They show plausible relationships between the roles named in the brief; actual hand-offs, triggers and data objects are validated in Module 2.

## Interpretation and gaps
- The map shows ownership by role, not by person; owners are UNKNOWN.
- Moving suppliers or demand inside would change the investigation. Confirm with the sponsor.
- No system names are used on purpose; MES/SCADA/ERP/CMMS remain leads.

## Next action
Confirm boundary and scope (G-03) with the sponsor. Owner: FDE team.
