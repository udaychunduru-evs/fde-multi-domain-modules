# M6-01 Analytical Problem Framing

- **Purpose:** Decide which analytical approach fits each candidate task (descriptive, rules, forecasting, prediction, classification, optimisation), whether ML is justified, and what a prediction task would have to specify.
- **Audience:** FDE team, instructor, sponsor.
- **Decision supported:** Whether to start any modelling, which task to frame first, and what must be true before modelling begins.
- **Status:** DRAFT v0.2 (2026-12-30; fixes from `05_validation_review.md`, see `06_change_log.md`). **Recommendation: no ML now.** Everything below is RECOMMENDATION or HYPOTHESIS.
- **Owner:** FDE team. Analytical owner, business owner: UNKNOWN (G-38, G-59).
- **Evidence:** E-05 (PROVIDED-FACT), E-07 (HYPOTHESIS); Module 5 readiness (DERIVED); no event data.
- **Assumptions:** A-16, A-17.
- **Unknowns:** Every parameter in the framing card; G-52..G-62.
- **Next action:** Obtain the evidence in the entry criteria (EC-1..EC-10); re-assess. Owner: FDE team.

## Candidate analytical tasks
| AT | Task | Type | Decision (DEC) | Value mechanism | Data (DC) | Verdict |
|---|---|---|---|---|---|---|
| AT-01 | Trusted measurement and reporting of runs, stops, maintenance | Descriptive analytics | DEC-01..DEC-07 | Clear view (E-04); fewer report disputes | DC-01..DC-05 | **Do now (Modules 3 to 5).** Not ML. |
| AT-02 | Coding rules and consistency checks (definitions, "other" share, validity checks) | Rules | DEC-06 | Consistent codes (E-05) so labels become usable | DC-02, DC-05, DC-06 | **Do now.** Rules and sampling; no model. |
| AT-03 | Forecast of good output per run or period against plan | Forecasting | DEC-01, DEC-02 | Better targets and plans | DC-01, DC-05 | **Later, conditional.** Baseline is the plan itself. Target and error metrics specified in `03_` (LB-02) and `04_` (EV-F1..F3); parameters UNKNOWN. |
| AT-04 | Risk of unplanned stop at a resource in a coming window | Prediction (binary classification of a window) | DEC-03, DEC-04, DEC-05 | Earlier attention to at-risk resources | DC-01..DC-03, DC-05 | **Later, conditional.** Frame fully (below); do not build. |
| AT-05 | Suggest a reason code to the operator at entry | Classification | DEC-06 | Faster coding | DC-02, DC-05 | **Not justified.** Labels are the known problem (E-05, C-22). |
| AT-06 | Schedule or maintenance optimisation | Optimisation | DEC-02, DEC-04 | Better sequence | Needs constraints and costs | **Not considered.** No constraint model, cost model or data. |

## Is ML justified? (assessment per task)
Criteria are a RECOMMENDATION. "No evidence" means UNKNOWN, not "fails".

| Criterion | AT-03 | AT-04 | AT-05 |
|---|---|---|---|
| A real decision uses the output | Hypothesised (DEC-01, 02) | Hypothesised (DEC-03..05); owner and action UNKNOWN (G-52) | Hypothesised (DEC-06) |
| An action exists in the time between warning and event | n/a | UNKNOWN (A-16) | n/a |
| Label defined and reliable | Output per run: depends on definitions (G-28) | Event definition UNKNOWN (G-54); times uncertain (G-42) | **No: inconsistent (E-05)** |
| Enough labelled history | UNKNOWN (G-56) | UNKNOWN (G-56) | UNKNOWN |
| Data ready (Module 5) | UNKNOWN or NOT READY | UNKNOWN or NOT READY | NOT READY (DC-02 semantics) |
| Simple baseline measured | No | No | No |
| Cost of errors known | n/a | UNKNOWN (G-53) | UNKNOWN |
| Governance and owner | UNKNOWN (G-59) | UNKNOWN (G-59) | UNKNOWN |
| **Verdict** | Not yet | **Not yet**; frame and set entry criteria | **No** |

**Conclusion (RECOMMENDATION).** Machine learning is **not justified now** for any task: no label is reliable, no baseline exists, no action or cost is defined, and data readiness is UNKNOWN or NOT READY. This agrees with ADR-001 (O5 deferred). The nearest candidate is AT-04, and AT-02 is the prerequisite that makes its labels usable.

