# M4-06 Module 4 Validation Review

- **Purpose:** Validate Module 4 drafts for evidence quality, label discipline, completeness and traceability before the exit gate.
- **Audience:** FDE team, instructor.
- **Status:** DRAFT v0.1 (2026-12-30). Review of commit `ecfbc16`. No Module 4 artifact was changed by this review ("do not silently repair"); fixes await team approval.
- **Owner:** FDE team (review run by Claude Code). Client architecture owner, ADR approver: UNKNOWN.
- **Method:** Read of the six content files, four CSVs and README against `CLAUDE.md` and the workbook Module 4 prompt. Scripted checks: vendor/product names, figures with units, secrets/PII/URLs, ID resolution (G, C, A, AH, PH, PC, PQ, VS, VH, E, K, MET, DEC, CAP) against Modules 1 to 3 registers, coverage of metrics, components, interfaces and data objects by requirements and traceability CSV.
- **Evidence:** All findings are DERIVED from the committed files (grep counts reproduced by the scripted checks). No client evidence exists (E-06 UNKNOWN).
- **Assumptions:** Hypothesis-level architecture is the intended output of this module given no client data.
- **Unknowns:** Whether any source system exists, is reachable or can be read-only extracted (G-31, G-33, G-35, G-36, G-38).
- **Next action:** Team decision on fixes, then "Apply the fixes as v0.2 with a change log".

## Verdict
**No BLOCKER. Conditional pass for the Module 4 gate on the "traceable and explicitly marked" limb only.** The architecture is technology-neutral, every component carries a classification (0 CONFIRMED, 5 CANDIDATE-EXISTING, 7 LOGICAL-NEW, 1 cross-cutting, 1 deferred), and unknowns are named. Feasibility is unproven because no source is confirmed. Several traceability gaps and one labelling error should be fixed in v0.2.

## Checks that passed
| Check | Result |
|---|---|
| Invented vendors, products | None. No product or vendor names. |
| Invented figures | None. No number with a unit or currency. ADR ratings are qualitative. |
| Secrets, PII, URLs, emails | None found (scan exit 1 = clean). |
| ID resolution | Every G, C, A, AH, E, K, MET, DEC and CAP ID cited in Module 4 resolves to a register or table in Modules 1 to 4. |
| Component classification | All 14 components carry one of the four classes; none claims CONFIRMED. |
| Trust boundaries and flow direction | TB-A to TB-D defined; extraction one-way and read-only; no write-back (ADR-001). |
| ADR structure | Drivers, options, trade-offs, decision, consequences, revisit triggers present; approver UNKNOWN stated. |
| Privacy posture | Operator identity excluded (ADR-002); purpose, access and consent flagged for human review. |

## Findings
| ID | Severity | Finding | File | Remediation |
|---|---|---|---|---|
| H-R7 | HIGH | **Architecture feasibility is unproven.** No source system is confirmed; reachability, extraction method, interval, retention and ownership are UNKNOWN (G-31, G-33, G-35, G-36, G-38) and the ADR approver is UNKNOWN. The staged path (ADR-001) is therefore a recommendation, not a tested design. | all | Keep as accepted gap with explicit wording at the gate. Close through source walkthrough and data requests (DR-1 to DR-7) in Module 5. |
| H-R1..H-R4, H-R6 | HIGH (carried; accepted at earlier gates) | Sponsor, target, scope and owner unknown; thin evidence base; no workflow evidence; no baselines. | n/a | Carried as accepted gaps. |
| M-01 | MEDIUM | **Untraced components, interfaces and objects.** LC-04, LC-05, IF-11, IF-14, IF-15, DO-04 and DO-08 are cited by no architecture requirement (AR). Quality record capture and comparison with existing reports have no requirement. IF-04 is cited only through ranges. | `01_architecture_requirements.md`, `traceability_extension.csv` | Add or extend ARs, or mark each item as supporting/optional with its reason. |
| M-02 | MEDIUM | **Metric coverage is incomplete.** MET-10 is in the blueprint only (absent from requirements and CSV). MET-16 to MET-19 have no component or requirement coverage and are not stated as offline/manual or out of scope. MET-02, 03, 05, 07, 08, 09, 11, 20 appear only in the CSV, not the requirements body. | `01_`, `traceability_extension.csv`, `04_integration_blueprint.md` | Map MET-10; state MET-16 to MET-19 as offline/manual inputs or out of scope; list all metrics in the requirements body or a pointer to the CSV. |
| M-03 | MEDIUM | **LC-05 is mislabelled.** CANDIDATE-EXISTING is defined as "a lead from the brief". The brief does not mention existing reports (E-04, H-05 and G-09 only). | `03_application_landscape.md` | Relabel as ASSUMPTION (or LOGICAL-NEW comparison input) and cite G-09. |
| M-04 | MEDIUM | **Operator-identity wording is inconsistent.** TB-B says "pseudonymised or no operator identity"; IF-01 says "drop or hash"; ADR-002 says identity is not extracted. | `02_`, `04_`, `05_` | Use one rule: not extracted; hashing only as a fallback if a source cannot omit it, with approval. |
| M-05 | MEDIUM | **DO-01 lacks a scheduled or available-time attribute.** MET-04 and MET-20 need a scheduled-time basis and planned-stop treatment (G-28). | `04_integration_blueprint.md` | Add scheduled time and planned-stop attributes to DO-01, or add a separate data object. |
| L-01 | LOW | **Speculative wording.** LC-12 says "Likely an enterprise service". | `03_application_landscape.md` | Replace with UNKNOWN. |
| L-02 | LOW | **"History retained" and "full change history" without a retention policy.** Retention is UNKNOWN (G-10, G-35). | `04_integration_blueprint.md` (IF-02, IF-06), `05_` | Add "retention period UNKNOWN; for human review". |
| L-03 | LOW | **ADR ratings and cost claim lack stated basis.** "+/−/?" are team judgement; "O4 is the most demanding" is unevidenced. | `05_architecture_decision_record.md` | Label as ASSUMPTION (qualitative judgement). |
| L-04 | LOW | **Mermaid not rendered** (12 diagrams across Modules 1 to 4). | `02_`, `03_` | Preview in a Mermaid viewer before the capstone. |
| L-05 | LOW | **No data-classification scheme.** DO classifications are indicative. | `04_` | Defer to Module 5; note in the change log. |
| L-06 | LOW | **Three duplicate register copies** (E-01 to E-xx). Module 1 file is the source of truth. | CSVs | Consolidate at the capstone. |

## Traceability
Outcome to user to workflow to decision to KPI to data element is carried through `traceability_extension.csv` for AR-01 to AR-15. Gaps are M-01 and M-02. The source/owner to contract/readiness link is intentionally open and belongs to Module 5.

## Critical blockers
None.

## Next actions
1. Team decides which findings to accept or fix (recommend fixing M-01 to M-05 and L-01 to L-03).
2. Apply as v0.2 with a change log (`07_change_log.md`); keep v0.1 in Git history.
3. Record the gate decision (D-M4-06) with accepted gaps H-R7 and carried H-R items.
