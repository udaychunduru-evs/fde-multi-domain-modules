# M3-04 Baseline Register

- **Purpose:** State, for each proposed metric, what the baseline is, how it is known (observed, derived, assumed, synthetic, unknown) and how it will be obtained.
- **Audience:** FDE team, instructor, sponsor.
- **Decision supported:** Whether any benefit can be claimed against a credible baseline.
- **Status:** DRAFT v0.2 (2026-12-30; see 10_change_log.md). **No quantitative baseline exists.** Two qualitative baselines come from the brief. Every other value is UNKNOWN.
- **Owner:** FDE team. Baseline data owners: UNKNOWN.
- **Evidence references:** E-01, E-05, E-10; `03_metric_dictionary.md`; data requests DR-1..DR-7 in `module_2_discover/01_discovery_plan.md`.

Allowed labels per row: OBSERVED (client record, with file/system and location), DERIVED (formula and inputs shown), ASSUMED (validation method stated), SYNTHETIC (never client evidence), UNKNOWN. These map to the project labels OBSERVED-EVIDENCE, DERIVED, ASSUMPTION, SYNTHETIC-DATA and UNKNOWN. Synthetic datasets in `data/synthetic/` are generic and are not used here.

## Register
| Metric | Baseline value | Label | Period | Evidence | Needed to establish | Data request | Blocking dependency |
|---|---|---|---|---|---|---|---|
| MET-01 Plan attainment | UNKNOWN (direction only: below target, E-01) | PROVIDED-FACT (qualitative) / quantitative UNKNOWN | UNKNOWN (G-05) | business_problem.md para 1 | Run-level planned vs good output for a representative period | DR-1 | G-01 target definition; G-28 good output; G-27 history |
| MET-02 On-time run completion | UNKNOWN | UNKNOWN | UNKNOWN | none | Scheduled vs actual end per run | DR-1 | G-28 |
| MET-03 Late-start incidence | UNKNOWN | UNKNOWN | UNKNOWN | none | Scheduled vs actual start per run | DR-1 | G-28 |
| MET-04 Unplanned stop time share | UNKNOWN | UNKNOWN | UNKNOWN | none | Stop records with validated planned/unplanned class and scheduled time | DR-3, DR-2 | K-02, G-28, G-13 |
| MET-05 Unplanned stop frequency | UNKNOWN | UNKNOWN | UNKNOWN | none | Same as MET-04 | DR-3 | K-02 |
| MET-06 Time to respond | UNKNOWN | UNKNOWN | UNKNOWN | none | Stop time and maintenance start for stops needing repair | DR-3, DR-4 | G-14 |
| MET-07 Time to restore | UNKNOWN | UNKNOWN | UNKNOWN | none | Stop and restart time | DR-3 | G-13 |
| MET-08 Reactive maintenance share | UNKNOWN | UNKNOWN | UNKNOWN | none | Work orders with reactive/preventive class and hours | DR-4 | G-14 |
| MET-09 Schedule change rate | UNKNOWN | UNKNOWN | UNKNOWN | none | Schedule change history per run | DR-1 | G-12 |
| MET-10 First-pass yield | UNKNOWN | UNKNOWN | UNKNOWN | none | Rework and reject records linked to runs | UNKNOWN (no request yet) | G-20 |
| MET-11 Speed ratio | UNKNOWN | UNKNOWN | UNKNOWN | none | Run-hours, good units, standard rate | DR-1 (plus standards, no request yet) | Standard rate source |
| MET-12 Code consistency rate | UNKNOWN (direction only: inconsistent across shifts, E-05) | PROVIDED-FACT (qualitative) / quantitative UNKNOWN | UNKNOWN | business_problem.md complication | Re-coding sample against an agreed code list | DR-2, DR-3 | G-07, G-18, G-10 |
| MET-13 Uncoded or other share | UNKNOWN | UNKNOWN | UNKNOWN | none | Stop records with code values | DR-3, DR-2 | Code list |
| MET-14 Report agreement rate | UNKNOWN | UNKNOWN | UNKNOWN | none | Two leader reports for the same period | DR-5 | G-09 |
| MET-15 Reporting latency | UNKNOWN | UNKNOWN | UNKNOWN | none | Event or period timestamps vs report availability | DR-5 | G-09 |
| MET-16 Guardrails | UNKNOWN | UNKNOWN | UNKNOWN | none | Guardrail definitions | none | G-30 |
| MET-17 Reconciliation effort | UNKNOWN | UNKNOWN | UNKNOWN | none | Time log or observation of reconciliation effort | none yet | G-24, VS-3 |
| MET-18 Buffer level | UNKNOWN | UNKNOWN | UNKNOWN | none | Buffer stock and WIP with policy rationale | none yet | G-29 |
| MET-19 Avoidable cost per stop | UNKNOWN | UNKNOWN | UNKNOWN | none | Cost records attributable to stops | none yet | G-23 |
| MET-20 Scheduled hours at limiting resource | UNKNOWN | UNKNOWN | UNKNOWN | none | Scheduled time; identification of the limiting resource | DR-1, DR-3 | PC-01, G-03 |
| MET-21 Good output rate at limiting resource | UNKNOWN | UNKNOWN | UNKNOWN | none | Good units and run-hours at the limiting resource | DR-1 | PC-01 |

## Baseline quality rules (RECOMMENDATION)
1. A baseline needs a **window** long enough to include normal variation and a **named source** (system/file, location, extract date).
2. Duration-based baselines are computed only after planned/unplanned and scheduled-time definitions are agreed (K-02, G-28). Otherwise they are UNKNOWN, not "approximately X".
3. If only estimates exist, label ASSUMED, record who gave the estimate by role, and the validation method.
4. Do not compare shifts or operators from baseline data (K-02, D-M2-03).
5. Keep a **before** snapshot unchanged once any intervention starts; changes to definitions create a new baseline version.
6. Report the sample size and missingness with every baseline.

## Gaps and next action
MET-10, MET-11, MET-16, MET-17, MET-18 and MET-19 have no data request covering all their inputs (rework records, standard rate and guardrail definitions are not yet requested). Several other metrics also need standards (scheduled time, plan basis) that the client has not provided. Next: send DR-1 and DR-3 (masked), confirm G-27 history window, and resolve G-28. Owner: FDE team.
