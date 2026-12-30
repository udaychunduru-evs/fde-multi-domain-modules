# M3-06 Unit Economics

- **Purpose:** Define transparent unit economics for production reliability: what one hour of unplanned stop, one stop and one recovered run-hour are worth, as formulas.
- **Audience:** FDE team, instructor, finance.
- **Decision supported:** Whether any hour or stop can be valued at all, and which inputs are missing.
- **Status:** DRAFT v0.2 (2026-12-30; see 10_change_log.md). **Formulas only. No unit value is computed because no input is provided.** All inputs are in `roi_assumptions.csv` and are blank.
- **Owner:** FDE team. Finance owner: UNKNOWN (G-26).
- **Evidence references:** G-21..G-26, G-29; `05_value_hypothesis_register.md`; `07_roi_model.md`.

## Units of analysis
| Unit | Why |
|---|---|
| One hour of unplanned stop at the limiting resource | Links MET-04 to output value (VH-01) |
| One unplanned stop | Links MET-05 to avoided variable cost (VH-08) |
| One hour of reconciliation effort | Links MET-14 to capacity release (VH-04) |
| One unit of buffer stock | Links reliability to working capital (VH-07) |

## Formulas (symbolic; parameter IDs refer to `roi_assumptions.csv`)
| ID | Quantity | Formula | Inputs | Notes |
|---|---|---|---|---|
| UE-1 | Value of one recovered production hour at the constraint | `ρ × u × m` | ρ AP-04 (realisation, 0 to 1), u AP-05 (good units per hour), m AP-06 (margin per good unit) | Zero if not demand-bound or if the stopped resource is not the constraint |
| UE-2 | Avoided variable cost of one stop | `c_s` | c_s AP-09 | Scrap, overtime, expediting, repair labour; only costs that would not be incurred (avoidable) |
| UE-3 | Value of one reconciliation hour released | `r_L × δ` | r_L AP-12 (loaded rate), δ AP-13 (redeployment factor, 0 to 1) | δ = 0 if time is not redeployed or removed |
| UE-4 | Cash released by one unit of buffer removed | `c_u` | c_u AP-15 (unit cost) | One-time working capital; not P&L |
| UE-5 | Annual carrying saving of one unit of buffer removed | `c_u × k` | c_u AP-15, k AP-16 (carrying cost rate) | Recurring P&L |
| UE-6 | Break-even recovered hours per year | `(C2 + C1 / T) / (AP-21 × UE-1)` | C1 AP-17, C2 AP-18, T AP-19, probability AP-21 | Undiscounted; counts the B1 output-value stream only (VH-01); the hours that must be recovered for simple P&L ROI to be zero, given the probability of realisation |

## What one stop-hour costs is not what it is worth
- Lost output value (UE-1) and avoidable variable cost (UE-2) are different benefits. Count each once.
- A "cost of downtime per hour" figure that mixes fixed overhead with variable cost overstates benefit. Only avoidable cost counts. How the client currently estimates it is UNKNOWN (G-23).

## Cost side
| Cost | Type | Input |
|---|---|---|
| Definition, validation and sampling work (M1/M2 mini-redesign) | One-time | C1 AP-17 |
| Data access and preparation effort | One-time | C1 AP-17 |
| Ongoing measurement, reporting and governance | Recurring | C2 AP-18 |
| Training after definitions are agreed (not before, K-02) | One-time | C1 AP-17 |
| Any tooling or platform | UNKNOWN, **not assumed or recommended** | none |

## Values
All unit values are **UNKNOWN**. A value is shown only after the client supplies the input, with label, source and owner.

## Gaps and next action
Missing: m, u, ρ, c_s, r_L, δ, c_u, k, C1, C2, T, r (G-21..G-26, G-29). Next: ask finance for margin, avoidable-cost method, rates and hurdle rate; ask production whether the limiting resource is known and demand-bound. Owner: FDE team.
