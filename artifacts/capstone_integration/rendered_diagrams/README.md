# Rendered Mermaid Diagrams

- **Purpose:** Show that every Mermaid diagram in Modules 1 to 6 parses and renders, and give viewable copies.
- **Audience:** FDE team, instructor, sponsor.
- **Status:** DRAFT v0.1 (2026-12-30). Closes accepted gap AG-10 (see `../06_change_log.md`, v0.3 note).
- **Evidence:** OBSERVED-EVIDENCE: all 14 diagrams were parsed and rendered with Mermaid 10.9.3 in headless Chrome on 2026-12-30; no parse error. Layout of 5 diagrams was inspected as images (M1 loop diagram, M2 value stream, M4 context diagram, M4 landscape, M6 timeline). All were readable; one minor flaw: in the M4 context diagram the IF-10 label sits apart from its edge and an edge crosses the TB-C title. The other 9 were checked for parse and render only.
- **Assumptions:** The viewer used by the team is similar in version; other versions can lay out nodes differently.
- **Unknowns:** Rendering in the team's own viewer or slide tool was not tested.
- **Owner:** FDE team.
- **Next action:** Re-render if a source diagram changes. The Markdown sources remain the single source of truth; these files are generated copies.

SVG files use HTML labels and open correctly in a browser; use the PNG where an SVG viewer shows blank labels.

| File | Source | Type | Result | Copies |
|---|---|---|---|---|
| module_1_frame__02_system_boundary_map | `artifacts/module_1_frame/02_system_boundary_map.md` | flowchart | Rendered, no syntax error | [svg](module_1_frame__02_system_boundary_map.svg) [png](module_1_frame__02_system_boundary_map.png) |
| module_1_frame__03_causal_loop_diagram | `artifacts/module_1_frame/03_causal_loop_diagram.md` | flowchart | Rendered, no syntax error | [svg](module_1_frame__03_causal_loop_diagram.svg) [png](module_1_frame__03_causal_loop_diagram.png) |
| module_2_discover__02_stakeholder_map | `artifacts/module_2_discover/02_stakeholder_map.md` | flowchart | Rendered, no syntax error | [svg](module_2_discover__02_stakeholder_map.svg) [png](module_2_discover__02_stakeholder_map.png) |
| module_2_discover__06_journey_map | `artifacts/module_2_discover/06_journey_map.md` | flowchart | Rendered, no syntax error | [svg](module_2_discover__06_journey_map.svg) [png](module_2_discover__06_journey_map.png) |
| module_2_discover__07_capability_map | `artifacts/module_2_discover/07_capability_map.md` | flowchart | Rendered, no syntax error | [svg](module_2_discover__07_capability_map.svg) [png](module_2_discover__07_capability_map.png) |
| module_2_discover__09_dependency_map | `artifacts/module_2_discover/09_dependency_map.md` | flowchart | Rendered, no syntax error | [svg](module_2_discover__09_dependency_map.svg) [png](module_2_discover__09_dependency_map.png) |
| module_2_discover__10_current_state_value_stream | `artifacts/module_2_discover/10_current_state_value_stream.md` | flowchart | Rendered, no syntax error | [svg](module_2_discover__10_current_state_value_stream.svg) [png](module_2_discover__10_current_state_value_stream.png) |
| module_3_quantify__01_decision_architecture | `artifacts/module_3_quantify/01_decision_architecture.md` | flowchart | Rendered, no syntax error | [svg](module_3_quantify__01_decision_architecture.svg) [png](module_3_quantify__01_decision_architecture.png) |
| module_3_quantify__02_kpi_tree | `artifacts/module_3_quantify/02_kpi_tree.md` | flowchart | Rendered, no syntax error | [svg](module_3_quantify__02_kpi_tree.svg) [png](module_3_quantify__02_kpi_tree.png) |
| module_4_architect__02_system_context_diagram | `artifacts/module_4_architect/02_system_context_diagram.md` | flowchart | Rendered, no syntax error | [svg](module_4_architect__02_system_context_diagram.svg) [png](module_4_architect__02_system_context_diagram.png) |
| module_4_architect__03_application_landscape | `artifacts/module_4_architect/03_application_landscape.md` | flowchart | Rendered, no syntax error | [svg](module_4_architect__03_application_landscape.svg) [png](module_4_architect__03_application_landscape.png) |
| module_4_architect__04_integration_blueprint | `artifacts/module_4_architect/04_integration_blueprint.md` | flowchart | Rendered, no syntax error | [svg](module_4_architect__04_integration_blueprint.svg) [png](module_4_architect__04_integration_blueprint.png) |
| module_5_data_readiness__02_data_flow_diagram | `artifacts/module_5_data_readiness/02_data_flow_diagram.md` | flowchart | Rendered, no syntax error | [svg](module_5_data_readiness__02_data_flow_diagram.svg) [png](module_5_data_readiness__02_data_flow_diagram.png) |
| module_6_ml_solution_framing__01_analytical_framing | `artifacts/module_6_ml_solution_framing/01_analytical_framing.md` | flowchart | Rendered, no syntax error | [svg](module_6_ml_solution_framing__01_analytical_framing.svg) [png](module_6_ml_solution_framing__01_analytical_framing.png) |
