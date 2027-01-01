# Testing 1.8, the long game

What the release does and why is in [design/long_game.md](../design/long_game.md). Seven observer games have run to February 1955. The four scenes below are the part
that needs a player.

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

## Run 2: four scenes for a player, about ten minutes each

Each scene starts from its own save, made from observer game 1.8j. Load it with Divided States 1.8 enabled, stay paused, and read first. Tick
what works, and take a screenshot of anything that reads oddly or does nothing.

### Scene 1. Georgia, January 1946: the claim

Georgia claimed the succession the day before.

- [ ] Open the decisions. *The Question of the Union* is there, and every requirement that is not met reads in plain words.
- [ ] Ask Alabama and Tennessee for recognition. Both answer within a few days.
- [ ] After a refusal, the decision to ask that state again is gone. It stays away for three years.
- [ ] In *Public Programs*, start a program for the year. No second one can be started beside it.

### Scene 2. Georgia, January 1946: a landing

Japan is ashore at Savannah.

- [ ] *Foreign Army on Our Ground* appears within a week. Call on the neighbors.
- [ ] Within two weeks some of them join, send rifles or stay out, and there is peace with those that join.
- [ ] If a member has the larger army, it may ask for the command. Answer it.
- [ ] Retake Savannah. About two weeks later *Invader Is Gone* appears, with the choice to go home or fight on.

### Scene 3. Georgia, January 1946: guests

Georgia has joined the Soviet Union's alliance.

- [ ] Take *Ask Our Allies for Divisions*. Moscow answers in a few days. If it agrees, the divisions land after thirty days.
- [ ] A neighbor may demand that they leave. Refuse once, and look at the answer.
- [ ] Take *Send the Foreign Troops Home*. The Soviet divisions leave Georgia.

### Scene 4. State of Washington, January 1948: the Congress

The State of Washington holds a claim, and the democratic states back it.

- [ ] *Call the Continental Congress* can be taken, and the numbers in its description make sense.
- [ ] After it is called, the states that back us answer one by one, and the rival claimants acknowledge us or stand apart.
- [ ] A state that accepts becomes part of our country, with its regions and its army.
