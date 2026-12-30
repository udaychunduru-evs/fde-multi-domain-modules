# M5-01 Source Inventory

- **Purpose:** List the data sources the approved metrics and architecture would need, with what is known and unknown about each, so discovery can confirm or drop them.
- **Audience:** FDE team, instructor, client data owners.
- **Decision supported:** Which sources to request first, from whom, and which metrics are blocked without them.
- **Status:** DRAFT v0.2 (2026-12-30; fixes from `05_validation_review.md`, see `06_change_log.md`). **No source is confirmed.** Entries describe kinds of record. Class follows Module 4: CANDIDATE-EXISTING (lead in the brief), ASSUMPTION (not in the brief), LOGICAL-NEW (to be created by the solution), OFFLINE (manual, private).
- **Owner:** FDE team. Source owners: UNKNOWN for every entry (G-38).
- **Evidence:** E-05 (PROVIDED-FACT) for SRC-01 code quality; E-06 lead for SRC-01..SRC-03; all other cells UNKNOWN. No client data viewed (E-12, E-16).
- **Assumptions:** A-13, A-14, A-15; A-11, A-12 (Module 4).
- **Unknowns:** Owner, system of record, access, freshness, quality, sensitivity, residency, retention, schema, grain, keys, SLA for every source (G-41..G-50, G-31..G-40).
- **Next action:** Send data requests DR-1..DR-7 plus DR-8 to DR-10 (below) through the sponsor; owner of each answer logged here. Owner: FDE team.

## Inventory
Columns shared by all rows unless stated: **Owner** UNKNOWN; **System of record** UNKNOWN; **Access** UNKNOWN (read-only batch is the proposed method, A-08); **Freshness** UNKNOWN (G-36); **Residency/retention** UNKNOWN (G-35, G-48); **Schema/grain/keys** UNKNOWN (G-41).

| SRC | Source (kind of record) | Class | Component, contract | Objects (logical) | Metrics fed | Evidence on quality | Sensitivity (RC) | Request |
|---|---|---|---|---|---|---|---|---|
| SRC-01 | Production execution records (runs and stops) | CANDIDATE-EXISTING (E-06) | LC-01; DC-01, DC-02 | Run actuals, stop events, reason codes, shift | MET-01..07, 09, 11, 12, 13, 21 | **Reason codes inconsistent across shifts (E-05, PROVIDED-FACT).** Timestamps possibly manual (G-13, UNKNOWN) | Business-confidential; stop data may identify people through shift or role (G-10) | DR-1, DR-3 |
| SRC-02 | Planning and schedule records | CANDIDATE-EXISTING (E-06) | LC-02; DC-01 | Planned quantities, planned start/end, schedule changes, scheduled time | MET-01..03, 09, 20 | UNKNOWN | Business-confidential | DR-1, DR-8 |
| SRC-03 | Maintenance work records | CANDIDATE-EXISTING (E-06) | LC-03; DC-03 | Work orders: type, request, start, end, hours, link to stop | MET-06..08 | UNKNOWN | Low to medium; technician identity not needed | DR-4 |
| SRC-04 | Quality and rework records | ASSUMPTION (A-11) | LC-04; DC-04 | Units started and passed first time, rework, link to run | MET-10 | UNKNOWN | Business-confidential | DR-9 |
| SRC-05 | Existing performance reports | ASSUMPTION (A-12) | LC-05; DC-07 | Selected report values for one period | MET-14, 15 | UNKNOWN | Business-confidential | DR-5 |
| SRC-06 | Reference data and definitions (code lists, resource list, shift calendar, planned/unplanned rule, scheduled-time and good-output definitions) | LOGICAL-NEW for definitions (LC-06); code lists and calendar CANDIDATE (DR-2, DR-7) | LC-06; DC-05 | Code list with versions, resource list, shift calendar, definition versions | All metrics | **Definitions not agreed (Module 3: all PROPOSED)**; code semantics inconsistent (E-05) | Low | DR-2, DR-7 |
| SRC-07 | Coding-consistency sample results | LOGICAL-NEW (LC-10) | LC-10; DC-06 | Sampled stop ids, original code, independent code, role | MET-12, 13 | Not yet created | Sensitive until G-10 cleared; roles only | DR-2, DR-3 |
| SRC-08 | Buffer and work-in-progress records | OFFLINE (value input; MET-18) | none (outside architecture, AR out-of-scope list) | Item, units, unit cost, buffer designation | MET-18 | UNKNOWN | Business-confidential | DR-10 |
| SRC-09 | Cost records linked to stops; time logs for reporting effort | OFFLINE (value inputs; MET-19, MET-17) | none | Cost category and amount per stop; hours per activity | MET-17, MET-19 | UNKNOWN | Confidential; private, outside repository (D-M3-07) | DR-11 |
| SRC-10 | Safety and other guardrail records | UNKNOWN (MET-16 undefined, G-30) | none | UNKNOWN | MET-16 | UNKNOWN | UNKNOWN | G-30 (define MET-16 first) |

## New data requests (extend DR-1..DR-7 of Module 2)
| ID | Request | Needed for | Sensitivity |
|---|---|---|---|
| DR-8 | Definition of scheduled and available production time and how planned stops are recorded | MET-04, MET-20; G-28, G-44 | Low |
| DR-9 | Sample of quality or rework records linked to runs, masked | MET-10; A-11 | Business-confidential |
| DR-10 | Description (not data) of how buffers and WIP are recorded | MET-18 | Low |
| DR-11 | Finance and cost inputs for the ROI model (margin, labour rate, avoidable cost, buffer value, reporting effort), delivered through a private route outside the repository (D-M3-07) | MET-17..MET-19; FL-14; DEC-08 | Confidential; never committed |

## Proposed data classification (RECOMMENDATION; replaces free-text sensitivity)
Pending the client's own scheme (G-34, G-35). Contracts carry a `classification` value from this table; the free-text sensitivity remains as the reason.

| Class | Meaning | Examples here | Handling (proposed) |
|---|---|---|---|
| C1 Internal | No business or personal sensitivity | DC-05 definitions and code lists | Role-based access; normal retention |
| C2 Confidential | Business-sensitive, no personal data | DC-01, DC-03, DC-04, DC-07, DC-08 | Named roles only; masked extracts; stored outside the repository |
| C3 Restricted | Can identify or profile people directly or in combination (shift, role, timestamps) | DC-02, DC-06 | Purpose and approval recorded first (G-47); minimum group size before any grouped result (G-51); no operator identity; short retention (period UNKNOWN) |

DC-03 is rated "low to medium" in `03_`; it takes C2 as the conservative choice until the owner confirms.

## Rules for any extract
Masked or synthetic only in this repository. No operator or technician names, badge numbers or account numbers. Any extract with shift or role detail needs recorded purpose and approval first (G-47). Extracts are kept outside the repository (as with D-M3-07) and `*.private.*` stays git-ignored.

## Gaps
All source facts. The inventory is a request list, not a finding.
