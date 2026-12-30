from __future__ import annotations

import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

import weather_bureau as wb

ROOT = Path(__file__).resolve().parents[1]

FORECAST_4 = """--- signal 4 ---
FORECAST FOR THE PARISH OF BORROWED UMBRELLAS
Sky: low clouds rearranging themselves into a queue.
Wind: a steady breeze from the margin of the page.
Temperature: thirteen degrees, exactly as promised, which is annoying.
Advisory: Carry a small biscuit for emergencies. The definition of emergency is yours."""

FORECAST_19 = """--- signal 19 ---
FORECAST FOR VELLICHOR-ON-SEA
Sky: brief, emphatic sunshine followed by rumour.
Wind: a steady breeze from the margin of the page.
Temperature: thirty-one degrees in the market square, twenty in the shade of the town hall.
Advisory: Take the long way around the square; the short way is thinking about you."""

FORECAST_27 = """--- signal 27 ---
FORECAST FOR THE AUTONOMOUS BOROUGH OF NEXT WEEK
Sky: a sky of neatly filed grievances, mostly grey.
Wind: gusts that rattle the shutters and apologise afterward.
Temperature: eighteen degrees if you stand out of the wind.
Advisory: Take the long way around the square; the short way is thinking about you."""

FORECAST_6 = """--- signal 6 ---
FORECAST FOR BRAMBLEWICK
Sky: a thin rain of brass tacks.
Wind: a nervous wind that starts every sentence twice.
Temperature: fifteen degrees, warmer in patches of good luck.
Advisory: The pigeons have issued a competing forecast. Ignore it; they are paid by
          the hour."""


def default_output() -> str:
    return f"{FORECAST_4}\n\n{FORECAST_19}\n\n{FORECAST_27}\n\n"


def decode_forecast(text: str, seed: int) -> tuple[str, str, str, str, str]:
    lines = text.split("\n")
    assert lines[0] == f"--- signal {seed} ---"
    assert lines[1].startswith("FORECAST FOR ")
    place = lines[1][len("FORECAST FOR ") :]
    assert lines[2].startswith("Sky: ") and lines[2].endswith(".")
    assert lines[3].startswith("Wind: ") and lines[3].endswith(".")
    assert lines[4].startswith("Temperature: ") and lines[4].endswith(".")
    assert lines[5].startswith("Advisory: ")
    advisory_lines = [lines[5][len("Advisory: ") :]]
    for extra in lines[6:]:
        assert extra.startswith("          ")
        assert len(extra) <= 86
        advisory_lines.append(extra[10:])
    sky = lines[2][len("Sky: ") : -1]
    wind = lines[3][len("Wind: ") : -1]
    temperature = lines[4][len("Temperature: ") : -1]
    advisory = " ".join(advisory_lines)
    return place, sky, wind, temperature, advisory


def test_golden_default_seeds_and_wrapping() -> None:
    assert wb.forecast(4) == FORECAST_4
    assert wb.forecast(19) == FORECAST_19
    assert wb.forecast(27) == FORECAST_27
    assert wb.forecast(6) == FORECAST_6
    assert "\n          the hour." in wb.forecast(6)


@pytest.mark.parametrize("seed", [-7, -1, 0, 1, 6, 42, 101, 9999, 10**9])
def test_forecast_is_deterministic_and_well_formed(seed: int) -> None:
    first = wb.forecast(seed)
    assert first == wb.forecast(seed)
    place, sky, wind, temperature, advisory = decode_forecast(first, seed)
    assert place in {p.upper() for p in wb.PLACES}
    assert place == place.upper()
    assert sky in wb.SKIES
    assert wind in wb.WINDS
    assert temperature in wb.TEMPERATURES
    assert advisory in wb.ADVISORIES
    wrapped = textwrap.fill(advisory, 76, subsequent_indent="          ")
    assert first.split("\n", 5)[5] == "Advisory: " + wrapped


def test_vocabulary_lengths_uniqueness_and_cleanliness() -> None:
    lists = [wb.PLACES, wb.SKIES, wb.WINDS, wb.TEMPERATURES, wb.ADVISORIES]
    assert [len(entries) for entries in lists] == [21, 21, 19, 18, 29]
    for entries in lists:
        assert len(set(entries)) == len(entries)
        for entry in entries:
            assert isinstance(entry, str)
            assert entry
            assert entry == entry.strip()
            assert "\n" not in entry
            assert "  " not in entry


def test_seed_sweep_reaches_every_vocabulary_item() -> None:
    seen = [set() for _ in range(5)]
    for seed in range(1200):
        fields = decode_forecast(wb.forecast(seed), seed)
        for index, value in enumerate(fields):
            seen[index].add(value)
    places = {p.upper() for p in wb.PLACES}
    assert seen[0] == places
    assert seen[1] == set(wb.SKIES)
    assert seen[2] == set(wb.WINDS)
    assert seen[3] == set(wb.TEMPERATURES)
    assert seen[4] == set(wb.ADVISORIES)


def test_seed_sweep_includes_wrapped_advisories() -> None:
    wrapped_seeds = []
    for seed in range(300):
        text = wb.forecast(seed)
        if "\n          " in text:
            wrapped_seeds.append(seed)
    assert wrapped_seeds
    for seed in wrapped_seeds[:10]:
        place, sky, wind, temperature, advisory = decode_forecast(wb.forecast(seed), seed)
        assert place and sky and wind and temperature and advisory
        assert (
            "Advisory: " + textwrap.fill(advisory, 76, subsequent_indent="          ")
            == wb.forecast(seed).split("\n", 5)[5]
        )


def test_main_defaults_and_custom_seeds(capsys: pytest.CaptureFixture[str]) -> None:
    assert wb.main([]) == 0
    captured = capsys.readouterr()
    assert captured.out == default_output()
    assert captured.err == ""
    assert wb.main(["1", "-2", "0"]) == 0
    captured = capsys.readouterr()
    expected = "\n\n".join(wb.forecast(seed) for seed in (1, -2, 0)) + "\n\n"
    assert captured.out == expected
    assert captured.err == ""


def test_main_rejects_non_integer_arguments(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(ValueError):
        wb.main(["not-an-int"])
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == ""


def test_cli_default_and_custom_seed() -> None:
    script = ROOT / "weather_bureau.py"
    default_run = subprocess.run(
        [sys.executable, str(script)], capture_output=True, text=True, check=False
    )
    assert default_run.returncode == 0
    assert default_run.stdout == default_output()
    assert default_run.stderr == ""
    custom_run = subprocess.run(
        [sys.executable, str(script), "6"], capture_output=True, text=True, check=False
    )
    assert custom_run.returncode == 0
    assert custom_run.stdout == FORECAST_6 + "\n\n"
    assert custom_run.stderr == ""


def test_cli_bad_seed_exits_nonzero() -> None:
    script = ROOT / "weather_bureau.py"
    bad_run = subprocess.run(
        [sys.executable, str(script), "nope"], capture_output=True, text=True, check=False
    )
    assert bad_run.returncode != 0
    assert "invalid literal for int" in bad_run.stderr
