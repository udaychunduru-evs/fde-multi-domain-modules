# M3-09 Module 3 Validation Review

- **Purpose:** Validate Module 3 drafts for evidence quality, formula correctness, completeness and traceability before the exit gate.
- **Audience:** FDE team, instructor.
- **Status:** DRAFT v0.1 (2026-12-30). Review of commit `1daff0c`. No Module 3 artifact was changed by this review ("do not silently repair"); fixes await team approval.
- **Owner:** FDE team (review run by Claude Code). Client finance and process owners: UNKNOWN.
- **Method:** Read of all 9 content files, the calculator and 6 CSVs against `CLAUDE.md` and the workbook Module 3 prompt. Scripted checks: figures with units or currency, blank-input check, ID resolution (G, AP, VH, MET), KPI-to-decision mapping, edge-case runs of `roi_calc.py` on scratch copies kept outside the repository, secret/PII scan. The calculator's arithmetic was also hand-checked in the earlier build test.

## Verdict
**No BLOCKER. Conditional pass for the Module 3 gate on the "traceable and transparent" limb only.** Definitions and baselines are traceable (every baseline is explicitly UNKNOWN with a named blocker) and assumptions are transparent (no value is stated). The gate's implied requirement of **credible baselines is not met**, because no data exists. Two HIGH items need a decision before real client numbers enter the model.

## Checks that passed
| Check | Result |
|---|---|
| Invented figures | None. No number with a unit or currency in any artifact. All 21 inputs in `roi_assumptions.csv` are blank. Synthetic files are not used (E-12). |
| Stream separation | Recurring P&L (B1 to B4), working-capital release (W1) and one-time costs (C1) are separate; W1 is excluded from NPV and ROI. |
| Formula logic | Hours recovered = reduction in stop-time share × scheduled hours (consistent with the MET-04 definition). Ratio-of-sums used for aggregates. Calculator results match hand calculation (net 220.00, NPV −452.89, payback 4.55, ROI −0.34 on dummy values). |
| Blank-input behaviour | Committed file prints "NOT COMPUTABLE" and fills nothing. Missing streams are named. Totals flagged PARTIAL. |
| Constraint and demand logic | Realisation factor AP-04 is explicit; coding consistency is held as a non-financial enabler (D-M3-04, D-M3-05). |
| Completeness | Decision architecture, KPI tree, metric dictionary, baseline register, value hypotheses, unit economics, ROI model, benefits tracker and executive readout are all present. |
| ID resolution | Every G-21..G-30, AP-, VH- and MET- ID used resolves to a register or table. |
| Privacy of drafts | No PII, secrets, URLs or emails. |
| Data elements | Named as "Logical" needs, not client fields or systems. |

