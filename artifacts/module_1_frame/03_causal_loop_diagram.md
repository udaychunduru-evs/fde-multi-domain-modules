# M1-03 Causal Loop Diagram

- **Purpose:** Show feedback loops, delays and incentives that may sustain missed targets, so Module 2 can test them.
- **Audience:** FDE team, instructor.
- **Decision supported:** Which mechanisms to investigate first and what evidence would separate symptoms from causes.
- **Status:** DRAFT v0.2 (2026-12-30; see `06_change_log.md`). **Every causal link is a HYPOTHESIS.** No link is evidenced. No root cause is claimed.
- **Owner:** FDE team.
- **Evidence references:** E-01..E-05; `01_problem_framing_canvas.md` H-01..H-05.

The brief provides no causal evidence. The links below are general operational reasoning, offered to be tested. Each can be refuted.

## Diagram
`+` = same direction, `-` = opposite direction. `DELAY` marks a hypothesised delay. Dashed edges are all hypotheses (all edges are).

```mermaid
flowchart TB
  UD["Unplanned stops"]
  OUT["Output vs plan"]
  GAP["Gap to target"]
  PRESS["Pressure to recover schedule"]
  REAC["Reactive maintenance load"]
  PREV["Preventive / planned maintenance time"]
  CODE["Pressure to restart fast,<br/>less careful coding"]
  QUAL["Reliability of downtime records"]
  VIS["Leaders' clarity on causes"]
  TARG["Targeted fixes"]
  SCHED["Schedule changes and<br/>rushed changeovers"]

  UD -.->|"- (H-C1)"| OUT
  OUT -.->|"- (H-C2)"| GAP
  GAP -.->|"+ (H-C3)"| PRESS
  PRESS -.->|"+ (H-C4)"| SCHED
  SCHED -.->|"+ (H-C5) DELAY"| UD
  UD -.->|"+ (H-C6)"| REAC
  REAC -.->|"- (H-C7)"| PREV
  PREV -.->|"- (H-C8) DELAY"| UD
  PRESS -.->|"+ (H-C9)"| CODE
  UD -.->|"+ (H-C10)"| CODE
  CODE -.->|"- (H-C11)"| QUAL
  QUAL -.->|"+ (H-C12)"| VIS
  VIS -.->|"+ (H-C13) DELAY"| TARG
  TARG -.->|"- (H-C14) DELAY"| UD
```

## Hypothesised loops
| Loop | Type | Path | Story (hypothesis) | Connects to |
|---|---|---|---|---|
| R1 Firefighting | Reinforcing | UD → Reactive load → less Preventive time → UD | Time spent on breakdowns crowds out prevention, causing more breakdowns | H-01 |
| R2 Schedule pressure | Reinforcing | Gap → Pressure → Schedule changes → UD → Output → Gap | Recovery attempts destabilize runs | H-02 |
| R3 Data trust | Reinforcing | UD → Coding pressure → Record reliability → Clarity → Targeted fixes (delay) → UD | Poor coding blocks the learning that would cut stops | H-03, H-05 |
| B1 Corrective-action leg (of R3) | Balancing leg, not a separate closed loop | Clarity → Targeted fixes → UD (links H-C13, H-C14) | If records are trusted, fixes reduce stops. It closes only through the R3 chain (UD → Coding pressure → Record reliability → Clarity), so there are **3 closed loops (R1, R2, R3)** and one balancing leg | H-05 |

R3 is the loop most directly tied to the stated complication (E-05), but the complication does not itself prove any link in R3.

## Link register
| Link | Hypothesis | Label | Confirming evidence | Refuting evidence |
|---|---|---|---|---|
| H-C1 | More unplanned stops reduce output vs plan | HYPOTHESIS | Missed runs coincide with stop time | Stops absorbed without missing plan |
| H-C2 | An output shortfall widens the gap to target (largely definitional; included for completeness) | HYPOTHESIS | Gap to target is computed from per-run plan vs actual and moves with output | Target is unrelated to run output (for example set on a different basis or period) |
| H-C3, C4 | Missing targets raises pressure and schedule changes | HYPOTHESIS | Schedule change log rises after shortfalls | Schedules stable after shortfalls |
| H-C5 | Schedule changes raise later stops (delayed) | HYPOTHESIS | Stops cluster after changes or changeovers | No pattern after changes |
| H-C6, C7, C8 | Stops load maintenance and reduce prevention, raising later stops | HYPOTHESIS | Work-order mix shifts to reactive with preceding stops | Preventive time unaffected by stop volume |
| H-C9, C10, C11 | Pressure and stop frequency degrade coding quality | HYPOTHESIS | Coding quality worse in busy periods or shifts | Consistent coding regardless of load |
| H-C12, C13, C14 | Better records improve clarity and fixes, reducing stops | HYPOTHESIS | Corrective actions follow clear stop evidence and stops decline after | No relation |

## Delays and incentives (all UNKNOWN or hypothesised)
- **Delays:** time from stop to coding; from record to report; from report to action. Durations UNKNOWN; no figures are claimed.
- **Incentives:** whether performance is judged by uptime, output or schedule adherence could shape coding behaviour. Existence and design of incentives UNKNOWN.

## What would distinguish symptoms from causes
| Observed symptom | Possible cause(s) in play | Evidence needed (Module 2/5) |
|---|---|---|
| Missed targets | stops, delays, planning, quality loss, supply | Per-run plan vs actual with timeline of loss types |
| Inconsistent codes | training, ambiguous definitions, time pressure, tool design | Code definitions, sample re-coding, shift comparison |
| Delays vs interruptions | different mechanisms | Event logic separating start lag from in-run stop |

## Gaps and next action
Variables are generic; names, units and measurement are UNKNOWN. Validate or discard each link through interviews and records in Module 2. Owner: FDE team.
