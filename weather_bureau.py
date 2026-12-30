#!/usr/bin/env python3
# @name: imaginary-weather-bureau
# @description: Generate seeded forecasts for fictional places: sky, wind, temperature and a mock-serious advisory. Default seeds reproduce the current three forecasts; pass integer seeds as argv for others. Deterministic seeds make outputs re-runnable; expanded vocabulary keeps combinations plentiful.
# @tags: recreation, generator, weather, whimsy, python, stdout
"""Deterministic generator of whimsical weather forecasts for fictional places."""

import random
import sys
import textwrap

PLACES = [
    "The Glass Borough of Nettle",
    "Vellichor-on-Sea",
    "The Peninsula of Small Regrets",
    "Upper Mothlight",
    "Port Oblivion",
    "The Municipal Township of Almost Tuesday",
    "Lower Meridian",
    "The Parish of Borrowed Umbrellas",
    "Harrowgate-under-Lint",
    "The Free Port of Slight Delay",
    "Nettlebed Junction",
    "The Village of One Long Afternoon",
    "Saint Expeditus of the Roundabout",
    "The Hanging Town of Folded Maps",
    "Cinderford-by-the-Tide",
    "The District of Unclaimed Sundays",
    "Little Indecision",
    "The Coastal Republic of Nearly",
    "Bramblewick",
    "Three Kettles",
    "The Autonomous Borough of Next Week",
]
SKIES = [
    "low cloud made of forgotten lullabies",
    "unseasonal sunlight, slightly overripe",
    "a thin rain of brass tacks",
    "fog with excellent posture",
    "a sky the color of unanswered letters",
    "high cirrus arranged like a rumour",
    "a ceiling of pewter drawn with a soft pencil",
    "intermittent drizzle with theatrical timing",
    "a sky in the middle of deciding something",
    "low clouds rearranging themselves into a queue",
    "afternoon light with the texture of old paper",
    "a scatter of rain like dropped pins",
    "high, pale overcast, professionally unbothered",
    "sunlight arriving slightly out of breath",
    "thin fog that smells faintly of libraries",
    "a sky of neatly filed grievances, mostly grey",
    "brief, emphatic sunshine followed by rumour",
    "twilight arriving early with its coat already buttoned",
    "clouds like poorly folded sheets",
    "a clear sky with one official exception",
    "the air rinsed clean after an argument of rain",
]
WINDS = [
    "a wind from the direction of an old argument",
    "almost no wind, just a suggestion of draught",
    "gusts carrying the scent of someone else’s toast",
    "a steady breeze from the margin of the page",
    "one warm updraught, rising from a hidden argument between starlings",
    "a small wind that keeps changing its mind",
    "a breeze with a folded note in its pocket",
    "wind from the harbour, smelling of rope and delayed departures",
    "gusts that rattle the shutters and apologise afterward",
    "a slow thermal rising out of someone’s afternoon tea",
    "a draught from a door left open in a previous chapter",
    "wind carrying the last sentence of a conversation two streets away",
    "almost-calm interrupted by one rude puff",
    "a round-the-houses breeze that has lost the address",
    "wind off the hills with grass in its teeth",
    "a nervous wind that starts every sentence twice",
    "the sort of wind that rearranges hat brims and opinions",
    "a cool current sliding under the day like a plate",
    "a wind with no destination, only errands",
]
ADVISORIES = [
    "Carry a spoon. You will not need it, but it will make you feel prepared.",
    "The pigeons have issued a competing forecast. Ignore it; they are paid by the hour.",
    "Best hour: the one immediately after the kettle sings.",
    "Postpone all errands that require a straight face.",
    "Wear a hat of moderate opinion. The atmosphere respects a balanced silhouette.",
    "If approached by a rumour, decline to subscribe.",
    "Take the long way around the square; the short way is thinking about you.",
    "Do not lend money to a clock.",
    "A second cup of tea is medically unnecessary and spiritually mandatory.",
    "If the sky asks for feedback, say “atmospheric.”",
    "Best avoid decisions larger than a loaf of bread before noon.",
    "Return all borrowed umbrellas before the weather notices.",
    "The correct answer to “what’s the forecast?” is “yes, probably.”",
    "Wear sensible shoes. The pavement is in a mood.",
    "Do not argue with a puddle; it has home advantage.",
    "Carry a small biscuit for emergencies. The definition of emergency is yours.",
    "If someone offers you a map, ask whether it knows where it is going.",
    "Keep one window open for rumours and one closed for draughts.",
    "Let the kettle make the first announcement of the day.",
    "Avoid machinery that insists it knows best.",
    "A hat is recommended; a dignified hat is optional.",
    "If you meet a coincidence, do not follow it home.",
    "The afternoon will improve, or at least become more interesting.",
    "Trust the locals about weather and nobody about the shortest route.",
    "Put a note in your pocket reminding you that nobody asked you to be sensible.",
    "Consider doing one thing badly for the pleasure of it.",
    "Carry a spare minute in case the day runs long.",
    "If it rains, take it personally only in a decorative way.",
    "Delay all serious thoughts until after the next meal.",
]
TEMPERATURES = [
    "a high of seventeen and a half sincere degrees",
    "four degrees, rising to a reluctant maybe",
    "twenty-one degrees by noon, then a vague shrug",
    "an even twelve degrees, like a held breath",
    "a low of eleven, with an unexplained humming",
    "nine degrees and refusing to discuss it",
    "twenty-three degrees with a hint of theatrical thunder",
    "a low of six and a high of perhaps",
    "fifteen degrees, warmer in patches of good luck",
    "eighteen degrees if you stand out of the wind",
    "twenty-six degrees and getting ideas",
    "ten degrees, with a wind-chill of mild foreboding",
    "thirteen degrees, exactly as promised, which is annoying",
    "a tropical twenty-eight in the sun and a temperate twelve in the shade",
    "five degrees above freezing and bravely pretending otherwise",
    "nineteen degrees, softening toward evening",
    "thirty-one degrees in the market square, twenty in the shade of the town hall",
    "sixteen degrees with the warmth of a recently vacated chair",
]


def forecast(seed: int) -> str:
    """Return one five-field forecast string for the given integer seed."""
    rng = random.Random(seed)
    place = rng.choice(PLACES)
    lines = [
        f"--- signal {seed} ---",
        f"FORECAST FOR {place.upper()}",
        f"Sky: {rng.choice(SKIES)}.",
        f"Wind: {rng.choice(WINDS)}.",
        f"Temperature: {rng.choice(TEMPERATURES)}.",
        "Advisory: " + textwrap.fill(rng.choice(ADVISORIES), 76, subsequent_indent="          "),
    ]
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    """Print forecasts for integer seeds in argv, or the default three; return 0."""
    seeds = [int(arg) for arg in argv] if argv else [4, 19, 27]
    for seed in seeds:
        print(forecast(seed))
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
