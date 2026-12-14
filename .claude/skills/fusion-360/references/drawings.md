# Inspect and draw

## Establish the evidence

For a new drawing or full inspection, capture the document identity and saved revision. Record component and occurrence transforms, bodies, material, finish, units, bounds and relevant datums. Inspect all sketches and timeline entries in scope, including construction and projected geometry, constraints, driving expressions, user parameters, suppression, health and warnings. For imported solids without history, document that limitation. A healthy feature does not prove its sketch is constrained.

Trace operations in order. Check starts, limits, direction, joins and cuts, hole types, pattern axes, quantities, fillets, chamfers and later edits. Compare to the final solid using cylindrical faces, cones, edges, vertices and measured depths. Transform sketch coordinates into a common model frame. Check internal units before converting to mm. Never use a long cutter distance as finished hole depth.

For a new drawing or full model inspection, inspect six orthographic views and a useful isometric. Use temporary Section Analysis through stepped bores, blind features or interfaces that exterior views cannot establish. Capture the result and restore visibility. Preserve unrelated edits. Never close a modified source to discard an analysis. Report uncertain dimensions or material conflicts. Do not repair sketches just to make a drawing.

## Layout

Use the project standard or requested template. Otherwise start with ISO, first-angle projection, A3 landscape and mm. Use one readable scale across all views, including isometric. A project may specify 3:2. Reduce the whole layout if crowded. Only use a different detail scale when requested or agreed and label it. Check actual view scales after regeneration.

Create a native drawing linked to the verified source. Choose a principal view that exposes important geometry. Add aligned projections, the opposite face or a section where useful and a shaded isometric with visible edges. Verify projected directions from actual geometry. Label separately rotated views. Keep dimension lanes clear of borders, title block and nearby views. Match visible lines, hidden lines, centre marks and pitch circles to each view.

## Dimensions

- Prefer associative dimensions on visible features. Identify curves by geometry, position and radius in the intended view, never by a remembered index. Re-query after regeneration. Check the resulting measurement and both attachment points. A concentric pick can attach to a countersink or pitch circle instead of the hole.
- Show overall size, interfaces, wall and flange thickness, bearing seats, shoulders and depths. Use diameter and radius symbols as appropriate. Locate features from functional datums. Avoid redundant or closed dimension chains.
- Put counts, diameter, depth or THRU, thread, countersink diameter and included angle, counterbore diameter and depth, or hex across-flats and depth on short leaders. Identify the opening face.
- Circular patterns need quantity, pitch circle diameter, spacing and orientation where relevant. For three equal holes use 3× Ø4.5 THRU, Ø44.5 PCD and a 120° spacing arc only when those values match the model. For partial patterns check the actual sweep and intervals. Rectangular patterns need counts, pitches and offsets.
- Dimension slot width, depth, end radius and centre location independently. Common radial alignment does not guarantee coincident centres. Show chamfer size and angle and repeated features once with a count.
- Minimize prose notes. Never invent tolerances, bearing fits, thread specifications or approval. Flag unresolved production requirements. If native association fails, verify any manual leaders against the solid and disclose which annotations must be rechecked after edits.

## Title block

For title-only edits preserve the linked revision, projection, geometry and dimensions. Inspect the existing fields. Use confirmed project, reference, part, drawing number, author, material, units, scale, sheet, revision and status where applicable. Preserve known values. Keep approval and issue fields blank without evidence.

Prefer actual editable attributes. Check whether the live API exposes values or only positions. Position changes cannot replace an author. If authorized, edit in Fusion Properties, confirm the selected field, commit it, finish the command and verify the exported result. Never cover a personal name with another text object. Check author metadata too. Supplemental sheet text can snap to a grid intersection. Inspect a magnified title crop for overlaps, clipped values and stray placeholders.

## Save and verify

1. Prefer a recoverable native version. Verify the save completed, the intended revision is current and no changes remain pending. Reopen the saved drawing and check linked model ID and version, sheets, views, dimensions, broken references and any damage warning. Rebuild a damaged draft from the verified source. Preserve existing work until a replacement is verified.
2. For a new drawing normally deliver native Fusion, PDF and editable DXF. For edits update the requested existing outputs. Use stable part-based names, for example Part_A3.pdf and Part_A3.dxf. Inspect the full PDF and enlarged dense areas. Compare the reopened drawing export with the approved layout.
3. Audit DXF units, dimensions, text and geometry with available CAD tools. A scaled sheet is not a 1:1 cutting profile. Check measured lengths with dimension scale factors, angular units and text overrides. Keep raw output separate when repairing an export. Re-audit and compare dimensions after repair.
4. If independent review is requested, use a separate read-only reviewer when available. Supply model evidence, section, views and plotted sheet. Resolve findings before delivery. Identify a self-check as such if no reviewer is available.
5. Remove superseded drawings only when requested, after verifying the replacement and matching exact IDs, dependencies and paths. Never delete a source design. Leave the final drawing active when practical.
