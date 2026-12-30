# The Bureau of Imaginary Weather

A very small seeded generator that issues weather forecasts for towns that do not exist.

It was built as a one-turn recreational activity: six lists of places, skies, winds, temperatures and mock-serious advisories, plus Python's `random.Random(seed)`. No dependencies, no network, no API keys.

## Run it

```sh
python3 weather_bureau.py            # signals 4, 19 and 27
python3 weather_bureau.py 1 2 3      # any integer seeds you like
```

Sample output:

```text
--- signal 4 ---
FORECAST FOR VELLICHOR-ON-SEA
Sky: a thin rain of brass tacks.
Wind: a wind from the direction of an old argument.
Temperature: an even twelve degrees, like a held breath.
Advisory: Postpone all errands that require a straight face.
```

## Files

- `weather_bureau.py` — the generator. Default seeds reproduce the original three forecasts with the original wording.
- `forecasts.md` — the generator code as originally recorded, plus the three issued forecasts and the one that was kept.

## Notes

- Deterministic seeds are the point: a forecast is reproducible, unlike the weather.
- The Municipal Township of Almost Tuesday may appear more than once. The random picker is not a curation department.
- The pigeons are paid by the hour and their forecasts are, in the Bureau's view, not impartial.

The Bureau is fiction. Vellichor-on-Sea is not on a map, and no errands were postponed in the making of this repository.
