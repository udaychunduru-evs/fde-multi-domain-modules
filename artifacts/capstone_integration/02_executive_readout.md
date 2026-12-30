# INT-02 Executive Readout: Production Reliability and Downtime

- **Purpose:** Give the sponsor a plain account of what the engagement established, what it did not, what is recommended, and what is needed to proceed.
- **Audience:** Client sponsor and leadership (names UNKNOWN); instructor.
- **Decision supported:** Whether to authorise Phase 0 (evidence and approvals) and the first workstream (definitions and coding consistency).
- **Status:** DRAFT v0.1 (2026-12-30). Hypothesis-level: **no client data was available.** Nothing here is a finding about your plant.
- **Owner:** FDE team. Sponsor: UNKNOWN.
- **Evidence:** Five statements from the brief (E-01 to E-05). All else is HYPOTHESIS, ASSUMPTION or UNKNOWN.
- **Assumptions:** The brief is accurate.
- **Unknowns:** Targets, volumes, systems, owners, costs, baselines (see `03_client_asks.md`).
- **Next action:** Sponsor confirms Tier 1 answers; team starts Phase 0.

## The situation (what we were told)
Production targets are being missed. Runs vary, with delays and interruptions. Leaders want a clearer view of what drives output and reliability. And operators record downtime reasons inconsistently across shifts. That is all the evidence we have.

## What we did
We framed the problem, mapped who decides what, defined candidate measures, sketched a minimal data and systems design, assessed data readiness, and examined whether prediction is worthwhile. We named assumptions and unknowns throughout and invented no figures, systems or results.

## What we can say
1. **The first problem is measurement, not prediction.** If downtime reasons are not coded consistently, no report, comparison or model built on them can be trusted. This is the one data-quality issue we know of.
2. **A small, careful measurement capability is the likely next step**, but only after definitions are agreed and the data sources are confirmed. We propose a read-only, scheduled, low-disturbance design that collects no operator identity.
3. **Machine learning is not justified now.** There is no history we can rely on, no defined action after a warning, and no cost of a false alarm. We have set out what must be true first (ten entry conditions, none met).
4. **We cannot yet state any benefit.** Savings, cost and payback depend on figures only your finance and operations teams hold. We have not estimated them.

## What we cannot say
We cannot say how large the problem is, which lines or shifts are worse, whether any system holds usable data, what the solution would cost, or whether prediction would help.

## What we recommend
| Phase | Purpose | Go forward when |
|---|---|---|
| 0 Evidence and approvals | Name the sponsor and owners; get privacy approval; confirm sources; receive a small masked data sample | Owners named; approvals recorded; sample received |
| 1 Definitions and coding | Agree what counts as planned and unplanned downtime; measure how consistent coding is; set the first baselines | Definitions agreed; baselines measured |
| 2 Measurement layer | Build a thin, read-only, scheduled reporting layer for the agreed measures | Sources confirmed; data usable; hosting and retention rules known |
| 3 Use and track benefits | Put the measures in front of decision-makers; track benefits against baselines; re-run the value case with private figures | Measures trusted by users |
| 4 Analytics (optional) | Consider forecasting or stop-risk ranking | All ten entry conditions met; shadow period first |
We do not recommend real-time streaming, replacing systems, comparing operators or shifts, or predicting the cause of stops.

## What we need from you
1. A named sponsor and the target definition.
2. Owners for the downtime code list, the data sources, privacy approval and security.
3. The downtime code list and any operator guidance.
4. A masked sample of runs, stops and maintenance, once privacy approval is in place.
5. A private route for the financial figures.
Full question list: `03_client_asks.md` (19 questions, in three tiers).

## Risks to note
| Risk | Why it matters |
|---|---|
| Coding cannot be agreed quickly | Everything downstream waits on it |
| Privacy or labour concerns about shift-level data | Could limit what can be measured |
| Sources cannot be read without disturbing operations | Would change the design |
| Pressure to show benefit early | There is no baseline; early numbers would be invented |

## Decision requested
Authorise Phase 0 and name the sponsor and owners. No investment decision is requested or possible yet.
