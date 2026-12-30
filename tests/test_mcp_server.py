from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

import weather_bureau as wb

ROOT = Path(__file__).resolve().parents[1]
SERVER = ROOT / "mcp_server.py"


def run_server(messages: list[dict[str, Any] | str]) -> list[dict[str, Any]]:
    payload = "\n".join(m if isinstance(m, str) else json.dumps(m) for m in messages) + "\n"
    completed = subprocess.run(
        [sys.executable, str(SERVER)],
        input=payload,
        capture_output=True,
        text=True,
        check=False,
    )
    assert completed.returncode == 0, completed.stderr
    assert completed.stderr == ""
    return [json.loads(line) for line in completed.stdout.splitlines() if line.strip()]


def rpc(request_id: Any, method: str, params: Any = None) -> dict[str, Any]:
    message: dict[str, Any] = {"jsonrpc": "2.0", "id": request_id, "method": method}
    if params is not None:
        message["params"] = params
    return message


def test_initialize_tools_list_and_ping() -> None:
    responses = run_server(
        [
            rpc(
                1,
                "initialize",
                {
                    "protocolVersion": "2025-06-18",
                    "capabilities": {},
                    "clientInfo": {"name": "pytest", "version": "0"},
                },
            ),
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            rpc(2, "tools/list"),
            rpc(3, "ping"),
        ]
    )
    assert [response["id"] for response in responses] == [1, 2, 3]
    init = responses[0]["result"]
    assert init["protocolVersion"] == "2025-06-18"
    assert init["capabilities"] == {"tools": {"listChanged": False}}
    assert init["serverInfo"]["name"] == "imaginary-weather-bureau"
    tools = responses[1]["result"]["tools"]
    assert [tool["name"] for tool in tools] == ["forecast", "vocabulary"]
    assert tools[0]["inputSchema"]["required"] == ["seed"]
    assert responses[2]["result"] == {}


def test_tools_call_forecast_and_vocabulary() -> None:
    responses = run_server(
        [
            rpc("f", "tools/call", {"name": "forecast", "arguments": {"seed": 4}}),
            rpc("f2", "tools/call", {"name": "forecast", "arguments": {"seed": -7}}),
            rpc("v", "tools/call", {"name": "vocabulary", "arguments": {}}),
        ]
    )
    forecast = responses[0]["result"]
    assert forecast["isError"] is False
    assert forecast["content"] == [{"type": "text", "text": wb.forecast(4)}]
    assert forecast["structuredContent"] == {"seed": 4, "forecast": wb.forecast(4)}
    assert responses[1]["result"]["structuredContent"] == {"seed": -7, "forecast": wb.forecast(-7)}
    vocabulary = responses[2]["result"]
    payload = vocabulary["structuredContent"]
    assert payload["counts"] == {
        "places": 21,
        "skies": 21,
        "winds": 19,
        "temperatures": 18,
        "advisories": 29,
    }
    assert payload["combinations"] == 4_373_838
    assert payload["places"] == wb.PLACES
    assert payload["advisories"] == wb.ADVISORIES
    assert json.loads(vocabulary["content"][0]["text"]) == payload


def test_protocol_errors_are_explicit() -> None:
    responses = run_server(
        [
            rpc("bool", "tools/call", {"name": "forecast", "arguments": {"seed": True}}),
            rpc("str", "tools/call", {"name": "forecast", "arguments": {"seed": "4"}}),
            rpc("missing", "tools/call", {"name": "forecast", "arguments": {}}),
            rpc("unknown-tool", "tools/call", {"name": "pigeon", "arguments": {}}),
            rpc("unknown-method", "no/such/method"),
            rpc("res", "resources/list"),
            rpc("bad", 123),
            "{not json",
        ]
    )
    by_id = {response["id"]: response for response in responses}
    for key in ("bool", "str", "missing", "unknown-tool"):
        assert by_id[key]["error"]["code"] == -32602
    assert by_id["unknown-method"]["error"]["code"] == -32601
    assert by_id["res"]["result"] == {"resources": []}
    assert by_id["bad"]["error"]["code"] == -32600
    assert by_id[None]["error"]["code"] == -32700


def test_protocol_version_falls_back_and_notifications_are_silent() -> None:
    responses = run_server(
        [
            rpc(
                1,
                "initialize",
                {
                    "protocolVersion": "1999-01-01",
                    "capabilities": {},
                    "clientInfo": {"name": "pytest", "version": "0"},
                },
            ),
            {"jsonrpc": "2.0", "method": "notifications/cancelled", "params": {"requestId": 9}},
            rpc(2, "tools/call", {"name": "vocabulary", "arguments": {"extra": "ignored"}}),
        ]
    )
    assert responses[0]["result"]["protocolVersion"] == "2025-06-18"
    assert len(responses) == 2
    assert responses[1]["result"]["isError"] is False
