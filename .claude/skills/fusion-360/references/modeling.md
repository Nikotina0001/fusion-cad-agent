# Parametric mechanical design

## Confirm inputs before modeling

- Confirm the intended physical material for each part. If the user already specified it, use it. Otherwise, ask and wait before creating or changing geometry, even if the user provided dimensions.
- Treat supplied dimensions as requirements. Ask about any missing, ambiguous, or conflicting dimensions that affect the design. Clarify units, tolerances, fits, mating geometry, loads, and manufacturing method where they affect the result. When the mechanical intent or modeling approach is unclear, group a few focused questions into one reply and wait before making the affected changes.

## Establish the part datum

- For each new part, place its primary bottom face on its component XY plane at Z = 0, with the origin centered on that face. Build the solid in +Z and keep it at or above XY. Use the center of the outer footprint for a symmetric bottom face, including when it contains holes.
- Align the part's principal symmetry directions with X and Y so the XZ and YZ planes can serve as mirror planes. If the footprint is asymmetric and its center is ambiguous, or there is no clear bottom face, confirm the intended datum before modeling. Existing designs and assemblies may rely on their current datums. Confirm before changing an established datum.
- This placement rule governs the finished solid. A feature such as a counterbore opening on the bottom face can still cut upward into the part.

## Build editable mechanical features

- Enable design history and use a parametric feature timeline. Define named user parameters for key and shared dimensions, with units and expressions for intentional relationships. Model holes, clearances, wall thicknesses, and interfaces around the confirmed material, manufacturing method, and mating parts.
- Fully dimension and constrain every feature-driving sketch, including construction geometry. Use driving dimensions for sizes and locations and geometric constraints for design intent. Verify zero remaining degrees of freedom. Use Fix only for intentionally fixed references, never to lock geometry as a substitute for dimensions and constraints.
- Dimension local geometry using feature widths, gaps, edge offsets, and center-to-center spacing. Anchor overall placement to the origin where it expresses design intent. Share repeated positions and sizes through geometric constraints, and place dimension labels outside the profile where practical. Separate detail features when the main layout becomes difficult to read.
- Keep sketches to the minimum that expresses the design clearly. Reuse or share profiles and sketch points on the same datum when one sketch can cleanly drive several extrusions, cuts, holes, or other features. Use a separate sketch for a different plane or when sharing would make dependencies or edits fragile.
- Use native Hole, Mirror, Pattern, Fillet, and Chamfer features where appropriate. Prefer stable origins, datum planes, and intentional sketch references for feature placement.

## Design assemblies and check manufacturing

- Apply these checks when the part has mating interfaces, moves, or is being prepared for manufacture. Give each separately made, purchased, or moving part its own component. Use functional mating datums and shared interface layouts to control related features. Establish the assembly frame, insertion direction, and fit before adding detail. Keep cross-component references one-way.
- For enclosures, check lid engagement, cable bends, connector access, and removal paths. For bosses and fasteners, use the hardware maker's dimensions and check seating, engagement, and driver clearance. For snap fits and hinges, check how the part engages, where movement stops, and which parts need clearance across the full travel.
- Check the chosen process. For FFF/FDM, consider orientation, layer strength, supports, and fit coupons. For CNC, check workholding, tool reach, internal radii, and pocket depth. For molding, check pull direction, draft, undercuts, and wall transitions. Confirm critical fits and tolerances against the actual hardware, process, or supplier capability before release.
- Review saved-model interference, minimum clearance, tolerance stack-up at critical interfaces, and assembly and service access where relevant. Test valid parameter extremes when fit depends on them. Reopen native deliverables and check linked dependencies. Reimport exchange files when geometry or units need confirmation. Record the model revision, what was measured, the result, and any unverified checks. Physical performance needs its own evidence.
- Consult external reference models only when they answer a design question. Check usage rights before using geometry. Autodesk Fusion Gallery data is for non-commercial research.

## Save after each major iteration

- After each major modeling iteration, verify the result and save a recoverable native Fusion version before starting the next iteration or deriving a drawing. Verify that the save succeeded. Use the existing Fusion document version history for an established project or export a versioned F3D archive for a local workflow.

## Share findings in the chat

- When a measurement, drawing interpretation, tradeoff, or unexpected result affects a design decision, share it in the current chat while the work is in progress. Include the relevant evidence, views, or measurements, the decision it affects, and a focused question when user input is needed.

## Verify before delivery

- For new models, substantial geometry changes or a full inspection, inspect six orthographic views and a useful isometric. For a small geometry edit, check the affected dimensions and interfaces with only the views needed. For property-only work, follow [simple property checks](../SKILL.md#simple-property-checks-and-edits) and skip the geometry checklist below.
- Use Fusion Section Analysis when the exterior views cannot verify internal geometry, blind pocket floors, wall thickness, clearances, or interfaces. Capture the section view and report what it confirms.

- Check sketch constraint status, critical dimensions, origin placement, symmetry, and that the solid stays at or above its XY plane. Confirm the specified physical material is assigned in Fusion 360.
- Only in a disposable copy of a design being modeled, change representative user parameters within the intended range. Recompute the timeline, check the affected features, restore the requested values, and verify the restored model. If any check cannot be performed with the available tools, identify it as unverified.
