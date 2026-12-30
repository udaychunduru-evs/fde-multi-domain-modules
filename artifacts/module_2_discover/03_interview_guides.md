# M2-03 Role-Based Interview Guides

- **Purpose:** Give interviewers neutral, non-leading questions to validate how work happens, per role.
- **Audience:** FDE interviewers.
- **Decision supported:** Whether each journey step (S-01..S-09) and hypothesis is confirmed, corrected or discarded.
- **Status:** DRAFT v0.2 (2026-12-30; see 13_change_log.md). Questions are RECOMMENDATION. No answers exist; no quotes are recorded here.
- **Owner:** FDE team.
- **Evidence references:** `01_discovery_plan.md`, `06_journey_map.md`, M1 H-01..H-05.

## Conduct rules
1. **Opening statement (read aloud):** "We are studying how production runs are planned, run and recorded, to give leaders a clearer view. This is not an evaluation of you or your team. We record roles, not names. You may skip any question." Confirm consent, access terms and note-taking rules first (G-18).
2. Ask for examples of the last run or stop, not opinions in general.
3. Do not suggest causes, codes or systems. Do not name MES/SCADA/ERP/CMMS; ask what they use.
4. Record answers as PROVIDED-FACT attributed by **role**. Anything seen first-hand is OBSERVED-EVIDENCE. Do not record timings unless the interviewee gives them or a record shows them, and mark them as stated estimates.
5. Capture contradictions between interviews; do not resolve them silently.
6. **Note handling:** raw notes and observation records are held outside this repository in client-approved storage. Only anonymised, role-level summaries are committed here. Retention of raw notes follows client policy (UNKNOWN, to be agreed in Phase 0).

## Capture template (CSV columns)
`interview_id, date, role, step_ref, question_ref, answer_summary, evidence_label, documents_offered, contradicts_ref, follow_up`

## Guide A: Leaders / sponsor (SH-01)
1. What decision will you take differently with a clearer view? Who else takes it? (G-02)
2. Which target is being missed, set by whom, measured how, over which period? (G-01, G-05)
3. What do you look at today to judge output and reliability? How do the different views you look at compare with each other, if at all? (G-09, H-05)
4. Which lines, sites and products matter first? (G-03)
5. Who owns output end to end? (G-04)
6. What may not change (safety, labour, regulation, budget, timing)? (G-08)
7. What has already been tried? (G-17)

## Guide B: Production management and planning (SH-02, SH-03)
1. Walk me through the last run from plan to close. Who did what?
2. What defines a run, and when is it considered late or complete? (G-12)
3. How is a schedule released and changed? What triggers a change?
4. Tell me about the last run that did not go to plan. What happened, step by step?
5. Where do you keep schedule information outside formal systems? (G-16)
6. How do you learn a run is at risk, and what do you do next? (G-19)

## Guide C: Shift supervisors and operators (SH-04, SH-05)
1. Describe your last stop. What did you see, who did you call, what did you record, and where?
2. When you record a reason, how do you choose it? What options do you see? (G-13)
3. What happens when none fits, or when you are busy? When, relative to the stop, do you record it?
4. How are shifts handed over? What is passed on and how? (G-11)
5. What do you use that is not an official system (notes, messaging, paper)? (G-16)
6. Who looks at what you record, and what happens afterwards?
7. Has anyone explained what the codes mean? When? (G-17)

*Note: ask operator questions as process questions. Do not ask them to rate colleagues or other shifts.*

## Guide D: Maintenance (SH-06)
1. Walk me through the last stop you responded to, from request to return to service.
2. How are requests received and prioritised? (G-14)
3. How are preventive and reactive work split in your week? What gets deferred?
4. What do you record after repair, and who uses it?
5. How do you learn the cause and does it match what was coded at the line?

## Guide E: Quality / rework (SH-07)
1. How are rejects and rework recorded and tied to a run? (G-20)
2. When quality holds delay a run, who records it and how?

## Guide F: Data and system owners (SH-08)
1. Which records exist for runs, stops, codes, work orders and schedules? Which are authoritative? (Module 5 input; do not assume system names)
2. Who defines the code list and when was it last changed?
3. How are records extracted, to whom, how often?
4. Which fields are free text or manually entered?
5. What are the access, privacy and retention rules for operator- and shift-level records? (G-10)

## Guide G: Privacy, safety, labour (SH-09)
1. What must we do before observing or sampling operator-level records?
2. Who approves; for what purposes may findings be used?
3. What are residency and retention expectations?

## Closing (all guides)
Thank the interviewee; restate how notes will be used and stored; offer the chance to correct or withdraw any statement; ask who else should be consulted and which documents could be shared.

## Gaps
Role list, wording and language need local adaptation. Interview count and order are set by the plan, not here.
