# M5-05 Module 5 Validation Review

- **Purpose:** Validate Module 5 drafts for evidence quality, label discipline, completeness and traceability before the exit gate.
- **Audience:** FDE team, instructor.
- **Status:** DRAFT v0.1 (2026-12-30). Review of commit `3875db1`. No Module 5 artifact was changed by this review ("do not silently repair"); fixes await team approval.
- **Owner:** FDE team (review run by Claude Code). Client data owners, rating approvers: UNKNOWN.
- **Method:** Read of the five content files, four CSVs and README against `CLAUDE.md` and the workbook Module 5 prompt. Scripted checks: YAML parse of the contracts (no nulls, all required contract attributes present), vendor/product names, figures with units, secrets/PII/URLs/emails, ID resolution (G, C, A, AH, E, DR, MET, DEC, CAP, IF, LC, DO, AR, K, SRC, FL, DC, CB) against Modules 1 to 5, decision and metric mapping against Module 3, count claims (ratings, flows, sources), Mermaid count.
- **Evidence:** All findings are DERIVED from the committed files. No client data exists (E-16).
- **Assumptions:** Hypothesis-level readiness is the intended output while no source has been seen.
- **Unknowns:** Every source fact (G-41..G-50, G-31..G-40).
- **Next action:** Team decision on fixes, then "Apply the fixes as v0.2 with a change log".

## Verdict
**No BLOCKER. Conditional pass for the Module 5 gate on the "visible" limb only.** Sources, flows, contracts and readiness are all visible and every blocker is named, which is what the gate asks for. Nothing is validated: no field in any contract has been checked against a source, and readiness cannot rise above UNKNOWN or NOT READY without data. Two traceability errors and one internal inconsistency should be fixed in v0.2.

## Checks that passed
| Check | Result |
|---|---|
| Contract file validity | Parses as YAML; 8 contracts; no null values; each has grain, keys, fields, excluded fields, quality rules, sensitivity, residency, retention, versioning, failure handling, observability and freshness. |
| Invented client facts | None. No client system, table or field named; all fields marked `proposed`. |
| Invented vendors, figures | None (scan clean). Quality rules carry no thresholds. |
| Secrets, PII, URLs, emails | None found. No person's name in any contract; operator, technician, inspector and coder identity fields are explicitly excluded. |
| Readiness discipline | Default UNKNOWN; weakest-critical-dimension rule stated; each NOT READY has a stated basis; counts agree (0 / 0 / 4 / 4). |
| Count claims | 10 sources, 15 flows, 8 contracts, 8 blockers match the tables and README. |
| ID resolution | Every ID cited in Module 5 resolves to a register or table. |
| Batch default | No streaming flow proposed; justified by absence of latency evidence (G-36). |
| Synthetic data | Not used (C-19). |
| Flow types | Material, information, financial and event flows are all registered. |

