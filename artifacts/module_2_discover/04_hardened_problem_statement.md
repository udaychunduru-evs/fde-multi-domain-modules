# M2-04 Hardened Problem Statement

- **Purpose:** Replace the vague brief with a precise statement that separates fact, gap and hypothesis, and contains no embedded solution.
- **Audience:** Sponsor, FDE team, instructor.
- **Decision supported:** Agreement on what problem Module 3 will quantify.
- **Status:** DRAFT v0.2 (2026-12-30; see 13_change_log.md). Contains bracketed placeholders for facts the client has not provided.
- **Owner:** FDE team. Client approver: UNKNOWN.
- **Evidence references:** E-01..E-05; G-01..G-04; H-01..H-05; refines the problem frame in the Module 1 canvas; the approved Module 1 artifacts are unchanged.

## Statement (with placeholders)
> **[SITE/LINES — UNKNOWN, G-03]** is missing **[TARGET — UNKNOWN, G-01]** (PROVIDED-FACT that targets are missed, E-01). Some production runs complete as planned while others suffer delays and unexpected interruptions (PROVIDED-FACT, E-03). **[MAGNITUDE AND PERIOD — UNKNOWN, G-01, G-05]**.
>
> Leaders **[SPONSOR — UNKNOWN, G-02]** want a clearer view of the factors affecting output and reliability (PROVIDED-FACT, E-04); how clear or unclear the current view is remains UNKNOWN (G-09). Downtime reason codes are used inconsistently across shifts (PROVIDED-FACT, E-05; extent UNKNOWN, G-07), which may limit how reliably stoppages can be attributed (HYPOTHESIS H-03).
>
> The problem to solve is to **establish, with trusted definitions and evidence, why runs miss plan and how much of the loss each factor explains**, so that **[DECISION — UNKNOWN, G-02]** can be taken with confidence.

## What was hardened and why
| Change from brief | Reason |
|---|---|
| "Delays" and "interruptions" kept separate | Different mechanisms may apply (H-02, C-01) |
| Outcome stated as understanding why runs miss plan, not "reduce downtime" | Downtime is only a hypothesised driver (H-01); the brief names output and reliability |
| Coding inconsistency stated as a limitation on attribution, not a cause | No evidence it causes missed targets |
| No technology or model in the statement | Module 1 non-goal; Module 6 only |
| Placeholders for target, scope, sponsor, decision | Not provided; guessing would be invention |

## Scope and exclusions
- In scope (RC): run-level delivery, stoppages, maintenance response, downtime recording, the information leaders use.
- Out of scope for now (RC): supply and demand as a workstream, capital decisions, individual or shift performance ranking. Material availability is examined only as a possible cause of late starts (PC-06, DP-01), not as a separate investigation.

## Testable problem questions
| # | Question | Hypothesis | Evidence needed | Module |
|---|---|---|---|---|
| PQ-1 | Which runs miss plan and by how much? | H-01, H-04 | Run-level plan vs actual | 3, 5 |
| PQ-2 | What share of lost output is delay, interruption, slow running or quality loss? | H-01, H-02 | Loss classification with valid definitions | 3 |
| PQ-3 | How consistently are the same stops coded? | H-03 | Re-coding sample | 2, 5 |
| PQ-4 | Do leaders' existing reports agree? | H-05 | Reports for one period | 3 |
| PQ-5 | How do stops flow into maintenance and back into planning? | R1, R2 | Process trace | 2 |

## Success of the discovery (not the solution)
The statement is considered validated when the sponsor confirms target, scope and decision and each placeholder is replaced by a sourced fact or logged as blocked. Business success metrics are defined in Module 3 and are not set here.

## Open items
G-01, G-02, G-03, G-04, G-05, G-07 remain unanswered.

## Next action
Present to the sponsor, replace placeholders, version as v0.2. Owner: FDE team.
