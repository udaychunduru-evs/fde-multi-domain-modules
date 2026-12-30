# INT-01 Cross-Module Quality Review

- **Purpose:** Check the six approved modules as one body of work: traceability, orphans, contradictions, unsupported values, missing owners and blockers. Prompt: `prompts/review_all_modules.md`.
- **Audience:** FDE team, instructor, sponsor (readout in `02_`).
- **Status:** DRAFT v0.2 (2026-12-30; fixes from `05_validation_review.md`, see `06_change_log.md`). Nothing in Modules 1 to 6 was changed by this review ("do not silently repair"). Fixes await team decision.
- **Owner:** FDE team (review by Claude Code). Client owners: UNKNOWN.
- **Evidence:** DERIVED from the committed artifacts at tag `m6-v0.2-approved`. No client data exists.
- **Assumptions:** The module reviews (Modules 1 to 6) were accurate for their own scope.
- **Unknowns:** Everything the registers list as UNKNOWN (see `consolidated_assumptions_unknowns.csv`).
- **Next action:** Team decides on findings; then validate the capstone pack the same way as the modules.

**Method and limits.** Scripted checks across all registers (ID collisions, sequences, status, owner and label counts), a completed traceability matrix (`traceability_matrix.csv`) built from the module CSVs, and a read of each module's review and change log. This is not a re-read of every sentence of every file. Claims of "no contradiction" below mean "none found by these checks".

## 1. What the six modules established
| Fact | Count or state |
|---|---|
| Statements about the client that are PROVIDED-FACT | **5** (E-01 to E-05): targets are missed; lines, maintenance and planning exist; runs vary with delays; leaders want a clearer view; operators code downtime inconsistently across shifts |
| Evidence entries in total | 18 (10 PROVIDED-FACT, of which 5 are session approvals; 6 OBSERVED-EVIDENCE that data is absent; 1 UNKNOWN lead; 1 HYPOTHESIS) |
| Open unknowns, assumptions and hypotheses | **141**, all Open: 79 UNKNOWN, 44 HYPOTHESIS, 18 ASSUMPTION |
| Decisions logged | 44: 37 confirmed with module approval, 6 gate approvals "with accepted gaps", **1 still Proposed** (D-M4-03, ADR-001) |
| Design objects | 8 decisions, 21 metrics, 14 components, 15 interfaces, 9 data objects, 8 contracts, 16 requirements, 6 analytical tasks, 14 Mermaid diagrams |
| Data readiness | 0 READY, 0 PARTIALLY READY, 4 NOT READY, 4 UNKNOWN |
| Baselines and value | No quantitative baseline; every ROI input is blank; no benefit can be claimed |
| ML | Not justified now; entry criteria EC-1..EC-10 all NOT MET |

## 2. Traceability result
`traceability_matrix.csv` completes the chain from outcome to approval for all eight decisions (outcome, user, workflow step, decision, KPI, baseline, contracts, source kind, owner, readiness, components, analytical task, evaluation and monitoring, control, risk, blockers, approval).

| Check | Result |
|---|---|
| Every decision reaches at least one contract | Yes. DEC-01 to DEC-07 through DC-01..DC-08. DEC-08 reaches DC-01 through MET-20 and MET-21, and offline private inputs (SRC-08 to SRC-10) through MET-17 to MET-19. |
| Every decision reaches a component | Yes, including the pipeline components LC-07, LC-08, LC-11, LC-12, LC-13 (added to the matrix in v0.2). DEC-08 reaches LC-01 and LC-02 through DC-01; its offline inputs have no component. |
| Every decision reaches an analytical task | DEC-01 to DEC-07 reach AT-01. DEC-08 has none (it is an investment decision fed by the ROI model). |
| Every metric reaches a contract | MET-01 to MET-15, MET-20, MET-21 yes. **MET-16 to MET-19 do not** (offline; MET-16 undefined). |
| Every contract reaches a source owner | **No.** All source owners are UNKNOWN. |
| Every contract has a readiness rating | Yes (UNKNOWN or NOT READY). |
| Chain breaks at | Baseline (UNKNOWN everywhere), owner (UNKNOWN everywhere), approval (instructor sign-off UNKNOWN). |

## Severity terms (used in this pack)
- **Gate blocker:** stops a module or capstone gate. None exists; every module review said "No BLOCKER".
- **Decision blocker:** stops a client decision (build, model, invest) until evidence exists. X-B1 is one.
- **HIGH, MEDIUM, LOW:** as in the module reviews.

