# M2-02 Stakeholder Map

- **Purpose:** Identify who is affected by, performs, decides or influences the process, and how to engage them.
- **Audience:** FDE team, instructor.
- **Decision supported:** Who to interview first and who must approve access and findings.
- **Status:** DRAFT v0.1 (2026-12-30).
- **Owner:** FDE team. Client owner: UNKNOWN.
- **Evidence references:** E-02, E-04, E-05; M1 canvas section 3; `00_input_gap_analysis.md`.

Roles only. No individuals, headcounts or titles are known. Influence, interest and attitude are **UNKNOWN** and are deliberately not scored. Engagement priority is a RECOMMENDATION.

## Stakeholder register
| ID | Role | Existence basis | Likely stake or involvement | Decision rights | Priority (RC) | First question |
|---|---|---|---|---|---|---|
| SH-01 | Leaders / sponsor | PF, E-04 | Want a clearer view of output and reliability | UNKNOWN | 1 | What decision will this view change? (G-02) |
| SH-02 | Production management (plant/line level) | HY, implied by "production lines" E-02 | Own run delivery; role in target setting UNKNOWN | UNKNOWN | 1 | Who owns output, and what is the target? (G-01, G-04) |
| SH-03 | Production planning/scheduling | PF, E-02 ("planning processes") | Schedules, release, replanning | UNKNOWN | 1 | How is a run planned and re-planned? (G-12) |
| SH-04 | Shift supervisors | HY ("across shifts" E-05) | Shift handover, coding oversight | UNKNOWN | 1 | How do shifts code and hand over? (G-11, G-13) |
| SH-05 | Operators (all shifts) | PF, E-05 | Run the lines; use reason codes | UNKNOWN | 1 | What do you record when a line stops, and how? (G-13) |
| SH-06 | Maintenance teams (technicians and planners) | PF, E-02 | Respond to stops; preventive work | UNKNOWN | 1 | How are stops requested and prioritised? (G-14) |
| SH-07 | Quality / rework | Lead only, E-06 | Rejects, rework, holds | UNKNOWN | 2 | How are rework and rejects tied to runs? (G-20) |
| SH-08 | Data and system owners (OT/IT, reporting) | Lead only, E-06 | Own records, definitions, extracts | UNKNOWN | 1 | What records exist and who owns them? (Module 5 input) |
| SH-09 | Privacy, safety, HR/labour representatives | HY: operator data may be personal (G-10) | Approve access, consent, retention | UNKNOWN | 1 | What is permitted for operator- and shift-level data? (G-18) |
| SH-10 | Materials/supply planning | HY, outside boundary (M1) | Material availability for runs | UNKNOWN | 3 | Does material availability delay runs? |
| SH-11 | Finance / capital planning | HY, outside boundary (M1) | Targets, investment | UNKNOWN | 3 | Defer unless the sponsor places it in scope |

## Relationship view
All links are hypotheses; solid vs dashed carry no meaning beyond that.

```mermaid
flowchart LR
  SH01["SH-01 Leaders / sponsor"]
  SH02["SH-02 Production management"]
  SH03["SH-03 Planning"]
  SH04["SH-04 Shift supervisors"]
  SH05["SH-05 Operators"]
  SH06["SH-06 Maintenance"]
  SH07["SH-07 Quality (lead)"]
  SH08["SH-08 Data / system owners (lead)"]
  SH09["SH-09 Privacy, safety, labour"]

  SH01 -.->|"asks for view; sets expectations (HY)"| SH02
  SH02 -.-> SH03
  SH02 -.-> SH04
  SH04 -.-> SH05
  SH05 -.->|"stop requests (HY)"| SH06
  SH05 -.->|"coded downtime (HY, E-05)"| SH08
  SH08 -.->|"reports (HY)"| SH01
  SH09 -.->|"approves access (RC)"| SH05
  SH07 -.-> SH02
```

## Engagement approach (RECOMMENDATION)
| Group | Approach |
|---|---|
| Sponsor and production management | Early framing session; confirm scope, target, decision |
| Operators and supervisors | Point-of-work conversations on every shift, with a non-attribution statement; not a performance review |
| Maintenance and planning | Walk-through of a sample stop and a sample re-plan |
| Data owners | Request definitions, code list and masked extracts; confirm system-of-record status for Module 5 |
| Privacy, safety, labour | Engage before collecting operator-level evidence |

## Gaps
- Names, titles, headcount, influence, interest and attitude: UNKNOWN.
- Whether SH-04 and SH-07 to SH-11 exist as separate roles: UNKNOWN.
- Who may authorize interviews (G-18).

## Next action
Confirm role list with sponsor; add real role names (not individuals) once provided. Owner: FDE team.
