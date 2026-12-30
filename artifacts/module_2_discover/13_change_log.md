# M2-13 Module 2 Change Log

- **Purpose:** Record what changed between Module 2 versions and why, so no change is silent.
- **Audience:** FDE team, instructor.
- **Status:** Module 2 v0.2 (commit `8a92e3d`) **APPROVED with accepted gaps** by the user on 2026-12-30 (`decision_log.csv` D-M2-05). Approval covers the "gaps explicit" limb only; nothing in Module 2 is client-validated. Artifact files still carry "DRAFT v0.2" status lines and were deliberately not edited after approval; any change must be a new version (v0.3) with a change log entry. Local git tag: `m2-v0.2-approved`.
- **Owner:** FDE team (edits applied by Claude Code).
- **Version history:** v0.1 = commit `c6cedaa` (artifacts) and `cb545e5` (validation review). Retrieve with `git show c6cedaa:artifacts/module_2_discover/<file>`.

## v0.1 → v0.2 (2026-12-30)
Trigger: `12_validation_review.md`. Team instruction: apply the fixes as v0.2 with a change log. `12_validation_review.md` is kept as issued (it describes v0.1).

| Change | File | Finding | Detail |
|---|---|---|---|
| C-1 | `04_hardened_problem_statement.md` | M-01 | "Supersedes" replaced by "refines ... Module 1 artifacts are unchanged". The sentence that leaders "cannot see clearly" now reads "want a clearer view ... (E-04); how clear or unclear the current view is remains UNKNOWN (G-09)". |
| C-2 | `01_discovery_plan.md`, `07_capability_map.md` | M-02 | Data requests R-1..R-7 renamed DR-1..DR-7. Capabilities C1..C10 renamed CAP-1..CAP-10 (diagram node IDs CAP1..CAP10). Logged as D-M2-06. |
| C-3 | `03_interview_guides.md` | M-03 | Guide A Q3 and Guide C Q3 reworded to remove presupposition. |
| C-4 | `01_discovery_plan.md` §6, `03_interview_guides.md` rule 6 | M-04 | Added: raw notes held outside the repo in client-approved storage; only anonymised role-level summaries committed; retention UNKNOWN. |
| C-5 | `05_personas.md` | M-05 | P-01 goal relabelled HYPOTHESIS (inferred from E-01). |
| C-6 | `04_hardened_problem_statement.md` | M-06 | Scope line clarifies supply is examined only as a possible cause of late starts (PC-06, DP-01). |
| C-7 | `11_constraint_analysis.md` | L-01 | K-03 and K-04 sourced to "project instruction (CLAUDE.md)" and both labelled PROVIDED-FACT. |
| C-8 | `assumptions_unknowns.csv` | L-02 | Added VS-1..VS-5 and PQ-1..PQ-5 as HYPOTHESIS rows. |
| C-9 | `10_current_state_value_stream.md` | L-03 (part) | Removed `|` characters from node text (replaced by `/`), as a precaution for rendering. Diagrams are still not rendered. |
| C-10 | `evidence_register.csv`, `README.md` | L-04 | E-07 reference qualified as "Module 1 decision D-01". README states that Module 1's `evidence_register.csv` is the source of truth for E-01..E-08 until changed. |
| C-11 | `07_capability_map.md` | L-05 | CAP-6 maturity cell reworded to "Inconsistent coding stated (E-05); maturity UNKNOWN". |
| C-12 | `03_interview_guides.md` | L-06 | Added a closing section for all guides. |
| C-13 | `decision_log.csv` (D-M2-06), `README.md`, this file | — | Decision, index and change log added. Status lines bumped to v0.2 in the seven edited artifacts. |

M-07 (hand-off summary error about K-01..K-06 labels) needed no file change; the correction is in `12_validation_review.md`.

## Findings not changed (open)
| Finding | Why open | Next action |
|---|---|---|
| H-R3 no workflow evidence; exit criteria unmet | Needs client discovery | Phase 0 to 2 of `01_discovery_plan.md`, or instructor accepts the gaps (D-M2-02, D-M2-05) |
| H-R4 baselines will block Module 3 | Needs data | Obtain DR-1 and DR-3 (masked), or register baselines as UNKNOWN |
| L-03 Mermaid not rendered | No renderer available | Preview all five diagrams in a Mermaid viewer |
| Module 1 carry-overs H-R1 and H-R2 | Needs client answers | G-01..G-04 and sponsor context |

## Remaining unverified
All journey steps (UNVALIDATED), dependencies (SUSPECTED), suspected constraints, personas, capability maturity, stakeholder roles and every timing, volume and rate. No client evidence has been added since Module 1.