## 3. Findings
| ID | Severity | Finding | Where | Recommended action |
|---|---|---|---|---|
| X-B1 | **DECISION BLOCKER** (stops any client build, model or investment decision; not a gate blocker) | **The evidence base is five client facts and one paragraph.** No target, baseline, volume, cost, owner, system or sample exists. The value case (DEC-08) cannot be computed, no source can be rated, and no model can be tested. Each module passed its gate on "explicit and traceable", not on "validated". | All modules | Do not present anything as a finding. Obtain the Tier 1 client answers in `03_client_asks.md` before any decision beyond discovery. |
| X-H1 | HIGH | **Nobody is accountable for closing anything.** 62 of the 141 open items have owner UNKNOWN, and the remainder show "FDE team". No sponsor, data owner, definition approver, privacy owner, security owner or model owner is named. | Registers; H-R1 | Name the sponsor and role owners first (Ask Q1, Q4, Q5). |
| X-H2 | HIGH | **One dependency gates five modules: agreed definitions and consistent coding.** Module 3 metrics (all PROPOSED), Module 5 readiness (DC-02, DC-05 NOT READY; CB-3, CB-4), and Module 6 labels (EC-1, EC-2) all wait on it. Module 1 already says process first (mini-redesign; ADR-001 O2). | M3, M5, M6 | Treat definitions and the coding-consistency sample as the first workstream (Phase 1). |
| X-H3 | HIGH | **One approval gates three modules and is unowned.** The sampling pilot (M2, M4 O2), masked extracts (M5) and any shift or role feature (M6) all need purpose, consent and approval (G-10, G-47, G-51). The first workstream therefore depends on an approval nobody owns. | M2, M4, M5, M6 | Identify privacy, labour and legal approvers (Ask Q5) at the same time as the sponsor. |
| X-H4 | HIGH | **Work builds on an unapproved decision.** ADR-001 (D-M4-03) is still "Proposed" because it needs the client sponsor and architecture owner. Modules 5 and 6 assume its staged path. | M4 to M6 | Keep ADR-001 proposed; present it as the recommendation to be approved at Phase 0 exit. |
| X-M1 | MEDIUM | **Approval status is invisible in the files.** Approved artifacts still say "DRAFT v0.2" (deliberately not edited, so that approved text is not silently changed). A reader cannot tell approved from draft without the decision logs and Git tags. | M1 to M6 | Use the pack index in `README.md` as the status record; optionally stamp v1.0 in one versioned change after the capstone gate. |
| X-M2 | MEDIUM | **Six copies of the evidence register.** One entry (E-07) had a stale status ("Reassess in Module 6") in every copy; Module 6 has reassessed it. Registers also differ in which E-ids they hold. | M1 to M6 CSVs | The consolidated registers here supersede the copies; E-07 status is refreshed there with this note. Module copies remain as dated snapshots. |
| X-M3 | MEDIUM | **Placeholders in the Module 3 seed traceability.** `traceability_seed.csv` still reads "Module 4", "Module 5", "Module 6" for components, contracts and analytical tasks. | M3 | Superseded by `traceability_matrix.csv`; note in the next Module 3 change log if the team wants. |
| X-M4 | MEDIUM | **Gate approvals have no recorded approver identity or instructor sign-off.** All six gate rows say "User (approver identity/role not recorded; instructor sign-off UNKNOWN)". | Decision logs | Record approver and date if the engagement requires it. |
| X-M5 | MEDIUM (closed v0.3) | **Fourteen Mermaid diagrams were never rendered; now rendered, no syntax error.** Before rendering, syntax faults would have appeared only in front of an audience (carried L-04). | M1 to M6 | Done 2026-12-30: all 14 parsed and rendered (Mermaid 10.9.3, headless Chrome); copies in `rendered_diagrams/`. Residual: the team's own viewer is untested; re-render if a source diagram changes. |
| X-M6 | MEDIUM | **Metrics MET-16 to MET-19 have no data path.** MET-16 (guardrails) is undefined; MET-17 to MET-19 are offline value inputs. | M3, M4, M5 | Define MET-16 with safety and quality owners (Ask Q15); route MET-17 to MET-19 through the private finance route (D-M3-07, DR-11). |
| X-M7 | MEDIUM | **The value case is blank by design.** Any number quoted from the ROI model would be invented. The executive readout must not state benefit, cost, payback or ROI. | M3, readout | Keep inputs private; re-run `roi_calc.py` only on client-supplied private values. |
| X-L1 | LOW | **ID series start mid-sequence.** C-01..C-05 are absent (contradictions began at C-06 in Module 2); no collisions among 141 unique ids. | Registers | Note only; no action. |
| X-L2 | LOW | **Nothing is closed.** All 141 items are Open; no closure workflow exists. | Registers | Add a "closed by (evidence ref)" column when answers arrive. |
| X-L3 | LOW | **Duplicate wording.** Several gaps recur in different words (for example G-13, G-42, G-62 on timestamps; G-10, G-47, G-51 on privacy). | Registers | Group them in the asks (done in `03_`); no merging of IDs. |

