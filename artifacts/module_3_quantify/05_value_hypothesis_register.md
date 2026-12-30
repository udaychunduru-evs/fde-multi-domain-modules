# M3-05 Value Hypothesis Register

- **Purpose:** State how value could arise, as testable hypotheses, each with a mechanism, a metric, preconditions and the evidence that would confirm or refute it.
- **Audience:** FDE team, instructor, sponsor, finance.
- **Decision supported:** Which value claims are worth testing first and which cannot be made yet.
- **Status:** DRAFT v0.2 (2026-12-30; see 10_change_log.md). **All are HYPOTHESIS. No value is quantified.** Formulas are symbolic; inputs are in `roi_assumptions.csv` and are empty.
- **Owner:** FDE team. Value owner: UNKNOWN (finance owner, G-26).
- **Evidence references:** E-01, E-04, E-05; H-01..H-05; PC-01; G-21..G-30; `03_metric_dictionary.md`.

## Value types (never summed together)
| Type | Meaning |
|---|---|
| Recurring P&L | Repeating gain or saving in income or operating cost |
| Working capital | One-time cash released from lower inventory or WIP; the carrying-cost saving is recurring P&L, the cash release is not |
| One-time | Single-event cost or gain (for example implementation cost, one-off write-off avoided) |
| Non-financial enabler | Improves decisions or risk without a demonstrated cash mechanism yet |

## Register
| ID | Hypothesis (if ... then ...) | Mechanism | Metric(s) | Value type | Value driver (symbolic) | Preconditions | Confirming evidence | Refuting evidence | Label |
|---|---|---|---|---|---|---|---|---|---|
| VH-01 | If unplanned stop time at the limiting resource falls, then more good output is produced from the same scheduled time | Less lost time (H-01, R1) | MET-04, MET-01, MET-20, MET-21 | Recurring P&L | `ΔUSTS × scheduled hours × ρ × good units/hour × margin/unit` | The stopped resource limits output (PC-01); demand exists for extra output (G-22); margin known (G-21); definitions agreed (K-02) | Baseline and post-change MET-04 on the constraint; output rises | Loss is not at the constraint; sales are demand-limited | HYPOTHESIS |
| VH-02 | If response time to stops falls, then stop duration falls | Faster dispatch and better stop information (DP-03, DP-05) | MET-06, MET-07, MET-04 | Recurring P&L (via VH-01) | Contributes to ΔUSTS | Response wait is a material part of stop duration; two reliable timestamps (G-13, G-14) | Waits dominate restore time in records | Stops are mostly repair time, not waiting | HYPOTHESIS |
| VH-03 | If downtime definitions and coding become consistent, then attribution of loss becomes reliable and improvement effort is better targeted | Better information for DEC-06, DEC-07 (R3) | MET-12, MET-13 | Non-financial enabler | None demonstrated; indirect via VH-01, VH-02, VH-05 | Definitions agreed; measured improvement in MET-12 | MET-12 rises, and decisions or actions change as a result | Coding is already consistent, or decisions would not change | HYPOTHESIS |
| VH-04 | If reporting reconciliation effort falls, then staff time is released | Single agreed definitions and fewer manual reconciliations (H-05) | MET-14, MET-15, MET-17 | Recurring P&L only if time is redeployed or cost removed; otherwise capacity release (non-cash) | `hours saved × loaded rate × redeployment factor` | Reconciliation effort exists and is measurable (VS-3); labour cost known (G-24) | Observed reconciliation hours fall | Little reconciliation effort today | HYPOTHESIS |
| VH-05 | If schedule re-plans fall, then run stability and on-time completion improve | Fewer disruptive changes (R2) | MET-09, MET-02, MET-03 | Recurring P&L (via output) and cost avoidance | Contributes to ΔUSTS and avoided changeover cost | Re-plans precede loss (PC-03) | Loss follows re-plans | Re-plans are a response to equipment failure, not a cause | HYPOTHESIS |
| VH-06 | If reactive work gives way to preventive work, then unplanned stops fall | Break R1 | MET-08, MET-05, MET-04 | Recurring P&L (via VH-01, VH-08) | Contributes to ΔUSTS and `stops avoided × cost/stop` | Preventive work can address the main failure modes; capacity exists (G-14) | Stops fall as reactive share falls | Failures are not preventable by planned work | HYPOTHESIS |
| VH-07 | If reliability improves, then buffer inventory or WIP held against disruption can be reduced | Lower need for safety buffers | MET-18, MET-01 | Working capital (cash release, one time) plus carrying-cost saving (recurring P&L) | Release `ΔB × unit cost`; saving `ΔB × unit cost × carrying rate` | Buffers exist because of unreliability (G-29); sustained reliability | Buffer policy rationale; buffer reduced without service loss | Buffers set for other reasons (demand variability) | HYPOTHESIS |
| VH-08 | If stops fall, then avoided variable costs (scrap, overtime, expediting, repair labour) accrue | Fewer disruption-driven costs | MET-05, MET-19 | Recurring P&L | `stops avoided × cost per stop` | Cost per stop estimable (G-23) | Cost records per stop fall | Costs are fixed or not attributable | HYPOTHESIS |
| VH-09 | If the measurement frame costs less than the value it unlocks, then it is worth funding | Compare ROI streams to cost | ROI model | One-time and recurring costs vs benefits | `07_roi_model.md` | G-25, G-26 | Computed ROI from client-sourced inputs | Computed ROI negative or too uncertain | HYPOTHESIS |

## Cross-cutting cautions
- **Constraint and demand test:** VH-01, VH-02, VH-05, VH-06 value depends on the constraint (PC-01) and demand (G-22). The realisation factor ρ (0 to 1) is an explicit parameter, not a rounding.
- **Double counting:** VH-02, VH-05, VH-06 mostly act through lower stop time. Their combined effect must be counted once through ΔUSTS, with separate attribution only for reporting.
- **Working capital vs P&L:** VH-07 produces a one-time cash release; do not add it to annual P&L benefits.
- **Investment is not benefit:** VH-09 is the decision test, not a benefit.

## Gaps and next action
No hypothesis is testable until baselines exist (`04_baseline_register.md`). Next: collect G-21..G-23, G-29 and the baseline inputs; reduce the list to the two or three hypotheses with the clearest evidence path. Owner: FDE team.
