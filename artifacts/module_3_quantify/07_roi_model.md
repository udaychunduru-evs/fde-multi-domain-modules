# M3-07 ROI Model

- **Purpose:** Provide an editable, transparent model structure for the economic case, with separate treatment of recurring P&L benefit, working-capital release and one-time effects, plus sensitivity analysis.
- **Audience:** FDE team, instructor, sponsor, finance.
- **Decision supported:** Whether and when an investment case can be computed, and what must be known first (DEC-08).
- **Status:** DRAFT v0.2 (2026-12-30; see 10_change_log.md). **Structure and formulas only. Inputs are blank, so no ROI, NPV or payback is computed or implied.**
- **Owner:** FDE team. Finance owner: UNKNOWN (G-26).
- **Evidence references:** `05_value_hypothesis_register.md`, `06_unit_economics.md`, `roi_assumptions.csv`, `roi_calc.py`.

## How to use
1. **Keep the committed `roi_assumptions.csv` blank.** It is tracked in Git and the client's margin, costs, rates and hurdle rate are confidential. A person with the authority and source copies it to a **private location outside the repository** (or a file named `*.private.csv`, which is git-ignored) and enters values there with `label`, `source` and `owner`; optional `low` and `high` support sensitivity. Never enter a number without a label and source. Values that must be shared in the repo need client-approved masking or indexing, labelled as such.
2. Run `python -I roi_calc.py <path-to-private-copy>` from this folder. Without a path the script reads only the committed (blank) file. The script validates inputs (numeric; ratios between 0 and 1; whole-year horizon of at least 1; reduction not above baseline) and stops with an `INPUT ERROR` list instead of computing.
3. The script reports each stream that can be computed, names the inputs missing for the others, and flags any total as PARTIAL when streams are missing. It never fills in a default.

## Streams (kept separate)
| Stream | Formula | Inputs |
|---|---|---|
| B1 Output value (recurring P&L) | `AP-01 × AP-03 × AP-04 × AP-05 × AP-06` | scheduled hours; reduction in unplanned stop share; realisation; units per hour; margin |
| B2 Avoided variable cost (recurring P&L) | `AP-07 × AP-08 × AP-09` | stops per year; fraction avoided; cost per stop |
| B3 Capacity released, cash only if redeployed (recurring P&L) | `AP-10 × AP-11 × AP-12 × AP-13` | effort hours; fraction reduced; loaded rate; redeployment factor |
| B4 Buffer carrying saving (recurring P&L) | `AP-14 × AP-15 × AP-16` | buffer units removed; unit cost; carrying rate |
| W1 Working-capital release (one-time cash, **not P&L**) | `AP-14 × AP-15` | buffer units removed; unit cost |
| C1 One-time cost | `AP-17` | |
| C2 Recurring cost per year | `AP-18` | |

Risk adjustment: expected recurring benefit = `AP-21 × (B1 + B2 + B3 + B4)`, where AP-21 is the probability the benefit is realised (0 to 1), set by the client, not by the FDE team.

No one-time **benefit** stream has been identified. If one emerges (for example an avoided one-off write-off), add it as a separate stream and keep it out of the recurring figures.

## Outputs (formulas)
| Output | Formula | Requires |
|---|---|---|
| Net recurring benefit per year | `AP-21 × (B1 + B2 + B3 + B4) − C2` | at least one benefit stream, C2, AP-21 |
| Simple payback (years) | `C1 / net recurring` when net > 0 | C1 and net recurring |
| NPV of P&L effects | `−C1 + Σ_{t=1..T} net_recurring / (1 + r)^t` | C1, T (AP-19), r (AP-20) |
| Simple ROI | `(T × net_recurring − C1) / C1` | C1, T, net recurring |
| Working-capital view (separate) | `W1` as one-time cash in year 0 or 1; **not added to NPV or ROI above** | W1 inputs |
| Break-even recovered hours | UE-6 in `06_unit_economics.md` | C1, C2, T, AP-21, UE-1 |

The P&L NPV and the working-capital release are reported side by side, never combined. If a client wants a combined cash view, that is a separate, labelled calculation.

## Sensitivity analysis (design)
- **One-way:** for each input with both `low` and `high`, hold others at `value` and recompute net recurring benefit and NPV. The script prints a table ordered by swing in net recurring benefit, with the NPV at low and high alongside when NPV is computable.
- **Priority inputs to range first (HY):** AP-04 realisation (demand and constraint), AP-03 reduction achieved, AP-06 margin, AP-21 probability, AP-18 recurring cost, AP-20 discount rate.
- **Ranges** come from the client or from observed variability in baseline data. FDE-chosen ranges would be ASSUMPTION and must say so.
- **Scenarios:** conservative / base / upside as sets of low/base/high values are defined only after one-way results show which inputs matter.
- **Not claimed:** probability distributions (Monte Carlo) are deferred until inputs have evidence.

## What the model cannot show
- Whether downtime is a major driver of missed targets (H-01).
- Any benefit from data quality improvements without a mechanism (VH-03).
- Any benefit from ML or tooling (not in scope; Module 6).

## Gaps and next action
All inputs blank. Next: obtain G-21..G-26, G-29, baseline data; enter with labels; run; review with finance owner. Owner: FDE team.