## 4. Orphans
| Item | Why it is not linked downstream | Verdict |
|---|---|---|
| MET-16 to MET-19 | Offline or undefined | Intentional; see X-M6 |
| DEC-08 | Investment decision; fed by ROI model and DC-01 (MET-20, MET-21); no analytical task | Intentional |
| AT-05, AT-06 | Not justified / not considered | Intentional terminal items |
| FH-10, FH-11 | Features blocked by missing contract fields or sources | Intentional; recorded as blocked |
| SRC-08 to SRC-10 | Outside the data architecture (offline, private) | Intentional |
No unexplained orphan was found by these checks.

## 5. Contradictions
No factual contradiction between approved artifacts was found by these checks. Stale or duplicated statements: X-M2 (E-07), X-M3 (seed placeholders), X-M1 (status wording). One tension was surfaced and handled earlier: in-run prediction versus the batch default (C-20, D-M6-02).

## 6. Unsupported values
None. No artifact contains a figure with a unit or currency, a performance result or a vendor name (scripted scans passed in every module review). All counts quoted here are counts of rows or IDs.

## 7. Accepted-gap ledger (carried through the gates)
Review-local "L-" numbers restart in every module review (for example L-03 is "Mermaid not rendered" in Modules 1, 2 and 6 but "one material flow" in Module 5), so the pack uses stable IDs AG-01..AG-14. The same ledger is in `accepted_gaps_ledger.csv`.

| AG | Gap | Source reviews | Accepted at | Status | Cleared by |
|---|---|---|---|---|---|
| AG-01 | Sponsor, target, scope, owner unknown (H-R1) | M1 | M1 gate | Open | Q1, Q2, Q20 |
| AG-02 | Evidence base is one paragraph (H-R2) | M1 | M1 gate | Open | Tier 1 and 2 asks |
| AG-03 | No workflow evidence (H-R3) | M2 | M2 gate | Open | Interviews (Module 2 plan) |
| AG-04 | Baselines will be missing (H-R4) | M2 | M2 gate | Open | DR-1, DR-3, DR-4 |
| AG-05 | Confidential ROI inputs could be committed (H-R5) | M3 | not accepted; fixed | **Closed** in Module 3 v0.2 (private inputs, git-ignore, D-M3-07) | n/a |
| AG-06 | No credible baselines; value untestable (H-R6) | M3 | M3 gate | Open | Phase 1 measurement |
| AG-07 | Architecture feasibility unproven (H-R7) | M4 | M4 gate | Open | Source walkthrough (Q4) |
| AG-08 | Contracts and ratings unvalidated (H-R8) | M5 | M5 gate | Open | Masked samples and re-rating |
| AG-09 | No analytical claim testable (H-R9) | M6 | M6 gate | Open | EC-1..EC-10 |
| AG-10 | Mermaid diagrams not rendered (M1 L-03, M2 L-03, M3 L-04, M4 L-04, M5 L-04, M6 L-03) | M1 to M6 | each gate | **Closed** 2026-12-30: 14 of 14 rendered (`rendered_diagrams/`) | Viewer preview done |
| AG-11 | Duplicate register copies (M2 L-04, M4 L-06, M5 L-06, M6 L-04) | M2, M4 to M6 | M4 to M6 gates | **Addressed** by the consolidated registers; module copies remain as snapshots | This capstone |
| AG-12 | No data-classification scheme (M4 L-05) | M4 | M4 gate | **Closed on the team side** by Module 5 v0.2 (proposed C1 to C3); client scheme still UNKNOWN | Q11, G-34, G-35 |
| AG-13 | Only one material flow registered (M5 L-03) | M5 | M5 gate | Open | Add FL-15a and FL-15b if wanted |
| AG-14 | ADR-001 still Proposed (D-M4-03) | M4 | M4 gate | Open | Q25 |

## 8. Critical path (RECOMMENDATION)
Sponsor and owners (Q1, Q4, Q5) → approvals and access (Q5, Q6) → definitions and coding list (Q3) → masked sample (DR-1, DR-3, DR-4) → baselines and data quality results → re-rate readiness → decide on measurement layer → only then consider analytics. See `04_phased_recommendation.md`.
