# M4-07 Module 4 Change Log (v0.1 to v0.2)

- **Purpose:** Record every change made in response to `06_validation_review.md`, so v0.1 (commit `ecfbc16`) stays reconstructible.
- **Audience:** FDE team, instructor.
- **Status:** DRAFT v0.2 (2026-12-30). Gate approved with accepted gaps (D-M4-06, 2026-12-30).
- **Owner:** FDE team.
- **Evidence:** DERIVED from the review findings; no new client evidence. All changes are RECOMMENDATION or relabelling.
- **Assumptions:** A-11, A-12 added (below).
- **Unknowns:** Unchanged; feasibility (H-R7) remains open.
- **Next action:** Team confirms D-M4-01..05 and decides the gate (D-M4-06).

| Finding | Action | Files |
|---|---|---|
| M-01 untraced items | Added AR-16 (optional quality guardrail: LC-04, IF-04, DO-04, MET-10). Added IF-14 to AR-04, IF-15 to AR-08, LC-05 and IF-11 (with DO-08) to AR-10. All of LC-04, LC-05, IF-04, IF-11, IF-14, IF-15, DO-04, DO-08 now cite an AR. | `01_`, `03_`, `traceability_extension.csv` |
| M-02 metric coverage | MET-10 mapped to AR-16. MET-16 to MET-19 stated as offline/manual inputs, out of this architecture. Pointer added to the CSV for metric-to-requirement mapping. | `01_`, `traceability_extension.csv` |
| M-03 LC-05 label | Relabelled ASSUMPTION (A-12). **Extension beyond the review:** LC-04 relabelled ASSUMPTION (A-11) for the same reason (the brief names no quality records). Counts now: 0 CONFIRMED, 3 CANDIDATE-EXISTING, 2 ASSUMPTION, 7 LOGICAL-NEW, 1 cross-cutting, 1 deferred. Legend extended. | `03_`, `00_`, `assumptions_unknowns.csv` |
| M-04 operator identity | One rule everywhere: not extracted (ADR-002); fallback is drop at load, hash only with recorded approval. | `02_`, `04_`, `05_` |
| M-05 DO-01 | Added scheduled production time and planned-stop time attributes (definition UNKNOWN, G-28). | `04_` |
| L-01 | LC-12 "Likely an enterprise service" replaced by UNKNOWN. | `03_` |
| L-02 | IF-02 and IF-06 retention marked UNKNOWN, for human review (G-35). | `04_` |
| L-03 | ADR ratings labelled ASSUMPTION (team judgement); O4 cost claim labelled ASSUMPTION. | `05_` |
| L-04, L-05, L-06 | Not changed. Mermaid rendering, data-classification scheme (Module 5) and register consolidation (capstone) stay open. | none |
| H-R7 and carried H-R items | Not changed; accepted gaps for the gate. | none |

Version references in files changed: status lines updated to v0.2. `06_validation_review.md` is left as the v0.1 record.

## v0.3 correction note (2026-12-30, found in Module 5 review M-01)
After Module 4 approval (tag `m4-v0.2-approved`), the Module 5 review found that AR-16 traced MET-10 to DEC-01. The Module 3 KPI tree maps MET-10 to DEC-05 and DEC-07. Corrected in `01_architecture_requirements.md` and `traceability_extension.csv`. No other Module 4 content changed; the approval record (D-M4-06) is unaffected. The approved tag still points to the earlier text.
