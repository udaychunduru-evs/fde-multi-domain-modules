# M3-10 Module 3 Change Log

- **Purpose:** Record what changed between Module 3 versions and why, so no change is silent.
- **Audience:** FDE team, instructor.
- **Status:** Module 3 v0.2 (commit `73a7299`) **APPROVED with accepted gaps** by the user on 2026-12-30 (`decision_log.csv` D-M3-06). Approval covers the "traceable and transparent" limb only; no baseline, value or cost figure exists. Artifact files still carry "DRAFT v0.2" status lines and were deliberately not edited after approval; any change must be a new version (v0.3) with a change log entry. Local git tag: `m3-v0.2-approved`.
- **Owner:** FDE team (edits applied by Claude Code).
- **Version history:** v0.1 = commit `1daff0c` (artifacts) and `402de47` (validation review). Retrieve with `git show 1daff0c:artifacts/module_3_quantify/<file>`.

## v0.1 → v0.2 (2026-12-30)
Trigger: `09_validation_review.md`. Team instruction: apply the fixes as v0.2 with a change log. `09_validation_review.md` is kept as issued (it describes v0.1). H-R5 was resolved with the review's recommended approach (see C-1).

| Change | File | Finding | Detail |
|---|---|---|---|
| C-1 | `07_roi_model.md`, `README.md`, `roi_calc.py` docstring, `.gitignore`, `decision_log.csv` (D-M3-07) | H-R5 | Committed `roi_assumptions.csv` stays blank. Real client values go in a private copy outside the repository or a `*.private.csv` file; `*.private.*` is now git-ignored. The calculator takes the private file path. |
| C-2 | `roi_calc.py` | M-01 | Rewritten with validation: non-numeric values, ratios outside 0 to 1, non-whole or sub-1 horizon, discount rate at or below -1, negative quantities (margin excepted), reduction above baseline, low above high. Invalid input stops with an `INPUT ERROR` list (exit code 2). Messages fixed. Zero one-time cost no longer shows "net not positive". Re-tested on 8 scratch inputs held outside the repo. |
| C-3 | `roi_calc.py`, `07_roi_model.md` | M-02 | Net recurring benefit now needs only a benefit stream, AP-18 and AP-21; NPV, payback and ROI additionally need AP-17, AP-19, AP-20. Sensitivity prints net and NPV (when computable). Document and script now agree. |
| C-4 | `06_unit_economics.md`, `07_roi_model.md` | M-03 | UE-6 now divides by `AP-21 × UE-1`; scope stated as B1 only and undiscounted. |
| C-5 | `03_metric_dictionary.md`, `04_baseline_register.md`, `05_value_hypothesis_register.md`, `benefits_tracker.csv`, `roi_assumptions.csv`, `02_kpi_tree.md`, `decision_log.csv` (D-M3-08) | M-04 | Added MET-17 reconciliation effort, MET-18 buffer level, MET-19 avoidable cost per stop, MET-20 scheduled hours at the limiting resource, MET-21 good output rate at the limiting resource. VH-01, VH-04, VH-07, VH-08, BT-01, BT-04, BT-07, BT-08 and AP-01, AP-05, AP-09, AP-10, AP-14 now reference them. Baselines UNKNOWN. |
| C-6 | `02_kpi_tree.md`, `01_decision_architecture.md`, `traceability_seed.csv` | M-05 | Metric-to-decision mapping reconciled in both files. MET-10 now feeds DEC-05 and DEC-07; MET-16 is listed under DEC-07 and applies to all; MET-11 feeds DEC-01 and DEC-05; MET-03 and MET-05 also feed DEC-05; MET-04 also feeds DEC-01. |
| C-7 | `03_metric_dictionary.md`, `decision_log.csv` (D-M3-09) | M-06 | Shift roll-up of MET-04 marked BLOCKED until G-28 and the code-consistency test are met (K-02, D-M2-03). Cadence changed to per run or period. |
| C-8 | `08_executive_readout.md` | M-07 | "Have been identified" changed to "are hypothesised". Plain-language summary added at the top and a reference key at the end; detailed sections keep IDs for traceability. |
| C-9 | `03_metric_dictionary.md` | L-01 | MET-15 uses period end only; event-based latency deferred as MET-15b. |
| C-10 | `04_baseline_register.md` | L-02 | Label mapping to project labels stated. |
| C-11 | `07_roi_model.md` | L-03 | Stated that no one-time benefit stream has been identified. |
| C-12 | Eight artifacts, `README.md` | — | Status lines bumped to v0.2; README index and this log added. |

## Findings not changed (open)
| Finding | Why open | Next action |
|---|---|---|
| H-R6 no credible baselines | Needs client data | DR-1, DR-3 (masked), G-27, G-28, G-21..G-26 |
| L-04 Mermaid not rendered (9 diagrams across Modules 1 to 3) | No renderer available | Preview in a Mermaid viewer |
| L-05 three copies of E-01..E-10 | Consolidation belongs to the capstone register | Keep Module 1 as source of truth |
| Carry-overs H-R1, H-R2, H-R3, H-R4 | Need client answers | G-01..G-04, sponsor context, discovery |

## Remaining unverified
All metric definitions (PROPOSED or PENDING), all baselines (UNKNOWN), all value hypotheses, every ROI input (blank), decision-makers and cadences. No client evidence has been added since Module 1.
