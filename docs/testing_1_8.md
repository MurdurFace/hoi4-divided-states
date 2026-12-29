# Testing 1.8, the long game

What the release does and why is in [design/long_game.md](design/long_game.md). Nothing in it has run in the game yet.

## Run 1: observer, 1936 to January 1955, about an hour and forty minutes

New 1936 game, not Ironman, monthly autosaves, `observe`, speed 5. Run 0.10f took 34 minutes to January 1945, an hour to January 1950 and
an hour and forty minutes to January 1955. Most of what is new comes after 1945, so a run that stops there tests little.
`python3 tools/score_run.py <run>` judges the old targets on January 1945 and these on the whole run:

| Target | Judged in |
| --- | --- |
| Two to six states claim the succession by 1948 | January 1948 |
| Median unspent political power under 400 (0.10f and 1.0c had far more) | January 1948 |
| One to four wars over a claim | January 1955 |
| No state holds a third of the lower 48 | January 1955 |
| One Union Compact at a time | throughout |
| No Divided States errors | throughout |

Look for in the log as well (`grep "long game" game.log`): men sent home, slumps and booms, foreign missions, recognitions, places
offered and taken, and a Continental Congress.

If the contest is too quiet, lower `rival_strength` in `data/long_game.toml`. If it eats the map, lower `enter_base`.

## Run 2: a player's look, from an autosave of run 1

Load an autosave from 1946 or later and take over a state that has grown (`tag GRG`, or whichever has).

1. Open the decisions. *The Question of the Union* should be there, with *Claim the Succession* open to a state that has gained three regions.
2. Claim it, then ask two states for recognition. Each should answer within a few days.
3. Read a requirement that is not met. It should be in plain words.
4. Look at *Public Programs* for the public works and, from 1946, the program for the year, and *Win Over a Region* on a region taken from somebody.
5. Take over a state on the shared tree (`tag KNS`) and find the branch from *What Is the State For?*. Its columns should not overlap.
