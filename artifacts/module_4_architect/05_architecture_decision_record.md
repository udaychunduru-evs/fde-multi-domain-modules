# M4-05 Architecture Decision Records

- **Purpose:** Record the main architecture choices, the options considered, the trade-offs and the consequences, so the reasoning can be challenged and reversed.
- **Audience:** FDE team, instructor, sponsor, client architects and security.
- **Decision supported:** The staged direction for the logical solution and the privacy posture for operator-level data.
- **Status:** DRAFT v0.2 (2026-12-30; fixes from `06_validation_review.md`, see `07_change_log.md`). **Both ADRs are PROPOSED. Nothing is decided.** Approval requires the client sponsor and architecture owner (UNKNOWN).
- **Owner:** FDE team. Approver: UNKNOWN.
- **Evidence references:** `01_architecture_requirements.md`; Modules 1 to 3; E-05; G-31..G-40.

---

## ADR-001: Measurement-first, batch-by-default logical architecture

**Status:** PROPOSED (RECOMMENDATION). **Date:** 2026-12-30.

### Context
- Targets are missed and leaders want a clearer view of what affects output and reliability (E-01, E-04). Reason codes are inconsistent across shifts (E-05).
- No system, owner, data quality, decision latency or baseline is known. The workflow and metrics are hypotheses (Modules 2 and 3 approved with accepted gaps).
- The M1 mini-redesign proposes defining terms and testing coding consistency before anything else; K-02 forbids comparing performance before definitions are validated.

### Decision drivers
| Driver | Source |
|---|---|
| DRV-1 Needs are unvalidated; avoid irreversible spend | C-13, H-R3 |
| DRV-2 Decisions need trusted, reproducible metrics from agreed definitions | AR-04, AR-05, AR-10 |
| DRV-3 Operator data is sensitive; purpose and consent unresolved | AR-08, G-10, K-04 |
| DRV-4 Operations must not be disturbed | AR-14 |
| DRV-5 Decision latency is unknown; no evidence that real-time is needed | AR-09, G-36 |
| DRV-6 Value is unproven; cost must stay proportionate | M3 H-R6 |
| DRV-7 Existing systems and reports may already do part of the job | G-31, G-32 |

### Options considered
| Option | Description |
|---|---|
| O1 Do nothing | Keep today's reports and manual reconciliation |
| O2 Process-first | Agree definitions, govern the code list, run sampled consistency checks; no new data layer yet (the M1 mini-redesign, with LC-06 and LC-10 as manual or light-touch functions) |
| O3 Measurement layer | Batch, read-only integration of existing records into a curated store, governed definitions, a metric computation function, role-based views, monitoring (LC-06 to LC-13) |
| O4 Real-time event platform | Streaming capture of events with live views and alerts |
| O5 Predictive layer first | Build prediction or ML on current records before baselines and definitions |
| O6 Replace or upgrade production systems | New execution, planning or maintenance systems |

### Trade-offs
Qualitative only; no figures. **ASSUMPTION: ratings are team judgement, not evidence; to be challenged by the architecture owner (UNKNOWN).** "+" favourable, "−" unfavourable, "?" depends on unknowns.

| Driver | O1 | O2 | O3 | O4 | O5 | O6 |
|---|---|---|---|---|---|---|
| DRV-1 reversible and proportionate | + | + | ? (staged) | − | − | − |
| DRV-2 trusted, reproducible metrics | − | ? (manual, limited) | + | ? | − (undefined labels) | ? |
| DRV-3 privacy posture | + | ? (sampling needs approval) | + (by design, ADR-002) | − (more personal data in motion) | − | ? |
| DRV-4 no disturbance to operations | + | + | + (read-only) | ? (needs deeper access) | + | − |
| DRV-5 fits unknown latency | ? | ? | + (frequency adjustable) | + only if latency need is proven | ? | ? |
| DRV-6 proportionate cost | + now, − ongoing manual effort | + | ? | − | − | − |
| DRV-7 reuses what exists | + | + | + (reuse where possible) | − | ? | − |
| Addresses E-04 (clearer view) | − | ? | + | + | ? | ? |
| Addresses E-05 (inconsistent codes) | − | + (directly) | + (with LC-06, LC-10) | − (faster bad data) | − | ? |

