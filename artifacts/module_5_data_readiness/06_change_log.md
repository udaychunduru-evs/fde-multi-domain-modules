# M5-06 Module 5 Change Log (v0.1 to v0.2)

- **Purpose:** Record every change made in response to `05_validation_review.md`, so v0.1 (commit `3875db1`) stays reconstructible.
- **Audience:** FDE team, instructor.
- **Status:** DRAFT v0.2 (2026-12-30). Gate approved with accepted gaps (D-M5-07, 2026-12-30).
- **Owner:** FDE team.
- **Evidence:** DERIVED from the review findings; no new client evidence. All changes are RECOMMENDATION, relabelling or traceability corrections.
- **Assumptions:** None added.
- **Unknowns:** G-51 added (minimum group size). All others unchanged.
- **Next action:** Team confirms D-M5-01..09 and decides the gate (D-M5-07).

| Finding | Action | Files |
|---|---|---|
| M-01 MET-10 trace | DC-04 now traces to DEC-05 and DEC-07. Same error in Module 4 AR-16 corrected, with a v0.3 correction note in the Module 4 change log. | `traceability_extension.csv`; M4 `01_`, `traceability_extension.csv`, `07_change_log.md` |
| M-02 DC-01 key | Primary key is now `[run_id, resource_id]`, with a question for the source owner whether `run_id` alone is enough. | `03_` |
| M-03 classification | Proposed scheme C1 Internal, C2 Confidential, C3 Restricted added with handling; each contract carries `classification`. Marked RECOMMENDATION pending the client scheme. Closes Module 4 L-05 on the team side. | `01_`, `03_` |
| M-04 re-identification | Minimum group size rule added (value UNKNOWN, G-51) for DC-02, DC-06, DC-08; CB-7 extended. | `03_`, `04_`, `assumptions_unknowns.csv` |
| M-05 DC-06 rating | Rule 6 added: a pending critical approval counts as NOT READY with stated basis; DC-06 shown as "NR (pending)". Counts unchanged (0 / 0 / 4 / 4). | `04_` |
| L-01 n/a cells | DC-05 access rated UNKNOWN for code lists and calendar; n/a only for definitions created in LC-06. | `04_` |
| L-02 DEC-08 | Offline row added linking DEC-08 to FL-14 and SRC-08 to SRC-10. | `traceability_extension.csv` |
| L-05 request IDs | DR-11 added (finance inputs, private route); SRC-10 points to G-30. | `01_` |
| L-03, L-04, L-06 | Not changed: extra material flows, Mermaid rendering, register consolidation stay open. | none |
| H-R8 and carried H-R items | Not changed; accepted gaps for the gate. | none |

Status lines updated to v0.2 in changed files. `05_validation_review.md` is left as the v0.1 record. New decisions D-M5-08, D-M5-09.
