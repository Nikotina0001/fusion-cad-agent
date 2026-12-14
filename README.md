# Fusion Modeling & Engineering Agent

This fork of [mattward5500/fusion-modeling-agent](https://github.com/mattward5500/fusion-modeling-agent) adds [`fusion-360`](.claude/skills/fusion-360/SKILL.md), a portable skill for **Codex, Claude Code and DeepSeek Harness**. The original modeling and rendering skills remain available below.

## Install the portable Fusion skill

[Download fusion-360-skill.zip](https://github.com/Nikotina0001/fusion-modeling-agent/raw/refs/heads/main/fusion-360-skill.zip) and extract the enclosed `fusion-360` folder into your host's skills directory. The paths below start at your home folder.

| Host | Installed entry point |
| --- | --- |
| Codex | `~/.codex/skills/fusion-360/SKILL.md` |
| Claude Code | `~/.claude/skills/fusion-360/SKILL.md` |
| DeepSeek Harness | `~/.dsh/skills/fusion-360/SKILL.md` |

Connect your host to [Fusion MCP](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_connecting_to_the_fusion_mcp_server_html.html). If your host lacks a native connector, see [local Python adapter setup](.claude/skills/fusion-360/references/mcp.md). Keep endpoint settings and project details local. Start a fresh session and try a read-only check.

> Use fusion-360 to report the active design, material, volume and mass. Make no changes.

The skill checks simple property changes through MCP without a full screenshot sequence. It also covers [parametric parts and assemblies](.claude/skills/fusion-360/references/modeling.md) and [native drawings, hole patterns, title blocks and export checks](.claude/skills/fusion-360/references/drawings.md). Use `python tools/package_skill.py fusion-360` to rebuild the ZIP from this checkout.

## Original modeling and rendering toolkit

An Agent Skill and project reference library for Claude and Autodesk Fusion. It covers modeling standards, engineering design patterns, manufacturing, the Fusion API, and validation. The Assembly Catalog lets you narrow a project to a few reference models before importing geometry.

**Following the video?** The [v0.1.0 Video companion release](https://github.com/mattward5500/fusion-modeling-agent/releases/tag/v0.1.0) preserves the tutorial version and includes the three skill ZIPs.

## Set up from the GitHub link

In a **local Claude Code session** with Git and Python 3.9 or newer, paste:

> Set up https://github.com/Nikotina0001/fusion-modeling-agent on this computer. Follow the repository's setup steps, download the starter Blender references, and check what I still need to enable in Fusion.

Claude can use your existing checkout or clone the repository into a folder you can access. If your session starts elsewhere, open the checkout as the active project so Claude Code loads the included instructions and skills. If you prefer to run setup yourself:

```sh
git clone https://github.com/Nikotina0001/fusion-modeling-agent.git
cd fusion-modeling-agent
python3 tools/setup_project.py
claude
```

The checkout already contains **Fusion Modeling**, **Blender Product Rendering**, **Fusion Rendering** for fallback stills, the project instructions, the starter Assembly Catalog, and the Fusion MCP configuration. The setup command creates the local working folders. When Blender is available, setup downloads about 66 MB of CC0 references: Terlenka fabric, a studio HDRI, and an importable radio model. It verifies the files and reuses them on subsequent runs. Add `--offline` to set up without downloads. [Claude Code project skills](https://code.claude.com/docs/en/skills#choose-where-skills-load) · [Claude project instructions in a checkout](https://code.claude.com/docs/en/memory)

**One-time app setup.** Install and sign in to Fusion, open a design, then enable **Preferences → General → API → Fusion MCP Server**. Claude Code asks you to approve the project connection to Fusion's default local port when you open the checkout. Install Blender for the full visualization workflow. If setup cannot find Blender, it skips the starter Blender downloads and you can render stills in Fusion. After connecting, test Fusion on a scratch document. [Autodesk connection instructions](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_connecting_to_the_fusion_mcp_server_html.html) · [Blender downloads](https://www.blender.org/download/)

**Using Claude in a browser?** You can still give Claude the link and follow its setup guidance. To configure a Claude Project, paste [Claude Project Instructions](Claude_Project_Instructions.md) into **Set project instructions**, upload the seven [context files](.claude/skills/fusion-modeling/references/), and optionally install the [modeling ZIP](fusion-modeling-skill.zip), [Blender ZIP](blender-product-rendering-skill.zip), or [Fusion still-render fallback ZIP](fusion-rendering-skill.zip) via **Customize → Skills**. Use a local session or a connected desktop tool for Fusion and Blender execution. [Claude Project setup](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects) · [Claude Skill setup](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

**Following the tutorial?** The [reference download guide](Reference_Downloads.md) links to editable Blender studio scenes, animation examples, and optional Autodesk CAD batches. The Autodesk batch is only needed when you choose to retrieve a model from it.

## Start a modeling job

1. Describe the product, what it needs to do, and any fixed size or hardware constraints. If you start without a brief, Claude asks what you want to model.
2. Claude checks the Assembly Catalog and recommends up to three models or components, with batch numbers, IDs, and the files to retrieve.
3. Give Claude a sketch or open an existing Fusion freeform model. Claude uses it to define the design intent, plan editable features, and build and validate the design when live Fusion access is available.

You can start with **“Let’s model something.”** A more specific opening is **“I want a desktop Bluetooth speaker with room for two drivers and a removable rear plate.”** Claude uses that brief to search before it asks for design geometry. See [Modeling Workflow](.claude/skills/fusion-modeling/references/Modeling_Workflow.md) for both input routes.

## Render and animate in Blender

The [Blender skill](.claude/skills/blender-product-rendering/) is included in Claude Code checkouts. Use the [skill ZIP](blender-product-rendering-skill.zip) for manual installation, or rebuild it with `python3 tools/package_skill.py blender-product-rendering`.

Give the session access to Blender, the model, and your local `02_Blender_References` folder. After modeling in Fusion, use the Blender skill for studio stills, texture close-ups, exploded views, assembly animations, and camera walkthroughs. It reads the reference index, prepares an editable scene, and renders locally when available.

### Without Blender, render stills in Fusion

Use the [Fusion Rendering fallback](.claude/skills/fusion-rendering/) for hero images, finish studies, and orthographic stills. It is already in a Claude Code checkout. For manual installation, upload the [Fusion Rendering skill ZIP](fusion-rendering-skill.zip). Tell Claude which Fusion design and view to render. Claude checks the available Render workspace or local Fusion API. When it cannot render, it provides the scene settings and marks the image pending. The cinematic animation workflow uses Blender.

## Find and retrieve a model

Start with the [Assembly Catalog](catalog/Fusion_Assembly_Catalog.md). Its starter shortlist contains the most relevant reviewed examples from batches 00–10 for speaker and electronics-enclosure projects. Use the catalog and helper from the repository root.

```sh
python3 tools/assembly_catalog.py search speaker grille
python3 tools/assembly_catalog.py search enclosure --catalog /path/to/Fusion_Assembly_Catalog.md
```

Search terms are combined with AND. A result includes a batch and assembly ID. If the archive is missing, use the catalog's official Autodesk link for that batch. Autodesk distributes complete batch archives. The retrieval command extracts only selected members from an archive you have downloaded. It uses Python 3 and `bsdtar` with 7z support, which ships on macOS.

```sh
python3 tools/assembly_catalog.py extract local-data/a1.0.0_02.7z 36189_4338d4eb --output local-data/references --files preview step
```

Open the extracted `assembly.png` to confirm the match, then import `assembly.step` in Fusion. Request `metadata` for component names and relationships, or `smt` for a workflow that needs native kernel geometry. STEP provides geometry. To use a full local catalog from downloaded archives, rebuild it whenever you add batches.

```sh
python3 tools/assembly_catalog.py index /path/to/archives --output local-data/Fusion_Assembly_Catalog.md
python3 tools/assembly_catalog.py search speaker --catalog local-data/Fusion_Assembly_Catalog.md
```

The index reads assembly metadata and leaves other members in their archives. Its product clues come from source tags and part names, so confirm them in the preview before selecting a model.

## Example request

> Find a compact Bluetooth speaker enclosure with two driver positions, a service panel and accessible controls. Give me up to three Assembly Catalog references with batch numbers and IDs. Then propose a Fusion feature plan with editable baffle thickness, driver spacing, and rear panel clearance.

## Dataset use

Autodesk licenses the Fusion 360 Gallery Dataset for non-commercial research. Retrieve archives from Autodesk. Review the license before sharing assets or generated metadata. This repository contains original guidance and a curated reference list. Keep downloaded assets and source-derived catalogs local during normal use. [Autodesk dataset license](https://github.com/AutodeskAILab/Fusion360GalleryDataset/blob/master/LICENSE.md)

## License

The original skills, scripts, and documentation in this repository are available under the [MIT License](LICENSE). Downloaded third-party references retain their publishers’ terms. See the [reference download guide](Reference_Downloads.md) for sources and the Autodesk dataset terms.
