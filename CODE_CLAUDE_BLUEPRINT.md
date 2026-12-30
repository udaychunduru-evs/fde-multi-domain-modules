# Reusable Claude Code Blueprint for Any FDE Use Case

## 1. Initialize the engagement
- Create a project folder with `inputs/`, `prompts/`, `artifacts/`, `reviews/` and `exports/`.
- Save the vague business problem as `inputs/business_problem.md`.
- Save approved supporting material under `inputs/evidence/`.
- Add `CLAUDE.md` with the evidence rules, privacy constraints, project scope and artifact conventions.

## 2. Establish the evidence baseline
Ask Claude Code:
> Read the business problem and available evidence. Do not draft solution artifacts yet. Extract confirmed facts, observed evidence, derived values, assumptions, hypotheses and unknowns. Create an evidence register and a prioritized list of stakeholder questions. Identify contradictions and missing context. Do not infer systems, metrics, owners or root causes.

## 3. Run the six-module sequence
1. Frame: Problem Framing Canvas, System Boundary Map, Causal Loop Diagram, Mini-Redesign.
2. Discover: Discovery Plan, Stakeholder Map, Problem Statement, Personas, Journey, Capability Map, SIPOC, Dependency Map, Value Stream, Constraint Analysis.
3. Quantify: Decision Architecture, KPI Tree, Metric Dictionary, Baseline Register, Value Hypotheses, Unit Economics, ROI, Benefits Tracker, Executive Readout.
4. Architect: System Context, Application Landscape, Integration Blueprint, ADR.
5. Data Readiness: Data Flow Diagram, Source Inventory, Data Contracts, Readiness Assessment.
6. Analytics/ML Framing: Analytical Problem Statement, Baseline, Feature/Label Hypotheses, ML Evaluation Plan.

## 4. Use the same prompt pattern for every artifact
> Create [ARTIFACT] for [BUSINESS DECISION / AUDIENCE]. Use only supplied evidence. Label each claim. Include purpose, scope, owner (or UNKNOWN), source references, assumptions, unknowns, risks, open questions and next actions. Explain how to interpret the artifact. Save an editable source file in the correct module folder. Do not invent missing information.

## 5. Review before progressing
Ask Claude Code to:
- Check completeness against the module deliverable list.
- Check facts versus assumptions and hypotheses.
- Check calculations and formulas.
- Check consistency with previous modules.
- Check traceability to the business outcome and decision.
- Identify blockers and unresolved questions.
- Produce a change log; never silently overwrite approved work.

## 6. Human approval gates
Do not proceed to the next module until the team/instructor reviews and approves the current module's exit criteria. Claude Code drafts; the FDE team validates and owns the decisions.

## 7. Final handover
Produce a traceability matrix, integrated executive readout, risk and dependency register, phased roadmap, client question list and a clear go / conditional-go / no-go recommendation.