## Findings
| ID | Severity | Finding | File | Remediation |
|---|---|---|---|---|
| H-R5 | HIGH | **Confidential commercial data would be committed to Git.** The ROI model tells the user to enter values in `roi_assumptions.csv`, which is tracked. Margin, avoidable cost, labour rates and hurdle rate are confidential client financials. `CLAUDE.md` says to use synthetic or masked data and never expose confidential information. | `07_roi_model.md` "How to use"; `roi_assumptions.csv` | Change the procedure: keep the committed file blank; store real inputs in a copy outside the repository and run `python -I roi_calc.py <path>` (the script already accepts a path). If values must live in the repo, use client-approved masked or indexed values and label them. Add an ignore rule for a private copy (for example `*.private.csv`) and a warning in the README and script docstring. |
| H-R6 | HIGH (carried; accepted at earlier gates) | **No credible baselines; value cannot be tested.** Every quantitative baseline is UNKNOWN, no benefit can be claimed, and the benefits tracker has nothing to track. Module 1 H-R1/H-R2 and Module 2 H-R3/H-R4 remain open. | `04_baseline_register.md`; `benefits_tracker.csv` | Obtain DR-1 and DR-3 (masked), G-27, G-28 and the finance inputs G-21..G-26. If the gate is passed without data, record the acceptance in D-M3-06. Module 6 will also need a validated baseline. |
| M-01 | MEDIUM | **The calculator accepts bad inputs.** Edge runs on scratch files: a non-numeric value such as `UNKNOWN` crashes with a traceback. A realisation factor of 50 gives a payback of 0.03 years and ROI 94.7 without warning. A probability of 1.5 and a reduction of 0.5 are accepted. A horizon of 2.5 years is silently truncated to 2. No check that AP-03 does not exceed AP-02. When no benefit stream computes but costs are present, the message still says "and costs". | `roi_calc.py` `load()`, `compute()`, `main()` | Validate and stop with a clear message: numeric; ratios in [0, 1] for AP-04, AP-08, AP-11, AP-13, AP-21; AP-19 a positive whole number; AP-20 greater than −1; AP-03 ≤ AP-02 when AP-02 is entered. Fix the message. |
| M-02 | MEDIUM | **The model document and script disagree.** `07_roi_model.md` says net recurring benefit needs one benefit stream, C2 and AP-21; the script also requires AP-17, AP-19 and AP-20 before it prints net. The document says sensitivity recomputes net **and NPV**; the script prints net only. | `07_roi_model.md` outputs table and sensitivity section; `roi_calc.py` | Align: either add NPV to the sensitivity output and compute net independently of C1, T and r, or correct the document. |
| M-03 | MEDIUM | **Break-even formula ignores the probability factor.** UE-6 is `(C2 + C1 / T) / UE-1`, but the ROI model multiplies benefits by AP-21. Break-even hours are therefore understated by a factor 1/AP-21. | `06_unit_economics.md` UE-6; `07_roi_model.md` | Use `(C2 + C1 / T) / (AP-21 × UE-1)` and restate that it covers B1 only and is undiscounted. |
| M-04 | MEDIUM | **Value hypotheses rest on measures that are not in the dictionary.** VH-04 uses reconciliation effort hours, VH-07 buffer level, VH-08 avoidable cost per stop. AP-01 (scheduled hours at the constraint) and AP-05 (good units per hour) are also undefined metrics. | `05_value_hypothesis_register.md`; `benefits_tracker.csv` BT-04, BT-07, BT-08; `03_metric_dictionary.md` | Add MET-17 reconciliation effort, MET-18 buffer level, MET-19 avoidable cost per stop, and define the two AP-sourced quantities, each with formula, grain, owner and source. |
| M-05 | MEDIUM | **KPI tree and decision map disagree.** The tree maps MET-10 and MET-11 to DEC-05; DEC-05 lists neither. DEC-01 lists MET-04 and MET-11, which the tree does not map to it. DEC-05 lists MET-03 and MET-05, which the tree maps to DEC-02 and DEC-03 only. MET-10 and MET-16 appear in no decision's information list. | `02_kpi_tree.md` table; `01_decision_architecture.md` register | Reconcile both to one mapping, and either link or remove MET-10 and MET-16. |
| M-06 | MEDIUM | **Shift-level reporting conflicts with the agreed constraint.** MET-04 is rolled up "by line, shift, week" and MET-04/05 cadence is "per shift". K-02 and D-M2-03 forbid comparing shifts before definitions and coding are validated. | `03_metric_dictionary.md` MET-04 row and cadence table | Mark shift roll-ups BLOCKED until G-28 and the code-consistency test are satisfied; use line and week meanwhile. |
| M-07 | MEDIUM | **The executive readout overstates and is dense for its audience.** It says eight decisions "have been identified"; they are hypotheses (the journey is unvalidated). Roughly 34 internal IDs (E-, G-, MET-, DR-, K-) appear in text for a sponsor audience. | `08_executive_readout.md` section 3, throughout | Say "eight decisions are hypothesised". Move IDs to footnotes or add a short glossary. |
| L-01 | LOW | **MET-15 has two definitions** ("period end (or event time)"). | `03_metric_dictionary.md` | Choose one, or split into MET-15a (period-end) and MET-15b (event-time). |
| L-02 | LOW | **Label vocabulary differs.** The baseline register uses OBSERVED/DERIVED/ASSUMED/SYNTHETIC (from the module prompt); project labels are OBSERVED-EVIDENCE, ASSUMPTION, SYNTHETIC-DATA. | `04_baseline_register.md` | State the mapping, or use the project labels. |
| L-03 | LOW | **One-time benefits are not modelled** (only one-time costs and working capital). | `07_roi_model.md` | State "no one-time benefit identified" or add a placeholder stream. |
| L-04 | LOW | **Mermaid not rendered** (2 new diagrams; 9 across Modules 1 to 3). | `01_`, `02_` | Preview in a Mermaid viewer. |
| L-05 | LOW | **Three copies of E-01..E-10** across Module 1, 2 and 3 registers. Drift risk. | `evidence_register.csv` | Consolidate into the capstone register; keep Module 1 as source of truth until then. |

## Traceability (Module 3 scope)
Outcome (A-06) → decisions DEC-01..DEC-08 → journey steps S-01..S-09 → metrics MET-01..MET-16 → logical data elements → data requests DR-1..DR-5 → value hypotheses VH-01..VH-09 → benefits BT-01..BT-09 → ROI inputs AP-01..AP-21. Gaps: M-04 (value inputs without metrics) and M-05 (inconsistent mapping). Source system, owner, contract and readiness remain "pending" for Modules 4 and 5 by design.

## Critical blockers
None for Module 3. Forward: H-R6 baselines (Modules 3 value claims and 6); H-R5 must be settled before any client financial figure is entered.

## Next actions
1. Decide on H-R5 first (it changes how the model is used).
2. Team decides which other findings to fix; Claude Code applies them as v0.2 with a change log.
3. Gate decision D-M3-06: approve with accepted gaps, or hold for client data.