## Findings
| ID | Severity | Finding | File | Remediation |
|---|---|---|---|---|
| H-R8 | HIGH | **Contracts and ratings are unvalidated.** No source, sample, schema or owner exists (CB-1, CB-2). Every field, key, grain and quality rule is a proposal, and 4 of 8 ratings are UNKNOWN. The three NOT READY ratings that rest on evidence rely on one PROVIDED-FACT (E-05) and Module 3 definition status. This is the same root as H-R7 (feasibility). | all | Accept as an explicit gap at the gate. Close through DR-1..DR-10 under recorded approval, then re-rate. |
| H-R1..H-R4, H-R6, H-R7 | HIGH (carried; accepted at earlier gates) | Sponsor, target, scope and owner unknown; thin evidence base; no workflow evidence; no baselines; feasibility unproven. | n/a | Carried as accepted gaps. |
| M-01 | MEDIUM | **Wrong decision trace for the quality guardrail.** DC-04 traces MET-10 to DEC-01. The Module 3 KPI tree maps MET-10 to DEC-05 and DEC-07. The same error is in Module 4 AR-16 (added in v0.2) and `traceability_extension.csv`. | `traceability_extension.csv`, `module_4_architect/01_`, `module_4_architect/traceability_extension.csv` | Correct to DEC-05, DEC-07 in Module 5. Correct Module 4 through a v0.3 note in its change log (M4 is approved; do not edit silently). |
| M-02 | MEDIUM | **DC-01 grain and key disagree.** Grain is "one row per run per resource" but the primary key is `run_id` alone. A run on two resources would duplicate the key. | `03_data_contract_drafts.yaml` (DC-01) | Make the key `[run_id, resource_id]`, or set grain to one row per run with resource as an attribute. Record the choice as a question for the source owner (G-41). |
| M-03 | MEDIUM | **No data-classification scheme was delivered.** Module 4 L-05 passed this to Module 5. Sensitivity values are free text ("business-confidential", "low", "may identify individuals", "sensitive until G-10 cleared") and the YAML header states they are not a client classification. | `01_`, `03_` | Add a small proposed scheme (for example public, internal, confidential, restricted-personal) with handling rules, marked RECOMMENDATION and pending the client's own scheme (G-34, G-35). Map each contract to it. |
| M-04 | MEDIUM | **Re-identification risk is not addressed.** DC-02 keeps `shift_label`, `resource_id` and timestamps. On a small line or shift, these can single out a person from a roster, although operator identity is excluded. ADR-002 treats shift as safe to keep. | `03_data_contract_drafts.yaml` (DC-02, DC-06), `04_` | Add a rule: minimum group size before any grouped result by shift or role is shown (value UNKNOWN, for the privacy owner); generalise or withhold small cells; record under CB-7. |
| M-05 | MEDIUM | **DC-06 NOT READY rests on an approval that was never sought.** Absence of approval is not a failed dimension; it is a pending one. The rating is a judgement, not evidence of failure. | `04_data_readiness_assessment.md` | Show it as "BLOCKED (approval pending)" under the NOT READY count with that basis stated, or keep NOT READY and state the rule "pending critical approval counts as NOT READY". |
| L-01 | LOW | **Inconsistent n/a cells.** DC-05 access is "n/a" although the code list and calendar probably sit in an existing source (SRC-01 owner). DC-06 and DC-08 owner is "U". | `04_` | Rate DC-05 access as UNKNOWN for code lists and calendar; n/a only for LC-06-created definitions. |
| L-02 | LOW | **DEC-08 (investment decision) has no data path.** Its inputs are offline and private (SRC-08, SRC-09), but this is not said in the traceability table. | `traceability_extension.csv` | Add a note row linking DEC-08 to FL-14 and the offline sources. |
| L-03 | LOW | **Only one material flow.** FL-15 is context only; rework loop and buffers (the R1 to R3 loops and MET-18) are not broken out. | `02_` | Add FL-15a (rework) and FL-15b (buffer) as out-of-data-scope context flows, or state why not. |
| L-04 | LOW | **Mermaid not rendered** (13 diagrams across Modules 1 to 5). | `02_` and earlier | Preview in a Mermaid viewer before the capstone. |
| L-05 | LOW | **Two data requests lack IDs.** SRC-09 and SRC-10 point to "Finance, process owner" and "Define first (G-30)" instead of DR numbers. | `01_` | Add DR-11 (finance inputs, private route) and a G-30 reference line. |
| L-06 | LOW | **Duplicate register copies** (E-01..E-14 now in Modules 1, 4 and 5). | CSVs | Consolidate at the capstone. |

## Traceability
Source to contract to flow to interface to metric to decision to requirement to readiness to blocker is in `traceability_extension.csv` for DC-01 to DC-08. Gaps: M-01 (MET-10 to decision) and L-02 (DEC-08). MET-16 to MET-19 are deliberately outside the contracts (offline inputs, SRC-08 to SRC-10).

## Critical blockers
None for the gate. Operational blockers CB-1 to CB-8 are stated in the assessment and stay open by design.

## Next actions
1. Team decides which findings to accept or fix (recommend fixing M-01 to M-05 and L-01, L-02, L-05).
2. Apply as v0.2 with a change log (`06_change_log.md`); keep v0.1 in Git history; record the Module 4 correction in a Module 4 v0.3 change-log entry.
3. Record the gate decision (D-M5-07) with H-R8 and the carried H-R items as accepted gaps.
