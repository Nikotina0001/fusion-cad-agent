"""Small JSON-response client for an already configured loopback Fusion MCP server."""
import argparse
import http.client
import json
import os
from pathlib import Path
import sys
from urllib.parse import urlsplit


def connect(url):
    target = urlsplit(url)
    if (target.scheme != "http" or target.hostname not in {"127.0.0.1", "::1", "localhost"}
            or target.username is not None or target.password is not None
            or target.query or target.fragment or not target.port):
        raise ValueError("Expected a local HTTP MCP URL with an explicit port and no credentials")
    headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}

    def rpc(method, params, request_id=None):
        packet = {"jsonrpc": "2.0", "method": method, "params": params}
        if request_id is not None:
            packet["id"] = request_id
        conn = http.client.HTTPConnection(target.hostname, target.port, timeout=90)
        try:
            conn.request("POST", target.path or "/", json.dumps(packet), headers)
            response = conn.getresponse()
            if response.status not in (200, 202, 204):
                raise RuntimeError(f"{method} returned HTTP {response.status}")
            if method == "initialize" and response.getheader("MCP-Session-Id"):
                headers["MCP-Session-Id"] = response.getheader("MCP-Session-Id")
            if request_id is None:
                return
            if response.getheader("Content-Type", "").startswith("text/event-stream"):
                raise RuntimeError("Streaming response requires the host MCP connector")
            data = json.loads(response.read())
            if data.get("id") != request_id or "result" not in data:
                raise RuntimeError(f"{method} failed, check the server and tool schema")
            return data["result"]
        finally:
            conn.close()

    init = rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {},
             "clientInfo": {"name": "fusion-360-skill", "version": "1.0"}}, 1)
    headers["MCP-Protocol-Version"] = init["protocolVersion"]
    rpc("notifications/initialized", {})
    return rpc


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default=os.getenv("FUSION_MCP_URL"))
    parser.add_argument("operation", choices=("inspect", "tools", "call"))
    parser.add_argument("tool", nargs="?")
    args = parser.parse_args()
    if (args.operation == "call") != bool(args.tool):
        parser.error("Only call requires a tool name")
    config = Path.home() / ".config" / "fusion-360" / "mcp-url.txt"
    if not args.url and not config.is_file():
        parser.error("Set FUSION_MCP_URL or pass --url")
    rpc = connect(args.url or config.read_text(encoding="utf-8-sig").strip())
    tools = rpc("tools/list", {}, 2)["tools"]
    names = [tool["name"] for tool in tools]
    if args.operation == "tools":
        print(json.dumps(tools))
        return
    name = args.tool or "fusion_mcp_read"
    if name not in names or "fusion_mcp_read" not in names:
        raise ValueError("Fusion adapter or requested tool not found")
    arguments = (json.loads(sys.stdin.buffer.read().decode("utf-8-sig")) if args.tool else
                 {"queryType": "document", "operation": "open"})
    if not isinstance(arguments, dict):
        raise ValueError("Tool arguments must be a JSON object")
    result = rpc("tools/call", {"name": name, "arguments": arguments}, 3)
    failed = result.get("isError", False)
    for block in result.get("content", []):
        if block.get("type") == "text":
            try:
                block["text"] = json.loads(block["text"])
            except json.JSONDecodeError:
                continue
            if isinstance(block["text"], dict) and block["text"].get("success") is False:
                failed = True
    if args.operation == "inspect":
        if failed:
            raise RuntimeError("Fusion document inspection failed")
        docs = result["content"][0]["text"]["results"]
        result = {"tools": names, "active": [x for x in docs if x.get("isActive")]}
    print(json.dumps(result))
    return 1 if failed else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, KeyError, IndexError, TypeError,
            http.client.HTTPException) as error:
        sys.exit(f"Fusion MCP: {error}. Check live state before retrying.")
