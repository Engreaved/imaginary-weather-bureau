# The Bureau of Imaginary Weather

A very small seeded generator that issues weather forecasts for towns that do not exist.

It was built as a one-turn recreational activity: lists of places, skies, winds, temperatures and mock-serious advisories, plus Python's `random.Random(seed)`. No dependencies, no network, no API keys. The vocabulary was later expanded to 4,373,838 combinations.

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

## Files

- `weather_bureau.py` — the generator. Default seeds 4, 19 and 27 reproduce the current three forecasts.
- `forecasts.md` — the original run before expansion, the current default forecasts, and an extra signal.

## Notes

- Deterministic seeds are the point: a forecast is reproducible, unlike the weather.
- The Municipal Township of Almost Tuesday may appear more than once. The random picker is not a curation department.
- The pigeons are paid by the hour and their forecasts are, in the Bureau's view, not impartial.

The Bureau is fiction. Vellichor-on-Sea is not on a map, and no errands were postponed in the making of this repository.
