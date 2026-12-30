# M3-03 Metric Dictionary

- **Purpose:** Give each proposed metric an unambiguous definition: formula, numerator, denominator, grain, filters, time window, owner, source and cadence.
- **Audience:** FDE team, instructor, client metric owners.
- **Decision supported:** What exactly will be measured, so baselines and benefits are comparable and not argued afterwards.
- **Status:** DRAFT v0.1 (2026-12-30). **All definitions are PROPOSED (RECOMMENDATION), none agreed.** Owners UNKNOWN. Sources are candidates only; no system or field is confirmed.
- **Owner:** FDE team. Definition approver: UNKNOWN (G-28).
- **Evidence references:** `02_kpi_tree.md`; M1 E-05; M2 K-02, DR-1..DR-7, CAP-6, CAP-8.

## Conventions
- **Definition status:** `PROPOSED` (drafted), `PENDING-DEFINITIONS` (needs a client definition first), `AGREED` (none yet).
- **Source:** "UNKNOWN (candidate: ...)" lists the kind of record needed. These are logical data needs, not confirmed fields or systems.
- **Cadence:** RECOMMENDATION. Review cadence is UNKNOWN until decisions are validated (G-19).
- **Owner:** UNKNOWN for all metrics.
- **Time:** timestamps are assumed to be reliable only after validation (G-13); units of time are minutes unless stated.
- **Required definitions (G-28):** *planned vs unplanned stop*, *scheduled start/end*, *run complete*, *good output*. Until agreed, metrics that use them are PENDING-DEFINITIONS (K-02).

## Definitions
| ID | Metric | Type | Formula | Numerator / denominator | Grain | Filters and time window | Unit | Status |
|---|---|---|---|---|---|---|---|---|
| MET-01 | Plan attainment | Outcome | `good_output_run / planned_output_run`; aggregate = `Σ good / Σ planned` (not the mean of ratios) | good units produced in the run / units planned for the run | Run (A-02 unverified), roll-up by line and week | Completed and closed runs; exclude cancelled runs only if cancellation is defined and logged; weekly and by period | ratio | PENDING-DEFINITIONS (good output, plan basis, G-01) |
| MET-02 | On-time run completion | Driver | `runs_completed_by_scheduled_end / runs_scheduled` | runs with actual end ≤ scheduled end / runs scheduled | Run | Runs scheduled in the period; tolerance for "on time" UNKNOWN | ratio | PENDING-DEFINITIONS (scheduled end, G-28) |
| MET-03 | Late-start incidence | Driver | `runs_started_after_scheduled_start / runs_scheduled` | late starts / scheduled runs | Run | Tolerance UNKNOWN; exclude runs whose schedule was changed less than X before start (X UNKNOWN) | ratio | PENDING-DEFINITIONS |
| MET-04 | Unplanned stop time share | Driver | `Σ unplanned_stop_minutes / scheduled_production_minutes` | unplanned stop duration / scheduled production time | Resource-run (machine or line within a run); roll-up by line, shift, week | Stops that interrupt scheduled production; planned stops (changeover, breaks, planned maintenance) excluded only per agreed definition | ratio | PENDING-DEFINITIONS (planned vs unplanned, K-02) |
| MET-05 | Unplanned stop frequency | Driver | `count(unplanned_stops) / scheduled_production_hours` | stops / scheduled hours | Resource-run | Minimum stop length to count UNKNOWN | per hour | PENDING-DEFINITIONS |
| MET-06 | Time to respond | Driver | `Σ (maintenance_start − stop_time) / count(stops_requiring_maintenance)` | total wait / stops needing maintenance | Stop event | Only stops with both timestamps; report median and 90th percentile as well as mean | minutes | PENDING-DEFINITIONS (needs two reliable timestamps, G-13, G-14) |
| MET-07 | Time to restore | Driver | `Σ (restart_time − stop_time) / count(stops)` | total stop duration / stops | Stop event | Report median and 90th percentile with mean; separate maintenance-attended vs not | minutes | PENDING-DEFINITIONS |
| MET-08 | Reactive maintenance share | Driver | `reactive_maintenance_hours / total_maintenance_hours` | reactive work / all maintenance work | Maintenance work order, roll-up by week | Work orders classed reactive vs preventive per an agreed taxonomy (UNKNOWN) | ratio | PENDING-DEFINITIONS (G-14) |
| MET-09 | Schedule change rate | Driver | `re_plans / runs_released` | changes to a released run / runs released | Run | Change types counted UNKNOWN (time, sequence, quantity) | ratio | PENDING-DEFINITIONS |
| MET-10 | First-pass yield (guardrail) | Quality guardrail | `units_passed_first_time / units_started` | first-pass units / units started | Run | Rework recorded and linked to run (G-20) | ratio | PENDING-DEFINITIONS |
| MET-11 | Speed ratio | Driver | `actual_good_units_per_run_hour / standard_units_per_run_hour` | actual rate / standard rate | Run | Standard rate source UNKNOWN; run-hours exclude stops | ratio | PENDING-DEFINITIONS (standard rate) |
| MET-12 | Code consistency rate | Data-trust | `agreeing_stops / stops_sampled` (chance-corrected agreement reported alongside) | stops where original and independent codes match / stops in sample | Stop event (sample) | Random sample across shifts, lines and time; independent coder per agreed code list; sample size and selection rule UNKNOWN | ratio | PROPOSED (needs code list DR-2) |
| MET-13 | Uncoded or "other" share | Data-trust guardrail | `stops_uncoded_or_other / total_stops` | stops without a specific reason / all stops | Stop event | "Other" and "uncoded" values per the code list (UNKNOWN) | ratio | PENDING-DEFINITIONS |
| MET-14 | Report agreement rate | Data-trust | `metrics_that_agree / metrics_compared` between two reports for the same period | agreeing metric values / metrics compared | Report-metric-period | Reports and tolerance UNKNOWN (G-09, DR-5) | ratio | PROPOSED |
| MET-15 | Reporting latency | Data-trust | `report_available_time − period_end` (or event time) | median across reports | Report | Report list UNKNOWN | hours or days | PROPOSED |
| MET-16 | Safety and other guardrails | Guardrail | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN (G-30) |

