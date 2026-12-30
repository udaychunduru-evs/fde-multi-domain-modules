# M4-03 Application Landscape

- **Purpose:** List the logical components, their status (confirmed, candidate or placeholder), purpose, ownership and the requirements they satisfy.
- **Audience:** FDE team, instructor, client architects.
- **Decision supported:** Which functions must exist, which may already exist (to be reused), and which are new.
- **Status:** DRAFT v0.2 (2026-12-30; fixes from `06_validation_review.md`, see `07_change_log.md`). **0 components are CONFIRMED.** 3 are CANDIDATE-EXISTING (LC-01 to LC-03, leads from the brief), 2 are ASSUMPTION (LC-04, LC-05; existence not in the brief), 7 LOGICAL-NEW, 1 LOGICAL cross-cutting (LC-12) and 1 LOGICAL-DEFERRED (14 in total). No build, buy or reuse choice is made (G-39).
- **Owner:** FDE team. Component owners: UNKNOWN (G-38).
- **Evidence references:** E-05, E-06; `01_architecture_requirements.md`; `02_system_context_diagram.md`.

```mermaid
flowchart TB
  subgraph SRC["Source records (CANDIDATE-EXISTING or ASSUMPTION)"]
    LC01["LC-01 Production execution records"]
    LC02["LC-02 Planning and schedule records"]
    LC03["LC-03 Maintenance work records"]
    LC04["LC-04 Quality and rework records"]
    LC05["LC-05 Existing performance reports"]
  end
  subgraph INT["Integration (LOGICAL-NEW)"]
    LC07["LC-07 Ingestion and integration"]
  end
  subgraph DATA["Data and metrics (LOGICAL-NEW)"]
    LC08["LC-08 Curated measurement store"]
    LC09["LC-09 Metric computation"]
    LC10["LC-10 Coding-consistency sampling and review"]
  end
  subgraph CONS["Consumption (LOGICAL-NEW)"]
    LC11["LC-11 Role-based views"]
  end
  subgraph CROSS["Cross-cutting (LOGICAL)"]
    LC06["LC-06 Reference data and definitions registry"]
    LC12["LC-12 Identity, access and audit"]
    LC13["LC-13 Observability and data-quality monitoring"]
  end
  LC14["LC-14 Analytics workspace (LOGICAL-DEFERRED, Module 6)"]

  SRC -.-> INT -.-> DATA -.-> CONS
  CROSS -.-> INT
  CROSS -.-> DATA
  CROSS -.-> CONS
  DATA -.-> LC14
```

