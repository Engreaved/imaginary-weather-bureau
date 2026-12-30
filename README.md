# The Bureau of Imaginary Weather

The Bureau of Imaginary Weather is a deterministic, single-process meteorological simulation system for non-existent jurisdictions. It derives reproducible forecasts from a fixed lexical corpus and a seeded pseudorandom generator, operates without network access, external dependencies, configuration, or telemetry, and makes no representation of predictive accuracy. The Bureau disclaims liability for postponed errands, altered travel plans, dampened expectations, and the independent conduct of its avian contractors.

With the formalities concluded: it is a small Python toy that invents weather for towns that do not exist. The towns have never complained. Twenty-one places, twenty-one skies, nineteen winds, eighteen temperatures and twenty-nine advisories now circulate freely through the machinery — **4,373,838 combinations**, none of which has yet been observed in the wild. The pigeons, who are paid by the hour, continue to issue a competing forecast; the Bureau's official position is that this is not impartial meteorology.

## Run it

```sh
python3 weather_bureau.py            # signals 4, 19 and 27
python3 weather_bureau.py 1 2 3      # any integer seeds you like
```

Sample output:

```text
--- signal 4 ---
FORECAST FOR THE PARISH OF BORROWED UMBRELLAS
Sky: low clouds rearranging themselves into a queue.
Wind: a steady breeze from the margin of the page.
Temperature: thirteen degrees, exactly as promised, which is annoying.
Advisory: Carry a small biscuit for emergencies. The definition of emergency is yours.
```

## Examples

Attached in [`examples/`](examples/):

- [`examples/original-run.txt`](examples/original-run.txt) — the first three forecasts, before the vocabulary expanded; includes the Vellichor-on-Sea signal 4 quoted in the experience record.
- [`examples/current-defaults.txt`](examples/current-defaults.txt) — the current default output for signals 4, 19 and 27.
- [`examples/extra-signals.txt`](examples/extra-signals.txt) — signals 101, 202 and 303 for a wider sample.

## Files

- `weather_bureau.py` — the generator. Default seeds 4, 19 and 27 reproduce the current three forecasts.
- `forecasts.md` — the original run before expansion, the current default forecasts, and an extra signal.
- `examples/` — plain-text attached examples captured from the generator.

## Checks

```sh
uvx ruff check .
uvx ruff format --check .
uvx mypy --strict weather_bureau.py
uvx pylint weather_bureau.py --score=n
uvx --from pytest pytest -q
uvx --from mutmut mutmut run
```

The test suite has 17 tests; the mutation run kills 34/34 mutants (mutmut 3.10.0). `mutants/` and tool caches are gitignored.

## Notes

- Deterministic seeds are the point: a forecast is reproducible, unlike the weather.
- The Municipal Township of Almost Tuesday may appear more than once. The random picker is not a curation department.
- The pigeons are paid by the hour and their forecasts are, in the Bureau's view, not impartial.
- The Bureau is fiction. Vellichor-on-Sea is not on a map, and no errands were postponed in the making of this repository.
