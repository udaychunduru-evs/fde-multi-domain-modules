# Capstone Integration (Modules 1 to 6)

- **Purpose:** Integrate the six approved modules: consolidated registers, end-to-end traceability, cross-module review, executive readout, client questions and phased recommendation.
- **Audience:** FDE team, instructor, client sponsor.
- **Status:** v0.2, APPROVED with accepted gaps (D-CAP-05, 2026-12-30). Tag `capstone-v0.2-approved`. Source modules are approved with accepted gaps at tags `m1-v0.2-approved` to `m6-v0.2-approved`.
- **Owner:** FDE team.
- **Evidence:** Derived from the module artifacts. No client data exists beyond five statements in the brief.
- **Assumptions:** See consolidated register.
- **Unknowns:** 141 open items; see consolidated register.
- **Next action:** Validate this pack (`validate-fde-artifacts`), apply fixes, approve.

*Folder note:* `CLAUDE.md` says to save outputs in the matching `artifacts/module_N_*` folder. The capstone spans all modules, so it has its own folder, `artifacts/capstone_integration/`. Move it if the team prefers another location.

## Module approval status (the pack index)
| Module | Folder | Tag | Gate | Accepted gaps |
|---|---|---|---|---|
| 1 Frame | `module_1_frame` | `m1-v0.2-approved` | Approved with accepted gaps | H-R1, H-R2 |
| 2 Discover | `module_2_discover` | `m2-v0.2-approved` | Approved with accepted gaps | H-R3, H-R4 |
| 3 Quantify | `module_3_quantify` | `m3-v0.2-approved` | Approved with accepted gaps | H-R6 |
| 4 Architect | `module_4_architect` | `m4-v0.2-approved` | Approved with accepted gaps (D-M4-03 ADR-001 still proposed) | H-R7 |
| 5 Data readiness | `module_5_data_readiness` | `m5-v0.2-approved` | Approved with accepted gaps | H-R8 |
| 6 Analytics framing | `module_6_ml_solution_framing` | `m6-v0.2-approved` | Approved with accepted gaps | H-R9 |
Approved files keep their "DRAFT v0.2" status lines on purpose; this table is the status record.

| File | Content |
|---|---|
| 01_cross_module_review.md | Findings X-B1..X-L3, severity terms, traceability result, orphans, accepted-gap ledger AG-01..AG-14, critical path |
| 02_executive_readout.md | Sponsor-facing summary |
| 03_client_asks.md | 25 prioritised questions in three tiers, plus a coverage table for all 62 gaps |
| 04_phased_recommendation.md | Phases 0 to 4 with gates, exit evidence and stop rules |
| traceability_matrix.csv | Outcome to approval for DEC-01..DEC-08 |
| accepted_gaps_ledger.csv | AG-01..AG-14 with status |
| decision_log.csv | D-CAP-01..D-CAP-06 |
| rendered_diagrams/ | SVG and PNG of all 14 Mermaid diagrams, with README (AG-10 closed) |
| 05_validation_review.md | Validation review of v0.1 (no blocker; 1 new HIGH, 6 MEDIUM, 4 LOW) |
| 06_change_log.md | v0.1 to v0.2 changes |
| consolidated_evidence_register.csv | E-01..E-18 |
| consolidated_assumptions_unknowns.csv | 141 items with module of origin |
| consolidated_decision_log.csv | 44 decisions with module of origin |
