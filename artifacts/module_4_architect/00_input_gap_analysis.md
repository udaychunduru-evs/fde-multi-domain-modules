# M4-00 Input Gap Analysis (pre-draft check)

- **Purpose:** Before drafting the architecture, state which systems, interfaces and constraints are confirmed, which are candidates, and what must not be claimed.
- **Audience:** FDE team, instructor.
- **Status:** DRAFT v0.1 (2026-12-30).
- **Owner:** FDE team (drafted by Claude Code). Client architecture and IT/OT owners: UNKNOWN.
- **Inputs used:** Approved Modules 1 to 3 (each approved with accepted gaps), `inputs/business_problem.md`.

## 1. Critical limitation
**No system is confirmed.** The brief names none. MES, SCADA, ERP and CMMS appear only as "discovery leads (not facts)" (E-06). No interface, data volume, latency requirement, hosting rule, security policy or owner is known. Modules 1 to 3 are themselves hypothesis-heavy, with no validated workflow and no baselines.

Consequences:
1. The architecture is **logical and technology-neutral**. It names **functions and data objects**, never vendors, products or platforms.
2. Existing systems appear only as **CANDIDATE-EXISTING** placeholders (lead only). New components are **LOGICAL-NEW** placeholders. The count of **CONFIRMED** systems is **zero**.
3. Every interface is **proposed**. None is known to exist.
4. The central design choice (ADR-001) is a **RECOMMENDATION** that is explicitly conditional on later evidence.
5. The Module 4 gate ("architecture traceable to requirements; unknown systems and design choices marked") can be met on **traceability and explicit marking**. It cannot establish that the design is feasible in the client's estate.

## 2. Classification legend (used throughout)
| Status | Meaning |
|---|---|
| CONFIRMED | Evidence from the client or an authorised stakeholder that the system exists and what it does. **None yet.** |
| CANDIDATE-EXISTING | A lead from the brief that a system or record of this kind may exist. Existence, scope and ownership unknown. |
| ASSUMPTION | A source or record the team assumes may exist; not stated in the brief (v0.2; see A-11, A-12). |
| LOGICAL-NEW | A function the solution would need; not a product choice; may be met by something that already exists. |
| LOGICAL-DEFERRED | A function intentionally postponed (Module 6). |

## 3. Carried forward
| Item | Source |
|---|---|
| Decisions DEC-01..DEC-08, metrics MET-01..MET-21, value inputs | Module 3 |
| Capabilities CAP-1..CAP-10, journey S-01..S-09, dependencies DP-01..DP-10, constraints K-01..K-06 | Module 2 |
| Outcome A-06, hypotheses, loops R1..R3 | Modules 1 and 3 |
| Principles: definitions before comparison (K-02), no shift or operator comparison yet (D-M2-03, D-M3-09), private financial inputs (D-M3-07) | Modules 2 and 3 |
| Accepted gaps: H-R1..H-R4, H-R6 | Review reports |

## 4. New unknowns specific to architecture
| ID | Unknown | Why it matters | Priority |
|---|---|---|---|
| G-31 | Which systems and records actually exist for runs, stops, maintenance, quality, planning, and which is the system of record for each | Replaces placeholders with confirmed components; Module 5 inventory | HIGH |
| G-32 | Existing reporting and analysis tools and who uses them (extends G-09) | Reuse vs new; avoid duplicating | MEDIUM |
| G-33 | Network, security and integration constraints between operations and business environments, including read-only extraction rules | Decides how data can leave the operations zone | HIGH |
| G-34 | Identity, access and audit standards (single sign-on, roles, logging) | Access design and audit evidence | HIGH |
| G-35 | Hosting, residency and approved technology standards | Technology-neutral design must still fit these | HIGH |
| G-36 | Decision latency: how fresh the information must be for each decision (extends G-19) | Batch vs higher frequency (Module 5 rule) | HIGH |
| G-37 | Availability and support expectations for the measurement layer | Resilience design | MEDIUM |
| G-38 | Operating model: who runs, supports and owns the solution and its definitions | Ownership of components and interfaces | HIGH |
| G-39 | Build, buy or reuse policy and procurement constraints | Option feasibility, cost | MEDIUM |
| G-40 | Volumes and event rates for runs, stops and work orders | Sizing and batch window (Module 5) | MEDIUM |

## 5. Contradictions and ambiguities
| ID | Issue | Handling |
|---|---|---|
| C-13 | Architecture is requested while workflow and needs are unvalidated (Module 2 gate met by explicit gaps). | Requirements are labelled RECOMMENDATION derived from hypotheses; the ADR is PROPOSED, not decided; reversal triggers listed. |
| C-14 | Named leads (MES, SCADA, ERP, CMMS) may suggest specific products. | Used only as lead categories; no vendor or product named anywhere. |
| C-15 | A streaming or live-dashboard design is tempting for "unexpected interruptions". | No evidence of decision latency (G-36). Batch is the default; streaming is an option that needs evidence (ADR-001, O4). |
| C-16 | The mini-redesign (M1) is a process step, not a system, yet the architecture could pre-empt it. | ADR-001 sequences the process fix first (O2), then the measurement layer (O3). |

## 6. Claims not to make
- That any named system, product, vendor, platform or interface exists or is suitable.
- That a data lake, warehouse, streaming platform, dashboard tool or ML platform should be bought or built.
- Any sizing, throughput, latency or availability figure.
- That the solution will write back to production systems (the proposal is read-only extraction).
- That owners, hosting or security controls are known.

## 7. Next action
Review this check. Client asks before design can be firmed up: G-31, G-33, G-34, G-35, G-36, G-38.
