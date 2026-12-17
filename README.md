# Fusion CAD Agent for ChatGPT and Claude

Use **ChatGPT or Claude** to plan parametric models, review sketches, and prepare engineering drawings for Autodesk Fusion 360. On a computer running Fusion, **Codex in the ChatGPT desktop app** and **Claude Code or Claude Desktop** can also inspect and edit the active design through Fusion MCP.

Based on [fusion-modeling-agent by mattward5500](https://github.com/mattward5500/fusion-modeling-agent), which provides the modeling, rendering, and assembly-reference workflows. This independent edition includes the portable [Fusion 360 skill](.claude/skills/fusion-360/SKILL.md) and retains the original [MIT License](LICENSE).

| Where you work | What you can do |
| --- | --- |
| ChatGPT desktop with local Codex, or Codex CLI | Inspect and edit live designs through Fusion MCP |
| Claude Code or Claude Desktop on the Fusion computer | Inspect and edit live designs through Fusion MCP |
| ChatGPT or Claude in a browser | Plan features, review supplied sketches, and draft Fusion scripts from the included guidance |

## Hybrid Fusion workflow

Start every live Fusion task with **Fusion MCP**. Use it to inspect the active design, make requested changes, and verify the result.

Use **Computer Use** to interact with the Fusion interface only when a required step is unavailable through MCP or is still blocked after troubleshooting. End the Computer Use activity when Fusion starts loading or the fallback step finishes, where the host supports ending it. Leave Fusion running and return to MCP to continue and verify when available.

### Live spinner test on Windows

Both tests started with a read-only Fusion MCP call. Opening a design’s details in Fusion’s Data Panel showed a blue loading spinner. Both clients stopped UI interaction at that point and returned to Fusion MCP, which reported the active command as `Select`.

| Client | How it stopped Computer Use |
| --- | --- |
| ChatGPT desktop with local Codex | The Windows Computer Use tool has no explicit release command in this setup. Codex made no further UI calls after capturing the spinner and resumed through the local Fusion MCP adapter. |
| Claude Code in Claude Desktop | Claude called `release_full_control` and then `app_release`. Both returned successfully before Claude made its next Fusion MCP call. |

The last UI capture in each test showed the spinner. Its total duration remains unknown.

## Live Fusion setup

Open a design in Autodesk Fusion on your computer. Enable **Preferences → General → API → Fusion MCP Server** and keep Fusion running. Copy the **URL link** next to the port field. Use that URL even if its port differs from the value in the field. The documented default is `http://127.0.0.1:27182/mcp`. [Autodesk setup guide](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_connecting_to_the_fusion_mcp_server_html.html)

### ChatGPT desktop and Codex

1. Download [fusion-360-skill.zip](fusion-360-skill.zip) and extract its `fusion-360` folder into `~/.agents/skills/`. For a single checkout, use `.agents/skills/` at the repository root. Restart the client if the skill does not appear. [Codex skill locations](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)
2. In the ChatGPT desktop app, open **Settings → MCP servers → Add server**. Name it `autodesk-fusion`, choose **Streamable HTTP**, and enter the Fusion endpoint. Save and restart. For Codex CLI, use the command below with the URL you copied. [OpenAI MCP setup](https://learn.chatgpt.com/docs/extend/mcp?surface=cli)

   ```sh
   codex mcp add autodesk-fusion --url http://127.0.0.1:27182/mcp
   ```

3. Start a local Codex session on the Fusion computer and try the read-only prompt below.

### Claude Code and Claude Desktop

- **Claude Code.** Start Claude Code in this checkout and approve the Fusion connection from [`.mcp.json`](.mcp.json). If the copied URL differs from the default, set `FUSION_MCP_URL` in the terminal before starting Claude Code (PowerShell: `$env:FUSION_MCP_URL = '<fusion-mcp-url>'`, macOS/Linux: `export FUSION_MCP_URL='<fusion-mcp-url>'`). Run `claude mcp list` from the checkout to check the connection. The project skills load from `.claude/skills/`. If you only want the portable skill, extract [fusion-360-skill.zip](fusion-360-skill.zip) into `~/.claude/skills/` and run `claude mcp add --transport http autodesk-fusion <fusion-mcp-url>` in your working project, replacing `<fusion-mcp-url>` with the URL from Fusion. [Claude Code skills](https://code.claude.com/docs/en/skills#choose-where-skills-load) · [Claude Code MCP setup](https://code.claude.com/docs/en/mcp)
- **Claude Desktop.** Install **Autodesk Fusion** from the connector directory on the computer running Fusion. Match the connector's port to the URL copied from Fusion and enable the connector in your conversation. If your account supports custom skills, upload [fusion-360-skill.zip](fusion-360-skill.zip) through **Customize → Skills**. [Autodesk connector setup](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_connecting_to_the_fusion_mcp_server_html.html) · [Claude skill setup](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

### Try a read-only check

> Use Fusion MCP to report the current command in Fusion. Make no changes.

Approve the read-only tool call if your client prompts. Once it works, try asking for the active design's material, volume, and mass.

The skill also covers [parametric parts and assemblies](.claude/skills/fusion-360/references/modeling.md) and [native engineering drawings and exports](.claude/skills/fusion-360/references/drawings.md). For DeepSeek Harness, extract the same ZIP into `~/.dsh/skills/`. See the [MCP guide](.claude/skills/fusion-360/references/mcp.md) for clients that use the optional local Python adapter.

## ChatGPT and Claude in a browser

Start with [the engineering project instructions](Claude_Project_Instructions.md). Paste them into your project instructions or chat, then attach your brief, dimensioned sketch, and relevant [modeling references](.claude/skills/fusion-modeling/references/). Ask for a feature plan, a list of named parameters, or a Fusion Python script you can review and run locally. The included Fusion MCP endpoint is loopback-only.

If your workspace offers skill uploads, add the [Fusion 360 ZIP](fusion-360-skill.zip) or the [modeling ZIP](fusion-modeling-skill.zip). Use the Skills area in ChatGPT or **Customize → Skills** in Claude. [ChatGPT skill availability](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Claude skill setup](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

## Set up from the GitHub link

Clone the repository for the full reference library, project skills, and local tooling. Run setup with Git and Python 3.9 or newer.

```sh
git clone https://github.com/Nikotina0001/fusion-cad-agent.git
cd fusion-cad-agent
python tools/setup_project.py
```

The setup creates local working folders. When Blender is available, it downloads and verifies about 66 MB of CC0 references for rendering. Add `--offline` to skip downloads. Open this directory as your project in local Codex or Claude Code. For the full skill set in Codex, copy the skill folders from `.claude/skills/` into `.agents/skills/` at the repository root. For design jobs, point the session to the [engineering project instructions](Claude_Project_Instructions.md).

Rebuild any of the skill ZIPs with `python tools/package_skill.py <skill-name>`. The [reference download guide](Reference_Downloads.md) lists Blender scenes, animation examples, and optional Autodesk CAD batches. The original [v0.1.0 video companion release](https://github.com/mattward5500/fusion-modeling-agent/releases/tag/v0.1.0) contains the tutorial version.

## Start a modeling job

1. Describe the product, what it needs to do, and any fixed size or hardware constraints. If you start without a brief, the assistant asks what you want to model.
2. The assistant checks the Assembly Catalog and recommends up to three models or components, with batch numbers, IDs, and the files to retrieve.
3. Give the assistant a sketch or open an existing Fusion freeform model. The assistant uses it to define the design intent, plan editable features, and build and validate the design when live Fusion access is available.

You can start with **“Let’s model something.”** A more specific opening is **“I want a desktop Bluetooth speaker with room for two drivers and a removable rear plate.”** The assistant uses that brief to search before it asks for design geometry. See [Modeling Workflow](.claude/skills/fusion-modeling/references/Modeling_Workflow.md) for both input routes.

## Run or review a static stress study

Use the [Fusion Simulation skill](.claude/skills/fusion-simulation/SKILL.md) to plan load cases, check the mesh and setup, and review stress, displacement, and safety factor. Install it from the [skill ZIP](fusion-simulation-skill.zip) using your client’s skill instructions above.

The [furrow opener soil-load result](.claude/skills/fusion-simulation/references/furrow-opener.md) includes the three Fusion plots and their reported values.

## Render and animate in Blender

The [Blender skill](.claude/skills/blender-product-rendering/) is included in the repository. Use the [skill ZIP](blender-product-rendering-skill.zip) for manual installation, or rebuild it with `python3 tools/package_skill.py blender-product-rendering`.

Give the session access to Blender, the model, and your local `02_Blender_References` folder. After modeling in Fusion, use the Blender skill for studio stills, texture close-ups, exploded views, assembly animations, and camera walkthroughs. It reads the reference index, prepares an editable scene, and renders locally when available.

### Without Blender, render stills in Fusion

Use the [Fusion Rendering fallback](.claude/skills/fusion-rendering/) for hero images, finish studies, and orthographic stills. For manual installation, upload the [Fusion Rendering skill ZIP](fusion-rendering-skill.zip). Tell the assistant which Fusion design and view to render. The assistant checks the available Render workspace or local Fusion API. When it cannot render, it provides the scene settings and marks the image pending. The cinematic animation workflow uses Blender.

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

The skills, scripts, and documentation are distributed under the [MIT License](LICENSE). The original copyright notice is included. Downloaded third-party references retain their publishers’ terms. See the [reference download guide](Reference_Downloads.md) for sources and the Autodesk dataset terms.
