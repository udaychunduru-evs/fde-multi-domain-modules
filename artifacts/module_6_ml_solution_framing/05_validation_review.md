# M6-05 Module 6 Validation Review

- **Purpose:** Validate Module 6 drafts for evidence quality, label discipline, leakage and evaluation soundness, and traceability before the exit gate.
- **Audience:** FDE team, instructor.
- **Status:** DRAFT v0.1 (2026-12-30). Review of commit `520cefa`. No Module 6 artifact was changed by this review ("do not silently repair"); fixes await team approval.
- **Owner:** FDE team (review run by Claude Code). Client analytics owner, governance approver: UNKNOWN.
- **Method:** Read of the five content files, five CSVs and README against `CLAUDE.md` and the workbook Module 6 prompt. Scripted checks: secrets/PII/URLs/emails, vendor and library names, figures and performance claims (percentages, currency, AUC, accuracy), ID resolution against Modules 1 to 6, definition-versus-use check for LK, EV, MON, OA, EC, BL, FH, FX, AT, LB IDs, register row counts, CSV column consistency, Mermaid count. Formula and logic review of EV-01 to EV-07, the validation design and the framing card.
- **Evidence:** All findings are DERIVED from the committed files. No data exists (E-18).
- **Assumptions:** Framing without data is the intended output of this module.
- **Unknowns:** Every analytical parameter (G-52..G-62).
- **Next action:** Team decision on fixes, then "Apply the fixes as v0.2 with a change log".

## Verdict
**No BLOCKER. Conditional pass for the Module 6 gate on the "defined" limb only.** Analytical framing, baselines, leakage checks, evaluation and monitoring are all defined, and the module claims no performance. The recommendation (no ML now, gated entry criteria) matches the evidence. Nothing can be tested. One evaluation formula is ambiguous, one task has no evaluation or label specification, and two baseline and decision-mapping inconsistencies should be fixed in v0.2.

## Checks that passed
| Check | Result |
|---|---|
| Invented performance | None. No accuracy, AUC, lift value, cost, threshold, horizon or event rate appears. All parameters are UNKNOWN with a gap ID. |
| Invented vendors, libraries | None. |
| Secrets, PII, URLs, emails | None found. |
| ID resolution | Every ID cited resolves; all LK-1..10, EV-1..7, MON-1..7, OA-1..9, EC-1..10, BL, FH-01..12, FX-1..6, AT-01..06, LB-01 used are defined. Register has 19 rows matching the markdown. |
| Label and leakage discipline | Label tied to agreed definitions; forbidden inputs listed (identity, shift, post-T values, target stop attributes, aggregates over the label window); 10 leakage checks incl. as-of rebuild and late-entry effects. |
| Validation design | Time-ordered, rolling origin, gap of at least horizon plus label delay, group holdout, minimum events, intervals, no random splits, test used once. |
| Privacy | No operator identity or shift feature or subgroup; small-group rule and identity-proxy check present. |
| Justification of ML | Stated as a conditional recommendation, consistent with ADR-001 (O5 deferred); cause prediction rejected on evidence (E-05). |
| Human control | Model never acts; no write-back; named-role review; override logging by role. |
| Consistency with earlier modules | Batch default, K-02, ADR-002, D-M3-07 (private costs) all honoured. In-run conflict (C-20) surfaced. |
| Entry criteria | EC-1..EC-10 each tied to a gap or blocker; none claimed met. |

