#!/usr/bin/env python3
# @name: imaginary-weather-mcp
# @description: Standard-library MCP stdio server exposing the Bureau of Imaginary Weather: tools forecast(seed) and vocabulary(), plus ping. Newline-delimited JSON-RPC 2.0 on stdin/stdout; no network, no auth. Run python3 mcp_server.py.
# @tags: mcp, agent, weather, json-rpc, stdio, python
"""MCP stdio server for the Bureau of Imaginary Weather."""

from __future__ import annotations

import json
import sys
from typing import Any

import weather_bureau

SERVER_NAME = "imaginary-weather-bureau"
SERVER_VERSION = "0.1.0"
PROTOCOL_VERSIONS = ("2025-06-18", "2025-03-26", "2024-11-05")
DEFAULT_PROTOCOL_VERSION = PROTOCOL_VERSIONS[0]

TOOLS: list[dict[str, Any]] = [
    {
        "name": "forecast",
        "description": "Return a deterministic imaginary weather forecast for an integer seed.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "seed": {
                    "type": "integer",
                    "description": "Any integer; the same seed yields the same forecast.",
                }
            },
            "required": ["seed"],
            "additionalProperties": False,
        },
    },
    {
        "name": "vocabulary",
        "description": "Return the complete vocabulary lists and combination count used by the generator.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
]


class RpcError(Exception):
    """A JSON-RPC protocol error."""

    def __init__(self, code: int, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


def vocabulary_payload() -> dict[str, Any]:
    """Build the machine-readable vocabulary and statistics payload."""
    counts = {
        "places": len(weather_bureau.PLACES),
        "skies": len(weather_bureau.SKIES),
        "winds": len(weather_bureau.WINDS),
        "temperatures": len(weather_bureau.TEMPERATURES),
        "advisories": len(weather_bureau.ADVISORIES),
    }
    combinations = 1
    for count in counts.values():
        combinations *= count
    return {
        "counts": counts,
        "combinations": combinations,
        "places": list(weather_bureau.PLACES),
        "skies": list(weather_bureau.SKIES),
        "winds": list(weather_bureau.WINDS),
        "temperatures": list(weather_bureau.TEMPERATURES),
        "advisories": list(weather_bureau.ADVISORIES),
    }


def tool_result(
    text: str, structured: dict[str, Any] | None = None, is_error: bool = False
) -> dict[str, Any]:
    """Build an MCP tools/call result."""
    result: dict[str, Any] = {"content": [{"type": "text", "text": text}], "isError": is_error}
    if structured is not None:
        result["structuredContent"] = structured
    return result


def call_tool(params: Any) -> dict[str, Any]:
    """Execute one MCP tool call and return its result object."""
    if not isinstance(params, dict):
        raise RpcError(-32602, "tools/call params must be an object")
    name = params.get("name")
    arguments = params.get("arguments", {})
    if arguments is None:
        arguments = {}
    if not isinstance(arguments, dict):
        raise RpcError(-32602, "tools/call arguments must be an object")
    if name == "forecast":
        seed = arguments.get("seed")
        if isinstance(seed, bool) or not isinstance(seed, int):
            raise RpcError(-32602, "forecast requires an integer 'seed' argument")
        text = weather_bureau.forecast(seed)
        return tool_result(text, {"seed": seed, "forecast": text})
    if name == "vocabulary":
        payload = vocabulary_payload()
        return tool_result(json.dumps(payload, ensure_ascii=False, indent=2), payload)
    raise RpcError(-32602, f"Unknown tool: {name!r}")


def handle_message(message: Any) -> dict[str, Any] | None:
    """Handle one decoded JSON-RPC message; return a response or None for notifications."""
    if (
        not isinstance(message, dict)
        or message.get("jsonrpc") != "2.0"
        or not isinstance(message.get("method"), str)
    ):
        request_id = message.get("id") if isinstance(message, dict) else None
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "error": {"code": -32600, "message": "Invalid Request"},
        }
    request_id = message.get("id")
    is_notification = "id" not in message
    method = message["method"]
    params = message.get("params")
    try:
        if method == "initialize":
            requested = params.get("protocolVersion") if isinstance(params, dict) else None
            protocol = requested if requested in PROTOCOL_VERSIONS else DEFAULT_PROTOCOL_VERSION
            result: dict[str, Any] = {
                "protocolVersion": protocol,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
                "instructions": "Deterministic imaginary weather. Call forecast with an integer seed, or vocabulary for the lists.",
            }
        elif method == "ping":
            result = {}
        elif method == "tools/list":
            result = {"tools": TOOLS}
        elif method == "tools/call":
            result = call_tool(params)
        elif method == "resources/list":
            result = {"resources": []}
        elif method == "prompts/list":
            result = {"prompts": []}
        elif method.startswith("notifications/"):
            return None
        else:
            raise RpcError(-32601, f"Method not found: {method}")
    except RpcError as exc:
        if is_notification:
            return None
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "error": {"code": exc.code, "message": exc.message},
        }
    if is_notification:
        return None
    return {"jsonrpc": "2.0", "id": request_id, "result": result}


def main() -> int:
    """Serve newline-delimited JSON-RPC on stdin/stdout until EOF."""
    for raw in sys.stdin:
        line = raw.strip()
        if not line:
            continue
        response: dict[str, Any] | None
        try:
            message = json.loads(line)
        except json.JSONDecodeError as exc:
            response = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32700, "message": f"Parse error: {exc.msg}"},
            }
        else:
            response = handle_message(message)
        if response is not None:
            sys.stdout.write(json.dumps(response, ensure_ascii=False, separators=(",", ":")) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
