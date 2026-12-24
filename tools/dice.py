"""Let every roll of ours follow the game's own seed.

The game keeps a seed for each country and state for random effects, and those are the same in every new game. In the hands-off runs 1.4b, 1.4d
and two starts of 1.4e the states drew the same agendas, even when the game's own seed was changed first. Whether a player's games repeat like
that was not shown; two of them rolled different wary provinces. A random_list can ask for `seed = random`, which follows the game's own seed.
The single roll, random = { chance = N }, has no such option, so it is written as a random_list of two.
"""
from __future__ import annotations

import re

LIST = re.compile(r"\brandom_list = \{(?!\s*(?:log = yes\s*)?seed\b)")
ROLL = re.compile(r"\brandom = \{\s*chance = (\d+)\b")


def closing(text: str, start: int) -> int:
    """The position of the brace that closes the one before start."""
    depth, quoted = 1, False
    for i in range(start, len(text)):
        c = text[i]
        if c == '"':
            quoted = not quoted
        elif not quoted and c in "{}":
            depth += 1 if c == "{" else -1
            if not depth:
                return i
    raise SystemExit(f"a roll is never closed: {text[start - 40:start + 40]!r}")


def shake(text: str) -> str:
    out, at = [], 0
    while m := ROLL.search(text, at):
        end, chance = closing(text, m.end()), int(m[1])
        if not 0 < chance < 100:
            raise SystemExit(f"a roll with a chance of {chance}")
        out += [text[at:m.start()], f"random_list = {{ seed = random {chance} = {{", shake(text[m.end():end]), f"}} {100 - chance} = {{ }} }}"]
        at = end + 1
    return LIST.sub("random_list = { seed = random", "".join(out) + text[at:])
