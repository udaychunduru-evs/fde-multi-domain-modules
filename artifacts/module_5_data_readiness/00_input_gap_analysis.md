# M5-00 Input Gap Analysis (pre-draft check)

- **Purpose:** Before drafting the source inventory, flows, contracts and readiness assessment, state what data evidence exists, what does not, and what must not be claimed.
- **Audience:** FDE team, instructor.
- **Status:** DRAFT v0.1 (2026-12-30).
- **Owner:** FDE team (drafted by Claude Code). Client data owners: UNKNOWN.
- **Evidence:** OBSERVED-EVIDENCE for the absence of data (E-08, E-10, E-12, E-14 and E-16); PROVIDED-FACT E-05 for the single quality signal.
- **Assumptions:** A-13 to A-15 (below).
- **Unknowns:** G-41 to G-50 (below), plus G-31 to G-40 carried from Module 4.
- **Next action:** Team confirms scope, then drafts follow in `01_` to `04_`.
- **Inputs used:** Approved Modules 1 to 4 (each approved with accepted gaps), `inputs/business_problem.md`, `prompts/module_5_data_readiness.md`.

## 1. Critical limitation
**No source system, extract, schema, sample record, owner or access route exists in the evidence.** The brief names MES, SCADA, ERP and CMMS only as "discovery leads (not facts)" (E-06). `inputs/domain_context.md` is an empty stub (E-08). The synthetic files in `data/synthetic/` are generic (inventory, daily KPI, events), do not match this domain and are **not used** (E-12, C-19).

The only data-quality evidence is one PROVIDED-FACT: operators use inconsistent downtime reason codes across shifts (E-05).

Consequences:
1. The **source inventory lists kinds of record**, each CANDIDATE-EXISTING or ASSUMPTION as in Module 4. It names no system, vendor, table or field belonging to the client.
2. **Data contracts are drafts of logical needs** (RECOMMENDATION), derived from the approved metric dictionary. They are not descriptions of client schemas.
3. **Readiness is UNKNOWN by default.** A rating other than UNKNOWN needs evidence. Two dimensions carry evidence-based ratings of NOT READY (code semantics, E-05; definitions not agreed, Module 3 status).
4. **No averaging.** A source is as ready as its weakest critical dimension.
5. Batch is the default; no decision latency is evidenced (G-36), so no streaming flow is justified.

## 2. What Module 5 can and cannot establish
| Can | Cannot |
|---|---|
| Make every data need, owner gap and blocker visible | Confirm that any data exists or is usable |
| Specify what a contract must contain before any feed is built | Rate any source READY or PARTIALLY READY |
| Define the readiness test and the first masked sample to take | Measure completeness, accuracy or timeliness |
| Show which unknowns block which metrics | Resolve privacy, residency or retention |

## 3. Carried forward
| Item | Source |
|---|---|
| Logical components LC-01..LC-14, interfaces IF-01..IF-15, data objects DO-01..DO-09 | Module 4 |
| Metrics MET-01..MET-21 and logical data elements per metric | Module 3 |
| Data requests DR-1..DR-7 (none answered) | Module 2 |
| Constraints: definitions before comparison (K-02), no operator identity (ADR-002, D-M4-04), private financial inputs (D-M3-07), read-only batch extraction (D-M4-02, D-M4-05) | Modules 2 to 4 |
| Accepted gaps: H-R1..H-R4, H-R6, H-R7; L-04..L-06 (L-05 data classification is a Module 5 task) | Review reports |

## 4. New unknowns specific to data readiness
| ID | Unknown | Why it matters | Priority |
|---|---|---|---|
| G-41 | Field-level schema, grain and keys of each candidate source (run, stop, work order, quality record) | Contracts cannot be field-specific without it | HIGH |
| G-42 | Timestamp provenance (system or manual entry), time zone, clock agreement, late or back-filled entries (extends G-13) | Duration metrics MET-04 to MET-07 depend on it | HIGH |
| G-43 | Reason-code list: versions, who may edit, mandatory or free text, how changes are recorded (extends DR-2) | Code semantics are the one known quality issue (E-05) | HIGH |
| G-44 | Who assigns planned or unplanned class, when, and whether it can be changed afterwards | MET-04 to MET-05 split | HIGH |
| G-45 | Identifier linkage across sources (run to stop to work order to quality), key stability, and storage of stops that span shifts or midnight | Joins and shift attribution | HIGH |
| G-46 | Baseline data quality: completeness, duplicates, missing end times, outliers | No quality result exists | HIGH |
| G-47 | Approval route, purpose and consent for masked extracts that contain shift or role information (extends G-10, G-18) | Privacy gate before any extract | HIGH |
| G-48 | Retention, deletion, legal-hold and residency rules per source and for the measurement store (extends G-35) | Contract retention fields | HIGH |
| G-49 | Change control: how source schemas and code lists change and how consumers are told | Contract versioning | MEDIUM |
| G-50 | History depth available per source (period covered) | Baseline window | MEDIUM |

## 5. Contradictions and ambiguities
| ID | Issue | Handling |
|---|---|---|
| C-17 | Contracts are requested before any source is seen. | Contracts are labelled drafts of logical needs; fields marked "proposed"; client fields UNKNOWN. |
| C-18 | A READY / PARTIALLY READY / NOT READY rating is requested with no evidence. | Default is UNKNOWN. NOT READY only where evidence exists (E-05; Module 3 definition status). |
| C-19 | Synthetic CSVs in `data/synthetic/` could be used to "test" readiness. | Not used. They are SYNTHETIC-DATA of other domains and say nothing about client sources. |

## 6. Claims not to make
- That any source exists, is accessible, is complete or is of any measured quality.
- That any field name in a contract is a client field.
- That any source is READY or PARTIALLY READY.
- That a feed should be streaming.
- That shift-level or operator-level data may be collected.

## 7. Assumptions and hypotheses introduced
| ID | Type | Statement | Validation |
|---|---|---|---|
| A-13 | ASSUMPTION | Run, stop, maintenance and quality records can be linked by stable identifiers | Masked sample (DR-1, DR-3, DR-4); G-45 |
| A-14 | ASSUMPTION | Extracts can omit operator identity at the source or at load | Source owner and privacy review (G-47) |
| A-15 | ASSUMPTION | History long enough for a baseline exists | G-50 |
| AH-04 | HYPOTHESIS | Stop timestamps are reliable enough for duration metrics | Compare a sample of stops with an independent record (G-42, G-46) |
| AH-05 | HYPOTHESIS | Code inconsistency can be measured from a masked sample by independent re-coding | MET-12 pilot (DR-2, DR-3) |
