# M5-02 Data Flow Diagram and Flow Register

- **Purpose:** Show how material, information, financial and event flows would move between sources, the measurement layer and users, and register each flow with producer, consumer, trigger and latency basis.
- **Audience:** FDE team, instructor, client data and security owners.
- **Decision supported:** Which flows need owner agreement first, which cross a trust boundary, and where batch is enough.
- **Status:** DRAFT v0.1 (2026-12-30). **Every flow is PROPOSED or an unvalidated journey step (M2 S-01..S-09).** No flow is observed. Boundaries follow Module 4 (TB-A to TB-D).
- **Owner:** FDE team. Flow owners: UNKNOWN.
- **Evidence:** E-03, E-05 (PROVIDED-FACT) for the existence of runs, delays and coding; everything else HYPOTHESIS or RECOMMENDATION.
- **Assumptions:** A-08, A-13, A-14.
- **Unknowns:** Frequencies, volumes, latency need, owners (G-36, G-38, G-40).
- **Next action:** Walk each flow with the owner named in `01_source_inventory.md`; mark each flow OBSERVED, CORRECTED or DROPPED. Owner: FDE team.

## Diagram
Solid lines are material flows (physical, outside the data layer). Dashed lines are proposed data flows. Dotted lines are offline or private financial flows. Labels carry the flow id.

```mermaid
flowchart LR
  subgraph TBA["TB-A Operations and business records (RC)"]
    PLAN["SRC-02 Plan and schedule"]
    EXEC["SRC-01 Runs and stops"]
    MAINT["SRC-03 Maintenance work"]
    QUAL["SRC-04 Quality and rework (assumed)"]
    REP["SRC-05 Existing reports (assumed)"]
  end
  subgraph TBB["TB-B Measurement zone (RC)"]
    ING["LC-07 Ingest and validate"]
    STORE["LC-08 Curated store"]
    MET["LC-09 Metrics"]
    SAMP["LC-10 Sampling SRC-07"]
    MON["LC-13 Monitoring"]
  end
  REF["SRC-06 Definitions and codes (TB-D)"]
  VIEW["LC-11 Views (TB-C)"]
  SHOP["Physical production: material in, product out"]
  FIN["Finance and cost inputs SRC-08, SRC-09 (offline, private)"]
  SHOP --- EXEC
  PLAN -.->|FL-01| ING
  EXEC -.->|FL-02 FL-03| ING
  MAINT -.->|FL-04| ING
  QUAL -.->|FL-05| ING
  REP -.->|FL-06| MET
  REF -.->|FL-07| ING
  ING -.->|FL-08| STORE
  STORE -.->|FL-09| MET
  STORE -.->|FL-10| SAMP
  SAMP -.->|FL-11| MET
  MET -.->|FL-12| VIEW
  ING -.->|FL-13| MON
  FIN -.->|FL-14 offline| MET
```

## Flow register
Types: **M** material, **I** information, **F** financial, **E** event. Latency basis for all rows is UNKNOWN (G-36); batch is the default (AR-09). "Boundary" uses Module 4 labels.

| FL | Type | Flow | Producer | Consumer | Objects | Trigger | Cadence (proposed) | Boundary | Interface | Evidence | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| FL-01 | I | Plan, targets and schedule changes | SRC-02 | LC-07 | DC-01 | Schedule | Batch; UNKNOWN | TB-A to TB-B | IF-02 | HYPOTHESIS (E-06 lead) | PROPOSED |
| FL-02 | E | Run start, end, quantities | SRC-01 | LC-07 | DC-01 | Schedule | Batch; UNKNOWN | TB-A to TB-B | IF-01 | HYPOTHESIS | PROPOSED |
| FL-03 | E | Stop start, end, class, reason code, shift | SRC-01 | LC-07 | DC-02 | Schedule | Batch; UNKNOWN | TB-A to TB-B | IF-01 | E-03 and E-05 (PROVIDED-FACT) support that stops are coded; flow itself HYPOTHESIS | PROPOSED |
| FL-04 | E | Maintenance request, start, end, hours | SRC-03 | LC-07 | DC-03 | Schedule | Batch; UNKNOWN | TB-A to TB-B | IF-03 | HYPOTHESIS | PROPOSED |
| FL-05 | I | Units started, passed first time, rework | SRC-04 | LC-07 | DC-04 | Schedule | Batch; UNKNOWN | TB-A to TB-B | IF-04 | ASSUMPTION (A-11) | PROPOSED (optional) |
| FL-06 | I | Selected report values for one period | SRC-05 | LC-09 | DC-07 | Per comparison | Occasional | TB-A to TB-B | IF-11 | ASSUMPTION (A-12) | PROPOSED (optional) |
| FL-07 | I | Approved code lists, resource list, shift calendar, definition versions | SRC-06 | LC-07, LC-09 | DC-05 | On approved change; each load | Event plus per-load check | TB-D to TB-B | IF-05, IF-14 | RECOMMENDATION | PROPOSED |
| FL-08 | I | Conformed run, stop, maintenance (and quality) data | LC-07 | LC-08 | DC-01..DC-04 | After successful load | Same as source batch | within TB-B | IF-06 | RECOMMENDATION | PROPOSED |
| FL-09 | I | Inputs for metric computation | LC-08 | LC-09 | DC-01..DC-05 | After load or re-run | Per load | within TB-B | IF-07 | RECOMMENDATION | PROPOSED |
| FL-10 | I | Masked stop sample for re-coding | LC-08 | LC-10 | DC-02 (masked) | Per sampling round | Occasional | within TB-B | IF-09a | RECOMMENDATION; needs G-10, G-47 | PROPOSED, gated |
| FL-11 | I | Re-coding results | LC-10 | LC-09 | DC-06 | After a round | Occasional | within TB-B | IF-09b | RECOMMENDATION | PROPOSED |
| FL-12 | I | Metric results to role views (shift level hidden) | LC-09 | LC-11 | DC-08 | After metric run | Metric cadence UNKNOWN | TB-B to TB-C | IF-08 | RECOMMENDATION; K-02 | PROPOSED |
| FL-13 | E | Load status, counts, freshness, alerts | LC-07, 08, 09 | LC-13 | DO-09 | Each run | Each run | within TB-B | IF-12 | RECOMMENDATION | PROPOSED |
| FL-14 | F | Margin, labour rate, avoidable cost, buffer value, reporting effort | Finance and process owners | ROI model (offline) | Private inputs | When model is run | Ad hoc | Outside repository (D-M3-07) | none | UNKNOWN; AP-01..AP-21 blank | OFFLINE, private |
| FL-15 | M | Material and product through the line (including rework loop and buffers) | Physical production | Physical production | none (not digitised by this design) | n/a | n/a | n/a | none | E-03 (runs, delays) only | OUT OF DATA SCOPE; shown for context |

## Flow observations
- **Batch is justified by absence of evidence for anything faster.** Decision latency per decision is UNKNOWN (G-36), so no event or streaming flow is proposed. Stop events (FL-03) are event-type data but are moved in batch.
- **Critical path:** FL-03 and FL-02 carry the main metrics (MET-04 to MET-07, MET-01); FL-07 decides whether they mean anything (definitions and codes).
- **Privacy-gated flows:** FL-10 and any use of shift in FL-03/FL-12 (K-02, ADR-002).
- **Flow with no source evidence at all:** FL-05, FL-06 (assumptions) and FL-14 (private).

## Gaps
Whether FL-02 and FL-03 come from one record or two, whether stops carry run ids (G-45), and whether any flow already exists. All UNKNOWN.
