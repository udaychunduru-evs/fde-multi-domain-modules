# M6-02 Baseline Design

- **Purpose:** Define credible baselines that any analytical task must beat, and how they will be measured on the same windows as a model.
- **Audience:** FDE team, instructor, client analytics and operations owners.
- **Decision supported:** Whether a model adds anything over what people or simple rules already do.
- **Status:** DRAFT v0.2 (2026-12-30; fixes from `05_validation_review.md`, see `06_change_log.md`). **No baseline has been measured.** Designs only.
- **Owner:** FDE team. Baseline data owner: UNKNOWN.
- **Evidence:** None quantitative. Module 3 baseline register: all UNKNOWN.
- **Assumptions:** A-17.
- **Unknowns:** Every baseline result; current practice for attending to at-risk runs (G-52).
- **Next action:** Measure BL-0 to BL-3 on masked history once EC-1..EC-3 are met. Owner: FDE team.

## Baseline principles (RECOMMENDATION)
1. A baseline is what happens **without** the model, measured on the **same windows, population and label** as the model.
2. A model must beat the **best simple baseline**, not only the worst.
3. A baseline is reported with its definition version and data window (DC-05).
4. No baseline value may be stated before it is measured (UNKNOWN until then).

## Baselines for AT-04 (unplanned stop risk)
| BL | Baseline | How it works | Data needed | Why it matters |
|---|---|---|---|---|
| BL-0 | Current practice | Whatever supervisors and planners do today to spot at-risk resources; measured by what actions follow stops and how early they are noticed | Interviews, DR-3, DR-4 | The real alternative; may be informal. Practice UNKNOWN (G-52) |
| BL-1 | Base rate | Same risk for every resource-window = overall event rate in the training period | DC-02, DC-01 | Floor; shows whether any ranking helps |
| BL-2 | Resource history | Rank resources by their own recent unplanned-stop frequency (look-back length UNKNOWN) | DC-02 | Often strong; a model must beat it |
| BL-3 | Maintenance-state rule | Flag resources by time since last preventive work or open reactive orders (rule from agreed definitions; threshold UNKNOWN) | DC-03 | Tests whether a rule captures the signal (AH-08) |

## Baselines for AT-03 (output forecast)
| BL | Baseline | How it works |
|---|---|---|
| BL-F0 | The plan | Planned quantity is the forecast; error is the existing plan-versus-actual gap (MET-01) |
| BL-F1 | Naive repeat | Same as the last comparable run or period for the resource |
| BL-F2 | Historical mean by resource | Average of recent comparable runs; period UNKNOWN |

## Baseline for AT-02 (coding rules)
Current MET-12 and MET-13 before any rule or guidance change (Module 3 baseline register). No model.

## Reporting a comparison (template, no values)
| Item | Content |
|---|---|
| Windows | Same set for every baseline and any model |
| Metric | Those in `04_` (business-linked) |
| Result | UNKNOWN until measured |
| Uncertainty | Interval from temporal resampling |
| Verdict | Model adds value only if it beats the best of BL-0 to BL-3 at the agreed alert capacity and net benefit is positive using private costs. If BL-0 cannot be measured (current practice is informal), it is described from interviews, marked qualitative, and the comparison is made against BL-1 to BL-3 with that limit stated in the report |

## Gaps
All baseline values. Even the data fields BL-2 and BL-3 need (entry time, work type) are not yet contract-ready (G-62).
