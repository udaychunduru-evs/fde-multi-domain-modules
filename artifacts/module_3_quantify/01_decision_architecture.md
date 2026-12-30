# M3-01 Decision Architecture Map

- **Purpose:** Identify the decisions that must improve, who takes them, how often, with what information, and which KPI each decision uses.
- **Audience:** FDE team, instructor, sponsor.
- **Decision supported:** Which decisions and KPIs Module 3 should measure first, and the traceability from business outcome to workflow step to KPI.
- **Status:** DRAFT v0.2 (2026-12-30; see 10_change_log.md). **The decision list is a HYPOTHESIS** derived from the Module 2 journey (itself unvalidated). Decision-makers, cadence and current information are UNKNOWN.
- **Owner:** FDE team. Decision owners: UNKNOWN (G-02, G-04, G-19).
- **Evidence references:** E-01..E-05; `module_2_discover/06_journey_map.md`, `05_personas.md`, `07_capability_map.md`; M1 outcome A-01.

Business outcome (RECOMMENDATION pending G-01/G-02): **production targets are met more consistently**, with leaders having a trusted view of what affects output and reliability (E-01, E-04).

```mermaid
flowchart LR
  OUT["Outcome: targets met more consistently<br/>(RC, pending G-01, G-02)"]
  DEC1["DEC-01 Set targets and plan basis"]
  DEC2["DEC-02 Release, sequence, re-plan runs"]
  DEC3["DEC-03 Prioritise and dispatch stop response"]
  DEC4["DEC-04 Balance reactive vs preventive maintenance"]
  DEC5["DEC-05 Intervene when a run is at risk"]
  DEC6["DEC-06 Define and govern downtime codes"]
  DEC7["DEC-07 Review performance, choose improvement focus"]
  DEC8["DEC-08 Approve investment in measurement or analytics"]
  KPI["KPI set (see 02_kpi_tree.md)"]

  DEC1 -.-> OUT
  DEC2 -.-> OUT
  DEC3 -.-> OUT
  DEC4 -.-> OUT
  DEC5 -.-> OUT
  DEC6 -.->|"enables trusted data"| DEC7
  DEC7 -.-> OUT
  DEC8 -.-> DEC7
  KPI -.->|"informs"| DEC1
  KPI -.-> DEC2
  KPI -.-> DEC3
  KPI -.-> DEC4
  KPI -.-> DEC5
  KPI -.-> DEC7
```
All links are hypotheses.

## Decision register
| ID | Decision | Candidate decision-maker (HY) | Cadence | Trigger | Journey step / persona | Information needed (KPI) | Today's information source | Hypothesised weakness | Label |
|---|---|---|---|---|---|---|---|---|---|
| DEC-01 | Set targets and the plan basis | Leaders, planning (SH-01, SH-03) | UNKNOWN | Planning cycle | S-01 / P-01, P-04 | MET-01, MET-04, MET-11 | UNKNOWN | Targets may assume availability not achieved (H-04, CAP-1) | HYPOTHESIS |
| DEC-02 | Release, sequence and re-plan runs | Planning, production management (SH-02, SH-03) | UNKNOWN | Schedule period; disruption | S-02 / P-04 | MET-02, MET-03, MET-09 | UNKNOWN | Re-plans may reflect unreliable equipment (R2) | HYPOTHESIS |
| DEC-03 | Prioritise and dispatch stop response | Maintenance, supervisors (SH-04, SH-06) | UNKNOWN | Stop event | S-04, S-05 / P-03 | MET-05, MET-06, MET-07 | UNKNOWN | Poor stop information slows response (DP-05) | HYPOTHESIS |
| DEC-04 | Balance reactive and preventive maintenance | Maintenance planners (SH-06) | UNKNOWN | Maintenance planning cycle | S-05 / P-03 | MET-04, MET-08 | UNKNOWN | Reactive load crowds out prevention (R1) | HYPOTHESIS |
| DEC-05 | Intervene when a run is at risk | Supervisors, production management (SH-02, SH-04) | UNKNOWN | In-run signal | S-03 / P-02 | MET-01, MET-03, MET-05, MET-10, MET-11 | UNKNOWN | Risk seen late or not at all (G-19) | HYPOTHESIS |
| DEC-06 | Define and govern downtime codes, then train | Production, maintenance, data owners (SH-02, SH-06, SH-08) | UNKNOWN | Definition review | S-06 / P-02 | MET-12, MET-13 | UNKNOWN | Ambiguous definitions (PC-04). **Definitions come before training or comparison (K-02).** | HYPOTHESIS |
| DEC-07 | Review performance and choose the improvement focus | Leaders, production management (SH-01, SH-02) | UNKNOWN | Reporting cycle | S-08, S-09 / P-01 | MET-01, MET-04, MET-10, MET-14, MET-15, MET-16 | UNKNOWN | Reports may disagree or lag (H-05) | HYPOTHESIS |
| DEC-08 | Approve investment in measurement or analytics | Leaders, finance (SH-01; finance UNKNOWN) | UNKNOWN | Business case | S-09 | ROI model (`07_roi_model.md`); value inputs MET-17 to MET-21 | UNKNOWN | No baseline to support a case (H-R4) | HYPOTHESIS |

## Decision quality questions (for Phase 1 interviews)
For each decision: who takes it, on what information, how late, with what options, what happens if wrong, and how would anyone know it was better. These replace the "Hypothesised weakness" column when answered.

## Interpretation and gaps
- A decision here is a choice someone makes, not a process step. Improving a decision means better information, earlier information or better options.
- DEC-06 is a governance decision that gates the others: duration-based KPIs are unreliable until it is made.
- Decision-makers, cadence and information sources are UNKNOWN throughout (G-19).

## Next action
Validate the list in leader and planning interviews (Guides A and B); drop, merge or add decisions. Owner: FDE team.
