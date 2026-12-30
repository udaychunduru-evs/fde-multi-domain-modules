# M2-06 Journey Map (production run, hypothesised current state)

- **Purpose:** Lay out the hypothesised path of a production run, including stops and recording, so discovery can confirm, correct or discard each step.
- **Audience:** FDE team, instructor.
- **Decision supported:** Where to focus interviews, observation and data requests; where hand-offs and failure modes may sit.
- **Status:** DRAFT v0.1 (2026-12-30). **All steps are HYPOTHESIS** (generic sequence inferred from the brief's wording). Validation status of each step: UNVALIDATED. No timings are given because none are evidenced.
- **Owner:** FDE team. Process owner: UNKNOWN (G-04).
- **Evidence references:** E-01..E-05 support the existence of targets, runs, delays, interruptions, maintenance, planning and coding. Step order, actors, systems and hand-offs are not evidenced.

Legend for **Wait / processing time**: UNKNOWN everywhere. **System**: UNKNOWN everywhere (MES/SCADA/ERP/CMMS are leads only).

## Journey table
| Step | Actor (HY) | Trigger | Input | Activity | Output | System | Hand-off | Wait / processing time | Failure mode (HY) | Evidence ref | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S-01 Plan and set target | Planning, leaders | Planning cycle | Demand, capacity, targets (sources UNKNOWN) | Set production plan and targets | Plan | UNKNOWN | Planning → production | UNKNOWN | Plan assumes unrealistic availability or run time | E-01, E-02 (existence only) | UNVALIDATED |
| S-02 Schedule and release run | Planning, production management | Plan period | Plan, equipment and material status | Sequence and release runs | Released run | UNKNOWN | Planning → line | UNKNOWN | Late release; frequent re-plans (R2) | E-02, E-03 | UNVALIDATED |
| S-03 Start and execute run | Operators, supervisors | Run released | Released run, equipment, material | Set up and run | Output in progress | UNKNOWN | Previous shift → current shift (handover) | UNKNOWN | Late start; slow running; handover loss | E-03 (delays) | UNVALIDATED |
| S-04 Stop occurs | Equipment, operators | Interruption | Running line | Detect and stop; decide planned vs unplanned | Stop event | UNKNOWN | Operator → maintenance if repair needed | UNKNOWN | Stop undetected, mis-timed or misclassified | E-03 (interruptions) | UNVALIDATED |
| S-05 Respond and repair | Maintenance | Stop request | Stop information | Diagnose and fix or defer | Restored equipment; work record | UNKNOWN | Maintenance → operator | UNKNOWN | Slow response; reactive load displaces preventive work (R1) | E-02 | UNVALIDATED |
| S-06 Code and record downtime | Operators, supervisors | Stop or restart | Stop details, code list | Choose reason code, enter details | Downtime record | UNKNOWN | Operator → records / reporting | UNKNOWN | Inconsistent codes across shifts (anchor); late or missing entry | **E-05 (PF)** | Existence of inconsistency stated; mechanism UNVALIDATED |
| S-07 Restart, complete and close run | Operators, supervisors | Repair done or run end | Restored line, run status | Resume, finish, close, note rework | Completed run record | UNKNOWN | Line → quality / planning | UNKNOWN | Incomplete close; rework not linked to run | E-03 | UNVALIDATED |
| S-08 Report and review | Production management, leaders | Reporting cycle | Run and downtime records | Compile views, review performance | Reports | UNKNOWN | Data owners → leaders | UNKNOWN | Reports disagree; manual reconciliation (H-05) | E-04 | UNVALIDATED |
| S-09 Decide and act | Leaders, planning, maintenance | Review | Reports | Adjust plan, maintenance, targets | Actions | UNKNOWN | Leaders → teams | UNKNOWN | Actions not based on reliable causes (R3) | E-04 | UNVALIDATED |

## Flow
```mermaid
flowchart LR
  S01["S-01 Plan and set target"] -.-> S02["S-02 Schedule and release"]
  S02 -.-> S03["S-03 Start and run"]
  S03 -.-> S04["S-04 Stop occurs"]
  S04 -.->|"repair needed"| S05["S-05 Respond and repair"]
  S04 -.-> S06["S-06 Code and record downtime (E-05)"]
  S05 -.-> S07["S-07 Restart, complete, close"]
  S06 -.-> S08["S-08 Report and review"]
  S03 -.->|"no stop"| S07
  S07 -.-> S08
  S08 -.-> S09["S-09 Decide and act"]
  S09 -.->|"re-plan (HY)"| S02
  S09 -.->|"targets (HY)"| S01
```

## Process hypotheses (PH) to validate
| ID | Hypothesis | Confirming | Refuting | Ref |
|---|---|---|---|---|
| PH-01 | Runs follow the S-01 to S-09 sequence, with loop-backs via re-plan | Process trace of sample runs | Different sequence or additional steps | C-06 |
| PH-02 | Delay and interruption originate at different steps (S-02/S-03 vs S-04/S-05) | Run timelines distinguish late start from in-run stops | Delays arise only from stops | H-02 |
| PH-03 | Reason-code inconsistency arises at S-06 from definition, tool or time pressure | Observation of coding; re-coding disagreement | Codes consistent at entry; difference arises later | H-03, G-13 |
| PH-04 | Information from S-04/S-05 reaches S-08/S-09 only via the S-06 record | Trace shows no other route | Other routes (verbal, messaging) exist | G-16 |
| PH-05 | Shift handover at S-03 affects how stops are recorded | Differences concentrate at handover | No relation | G-11 |

## Interpretation and gaps
- Read left to right as a hypothesised path of one run. A step with no confirming source stays UNVALIDATED.
- Off-system work, rework loops and exception paths are not yet mapped (G-16, G-20); exceptions are a discovery objective (O-5).
- Wait and processing times are intentionally blank; see `10_current_state_value_stream.md` for the measurement plan.

## Next action
Confirm or correct each step in the interviews and process traces; update statuses to CONFIRMED / CORRECTED / DISCARDED. Owner: FDE team.
