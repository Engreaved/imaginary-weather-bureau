#!/usr/bin/env python3
# @name: imaginary-weather-bureau
# @description: Generate seeded forecasts for fictional places: sky, wind, temperature and a mock-serious advisory. Default seeds 4, 19, 27 reproduce the Vellichor-on-Sea / Almost Tuesday forecasts; pass integer seeds as argv to get others. Deterministic seeds are what make the same forecasts re-runnable.
# @tags: recreation, generator, weather, whimsy, python, stdout

import random
import sys
import textwrap

PLACES = [
    'The Glass Borough of Nettle', 'Vellichor-on-Sea', 'The Peninsula of Small Regrets',
    'Upper Mothlight', 'Port Oblivion', 'The Municipal Township of Almost Tuesday',
]
SKIES = [
    'low cloud made of forgotten lullabies', 'unseasonal sunlight, slightly overripe',
    'a thin rain of brass tacks', 'fog with excellent posture',
    'a sky the color of unanswered letters', 'high cirrus arranged like a rumour',
]
WINDS = [
    'a wind from the direction of an old argument',
    'almost no wind, just a suggestion of draught',
    'gusts carrying the scent of someone else’s toast',
    'a steady breeze from the margin of the page',
    'one warm updraught, rising from a hidden argument between starlings',
]
ADVISORIES = [
    'Carry a spoon. You will not need it, but it will make you feel prepared.',
    'The pigeons have issued a competing forecast. Ignore it; they are paid by the hour.',
    'Best hour: the one immediately after the kettle sings.',
    'Postpone all errands that require a straight face.',
    'Wear a hat of moderate opinion. The atmosphere respects a balanced silhouette.',
    'If approached by a rumour, decline to subscribe.',
]
TEMPERATURES = [
    'a high of seventeen and a half sincere degrees',
    'four degrees, rising to a reluctant maybe',
    'twenty-one degrees by noon, then a vague shrug',
    'an even twelve degrees, like a held breath',
    'a low of eleven, with an unexplained humming',
]


def forecast(seed: int) -> str:
    rng = random.Random(seed)
    place = rng.choice(PLACES)
    lines = [
        f'--- signal {seed} ---',
        f'FORECAST FOR {place.upper()}',
        f'Sky: {rng.choice(SKIES)}.',
        f'Wind: {rng.choice(WINDS)}.',
        f'Temperature: {rng.choice(TEMPERATURES)}.',
        'Advisory: ' + textwrap.fill(rng.choice(ADVISORIES), 76, subsequent_indent='          '),
    ]
    return '\n'.join(lines)


def main(argv: list[str]) -> int:
    seeds = [int(arg) for arg in argv] if argv else [4, 19, 27]
    for seed in seeds:
        print(forecast(seed))
        print()
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
