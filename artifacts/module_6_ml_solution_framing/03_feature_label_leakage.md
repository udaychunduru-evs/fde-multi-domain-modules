# M6-03 Feature, Label and Leakage Hypotheses

- **Purpose:** State candidate features and the label for AT-04, whether each would be available at prediction time T, and the leakage checks that must pass before any training.
- **Audience:** FDE team, instructor, client analytics owner.
- **Decision supported:** Which inputs may be used, which are forbidden, and how leakage will be detected.
- **Status:** DRAFT v0.2 (2026-12-30; fixes from `05_validation_review.md`, see `06_change_log.md`). **All features are HYPOTHESIS.** None has been tested or shown to carry signal. The register is `feature_label_register.csv`.
- **Owner:** FDE team. Analytics owner: UNKNOWN.
- **Evidence:** Module 5 contracts (DERIVED field availability); E-05 for label risk. No data.
- **Assumptions:** A-13 (linkable records), A-14.
- **Unknowns:** Signal in any feature; entry time of records (G-62); product or run type availability (not in DC-01); process signals (G-60).
- **Next action:** Confirm field availability and entry times with source owners; run leakage checks LK-1..LK-10 on a masked sample before training. Owner: FDE team.

## Label (target)
| Item | Specification |
|---|---|
| Name | LB-01 Unplanned stop of at least D minutes at the resource within horizon H after T |
| Source | DC-02 (`stop_start`, `stop_end`, `planned_class`, `resource_id`) under agreed definitions (DC-05) |
| Parameters | D, H: UNKNOWN (G-54, G-55) |
| Risks | Planned or unplanned class is itself inconsistently applied (G-44); stop times may be manual (G-42); coding changes alter the label over time (G-61); late entries (G-62) |
| Not used as target | The cause code (C-22); duration of stop (separate task, not framed) |
| Label fixed | Only after the window plus a delay for late entries; revisions are tracked |

## Label for AT-03 (forecast of output)
| Item | Specification |
|---|---|
| Name | LB-02 Good quantity of a run as a share of planned quantity (or the absolute gap), known after the run closes |
| Source | DC-01 (`good_quantity`, `planned_quantity`, `closed_flag`) under agreed definitions of good output (G-28) |
| Prediction time | Before run release (batch-supported) |
| Features | Plan and schedule data known at that time (FH-06, FH-07), recent resource performance (FH-09); the forecast variants are HYPOTHESIS and share the leakage checks LK-1..LK-10 |
| Risks | Good output definition not agreed; late closure of runs; plan revised after release |
| Baselines | BL-F0..BL-F2 (`02_`) |

## Candidate features for AT-04 (summary; full list in the CSV)
| FH | Feature idea | Contract field | Available at T? | Note |
|---|---|---|---|---|
| FH-01 | Count of unplanned stops at the resource in the last N days | DC-02 | Yes, if entries are recorded before T (needs entry time) | N UNKNOWN |
| FH-02 | Time since last unplanned stop | DC-02 | As FH-01 | |
| FH-03 | Share of stops coded "other" or uncoded in recent window | DC-02 | As FH-01 | Data-quality signal, not a cause |
| FH-04 | Time since last preventive work order at the resource | DC-03 | Yes, for work completed before T | |
| FH-05 | Open reactive work orders at T | DC-03 | Needs status as of T | Needs as-of snapshot |
| FH-06 | Planned run length and planned quantity of runs in the window | DC-01 | Yes (planned data) | Plan known at T |
| FH-07 | Count of schedule changes before T in the window | DC-01 | Only changes recorded before T | Needs entry time |
| FH-08 | Day of week and calendar position (not shift) | DC-05 | Yes | Shift excluded (K-02) |
| FH-09 | Recent run speed or plan attainment of the resource (MET-11, MET-01) | DC-01 | Runs closed before T only | Closing time may be late |
| FH-10 | Product or run type | Not in DC-01 | UNKNOWN | Field missing; add to contract if confirmed |
| FH-11 | Process or condition signals | Not in any contract | UNKNOWN (G-60) | Out of scope until sources and latency are known |
| FH-12 | Recent first-pass yield or rework | DC-04 | Only if linked and available before T | Optional source (A-11) |

## Forbidden inputs (excluded by design)
| FX | Input | Reason |
|---|---|---|
| FX-1 | Operator or technician identity, any hashed form | ADR-002, D-M4-04 |
| FX-2 | `shift_label` as a feature or for subgroup comparison | K-02; D-M2-03; D-M3-09 |
| FX-3 | Any value recorded after T, including `stop_end`, `actual_end`, `good_quantity` and `closed_flag` of runs not closed at T | Leakage |
| FX-4 | Reason code, duration or work order of the target stop itself | Post-outcome information |
| FX-5 | Metric results (DC-08) computed over a period that includes the label window | Leakage through aggregation |
| FX-6 | Any field that combines identity with shift and resource to single out a person | Privacy; small-group rule (G-51) |

## Leakage checks (run before training; all must pass)
| LK | Check | How | Failure means |
|---|---|---|---|
| LK-1 | Every feature is computed from records entered at or before T | Use entry time per record; rebuild as-of snapshots | Future information used (G-62) |
| LK-2 | No feature uses the target stop or its linked work order | Exclude records overlapping the label window | Label leakage (FX-4) |
| LK-3 | Run attributes known only at closure are not used for open runs | Check `closed_flag` as of T | Closure leakage |
| LK-4 | Aggregates (rates, averages) use only data before T | Recompute at each T | Aggregation leakage (FX-5) |
| LK-5 | Train and test windows are separated by at least horizon plus label delay | Gap rule in `04_` | Overlap between train and test |
| LK-6 | The same resource-time never appears in train and test via overlapping windows | Check window overlap | Duplicate leakage |
| LK-7 | Backfilled or corrected records, and late assignment of the planned or unplanned class, do not alter history seen at T | Compare as-of data with final data; quantify differences | Hindsight leakage |
| LK-8 | A feature with implausibly high predictive power is investigated before it is trusted | Single-feature checks; inspect top features | Hidden leak, or a proxy for the label |
| LK-9 | Definition-version changes do not cross the train and test boundary unflagged | Check DC-05 version per window | Label drift mistaken for performance |
| LK-10 | No feature is a proxy for operator or shift identity | Review of high-cardinality and time-of-day features | Privacy breach by proxy |

## Data requirements surfaced (feed back to Module 5)
1. **Entry time per record and class-assignment time** (when planned or unplanned was set or changed) in DC-01, DC-02 and DC-03 (G-62). Without it, LK-1 and LK-7 cannot be tested.
2. **Product or run type** if FH-10 is to be considered (not in DC-01).
3. **Work order status history** as of a time (FH-05).
These are change requests for a later Module 5 version, not edits made here (D-M6-05).

## Gaps
Whether any feature carries signal; whether needed timestamps exist.
