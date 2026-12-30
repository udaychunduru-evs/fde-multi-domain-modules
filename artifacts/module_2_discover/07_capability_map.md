# M2-07 Capability Map

- **Purpose:** Describe the business capabilities needed to deliver reliable output and a trusted view of it, independent of systems or organization.
- **Audience:** FDE team, instructor, sponsor.
- **Decision supported:** Which capabilities may be weak or missing and need investigation; input to Module 3 decisions and Module 4 architecture.
- **Status:** DRAFT v0.2 (2026-12-30; see 13_change_log.md). The capability list is a RECOMMENDATION derived from the brief's wording. **Maturity of every capability is UNKNOWN** and is not scored.
- **Owner:** FDE team. Client capability owners: UNKNOWN (G-04).
- **Evidence references:** E-02 (production, maintenance, planning exist), E-04, E-05.

```mermaid
flowchart TB
  subgraph PLAN["Plan"]
    CAP1["CAP-1 Production planning and target setting"]
    CAP2["CAP-2 Scheduling and run release"]
  end
  subgraph DO["Execute"]
    CAP3["CAP-3 Production execution and changeover"]
    CAP4["CAP-4 Equipment maintenance (reactive and preventive)"]
    CAP5["CAP-5 Quality and rework management"]
  end
  subgraph KNOW["Know"]
    CAP6["CAP-6 Downtime capture and classification (E-05)"]
    CAP7["CAP-7 Performance measurement and reporting"]
    CAP8["CAP-8 Master and reference data (codes, machines, shifts)"]
  end
  subgraph GOV["Govern"]
    CAP9["CAP-9 Definitions, training and data governance"]
    CAP10["CAP-10 Continuous improvement and decision-making"]
  end
  CAP1 -.-> CAP2 -.-> CAP3
  CAP3 -.-> CAP6
  CAP4 -.-> CAP6
  CAP6 -.-> CAP7 -.-> CAP10
  CAP8 -.-> CAP6
  CAP9 -.-> CAP6
  CAP10 -.-> CAP1
```

## Capability table
| ID | Capability | Needed for | Existence basis | Maturity | Linked hypotheses | Evidence needed |
|---|---|---|---|---|---|---|
| CAP-1 | Production planning and target setting | Realistic targets | PF E-02 ("planning processes") | UNKNOWN | H-04, R2 | Target method, plan basis |
| CAP-2 | Scheduling and run release | Stable schedules | HY | UNKNOWN | H-02, R2 | Schedule change practice |
| CAP-3 | Production execution and changeover | Run delivery | PF E-02 ("production lines") | UNKNOWN | H-01, H-02 | Run records; changeover practice |
| CAP-4 | Equipment maintenance | Reliability | PF E-02 | UNKNOWN | H-01, R1 | Work-order mix |
| CAP-5 | Quality and rework management | Output and delay | Lead only, E-06 | UNKNOWN | H-02 | Rework recording |
| CAP-6 | Downtime capture and classification | Attribution of loss | PF that coding is used and inconsistent, E-05 | Inconsistent coding stated (E-05); maturity UNKNOWN | H-03, R3 | Coding observation, re-coding sample |
| CAP-7 | Performance measurement and reporting | Leaders' view | PF E-04 need; current state UNKNOWN | UNKNOWN | H-05 | Existing reports (G-09) |
| CAP-8 | Master and reference data | Consistent identifiers and codes | Lead only (machine/shift IDs, codes, E-06) | UNKNOWN | H-03, H-05 | Identifier and code-list review |
| CAP-9 | Definitions, training and data governance | Consistent coding | HY | UNKNOWN | H-03 | Definition documents; training (G-17) |
| CAP-10 | Continuous improvement and decision-making | Acting on causes | HY | UNKNOWN | R3, B1 leg | Decision routes (G-19) |

## Interpretation
- A capability is something the organization must be able to do, not a team or tool. Boxes are not a statement of current performance.
- The only capability with a stated problem is CAP-6 (inconsistent coding, E-05). Others may be weak; that is untested.
- **Do not read the map as a heat map.** No maturity has been assessed.

## Gaps and next action
Assess maturity per capability against evidence from interviews and records (e.g. documented, followed, measured). Do not assign scores without evidence. Owner: FDE team.
