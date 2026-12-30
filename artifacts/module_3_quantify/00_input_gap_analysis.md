# M3-00 Input Gap Analysis (pre-draft check)

- **Purpose:** Before drafting Module 3, state what can and cannot be quantified from the evidence on hand, and what must not be claimed.
- **Audience:** FDE team, instructor.
- **Status:** DRAFT v0.1 (2026-12-30).
- **Owner:** FDE team (drafted by Claude Code). Client finance and process owners: UNKNOWN.
- **Inputs used:** Approved Module 1 v0.2 and Module 2 v0.2 (both approved with accepted gaps), `inputs/business_problem.md`. Synthetic files in `data/synthetic/` are generic and not manufacturing-shaped; they are **not used** as evidence (SYNTHETIC-DATA, never client evidence).

## 1. Critical limitation
**No quantitative evidence exists.** The repository holds no run data, stop records, work orders, targets, costs, prices, margins, volumes or financial rules. The brief states qualitatively that targets are missed (E-01) and that reason codes are inconsistent (E-05).

Consequences for this module:
1. **Every baseline is UNKNOWN** (only two qualitative baselines exist: E-01 and E-05).
2. **No financial figure is stated anywhere.** Unit economics, ROI and benefits are **structures with empty, editable inputs**, plus formulas, so a figure appears only when a client-sourced input is entered and labelled.
3. **Metric definitions are PROPOSED, not agreed.** Several depend on definitions not yet agreed with the client (planned vs unplanned stop, scheduled start and end, "run complete"). The facilitator complication (K-02) says to validate definitions and coding before comparing performance.
4. The Module 3 gate ("metric definitions and baselines traceable; assumptions and benefits transparent") can be met on **traceability and transparency**. It cannot be met on **credible baselines** until data is supplied.

## 2. Carried forward
| Item | Source |
|---|---|
| Facts E-01..E-05; hypotheses H-01..H-05; loops R1..R3 | Module 1 |
| Journey S-01..S-09, PH-/PC-/PQ-/VS-, DR-1..DR-7, CAP-1..CAP-10 | Module 2 |
| Open unknowns G-01..G-20 | Modules 1 and 2 |
| Accepted gaps: H-R1, H-R2, H-R3; forward risk H-R4 (baselines) | Review reports |

## 3. New unknowns specific to quantification
| ID | Unknown | Why it matters | Priority |
|---|---|---|---|
| G-21 | Value of one unit of good output (contribution margin) and whether lost output is recoverable | Converts recovered time to money | HIGH |
| G-22 | Whether demand or capacity limits sales (can extra output be sold?) | Recovered capacity has value only if demand binds and the constrained resource is relieved | HIGH |
| G-23 | Cost of an unplanned stop beyond lost output (scrap, overtime, expediting, repair labour) and how it is estimated today | Cost-avoidance benefit | HIGH |
| G-24 | Loaded labour cost for roles whose effort may change (reporting, reconciliation) | Capacity-release benefit | MEDIUM |
| G-25 | Intervention cost (one-time and recurring) and budget limits | Cost side of ROI | HIGH |
| G-26 | Finance owner, discount or hurdle rate, evaluation horizon, approval thresholds | ROI method | HIGH |
| G-27 | Available history for runs, stops, work orders, plans (period, completeness) | Baseline window | HIGH |
| G-28 | Owner and approval route for definitions: planned vs unplanned, scheduled start/end, run complete | Gate for all duration-based metrics | HIGH |
| G-29 | Buffer stock or WIP held because of unreliability (working-capital hypothesis) | Working-capital release | MEDIUM |
| G-30 | Guardrails that must not worsen (safety, quality, compliance) and their existing measures | Metric guardrails | HIGH |

## 4. Contradictions and ambiguities
| ID | Issue | Handling |
|---|---|---|
| C-09 | "Output" vs "reliability" (C-02 carried over) decides which metric is the primary outcome. A-01 is unverified. | Plan attainment proposed as the primary outcome; reliability metrics as drivers. Marked RECOMMENDATION pending G-01/G-02. |
| C-10 | Downtime reduction does not translate to value unless the stopped resource limits output and demand exists (PC-01, G-22). | Value hypotheses carry explicit preconditions and a realisation factor. |
| C-11 | Module 2 treats reason-code consistency as an enabler, not an output. Its value is indirect. | Classified as non-financial enabler (VH-03) unless a mechanism to cash is evidenced. |
| C-12 | Some metrics (MET-04, MET-06, MET-07) rely on timestamps that may be recorded manually (G-13). | Dependencies listed; definitions PENDING until G-28 and data checks. |

## 5. Claims not to make in Module 3
- Any baseline value, target, benefit, cost, margin, price, volume, OEE, payback, NPV or ROI figure.
- That downtime is the main cause of missed targets (H-01 is a hypothesis).
- That inconsistent coding causes financial loss.
- That an ML model, tool or platform would deliver value (Module 6 only).
- That recovered hours convert to revenue without evidence on demand and the constraint.
- That working-capital release is a P&L benefit.

## 6. Method guardrails
- Recurring P&L benefit, working-capital release and one-time effects are kept in separate streams and never summed into one ROI figure.
- Inputs are one editable file (`roi_assumptions.csv`). Blank means not provided; the calculator reports "NOT COMPUTABLE" and lists what is missing.
- Any figure typed into that file requires label, source and owner.

## 7. Next action
Review this check. Priority client asks before any baseline or value work: G-27, G-28, G-26, G-21, G-22, plus DR-1 and DR-3 (masked) and the open Module 1 items G-01..G-04.