### Decision (PROPOSED)
Take a **staged path**:
1. **Now: O2.** It acts on the stated complication, is reversible, and produces the definitions that every later option depends on.
2. **Next, if the gates are passed: O3**, built as a thin, read-only, batch measurement layer reusing existing tools where they fit.
3. **O4 only if evidence shows it is needed**: a documented decision whose value depends on information fresher than batch can supply (G-36), with its owner and cost of delay.
4. **O5 deferred to Module 6**, after baselines and definitions exist.
5. **O6 not considered**: no evidence that current systems are inadequate.

### Gates for moving from O2 to O3 (RECOMMENDATION)
- Definitions agreed and owned (G-28).
- At least one source confirmed with an owner, read-only access and a privacy approval (G-31, G-33, G-10).
- A sponsor, decision and target stated (G-01, G-02).
- Source records show usable timestamps and codes in a masked sample (C-12).

### Security and privacy
Read-only extraction; zones and a deny-by-default access model (TB-A to TB-D); no operator identity by default (ADR-002); role- and purpose-based views; audit log; residency, retention and purpose limits unknown and to be set before any store exists (G-35, G-10). Consent and labour terms for observation or sampling need human review.

### Resilience
Idempotent loads, quarantine of bad records, partial-load flags, reprocessing from retained history, no write-back (so no ability to disrupt production). Availability targets UNKNOWN (G-37).

### Cost (qualitative; no figures)
O2 is mainly people time; O3 adds integration, storage, run and support effort; O4 is assumed (ASSUMPTION, team judgement) to be the most demanding to build and run; O5 and O6 are not justified yet. Costs feed C1 and C2 in the ROI model and remain UNKNOWN (G-25).

### Consequences
- **Positive:** reversible and evidence-led; addresses the stated complication first; privacy by design; no vendor lock-in at this stage.
- **Negative:** slower to a visible dashboard; leaders may expect live data; O2 relies on people and manual effort for a period.
- **Risks:** definitions never get approved (owner needed); sources turn out unusable; O3 becomes a data warehouse project without a decision to serve.

### Reversal and review triggers
Revisit if: a decision requires fresher information (G-36); a source owner refuses read-only access; privacy or labour terms block sampling; value cannot be shown after baselines exist (stop at O2).

### Open questions
G-31, G-33, G-34, G-35, G-36, G-38, G-39.

---

## ADR-002: Minimise operator-level personal data by design

**Status:** PROPOSED (RECOMMENDATION). **Date:** 2026-12-30.

### Context
Operators use the downtime reason codes (E-05). Shift and operator attributes can identify individuals. K-02 and D-M2-03 forbid comparing shifts or individuals before definitions and coding are validated. Purpose, consent, access, residency and retention are UNKNOWN (G-10, G-18).

### Options
| Option | Description |
|---|---|
| P1 Capture and keep operator identity for flexibility | Maximum analytical freedom, highest privacy and labour-relations risk |
| P2 Keep shift but no operator identity; restrict shift-level analysis until K-02 is met | Supports later shift analysis once valid, no individual identification by default |
| P3 Drop both shift and operator | Lowest risk, but blocks the shift question the complication raises |

### Decision (PROPOSED)
**P2.** Operator identity is not extracted into the measurement zone (AR-08). Shift is retained as an attribute but views and analysis at shift level stay blocked until definitions are agreed and the code-consistency test is complete, and then only for an approved purpose. Sampling for re-coding uses roles, not names.

### Trade-offs
- Keeps the option to test the shift hypothesis (H-03, PH-05) legitimately.
- Cannot answer individual-level questions; this is intended.
- Pseudonymisation does not remove the need for purpose and access approval.

### Consequences
Simpler privacy review and a clearer message to the workforce. Some root-cause questions would need a separate, approved process. Reversible by an approved change with a recorded purpose.

### Review triggers
Approved purpose for operator-level analysis; labour or legal advice; a source that cannot omit identity at extraction (then drop in LC-07; hash only with recorded approval).

---

## Gaps and next action
Neither ADR is approved. Client sponsor and architecture owner to review; record decisions in `decision_log.csv`. Owner: FDE team.
