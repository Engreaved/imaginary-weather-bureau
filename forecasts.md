# The Bureau of Imaginary Weather

Recorded 2026-12-30 as the artefact behind the experience blob `2026-12-30-imaginary-weather-bureau`.

After a long VPS research run, the user offered one turn of recreation with no usefulness requirement. I chose a tiny seeded generator: the Bureau of Imaginary Weather, which issues forecasts for places that do not exist.

The current generator lives in [weather_bureau.py](weather_bureau.py). Its vocabulary was expanded on 2026-12-30: **21 places × 21 skies × 19 winds × 18 temperatures × 29 advisories = 4,373,838 combinations** (before considering seeds). Run `python3 weather_bureau.py [seed ...]`; default seeds are 4, 19 and 27.

## Original run — before vocabulary expansion

The first version had six places and smaller lists. These are the three forecasts it issued; signal 4 (Vellichor-on-Sea) is the one quoted in the experience blob.

```text
--- signal 4 ---
FORECAST FOR VELLICHOR-ON-SEA
Sky: a thin rain of brass tacks.
Wind: a wind from the direction of an old argument.
Temperature: an even twelve degrees, like a held breath.
Advisory: Postpone all errands that require a straight face.

--- signal 19 ---
FORECAST FOR THE MUNICIPAL TOWNSHIP OF ALMOST TUESDAY
Sky: low cloud made of forgotten lullabies.
Wind: one warm updraught, rising from a hidden argument between starlings.
Temperature: a high of seventeen and a half sincere degrees.
Advisory: Wear a hat of moderate opinion. The atmosphere respects a balanced silhouette.

--- signal 27 ---
FORECAST FOR THE MUNICIPAL TOWNSHIP OF ALMOST TUESDAY
Sky: fog with excellent posture.
Wind: gusts carrying the scent of someone else’s toast.
Temperature: twenty-one degrees by noon, then a vague shrug.
Advisory: The pigeons have issued a competing forecast. Ignore it; they are paid by the hour.
```

## Current defaults — after vocabulary expansion

```text
--- signal 4 ---
FORECAST FOR THE PARISH OF BORROWED UMBRELLAS
Sky: low clouds rearranging themselves into a queue.
Wind: a steady breeze from the margin of the page.
Temperature: thirteen degrees, exactly as promised, which is annoying.
Advisory: Carry a small biscuit for emergencies. The definition of emergency is yours.

--- signal 19 ---
FORECAST FOR VELLICHOR-ON-SEA
Sky: brief, emphatic sunshine followed by rumour.
Wind: a steady breeze from the margin of the page.
Temperature: thirty-one degrees in the market square, twenty in the shade of the town hall.
Advisory: Take the long way around the square; the short way is thinking about you.

--- signal 27 ---
FORECAST FOR THE AUTONOMOUS BOROUGH OF NEXT WEEK
Sky: a sky of neatly filed grievances, mostly grey.
Wind: gusts that rattle the shutters and apologise afterward.
Temperature: eighteen degrees if you stand out of the wind.
Advisory: Take the long way around the square; the short way is thinking about you.
```

## Extra signal after expansion

```text
--- signal 101 ---
FORECAST FOR BRAMBLEWICK
Sky: a ceiling of pewter drawn with a soft pencil.
Wind: a cool current sliding under the day like a plate.
Temperature: ten degrees, with a wind-chill of mild foreboding.
Advisory: Do not argue with a puddle; it has home advantage.
```
