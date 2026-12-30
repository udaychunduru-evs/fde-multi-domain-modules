# M1-01 Problem Framing Canvas

- **Purpose:** Turn the vague symptom into a structured, testable problem frame without prescribing technology.
- **Audience:** FDE team, instructor, later the client sponsor.
- **Decision supported:** Whether the problem, users, outcomes and boundary are clear enough to start Module 2 discovery.
- **Status:** DRAFT v0.2 (2026-12-30; see `06_change_log.md`).
- **Owner:** FDE team. Client process owner: UNKNOWN (G-04).
- **Evidence references:** E-01..E-07 and gaps G-xx in `00_input_gap_analysis.md`; registers `evidence_register.csv`, `assumptions_unknowns.csv`.

Labels: PF = PROVIDED-FACT, AS = ASSUMPTION, HY = HYPOTHESIS, UK = UNKNOWN, RC = RECOMMENDATION.

## 1. Context
| Item | Content | Label / Ref |
|---|---|---|
| Industry | Manufacturing organization | PF, E-01 |
| Existing capability | Established production lines, maintenance teams, planning processes | PF, E-02 |
| Sites, lines, products, volumes | Not provided | UK, G-03 |

## 2. Symptom
| Item | Content | Label / Ref |
|---|---|---|
| Observed | Production targets are being missed | PF, E-01 |
| Variation | Some runs complete as planned; others see delays and unexpected interruptions | PF, E-03 |
| Magnitude, trend, which target | Not provided | UK, G-01, G-05 |
| Data-quality symptom | Downtime reason codes are used inconsistently across shifts | PF (unscoped), E-05 |

The symptom is the variation between runs that go as planned and runs that do not. The canvas treats that variation as the thing to explain.

## 3. Users and stakeholders
Only the existence of these groups, and the interests marked PF, come from the brief. Responsibilities are hypotheses to validate in Module 2.

| Role | Interest / responsibility | Label / Ref |
|---|---|---|
| Leaders / management | Want a clearer view of factors affecting output and reliability | PF, E-04 (individuals UNKNOWN, G-02) |
| Production line teams and operators | Operators use downtime reason codes (PF, E-05). Whether they run the lines and record all stops is an assumption | PF for coding use, E-05; HY for wider role |
| Maintenance teams | Hypothesised: respond to and prevent interruptions | PF for existence, E-02; HY for responsibilities, UNKNOWN |
| Planning team | Hypothesised: set schedules. Who sets the targets is UNKNOWN (G-01) | PF for existence, E-02; HY for responsibilities, UNKNOWN |
| Quality, supply and IT/OT data owners | Possibly involved | UK; discovery leads only (E-06) |

Process owner: UNKNOWN (G-04).

## 4. Desired outcome
| Level | Statement | Label |
|---|---|---|
| Business outcome | Production targets are met more consistently | RC (inferred from E-01; metric and threshold UNKNOWN) |
| Information outcome | Leaders have a clearer, evidence-based view of what affects output and reliability | PF, E-04 |
| Success measure | Not defined. KPIs are deferred to Module 3 | UK, G-01 |

## 5. Scope
**In scope (RC, pending G-03):**
- Understanding factors behind variation in run completion, delays and interruptions.
- Understanding how downtime is defined, coded and recorded (needed because of E-05).
- Identifying who decides what, and from which information.

**Non-goals (RC):**
- Prescribing a technology, platform or vendor.
- Building or promising a predictive model before baselines, event logic and data readiness exist (Module 6 only).
- Judging or comparing operator or shift performance before codes are validated (E-05).
- Claiming a root cause.

## 6. Constraints
| Constraint | Label / Ref |
|---|---|
| Do not infer root causes, systems, owners, data quality, KPIs or architecture from the brief | PF, business_problem.md participant instruction |
| Synthetic or masked data only; no PII or credentials | PF, CLAUDE.md |
| Operator- and shift-level data may be personal or sensitive; purpose and access need review | HY / UK, G-10 |
| Safety, regulatory, labour, budget and timeline constraints | UK, G-08 |

## 7. Facts (PROVIDED-FACT)
E-01 to E-05, as listed in `00_input_gap_analysis.md`. E-06 and E-07 are leads and directions, not facts.

## 8. Assumptions (each needs validation)
| ID | Assumption | Validation method |
|---|---|---|
| A-01 | "Output" is the primary outcome and "reliability" is a driver, not a separate goal | Confirm with leadership sponsor (G-02) |
| A-02 | "Production run" is the natural unit of analysis for delays and completion | Walk through scheduling with planning team |
| A-03 | The reason-code inconsistency affects attribution of downtime, not necessarily its recording | Sample review of coded stops against an independent account |
| A-04 | One organizational unit is in scope for the first pass | Confirm scope (G-03) |

## 9. Hypotheses (testable; none is a conclusion)
| ID | Hypothesis | Confirming evidence | Refuting evidence |
|---|---|---|---|
| H-01 | A material share of missed output is attributable to unplanned stops | Stop records linked to runs that missed plan | Missed runs show little unplanned stop time |
| H-02 | Delays have a separate mechanism from interruptions, such as late starts or changeovers | Run timelines separating start lag from in-run stops | Delays occur only alongside stops |
| H-03 | Inconsistent reason codes hide the true split between planned and unplanned stops and between causes | Same stop described differently by different shifts | Independent review shows consistent classification |
| H-04 | Run-to-run variation differs by line, shift, product or time (not uniformly distributed) | Segment comparison after code validation | Uniform variation |
| H-05 | Leaders currently lack a single trusted view because definitions and records differ | Reports that disagree on the same period | Reports align |

## 10. Unknowns and discovery questions
See G-01 to G-10 in `00_input_gap_analysis.md` and `assumptions_unknowns.csv`. Highest priority: target definition (G-01), decision-maker (G-02), scope (G-03), owner (G-04), meaning of delay vs interruption (G-06), extent of code inconsistency (G-07).

## 11. Interpretation and review questions
- Read this as a frame to be tested, not a diagnosis. Every H- item can be wrong.
- Instructor challenge: "Which statement is fact and which is hypothesis?" Facts are only section 7.
- Team questions: Is "output" the right primary outcome? Is one unit of analysis enough? What is the sponsor's decision?

## 12. Next action
Team review, then confirm gaps with the client sponsor. Owner: FDE team.
