---
name: fusion-simulation
description: Plan or review Autodesk Fusion static stress studies, including material assignments, load cases, constraints, contacts, mesh convergence, and interpretation of stress, displacement, and safety factor.
---

# Fusion static stress simulation

Use this workflow for linear static stress studies in Autodesk Fusion and for reviewing exported results. Confirm the study type when impact, large deformation, material nonlinearity, or buckling could govern. Treat an equivalent static load for a bump or impact as an explicit approximation.

## Define the study

1. Record the design revision, components included, unit system, load cases, and acceptance criteria. State the source or assumption behind each force, restraint, material property, and allowable.
2. Reproduce the real load path. Record constrained faces and restrained directions, load application regions and directions, and whether gravity is included. Review automatic contacts at each loaded interface. Match bonded, sliding, or separating behavior to the assembly.
3. Verify the study material assignments. Use properties appropriate for the material and manufacturing process. If a material or allowable is uncertain, report the dependency before deciding whether the design passes.

## Verify setup and results

- In the Simulation workspace, inspect the mesh around bolts, fillets, contacts, and load application areas. Check study warnings, support reactions against applied loads, and displacement direction before reporting values.
- For mesh sensitivity, compare displacement and stress at consistent physical locations across refinements. Investigate peaks at sharp corners, idealized point loads, or fixed boundaries separately. Report the mesh comparison and any unresolved sensitivity.
- For each case, report peak von Mises stress, maximum displacement, and minimum safety factor with locations and units where applicable. Record the stress criterion and allowable used for safety factor. Preserve the legend, result type, and deformation scale in exported plots.

Use registered Fusion MCP tools when they expose the operation needed. Check the live tool descriptions before attempting study setup, solve, or result export. When live tools cannot inspect the study, work from supplied reports or plots and record what remains unverified.

See the [furrow opener example](references/furrow-opener.md) for a result summary based on exported Fusion plots. [Autodesk static stress setup](https://help.autodesk.com/cloudhelp/ENU/Fusion-Simulate/files/SIM-SSA.htm) · [Autodesk mesh convergence](https://help.autodesk.com/cloudhelp/ENU/Fusion-Simulate/files/SIM-MESH-CONVERGENCE.htm)