## Findings
| ID | Severity | Finding | File | Remediation |
|---|---|---|---|---|
| H-R9 | HIGH | **No analytical claim can be tested.** No labels, base rate, baseline, cost, action or owner exist; every parameter is UNKNOWN and all ten entry criteria are NOT MET. This is the same root as H-R6 (no baselines), H-R7 (feasibility) and H-R8 (contracts unvalidated). | all | Accept as an explicit gap at the gate. Close only through EC-1..EC-10. |
| H-R1..H-R4, H-R6..H-R8 | HIGH (carried; accepted at earlier gates) | Sponsor, target, scope and owner unknown; thin evidence base; no workflow evidence; no baselines; feasibility and contracts unvalidated. | n/a | Carried as accepted gaps. |
| M-01 | MEDIUM | **EV-01 formula is ambiguous and may double count.** It subtracts "misses × cost of a miss, when they differ from the baseline" while benefits count only caught events. A miss is already an unrealised benefit; charging a miss cost on top counts it twice unless the miss cost is an extra cost beyond lost benefit. Terms (value of an avoided stop, cost of a false alarm, running cost) have no source or unit. | `04_evaluation_monitoring_plan.md` | Restate as: net benefit = Σ(benefit per caught event relative to baseline) − Σ(cost per false alarm) − running cost, with misses entering only through the baseline comparison. Name each input, its source (private inputs AP-xx, G-53) and unit. |
| M-02 | MEDIUM | **AT-03 (forecast) has no label, features or evaluation.** The label register and EV-01..EV-07 describe AT-04 only. `traceability_extension.csv` points AT-03 to "EV-04 style" and "FH-06; FH-09 (variants UNKNOWN)". | `03_`, `04_`, `traceability_extension.csv` | Add an AT-03 target definition (for example good quantity per run versus plan) and forecast-error metrics (error versus BL-F0, bias, by resource), or mark AT-03 as "framed at task level only; evaluation deferred" in the verdict. |
| M-03 | MEDIUM | **Baseline set is inconsistent.** `02_` principle 2 says a model must beat the best simple baseline; EV-04 and the verdict use BL-1 to BL-3 only, leaving out BL-0 (current practice), which `02_` calls "the real alternative". | `02_`, `04_` | Include BL-0 in EV-04 and the verdict, or state why BL-0 cannot be measured and what replaces it. |
| M-04 | MEDIUM | **EV-04 is mislabelled and ill-defined.** "Lift" normally means a ratio; EV-04 is defined as a difference ("result minus the result of the best baseline") with no stated measure. | `04_` | Rename to "improvement over best baseline" and state the measure it applies to (net benefit, precision at capacity, recall at capacity). |
| M-05 | MEDIUM | **Decision mapping mismatch.** DEC-05 is about a run at risk; AT-04 predicts a resource-window. The framing card also gives two unit definitions (resource-day or window from run release). The link to DEC-05 is not shown. | `01_` | Choose the unit explicitly (or list as two variants with their decisions), and show how a window risk supports the run-level decision DEC-05. |
| M-06 | MEDIUM | **Safety and control-group wording is incomplete.** The feedback-loop control keeps "a comparison group where safe and feasible". Withholding alerts from a resource is a safety and operations decision; G-59 names safety only as an unknown. | `04_` | Add: no group is denied an alert for experimental reasons without safety and operations approval; shadow mode and historical comparison are preferred. |
| L-01 | LOW | **Planned/unplanned class timing.** The label depends on a class that may be assigned after the event (G-44). The label-delay rule covers late entries but not late classification. | `03_` | Add class-assignment time to G-62 and to LK-7. |
| L-02 | LOW | **Entry criterion EC-3 depends on fields not in the approved contracts** (entry time per record). The dependency is noted in D-M6-05 but not shown in EC-3. | `01_` | Reference D-M6-05 and the Module 5 v0.3 request in EC-3. |
| L-03 | LOW | **Mermaid not rendered** (14 diagrams across Modules 1 to 6). | `01_` and earlier | Preview in a Mermaid viewer before the capstone. |
| L-04 | LOW | **Duplicate register copies** (E-01..E-16 in Modules 1, 4, 5, 6). | CSVs | Consolidate at the capstone. |
| L-05 | LOW | **Module 6 status wording.** The README says "no ML now; frame AT-04", while the traceability verdict says AT-03 and AT-04 are "later; conditional". Not wrong, but the README omits AT-03. | `README.md` | Name AT-03 and AT-04 together. |

## Traceability
Outcome to user to workflow to decision to KPI to data element to source/owner to contract/readiness to architecture to analytical task to evaluation/monitoring is present in `traceability_extension.csv` for AT-01..AT-06. Gaps: M-02 (AT-03 evaluation), M-05 (DEC-05 to AT-04 unit). Source/owner links remain UNKNOWN by design (Module 5).

## Critical blockers
None for the gate. Operational blockers are the entry criteria EC-1..EC-10 and Module 5 blockers CB-1..CB-8.

## Capstone items outstanding (not part of this gate)
Consolidated registers, end-to-end traceability matrix, integrated executive readout, client asks and phased recommendation.

## Next actions
1. Team decides which findings to accept or fix (recommend fixing M-01 to M-06 and L-01, L-02, L-05).
2. Apply as v0.2 with a change log (`06_change_log.md`); keep v0.1 in Git history.
3. Record the gate decision (D-M6-07) with H-R9 and the carried H-R items as accepted gaps.
