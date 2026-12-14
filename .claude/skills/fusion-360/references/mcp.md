# Fusion MCP access across hosts

Prefer a registered Fusion MCP connection. Discover operations from live tool descriptions. Host prefixes vary. A model name does not identify its tools. Do not assume access to another host's shell, UI, credentials, memory or agents.

- Claude Code can load the user skill by name or /fusion-360. Check the configured server with its MCP status command.
- DeepSeek Harness (DSH) uses the skill catalog. Ask it to load fusion-360. Use its MCP tools if exposed, otherwise its permitted local shell and the client below. Do not substitute a separate model router.
- Codex and other Agent Skills clients can load fusion-360 by name. For hosts without skill discovery, supply SKILL.md and the referenced files from the same folder.

## Local HTTP adapter

If there is no attached connector, use the user-configured loopback Fusion MCP URL from FUSION_MCP_URL or a confirmed local endpoint. On Windows, the listening ports of the actual Fusion360 process can help confirm a known configured endpoint. Do not scan ports or print secrets. The bundled Python 3 client uses only the standard library. Run from the skill folder or use an absolute path to the script. Shell permission is required. No server settings are changed.

    python scripts/fusion_mcp.py --url <confirmed-local-url> inspect
    python scripts/fusion_mcp.py tools
    python scripts/fusion_mcp.py call <live-tool-name> < arguments.json

The script checks --url, FUSION_MCP_URL and ~/.config/fusion-360/mcp-url.txt in that order. When configured, use python scripts/fusion_mcp.py inspect directly. In PowerShell pipe Get-Content -Raw arguments.json to the call command. Input is the arguments object only. Use the live schema. The client supports the local JSON-response HTTP adapter, not remote, authenticated or streaming-only servers. Use a native connector for those. Inspect is read-only and prints tool names and the active document. Call can change live data. Check scope and active identity immediately beforehand. Retrieve screenshot image blocks through a visual tool when possible. Do not dump base64 into chat.

## Recovery

- If no tools appear, distinguish a missing host connector, an inactive Fusion server, a wrong active product and an unavailable command. Check the current command for a modal or open editor. Do not bypass host permissions.
- In the Autodesk adapter, look for document and screenshot operations on fusion_mcp_read and an explicitly supported script operation on fusion_mcp_execute. Inspect the live schema and installed API documentation first. Use readOnly for inspection. Check nested success, error and message fields even for HTTP 200.
- After any timeout, missing handle or unexpected value, re-read the active file, sheet, view curves and exported result before retrying. An operation may have succeeded despite a reported failure. Avoid duplicate saves, dimensions, drawings and deletions. Stop repeating an operation that cannot be verified.
