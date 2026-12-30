# M6-04 Evaluation, Monitoring and Operational Acceptance Plan

- **Purpose:** Specify how an analytical task would be evaluated, monitored and accepted into use, so that no performance is claimed without valid evidence.
- **Audience:** FDE team, instructor, sponsor, client analytics, operations and governance owners.
- **Decision supported:** What evidence is required before a pilot, what stops a pilot, and how drift and harm are detected.
- **Status:** DRAFT v0.1 (2026-12-30). **No evaluation has been run and no performance is claimed.** Plan only.
- **Owner:** FDE team. Model owner, approver, alert recipients: UNKNOWN (G-58, G-59).
- **Evidence:** None quantitative. Design rules are RECOMMENDATION.
- **Assumptions:** A-16, A-17.
- **Unknowns:** Costs (G-53), base rate (G-56), alert capacity (G-58), governance (G-59), regime changes (G-61).
- **Next action:** Agree this plan with the analytics owner before EC-1..EC-10 are worked on; keep as the contract for any pilot. Owner: FDE team.

## 1. Business-linked metrics
Technical metrics are reported only alongside these. Costs are private inputs (D-M3-07); values are UNKNOWN.

| EV | Metric | Definition | Links to |
|---|---|---|---|
| EV-01 | Net benefit at the agreed alert capacity | (events caught and acted on × value of an avoided or shortened stop) − (false alarms × cost of a false alarm) − (misses × cost of a miss, when they differ from the baseline) − running cost | ROI model streams B1, B2, C2; G-53 |
| EV-02 | Precision at capacity | Share of alerts (top K per period, K from capacity G-58) that precede an event | Alert fatigue; EC-6 |
| EV-03 | Recall at capacity | Share of events preceded by an alert in the top K | MET-05 |
| EV-04 | Lift over best baseline | Result minus the result of the best of BL-1 to BL-3 on the same windows | `02_` |
| EV-05 | Lead time | Time between alert and event, compared with the intervention window | G-52 |
| EV-06 | Calibration | Whether predicted risk matches observed event share by risk band | Trust in ranking |
| EV-07 | Alert volume per period | Alerts per supervisor per shift period, tested against capacity | G-58 |
Accuracy alone is not used: events are likely to be rare (G-56), and it would reward never alerting.

## 2. Threshold analysis
1. Produce a table of alerts, hits, false alarms and misses across thresholds on validation windows.
2. Apply the cost ratio **false-alarm cost : miss cost** from private inputs (G-53) to compute EV-01 per threshold.
3. Show how the best threshold moves across a plausible range of the cost ratio and of capacity; report the range, not one point.
4. Choose by capacity first (EV-07), then net benefit. The threshold is a business decision recorded with its approver (G-59).

## 3. Validation design (temporal and group aware)
| Rule | Detail |
|---|---|
| No random splits | Time order is kept; later periods never train earlier ones |
| Rolling-origin evaluation | Train on a window, test on the next, then roll forward; report each fold |
| Gap | Gap between train end and test start at least horizon plus label delay (LK-5) |
| Group awareness | Hold out whole resources in one analysis to test transfer; keep resource out of both sides when testing generalisation |
| As-of features | Features rebuilt as known at T (LK-1, LK-7) |
| Definition versions | Folds do not straddle an unflagged definition change (LK-9) |
| Minimum events | A minimum count of events per fold, set with the analytics owner (value UNKNOWN, G-56); below it, report "not evaluable" |
| Uncertainty | Intervals from fold-level variation; no single headline number |
| Subgroups | By resource and period; **not by shift or operator** (K-02, ADR-002) |
| Seeds and versions | Data version, code version and definition version stored with each result |
| Test set use | Test windows are used once for the final report; tuning uses earlier folds only |

## 4. Explainability and human review
- Each alert shows plain-language reasons (the top contributing recent stops, maintenance state, load) in terms of agreed definitions, and the data window used.
- The model never acts. A named role reviews the risk list and decides; overrides and reasons are logged by role, not by person name.
- A model card records purpose, target, data window, definition version, known limits, baselines beaten and not beaten, and the approver.
- Alerts are views (LC-11). There is no write-back to production systems (AR-14, D-M4-02).

## 5. Feedback-loop controls
| Risk | Control |
|---|---|
| Acting on alerts prevents the events the model predicts, so later labels look "wrong" | Log alert, action and outcome; evaluate in shadow mode first; keep a comparison group or stepped introduction where safe and feasible; never evaluate only on acted-on cases |
| Resources flagged get more maintenance, changing future features | Include action logs as a feature-drift watch; retrain with awareness of the policy change |
| People recode stops to avoid being flagged (Goodhart) | Watch MET-12, MET-13 and the planned/unplanned mix (gaming controls, Module 3); alert on shifts in coding patterns |
| Alert fatigue lowers response | Track EV-07 and response rate; reduce threshold sensitivity when capacity is exceeded |
| Model used for people performance management | Out of scope by design; no operator or shift view (ADR-002) |

## 6. Monitoring (after any pilot)
| MON | Monitor | Signal | Response |
|---|---|---|---|
| MON-01 | Data quality | Contract rule failures, entry delay, share of other/uncoded, link rates (Module 5) | Withhold scores when critical rules fail |
| MON-02 | Feature drift | Distribution change of inputs against the training window | Review; retrain if material |
| MON-03 | Label drift | Event base rate and class mix change | Re-baseline; check for definition change |
| MON-04 | Performance | EV-01 to EV-06 on a rolling basis against baselines (labels arrive late; reported with a lag) | Pause if the model falls below the best baseline |
| MON-05 | Definition and code-list changes | DC-05 version change | Trigger re-baseline and retraining review |
| MON-06 | Operational | Alert volume, response and override rates, time to act | Adjust threshold or stop |
| MON-07 | Fairness and privacy | Small-group rule held; no identity proxy in features (LK-10) | Remove feature; audit |
Thresholds for "material" are UNKNOWN and set with the owner (G-59).

## 7. Retraining policy (RECOMMENDATION)
Scheduled review at a cadence set by the owner (UNKNOWN), plus event triggers: definition change, equipment or maintenance-policy change (G-61), sustained performance drop (MON-04), data-quality failure. A retrained model is accepted only through the same evaluation as the first one.

## 8. Operational acceptance criteria (for any pilot)
| OA | Criterion |
|---|---|
| OA-1 | Entry criteria EC-1..EC-10 recorded as met, with evidence |
| OA-2 | Offline evaluation shows positive EV-01 and a lift over the best baseline on rolling-origin windows, with intervals |
| OA-3 | Leakage checks LK-1..LK-10 passed and documented |
| OA-4 | Shadow period completed; alert volume within capacity |
| OA-5 | Named owner, approver, alert recipients and escalation path |
| OA-6 | Privacy approval, classification handling and small-group rule in force |
| OA-7 | Rollback and switch-off procedure tested; the process works without the model |
| OA-8 | Monitoring MON-01..MON-07 live with owners |
| OA-9 | Model card and explanation format accepted by users |
Failing any criterion means no go; criteria are not averaged.

## 9. Stop rules
Stop or pause the pilot if net benefit is not positive over the agreed review period, the model does not beat the best baseline, data quality rules fail, privacy concerns arise, or alerts exceed capacity.

## Gaps
All values: costs, capacity, base rate, thresholds, review cadence, owners.
