# INT-04 Phased Recommendation

- **Purpose:** Turn the module outputs into a staged, reversible plan with explicit entry gates, exit evidence and stop rules.
- **Audience:** Client sponsor, FDE team, instructor.
- **Decision supported:** What to do first, what to defer, and what evidence unlocks each next phase.
- **Status:** DRAFT v0.2 (2026-12-30; fixes from `05_validation_review.md`, see `06_change_log.md`). All content is RECOMMENDATION. Durations, costs and staffing are UNKNOWN and set by the sponsor.
- **Owner:** FDE team. Phase owners: UNKNOWN.
- **Evidence:** Module 1 to 6 artifacts (ADR-001 staged path, entry criteria EC-1..EC-10, readiness CB-1..CB-8). No client data.
- **Assumptions:** Sponsor and owners can be named in Phase 0. This is not yet evidenced: G-01, G-02 and G-38 are open.
- **Unknowns:** Effort, time, cost, hosting, owners.
- **Next action:** Sponsor reviews phases; Phase 0 starts once owners are named.

| Phase | Scope | Entry gate | Exit evidence | Stop or revisit if | Traces to |
|---|---|---|---|---|---|
| **0 Evidence and approvals** | Name sponsor, target, owners; privacy, labour and legal approval route; confirm sources, access and read-only rule; request DR-1..DR-11; confirm hosting and retention rules | Sponsor engaged | Owners recorded for every source and definition; approvals recorded; masked sample received; ADR-001 and ADR-002 approved or changed | No sponsor; no approval route; sources unreachable | H-R1, H-R2, H-R7; CB-1, 2, 5, 7, 8; Q1 to Q6, Q11 |
| **1 Definitions and coding consistency** (ADR-001 O2) | Agree planned/unplanned, scheduled time and good-output definitions; code list guidance; coding-consistency sampling (MET-12, MET-13); first baselines from the masked sample; first data-quality results against the contract rules | Phase 0 exit | Definitions AGREED and versioned; MET-12 and MET-13 measured; baselines MET-01..MET-11 measured or explicitly not measurable; contracts re-rated with evidence | Definitions cannot be agreed; data quality too poor to use | CB-3, CB-4, CB-6; EC-1, EC-2; X-H2 |
| **2 Thin batch measurement layer** (O3) | Read-only scheduled extraction into a curated store; metric computation with definition versions; role-appropriate views; monitoring of freshness and quality; no operator identity; shift analysis still blocked until K-02 is met | Phase 1 exit; at least PARTIALLY READY contracts for the needed fields; hosting and retention known; approver for the design | Reconciliation to source passes; reproducible metrics; access and audit in place | Extraction disturbs operations; quality rules fail persistently | AR-01..AR-16; DC-01..DC-08; AT-01 |
| **3 Use and benefits tracking** | Embed views in the planning, maintenance and review cycles; track benefits against baselines; re-run the value case with private client inputs | Phase 2 live; users trust the numbers | Decisions use the views; benefits tracker populated with evidence | No decision changes; benefit not evidenced | DEC-01..DEC-08; benefits tracker; D-M3-07 |
| **4 Analytics (optional)** | Frame AT-03 or AT-04 formally; shadow mode; evaluate against BL-0..BL-3 with business costs; human review; monitoring | All ten entry criteria met; governance owner named; safety and operations approval for any comparison | Offline evaluation and shadow period meet operational acceptance OA-1..OA-9 | Model does not beat the best baseline; net benefit not positive; alerts exceed capacity | EC-1..EC-10; EV-01..EV-07; MON-01..MON-07 |

## Not recommended (and why)
| Item | Reason |
|---|---|
| Real-time streaming now | No decision latency evidence (G-36); batch is the default (AR-09) |
| Replacing production, planning or maintenance systems | No evidence they are the problem (ADR-001 O6) |
| Predicting the cause of stops | Labels are inconsistent (E-05, C-22) |
| Comparing shifts (for now) | Allowed only after definitions are agreed and coding consistency is shown (K-02), and then only for an approved purpose and above the minimum group size (G-51) |
| Comparing individual operators | Not proposed; operator identity is excluded by design (ADR-002) |
| Quoting benefit, cost or ROI | Inputs blank and private (X-M7) |
| Model before definitions | Labels would not mean anything (C-23) |

## Governance of the plan
Each phase ends with an explicit gate decision recorded in a decision log, with accepted gaps named. Decisions are reversible until Phase 2 builds anything; Phase 2 and later need named owners and approvals that do not exist today.

## Gaps
Everything quantitative (duration, effort, cost, benefit).
