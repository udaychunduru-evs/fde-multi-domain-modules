# M2-08 SIPOC

- **Purpose:** Summarise suppliers, inputs, process, outputs and customers at a high level to align on scope and interfaces.
- **Audience:** FDE team, instructor, sponsor.
- **Decision supported:** Boundary of the process under study; who supplies and consumes information at each stage.
- **Status:** DRAFT v0.1 (2026-12-30). **Rows are HYPOTHESIS** unless marked PF. Suppliers and customers are role-level candidates.
- **Owner:** FDE team. Process owner: UNKNOWN (G-04).
- **Evidence references:** E-01..E-05; process steps in `06_journey_map.md`.

## Process scope
Start: a production plan or target exists (S-01). End: results are reviewed and acted on (S-09). Boundary consistent with M1 `02_system_boundary_map.md`.

## SIPOC table
| Suppliers (candidate roles) | Inputs | Process (steps) | Outputs | Customers (candidate roles) |
|---|---|---|---|---|
| Leaders, demand/materials planning (UNKNOWN) | Targets, demand and capacity information | S-01 Plan and set target | Production plan, targets | Planning, production management |
| Planning | Plan; equipment and material status | S-02 Schedule and release run | Released run | Line teams |
| Planning, maintenance, materials supply (UNKNOWN) | Released run, equipment, material | S-03 Start and execute run | Output; run status | Quality, planning, leaders |
| Operators | Running line, stop detection | S-04 Stop occurs | Stop event | Maintenance, record owners |
| Maintenance | Stop request and information | S-05 Respond and repair | Restored equipment, work record | Operators, planning |
| Operators, supervisors (PF E-05) | Stop details; code list (existence PF E-05, content UNKNOWN) | S-06 Code and record downtime | Downtime record | Reporting, maintenance, leaders |
| Operators, supervisors | Run status, repair status | S-07 Restart, complete, close | Completed run record | Quality, planning, reporting |
| Record and data owners (UNKNOWN) | Run and downtime records | S-08 Report and review | Reports | Leaders, production management |
| Leaders | Reports | S-09 Decide and act | Re-plans, maintenance actions, target changes | Planning, maintenance, production |

## Metrics linked to outputs (names only; formulas are Module 3)
Output vs plan; delay incidence; stop incidence and duration; coding consistency; report agreement. No definitions or values are set here.

## Interpretation and gaps
- SIPOC fixes scope and handoffs, not performance.
- Who supplies targets and demand (S-01) is UNKNOWN; materials supply is outside the M1 boundary.
- Customers of the final output (market, downstream process) are not in the brief and are excluded.

## Next action
Validate suppliers and customers per step in interviews; update. Owner: FDE team.
