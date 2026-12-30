# M6-06 Module 6 Change Log (v0.1 to v0.2)

- **Purpose:** Record every change made in response to `05_validation_review.md`, so v0.1 (commit `520cefa`) stays reconstructible in Git history.
- **Audience:** FDE team, instructor.
- **Status:** DRAFT v0.2 (2026-12-30). Gate approved with accepted gaps (D-M6-07, 2026-12-30).
- **Owner:** FDE team.
- **Evidence:** DERIVED from the review findings; no new client evidence. All changes are RECOMMENDATION, relabelling or logic corrections.
- **Assumptions:** None added.
- **Unknowns:** None added; G-62 extended to include class-assignment time.
- **Next action:** Team confirms D-M6-01..08 and decides the gate (D-M6-07).

| Finding | Action | Files |
|---|---|---|
| M-01 EV-01 | Restated: net benefit = benefit of caught-and-acted events relative to baseline − false-alarm cost − running cost. Misses not charged again. Each input named with source, privacy and unit. | `04_` |
| M-02 AT-03 | Added label LB-02 (output share of plan), forecast metrics EV-F1 to EV-F3, traceability update. AT-03 still "later; conditional". | `03_`, `04_`, `feature_label_register.csv`, `traceability_extension.csv`, `01_` |
| M-03 BL-0 | Verdict and EV-04 now compare with the best of BL-0 to BL-3; rule for when BL-0 cannot be measured. | `02_`, `04_` |
| M-04 EV-04 | Renamed "Improvement over best baseline"; applied separately to EV-01, EV-02, EV-03; OA-2 wording aligned. | `04_` |
| M-05 unit and DEC-05 | Primary unit V1 (window from run release) with run risk derived from resource window risk for DEC-05; variant V2 (resource-day) for DEC-03 and DEC-04. | `01_` |
| M-06 safety | No group denied an alert for experimental reasons without safety and operations approval; historical comparison and stepped introduction preferred. | `04_` |
| L-01 class timing | G-62 and LK-7 include class-assignment time; Module 5 request wording extended. | `03_`, `assumptions_unknowns.csv` |
| L-02 EC-3 | EC-3 references D-M6-05 and G-62. | `01_` |
| L-05 README | Names AT-03 and AT-04; index updated. | `README.md` |
| L-03, L-04 | Not changed: Mermaid rendering and register consolidation stay open. | none |
| H-R9 and carried H-R items | Not changed; accepted gaps for the gate. | none |

Status lines updated to v0.2 in changed files. `05_validation_review.md` is left as the v0.1 record. New decision D-M6-08.
