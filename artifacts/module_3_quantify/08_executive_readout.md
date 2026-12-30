# M3-08 Executive Readout: Measuring Production Reliability

- **Purpose:** Give leaders a short, honest account of what can and cannot yet be measured or valued, and what is needed to proceed.
- **Audience:** Client sponsor and leaders (sponsor identity UNKNOWN, G-02); FDE team and instructor review first.
- **Decision supported:** Whether to fund a bounded measurement phase and what to provide to make a value case possible (DEC-08).
- **Status:** DRAFT v0.2 (2026-12-30; see 10_change_log.md). Contains **no financial figures** because none can be supported.
- **Owner:** FDE team. Client approver: UNKNOWN.
- **Evidence references:** `00_` to `07_` in this folder; Modules 1 and 2.

## Summary in plain terms
- Targets are being missed and leaders want a clearer view; downtime codes are used inconsistently across shifts. These come from the client brief and are not yet checked against records.
- No run, stop, cost or margin data has been received, so no baseline, benefit or return can honestly be stated.
- We propose to agree definitions, test how consistently stops are coded on masked records, and measure plan attainment first.
- Whether stoppage is a major cause, and whether recovered time could be sold, are open questions we can answer once data arrives.
- We recommend a bounded measurement phase now and no investment decision yet.

*The detailed sections below use short reference codes (for example G-28, MET-04) so the review team can trace each point; see the reference key at the end.*

## 1. Situation (client-stated)
- Production targets are being missed. Some runs complete as planned; others suffer delays and unexpected interruptions (E-01, E-03).
- Leaders want a clearer view of what affects output and reliability (E-04).
- Operators use downtime reason codes inconsistently across shifts (E-05).

## 2. What we have, and what we do not
| | Status |
|---|---|
| Qualitative facts above | Provided by the client brief; not yet verified with records |
| Run, stop, maintenance or cost data | **None received** |
| Target definition, sponsor, scope, owners | **Not yet provided** (G-01 to G-04) |
| Agreed definitions (planned vs unplanned stop, scheduled time, good output) | **Not agreed** (G-28) |
| Baselines | **All unknown** except two qualitative ones |
| Value, cost, ROI | **Cannot be stated.** Structure and formulas are ready; inputs are blank |

## 3. Proposed way to measure (RECOMMENDATION, for agreement)
- **Outcome:** plan attainment per run (MET-01): good output divided by planned output.
- **Drivers:** unplanned stop time and frequency, response and restore time, on-time completion, late starts, schedule changes, speed, reactive maintenance share.
- **Trust measures:** coding consistency, uncoded share, report agreement and report timeliness.
- **Guardrails:** first-pass yield, safety and other measures that must not worsen (to be named, G-30).
- Eight decisions are hypothesised as places where better information could help (planning, re-planning, stop response, maintenance mix, in-run intervention, code governance, performance review, investment). Who takes each is not yet known.

## 4. How value could arise (hypotheses, not claims)
| Possible source | Type | Condition |
|---|---|---|
| More good output from recovered stop time | Recurring P&L | Stopped resource limits output **and** demand exists |
| Faster stop response; fewer re-plans; more preventive work | Recurring P&L (through the same stop-time effect) | Waiting or re-planning is a material cause |
| Avoided scrap, overtime, expediting | Recurring P&L | Costs are avoidable and measurable |
| Lower buffer stock | One-time cash release plus carrying saving | Buffers exist because of unreliability |
| Less reporting reconciliation | Capacity release; cash only if redeployed | Effort exists and is redeployed or removed |
| Consistent codes | Better decisions, no cash claim yet | Decisions change as a result |

Whether any of these is material is unknown. In particular, downtime is a hypothesis, not a finding (H-01), and consistent coding is an enabler, not an output.

## 5. What blocks a value case
1. No baseline data (DR-1 run plan vs actual, DR-3 stop records; masked).
2. No agreed definitions (G-28) and the stated requirement to validate coding before comparing performance (K-02).
3. No finance inputs: margin, avoidable cost per stop, rates, hurdle rate, horizon (G-21 to G-26).
4. No evidence on whether output is demand-limited or constraint-limited (G-22, PC-01).

## 6. Recommendation
- **Conditional go** for a bounded **definition and measurement phase**: agree definitions, test coding consistency on masked records, build the first plan-attainment and loss view. This is the Module 1 mini-redesign and the Module 2 discovery plan.
- **Not yet** a basis for investment, tooling or predictive modelling. A case can be computed (`roi_calc.py`) once client-sourced inputs are entered.

## 7. Asks of the client
| # | Ask | Closes |
|---|---|---|
| 1 | Name the sponsor, the decision this view serves, the target and scope | G-01 to G-04 |
| 2 | Approve who owns and approves definitions | G-28 |
| 3 | Authorise access and masked extracts for run plan vs actual and stop records; state history available | DR-1, DR-3, G-27, G-18, G-10 |
| 4 | Provide the downtime code list and any definitions or training | DR-2 |
| 5 | Name a finance owner; provide margin, avoidable stop cost, labour rate, hurdle rate and horizon | G-21 to G-26 |
| 6 | Tell us whether the plant is sold out or demand-limited and whether a limiting resource is known | G-22 |
| 7 | State measures that must not worsen (safety, quality) | G-30 |

## 8. Risks
| Risk | Mitigation |
|---|---|
| Benefits claimed that the data cannot support | No figure without label, source and owner |
| Coding review perceived as performance audit | No operator or shift comparison until definitions agreed; role-level reporting |
| Recovered time that cannot be sold | Realisation factor and constraint test before value is stated |
| Metric gaming (reclassifying stops) | Read stop time with coding consistency and "other" share |
| Double counting across levers | Count stop-time effects once, through MET-04 |

## 9. Next steps
Agree definitions and sponsor inputs; run Phase 0 to 3 of the discovery plan; fill baselines; enter inputs; compute and review the case; then proceed to architecture (Module 4) on the validated needs.

## Reference key
E- facts and observations from the brief; G- open questions; H-/VH- hypotheses (testing and value); MET- proposed metrics; DEC- decisions; DR- data requests; K- constraints; PC- suspected process constraints. Full definitions are in the register files of Modules 1 to 3.

## Gaps
This readout is limited by the evidence in section 2. It should be re-issued as v0.2 when the first baseline data arrives.
