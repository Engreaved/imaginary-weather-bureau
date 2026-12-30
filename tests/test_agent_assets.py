from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

import weather_bureau as wb

ROOT = Path(__file__).resolve().parents[1]


def test_static_vocabulary_api_matches_generator() -> None:
    payload = json.loads((ROOT / "api" / "vocabulary.json").read_text(encoding="utf-8"))
    assert payload["counts"] == {
        "places": 21,
        "skies": 21,
        "winds": 19,
        "temperatures": 18,
        "advisories": 29,
    }
    assert payload["combinations"] == 4_373_838
    assert payload["places"] == wb.PLACES
    assert payload["skies"] == wb.SKIES
    assert payload["winds"] == wb.WINDS
    assert payload["temperatures"] == wb.TEMPERATURES
    assert payload["advisories"] == wb.ADVISORIES


def test_static_forecast_api_matches_generator_for_all_100_seeds() -> None:
    payload = json.loads((ROOT / "api" / "forecasts.json").read_text(encoding="utf-8"))
    assert payload["seed_range"] == {"first": 0, "last": 99}
    forecasts = payload["forecasts"]
    assert sorted(forecasts, key=int) == [str(seed) for seed in range(100)]
    for seed in range(100):
        entry = forecasts[str(seed)]
        assert entry["seed"] == seed
        assert entry["text"] == wb.forecast(seed)
        assert entry["advisory"] in wb.ADVISORIES
        assert entry["place"] == entry["place"].upper()


def test_llms_txt_points_at_agent_resources() -> None:
    text = (ROOT / "llms.txt").read_text(encoding="utf-8")
    for needle in (
        "mcp_server.py",
        "api/forecasts.json",
        "api/vocabulary.json",
        "tools/call",
        "forecast(seed: integer)",
    ):
        assert needle in text


def test_interactive_page_has_contract_ids_and_no_external_scripts() -> None:
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    assert len(re.findall(r"<h1\b", html)) == 1
    assert (ROOT / ".nojekyll").exists()
    for element_id in (
        "forecast-form",
        "seed-input",
        "forecast-place",
        "forecast-raw",
        "copy-button",
        "random-button",
        "permalink",
    ):
        assert f'id="{element_id}"' in html
    script_tags = re.findall(r"<script[^>]*>", html)
    assert script_tags == ['<script defer src="app.js">']
    assert 'src="app.js"' in html
    assert 'href="llms.txt"' in html


def test_javascript_engine_matches_python_on_sample_seeds_and_vocabulary() -> None:
    node = shutil.which("node")
    if node is None:
        pytest.skip("node not installed")
    seeds = [-1, 0, 1, 4, 6, 19, 27, 42, 101, 202, 303, 9999, 2**40 + 123]
    expected = {str(seed): wb.forecast(seed) for seed in seeds}
    script = """
const w = require(process.env.APP_JS);
const input = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const lists = { PLACES: w.PLACES, SKIES: w.SKIES, WINDS: w.WINDS, TEMPERATURES: w.TEMPERATURES, ADVISORIES: w.ADVISORIES };
for (const [seed, text] of Object.entries(input.forecasts)) {
  if (w.forecastData(w.parseSeed(seed)).text !== text) { console.error('forecast mismatch', seed); process.exit(1); }
}
if (JSON.stringify(lists) !== JSON.stringify(input.vocabulary)) { console.error('vocabulary mismatch'); process.exit(1); }
console.log('js-python parity ok');
"""
    payload = {
        "forecasts": expected,
        "vocabulary": {
            "PLACES": wb.PLACES,
            "SKIES": wb.SKIES,
            "WINDS": wb.WINDS,
            "TEMPERATURES": wb.TEMPERATURES,
            "ADVISORIES": wb.ADVISORIES,
        },
    }
    env = dict(os.environ, APP_JS=str(ROOT / "app.js"))
    completed = subprocess.run(
        [node, "-e", script],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    assert completed.returncode == 0, completed.stderr
    assert completed.stdout.strip() == "js-python parity ok"
