---
name: fusion-360
description: Use for Autodesk Fusion (Fusion 360) mechanical CAD, parametric modeling, sketch and feature inspection, materials, assemblies, native 2D engineering drawings, title blocks, PDF and DXF exports, or Fusion MCP troubleshooting.
---

# Autodesk Fusion

Use the same workflow in any agent host. Resolve paths from this SKILL.md directory, independent of the working directory. Read the applicable references before acting. If a host only injects this file, retrieve the referenced files with its file reader or ask for the missing package.

## Start with Fusion MCP

1. Discover the configured Autodesk Fusion MCP server and list its live tools. Verify the active document, project, folder, stable file ID, version and modified state before editing. Distinguish a drawing from its source and loaded historical occurrences from the latest editable document. Recheck after document switches.
2. Use the host's MCP client for inspection, execution and verification. Read [MCP access](references/mcp.md) if tools are missing, a call times out, or you need the local HTTP workflow. An API script explicitly offered by the live Fusion MCP tool counts as MCP. Check the installed API definitions before using an unfamiliar operation.
3. If MCP cannot do a required step, state the limitation and ask before switching to standalone scripts or direct UI modeling unless already authorized. Follow the host's permission rules. A skill does not provide tools, credentials or permission. Without live access, work from supplied evidence and mark live checks unverified.
4. Match the request. Inspection, drafting and title edits do not authorize changes to part geometry, materials, existing datums or other files. Protect unsaved user edits. If saving would also commit unrelated edits, ask first. Keep one writer in a live Fusion session.

## Choose the task

- **New parts, geometry edits or assembly design** — read [modeling](references/modeling.md). Confirm physical material before creating or changing geometry. For mesh reconstruction, also use the cad-re skill if installed. Otherwise retain the original mesh, inspect sections, quantify deviation and state reconstruction limits.
- **Full model inspection, drawings or drawing exports** — read [drawings](references/drawings.md). For a title-only request use the title and verification sections, preserving existing views, dimensions and scale.
- **Simple property checks and edits** — follow the targeted checks below, including when the user has already resized the part and only wants its mass updated.
- **Material and linked assembly changes** — use the procedure below. Apply modeling checks when geometry or interfaces change.
- **Project defaults** — use only confirmed project records for title blocks, team attribution, drawing numbers, material and scale. Check the visible sheet and exported author metadata. Keep project-specific details local.

## Simple property checks and edits

- For density, mass, weight, physical material or metadata alone, take **zero screenshots** by default. Keep the camera unchanged. Read the affected properties and units through MCP before and after an edit. Verify the saved version when saving is in scope.
- For a target mass, use the current volume of the affected solid, account for any other bodies, and verify the resulting total mass in Fusion. Identify any equivalent density used to simulate a fill.
- For colour or finish, verify the appearance and overrides. Use at most one focused view if a visual check is useful, including combined mass and colour changes.
- Skip multi-view captures and section analysis for these tasks. Take additional views only when the user requests them or a specific unresolved issue needs visual evidence.

## Material and linked assemblies

Check physical material, appearance and face or occurrence overrides separately. Inspect current source versions and their direct parents. Confirm the affected parts and scope if ambiguous. For an authorized change, set the requested physical material and finish separately. Verify unchanged volume, geometry and timeline health. Save and verify the source before updating parents.

Follow requested links from child to parent. Update only affected references, verify every relevant occurrence and check for timeline warnings, broken joints and overrides. Preserve purchased hardware, unrelated references and historical versions. Distinguish open edits from saved versions. Refresh affected drawings within scope and verify the linked revision.

## Finish

Report the actual document and version, changes, checks, deliverable paths and remaining limitations. Distinguish saved, reopened and locally exported results. Share measurements or conflicts that affect a design decision while working. Never infer successful completion from a tool response alone.