## Timeline of a prediction (AT-04, structure only)
```mermaid
flowchart LR
  H["History window (length UNKNOWN)"] --> T["Prediction time T (batch-supported, for example run release or daily cut-off)"]
  T --> A["Action window (G-52, UNKNOWN)"]
  A --> W["Label window: event within horizon (G-55, UNKNOWN)"]
  W --> E["Label fixed after cut-off for late entries (G-62)"]
```
Only information recorded **at or before T** may be used. The label is read after the window closes plus a delay for late entries.

## Framing card for AT-04 (HYPOTHESIS; all values UNKNOWN until evidence)
| Element | Specification | Status |
|---|---|---|
| Business outcome | Fewer or shorter unplanned stops at the limiting resource (M1 outcome; value via ROI model, private) | RECOMMENDATION |
| User and decision | Supervisor and maintenance planner; DEC-03, DEC-04, DEC-05 | HYPOTHESIS |
| Analytical type | Binary classification of a resource-window; a ranked risk list | RECOMMENDATION |
| Unit of prediction | **Primary (V1):** one resource per window that starts at run release and covers the run's planned duration. **Variant (V2):** one resource per day, for ranking maintenance attention. Window length UNKNOWN | HYPOTHESIS |
| Link to decisions | V1 supports DEC-05: the risk of a run is the highest window risk among the resources it uses (a derived rule, to be tested). V2 supports DEC-03 and DEC-04 (ranking attention, balancing reactive and preventive work). Each variant is evaluated separately | HYPOTHESIS |
| Prediction time T | Batch-supported time before the window (run release or daily cut-off). Not in-run (C-20) | RECOMMENDATION |
| Target | At least one unplanned stop of at least D minutes at the resource within horizon H after T. D and H UNKNOWN (G-54, G-55) | HYPOTHESIS |
| Label window | From T to T + H; label fixed after an extra delay for late entries (G-62) | RECOMMENDATION |
| Eligibility | Resource scheduled to run in the window; a definition of planned vs unplanned exists in DC-05; history long enough | RECOMMENDATION |
| Exclusions | Windows with planned shutdown; windows overlapping a definition change; resources with too little history; records failing critical contract rules | RECOMMENDATION |
| Excluded by design | Operator identity (ADR-002); shift as a feature or comparison (K-02) until met | RECOMMENDATION |
| Action | A human reviews the risk list and may inspect, re-sequence or prepare maintenance. No automatic control or write-back (AR-14) | HYPOTHESIS; action UNKNOWN (G-52) |
| Consumer | View in LC-11; no new system required for a first pilot | RECOMMENDATION |
| Success measure | Net business benefit versus the baselines (`02_`) at the agreed alert capacity | RECOMMENDATION; costs UNKNOWN |

## Entry criteria before any modelling starts (RECOMMENDATION)
All must be met and recorded with evidence; none is met today.

| EC | Criterion | Evidence needed | Status |
|---|---|---|---|
| EC-1 | Metric definitions agreed and versioned (planned/unplanned, scheduled time) | DC-05 rows AGREED | NOT MET (CB-4) |
| EC-2 | Coding consistency measured and judged adequate by the process owner | MET-12 result and owner sign-off | NOT MET (CB-3) |
| EC-3 | Stop and run data readiness at least PARTIALLY READY for the needed fields, incl. entry time per record and class-assignment time (not in the approved Module 5 contracts; request D-M6-05, G-62) | Re-rated Module 5 matrix after a later Module 5 version | NOT MET |
| EC-4 | Event base rate and count of labelled windows known and enough for temporal validation | Count from masked history; minimum agreed with the analytics owner | NOT MET (G-56) |
| EC-5 | Baselines B0 to B2 measured on the same windows | `02_` results | NOT MET |
| EC-6 | Intervention window and action named, with an owner who agrees to act | Written confirmation (G-52, G-58) | NOT MET |
| EC-7 | Cost of false alarm and of miss estimated by finance and operations, held privately | Private inputs (D-M3-07; G-53) | NOT MET |
| EC-8 | Privacy approval for the fields used; small-group rule set | Recorded approval (G-47, G-51) | NOT MET |
| EC-9 | Model governance: approver, owner, retraining owner | Named roles (G-59) | NOT MET |
| EC-10 | Decision latency confirms batch prediction times are useful, or latency evidence supports a faster option | G-36 evidence | NOT MET |

## Gaps
Everything quantitative. This file shapes questions; it does not answer them.
