# M1-06 Module 1 Change Log

- **Purpose:** Record what changed between Module 1 versions and why, so no change is silent.
- **Audience:** FDE team, instructor.
- **Status:** Module 1 v0.2 (commit `e568c10`) **APPROVED with accepted gaps** by the user on 2026-12-30 (`decision_log.csv` D-05). The artifact files still carry their "DRAFT v0.2" status lines; they were deliberately not edited after approval. Any further change must be a new version (v0.3) with a change log entry. Local git tag: `m1-v0.2-approved`.
- **Owner:** FDE team (edits applied by Claude Code).
- **Version history:** v0.1 = commit `635d334` (artifacts) and `8805b58` (validation review). Retrieve with `git show 635d334:artifacts/module_1_frame/<file>`.

## v0.1 → v0.2 (2026-12-30)
Trigger: `05_validation_review.md`. Team instruction: apply the MEDIUM fixes and the cheap LOW fixes.

| Change | File | Finding | Detail |
|---|---|---|---|
| C-1 | `02_system_boundary_map.md` | M-01 | All arrows changed from solid to dashed and tagged (HY). Legend and interaction text state that no flow is validated. Node X4 marked "not in brief, UNKNOWN". |
| C-2 | `03_causal_loop_diagram.md` | M-02 | B1 re-described as the balancing leg of R3. The loop count is now 3 closed loops (R1, R2, R3). Earlier statement of "4 loops" is superseded. |
| C-3 | `03_causal_loop_diagram.md` | L-02 | Added link H-C2 to the link register with confirming and refuting evidence. |
| C-4 | `01_problem_framing_canvas.md` | M-03 | Stakeholder table split into PF (existence, coding use) and HY (responsibilities). Removed the unlabelled claim that planning "sets targets" (now G-01). |
| C-5 | `00_input_gap_analysis.md`, `evidence_register.csv` | M-04 | E-06 labelled UNKNOWN in both files. E-07 relabelled HYPOTHESIS with confirming/refuting criteria (D-01). |
| C-6 | `00_input_gap_analysis.md` | L-01 | C-05 wording corrected: same sentences and order, only heading format differs. |
| C-7 | `04_mini_redesign_one_pager.md` | L-05 | Data-handling risk now names consent, residency and retention as UNKNOWN items for human review. |
| C-8 | `decision_log.csv` (new) | L-04 | Decisions D-01 to D-05 recorded. |
| C-9 | `06_change_log.md` (new), `README.md` | L-04 | This log; folder index added. |
| C-10 | Five artifacts | — | Status line bumped to v0.2. |

## Findings not changed (open)
| Finding | Why open | Next action |
|---|---|---|
| H-R1 sponsor, target, scope and owner unknown | Needs client answers | Ask G-01, G-02, G-03, G-04 |
| H-R2 evidence base is one paragraph | Needs client context | Request sponsor context, existing reports and code list |
| L-03 Mermaid not rendered | No renderer was run | Preview both diagrams in a Mermaid viewer |
| L-04 (part) contradictions C-01..C-05 not in a register | Optional | Add to `assumptions_unknowns.csv` if the team wants |

## Remaining unverified
All brief statements remain as supplied; none validated with the client. No causal link has evidence. Role responsibilities, flows, systems, owners, targets and the scope of the reason-code inconsistency are unverified.