## Component register
| ID | Component (function, not product) | Status | Purpose | Candidate existing counterpart | Requirements | Owner | Build / buy / reuse | Open question |
|---|---|---|---|---|---|---|---|---|
| LC-01 | Production execution records | CANDIDATE-EXISTING | Source of run actuals and stop events | Lead only: MES/SCADA-type records (E-06) | AR-01, AR-02 | UNKNOWN | Not applicable (existing) | Does it exist, what is recorded, is it the system of record? (G-31, G-13) |
| LC-02 | Planning and schedule records | CANDIDATE-EXISTING | Source of plans, targets, schedule changes | Lead only: ERP-type records | AR-01 | UNKNOWN | Not applicable | Where are plans and changes recorded? (G-12) |
| LC-03 | Maintenance work records | CANDIDATE-EXISTING | Source of work orders | Lead only: CMMS-type records | AR-03 | UNKNOWN | Not applicable | Reactive/preventive taxonomy? (G-14) |
| LC-04 | Quality and rework records | ASSUMPTION (A-11) | Source of yield and rework | Lead only: quality/rework records | AR-16 (guardrail MET-10) | UNKNOWN | Not applicable | Linked to runs? (G-20) |
| LC-05 | Existing performance reports | ASSUMPTION (A-12) | As-is reports for agreement checks | UNKNOWN | AR-10 (MET-14, 15; IF-11) | UNKNOWN | Not applicable | Which reports and tools? (G-09, G-32) |
| LC-06 | Reference data and definitions registry | LOGICAL-NEW | Holds versioned code list, resources, shifts, planned/unplanned and scheduled-time definitions | May already exist as a code list (E-05 implies one) | AR-04, AR-05 | UNKNOWN (definition approver, G-28) | UNKNOWN | Where does the code list live and who changes it? |
| LC-07 | Ingestion and integration | LOGICAL-NEW | Scheduled read-only extraction, validation, quarantine, load | UNKNOWN | AR-01..AR-03, AR-08, AR-09, AR-12, AR-14 | UNKNOWN | UNKNOWN | Extraction methods allowed? (G-33) |
| LC-08 | Curated measurement store | LOGICAL-NEW | Conformed run, stop, maintenance data with lineage, history and definition versions | UNKNOWN | AR-01..AR-03, AR-05, AR-08, AR-10, AR-12, AR-15 | UNKNOWN | UNKNOWN | Hosting, residency, retention? (G-35) |
| LC-09 | Metric computation | LOGICAL-NEW | Applies agreed definitions to produce metric results, versioned and reproducible | UNKNOWN | AR-05, AR-10 | UNKNOWN | UNKNOWN | Definition ownership (G-28) |
| LC-10 | Coding-consistency sampling and review | LOGICAL-NEW | Draws masked samples, records independent re-coding, reports MET-12 and MET-13 | May start as a manual, offline process (M1 mini-redesign) | AR-06 | UNKNOWN | UNKNOWN | Who recodes, under what consent and labour terms? (G-10, G-18) |
| LC-11 | Role-based views | LOGICAL-NEW | Supplies each decision's metrics to its role | May reuse existing reporting tools | AR-07, AR-08, AR-11 | UNKNOWN | UNKNOWN | Existing tools? (G-32) |
| LC-12 | Identity, access and audit | LOGICAL (cross-cutting) | Authentication, role-based access, audit log | UNKNOWN | AR-08, AR-11, AR-15 | UNKNOWN | UNKNOWN | Standards? (G-34) |
| LC-13 | Observability and data-quality monitoring | LOGICAL-NEW | Freshness, completeness, reconciliation, lineage checks, alerts | UNKNOWN | AR-10, AR-13 | UNKNOWN | UNKNOWN | Alert ownership (G-38) |
| LC-14 | Analytics workspace | LOGICAL-DEFERRED | Possible home for Module 6 analysis; not designed now | UNKNOWN | none yet | UNKNOWN | UNKNOWN | Decided in Module 6 after baseline |

## Capability coverage (traceability from Module 2)
| Capability | Components that serve it | Note |
|---|---|---|
| CAP-1, CAP-2 planning and scheduling | LC-02, LC-07..LC-11 | The solution reads and reports; it does not plan |
| CAP-3 execution, CAP-4 maintenance, CAP-5 quality | LC-01, LC-03, LC-04 | Sources only; no change to operations systems |
| CAP-6 downtime capture and classification | LC-06, LC-10 (and LC-01 as source) | Improvement is governance and sampling first |
| CAP-7 performance reporting | LC-09, LC-11 | |
| CAP-8 master and reference data, CAP-9 definitions and governance | LC-06 | |
| CAP-10 improvement and decision-making | LC-11, LC-13 | Decisions stay with people |

## Interpretation and gaps
- A **placeholder is not a project**. Several functions (LC-06, LC-10, LC-11, LC-12) may be served by existing tools or by manual steps.
- Existence, owner, system-of-record status, access and quality of every source are UNKNOWN (G-31). Module 5 turns this into a source inventory.
- Cost, effort and build/buy/reuse are not estimated.

## Next action
Confirm which components exist; assign owners (G-38); mark any component CONFIRMED only with client evidence. Owner: FDE team.