## Ownership, source and cadence
| ID | Owner | Source (logical need; candidate, not confirmed) | Logical data elements required | Cadence (RC) |
|---|---|---|---|---|
| MET-01 | UNKNOWN | UNKNOWN (candidate: production records and schedules) | run id; planned quantity; good quantity; closed flag | Per run; weekly review |
| MET-02, 03 | UNKNOWN | UNKNOWN (candidate: schedule and run records) | run id; scheduled and actual start/end | Per run; weekly |
| MET-04, 05 | UNKNOWN | UNKNOWN (candidate: stop records) | stop id; resource; start and end time; planned/unplanned class; scheduled production time | Per shift; weekly |
| MET-06, 07 | UNKNOWN | UNKNOWN (candidate: stop and maintenance records) | stop time; maintenance start; restart time | Per stop; weekly |
| MET-08 | UNKNOWN | UNKNOWN (candidate: maintenance work orders) | work order type; hours | Weekly or monthly |
| MET-09 | UNKNOWN | UNKNOWN (candidate: schedule change history) | change events per run | Weekly |
| MET-10 | UNKNOWN | UNKNOWN (candidate: quality and rework records) | units started; passed first time; rework link to run | Per run; weekly |
| MET-11 | UNKNOWN | UNKNOWN (candidate: run and standards data) | good units; run-hours; standard rate | Per run; weekly |
| MET-12 | UNKNOWN | Re-coding sample (DR-2, DR-3) | original code; independent code | Per sampling round; then periodic |
| MET-13 | UNKNOWN | UNKNOWN (candidate: stop records) | reason code | Weekly |
| MET-14, 15 | UNKNOWN | UNKNOWN (candidate: reports, DR-5) | report values; availability timestamps | Monthly |
| MET-16 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |

## Design notes
- **Ratio of sums, not mean of ratios** for aggregates (MET-01, MET-04), so large and small runs weigh correctly.
- **Percentiles** for duration metrics: means hide long stops.
- **Time attribution:** stops spanning shifts or midnight need an attribution rule (UNKNOWN); the answer affects shift comparison and must follow K-02.
- **Gaming controls:** read MET-04 together with MET-12 and MET-13. A fall in MET-04 with a rise in "planned" or "other" is not evidence of improvement.

## Gaps and next action
Definitions are drafts until the client approves them (G-28). Owners, sources and cadences are UNKNOWN. Next: confirm definitions with the sponsor and data owners; record agreement in the decision log. Owner: FDE team.
