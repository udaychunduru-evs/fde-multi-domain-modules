# INT-03 Prioritised Client Questions

- **Purpose:** List the questions the client must answer to turn hypotheses into evidence, ordered by how much each unblocks.
- **Audience:** Client sponsor and role owners (via the FDE team); instructor.
- **Status:** DRAFT v0.1 (2026-12-30).
- **Owner:** FDE team asks; answer owners are roles, all UNKNOWN until named.
- **Evidence:** Each question points to the gap IDs it closes. No answers exist.
- **Assumptions:** The sponsor will route questions to the right roles.
- **Unknowns:** Every answer.
- **Next action:** Send Tier 1 first; log answers with evidence references in `consolidated_assumptions_unknowns.csv` (status Open to Closed).

Rules for answers: no personal data, no credentials, masked extracts only; confidential commercial values go through the private route, not into this repository.

## Tier 1: unblock everything
| Q | Question | Answer from (role) | Closes | Unblocks |
|---|---|---|---|---|
| Q1 | Who is the sponsor, what decision will they take, and what target defines "met" (definition, period, scope)? | Executive sponsor | G-01, G-02, G-05 | Outcome, KPI targets, value case |
| Q2 | Which lines and resources are in scope, and which is the limiting resource? | Operations leadership | G-03 | Scope; MET-20, MET-21; where value is real |
| Q3 | Who owns the downtime reason-code list and the planned versus unplanned rule? Please share the list, its definitions and any guidance given to operators. | Production and maintenance leads | G-28, G-43, G-44; DR-2, DR-8 | Definitions (CB-3, CB-4), labels, every duration metric |
| Q4 | Which systems or records hold runs, stops, maintenance, plans and quality, who owns each, and is read-only batch extraction permitted? | IT/OT and data owners | G-31, G-33, G-38; CB-1, CB-2, CB-5 | Source inventory, contracts, architecture |
| Q5 | Who approves the use of stop data with shift or role detail (purpose, consent, labour and legal view), and what minimum group size applies? | Privacy, labour relations and legal owners | G-10, G-18, G-47, G-51; CB-7 | Coding-consistency sample, extracts, any shift analysis |
| Q6 | Can we receive a small masked extract of recent runs, stops and maintenance (no operator identity)? | Data owners (after Q5) | DR-1, DR-3, DR-4; G-41, G-46 | First quality results, baselines, re-rating |

## Tier 2: make the data trustworthy
| Q | Question | Answer from (role) | Closes |
|---|---|---|---|
| Q7 | How are stop start and end times captured (system or by hand), are entry times and edits kept, and how late can entries be made? | Source owners | G-13, G-42, G-62 |
| Q8 | Which reports do leaders use today, and can we see one period of each? | Leaders, planning | G-09, G-32; DR-5 |
| Q9 | How does a stop link to a run and to a work order? Are the keys stable? Can a stop span shifts or midnight? | Source owners | G-45 |
| Q10 | How far back does history go for each source, and have there been regime changes (product mix, maintenance policy, equipment)? | Source owners, operations | G-50, G-61, A-15 |
| Q11 | What must be retained, deleted or kept in-country, and where may data be hosted? | Security, legal, IT | G-35, G-48; CB-8 |
| Q12 | What reports or dashboards are tolerable to run on a daily or weekly refresh, and for which decisions is fresher data needed? | Decision owners | G-19, G-36 |

## Tier 3: value and later analytics
| Q | Question | Answer from (role) | Closes |
|---|---|---|---|
| Q13 | Through a private route: margin, labour rate, cost of a stop, buffer value, reporting effort, hurdle rate. | Finance, process owners | G-21..G-26; DR-11; AP-01..AP-21 |
| Q14 | When a run is at risk, who can act, what can they do, and how early must they know? How many warnings can they handle? | Supervisors, maintenance planners | G-52, G-58 |
| Q15 | What are the safety and quality guardrails that must not worsen? | Safety and quality owners | G-30; MET-16 |
| Q16 | What do a false alarm and a missed stop cost the business? | Operations, finance (private) | G-53 |
| Q17 | Who approves and owns any model, its thresholds and its retraining? Any safety or regulatory limits? | Governance owner | G-59 |
| Q18 | Which hosting, buy-versus-build and procurement rules apply? | IT, procurement | G-34, G-37, G-39 |
| Q19 | Do process or condition signals exist and may they be used? | OT owners | G-60 |

## Dependencies between asks
Q1, Q4 and Q5 come first because every other answer needs a named owner or an approval. Q6 needs Q5. Q13 to Q19 can wait until the Phase 1 results exist.
