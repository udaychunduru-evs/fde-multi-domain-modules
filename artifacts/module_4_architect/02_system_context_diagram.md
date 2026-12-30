# M4-02 System Context Diagram

- **Purpose:** Show the solution boundary, the people who use it, the existing systems and records it would draw on, and the trust boundaries between them.
- **Audience:** FDE team, instructor, client architects and security.
- **Decision supported:** What is inside the solution, what is outside, and where data crosses a trust boundary.
- **Status:** DRAFT v0.2 (2026-12-30; fixes from `06_validation_review.md`, see `07_change_log.md`). **Technology-neutral. No system is confirmed. All flows are proposed (dashed).** Trust boundaries are RECOMMENDATION (network and security reality UNKNOWN, G-33).
- **Owner:** FDE team. Client owners: UNKNOWN.
- **Evidence references:** E-02, E-04, E-05, E-06; `01_architecture_requirements.md`; Module 2 stakeholders SH-01..SH-09.

Legend: **solid blue boxes** = logical components of the proposed solution (LOGICAL-NEW). **Dashed grey boxes** = CANDIDATE-EXISTING (leads from the brief; may not exist) or ASSUMPTION (LC-04, LC-05; not in the brief). People are roles (SH- IDs). Nothing here is a vendor or product.

```mermaid
flowchart LR
  subgraph USERS["Users (roles, not individuals)"]
    U1["SH-01 Leaders"]
    U2["SH-02/03 Production management and planning"]
    U3["SH-04/05 Supervisors and operators"]
    U4["SH-06 Maintenance"]
    U5["SH-08 Data and system owners"]
    U6["SH-09 Privacy, safety, labour"]
  end

  subgraph TBC["TB-C Consumption zone (RC)"]
    LC11["LC-11 Role-based views"]
  end

  subgraph TBB["TB-B Measurement zone (RC)"]
    LC07["LC-07 Ingestion and integration"]
    LC08["LC-08 Curated measurement store"]
    LC09["LC-09 Metric computation"]
    LC10["LC-10 Coding-consistency sampling and review"]
    LC13["LC-13 Observability and data-quality monitoring"]
  end

  subgraph TBD["TB-D Governance (RC)"]
    LC06["LC-06 Reference data and definitions registry"]
    LC12["LC-12 Identity, access and audit"]
  end

  subgraph TBA["TB-A Operations zone (RC): sources, read-only"]
    LC01["LC-01 Production execution records"]
    LC02["LC-02 Planning and schedule records"]
    LC03["LC-03 Maintenance work records"]
    LC04["LC-04 Quality and rework records"]
    LC05["LC-05 Existing performance reports"]
  end

  LC01 -.->|"IF-01"| LC07
  LC02 -.->|"IF-02"| LC07
  LC03 -.->|"IF-03"| LC07
  LC04 -.->|"IF-04"| LC07
  LC05 -.->|"IF-11 sample comparison"| LC09
  LC06 -.->|"IF-05"| LC09
  LC06 -.->|"IF-05"| LC07
  LC07 -.->|"IF-06"| LC08
  LC08 -.->|"IF-07"| LC09
  LC09 -.->|"IF-08"| LC11
  LC08 -.->|"IF-09a masked sample"| LC10
  LC10 -.->|"IF-09b results"| LC09
  LC11 -.->|"IF-10"| U1
  LC11 -.-> U2
  LC11 -.-> U3
  LC11 -.-> U4
  U5 -.->|"IF-14 definitions, code list"| LC06
  U6 -.->|"IF-15 approves access and purpose"| LC12
  LC12 -.->|"IF-13"| LC11
  LC07 -.->|"IF-12"| LC13
  LC08 -.->|"IF-12"| LC13
  LC09 -.->|"IF-12"| LC13

  classDef logical fill:#e8f1fb,stroke:#1f4e79,stroke-width:1.5px;
  classDef cand fill:#fff,stroke:#777,stroke-dasharray:4 3;
  class LC06,LC07,LC08,LC09,LC10,LC11,LC12,LC13 logical;
  class LC01,LC02,LC03,LC04,LC05 cand;
```

## Trust boundaries (RECOMMENDATION)
| Boundary | Contains | Crossing rule (proposed) | Open point |
|---|---|---|---|
| TB-A Operations zone | Existing records and systems that run production, planning and maintenance | Outbound extraction only, **read-only**, least privilege; nothing is written back (AR-14) | Network segmentation, allowed protocols and extraction windows UNKNOWN (G-33) |
| TB-B Measurement zone | Ingestion, curated store, metric computation, sampling, monitoring | Receives only the fields needed; no operator identity (AR-08, ADR-002); no inbound path to TB-A | Hosting, residency, retention UNKNOWN (G-35) |
| TB-C Consumption zone | Role-based views | Users authenticate; views enforce role and purpose (AR-07, AR-11) | Identity standard UNKNOWN (G-34) |
| TB-D Governance | Definitions registry; identity, access and audit | Changes to definitions are approved and versioned (AR-04); access decisions logged | Definition owner and approver UNKNOWN (G-28, G-38) |

## Interpretation and gaps
- Boxes are **functions**. Each may be fulfilled by something that already exists; that is a Module 5 and ADR question, not decided here.
- The dashed grey sources are leads: the brief names MES, SCADA, ERP and CMMS as possible sources (E-06), which this map shows only as kinds of record. Whether they exist, what they hold and who owns them is UNKNOWN (G-31).
- LC-05 (existing reports) is shown only as a comparison input for report-agreement measures (MET-14).
- No sizing, hosting or product is implied. No external parties (customers, suppliers, regulators) are modelled; they are outside the Module 1 boundary.

## Next action
Confirm which sources exist and the zone structure with client IT/OT and security (G-31, G-33, G-34, G-35). Owner: FDE team.
