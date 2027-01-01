# The 1.0 test

One plan for everything 1.0 still has to prove in the game. The scripts below check what can be checked without it.
Written on 22 December 2026 for `dev/0.10.0`, where nothing merged since 0.9.0 has been run in the game: twenty new
state trees, the shared-tree standard, 29 installations and nine named machines.

## Before a run

```
python3 tools/generate.py       # rebuild the mod
python3 tools/check.py          # the data and the generated files agree
python3 tools/check_script.py   # the script uses the game's effects, triggers and values correctly
python3 tools/audit_trees.py    # what each state's AI gets from its tree, on paper
```

Then restart the game, so that it loads the rebuilt mod.

## Part 1: observer runs

Five runs to January 1945, all on the same version. A run that breaks something is fixed and does not count. The 0.10a
to 0.10g runs do not count: fixes came after each. 1.0.0 was released before the five were
run. Run 1.0a does not count either: AI states addressed the legislature 212 times, each at a lasting 4% of stability,
and nine governments fell by force. Run 1.0b met 16 of 18 targets, but 41 states
were left in 1945, and Washington's conventions were added to answer that. The five start with 1.0c.
Runs 1.0c and 1.0d count, and met every target. 1.0.1 was released on 22 December 2026 after those two; the other three
and the multiplayer game are still to come.

1. Start a new 1936 game, not Ironman (the recorder reads plain-text saves), with monthly autosaves.
2. Start the recorder, with a new name for each run: `python3 tools/observe.py 1.0c`
3. In the console: `observe`, then speed 5.
4. Score it at any time, during the run too: `python3 tools/score_run.py 1.0c`. With no name it scores every run
   together, which is what decides 1.0. A run left going past January 1945 is judged on that month.

What the scorer marks, and how many runs must meet it:

| Target | Runs | From |
| --- | --- | --- |
| No state annexed before July 1937 | most | standards section 3 |
| Each tier 4 and 5 state alive past 1938 | half, state by state | standards section 3 |
| No state holds a quarter of the lower 48 by 1940 | most | standards section 3 |
| No war between states before July 1937 | most | dynamics section 10 |
| About two to four wars a year from then to 1942 (4.5 at most) | most | dynamics section 10, as raised after 1.0d |
| One to eight changes of government by force; elections are not counted | most | dynamics section 10, as changed after 0.10c |
| A bloc breaks or loses a member | most | dynamics section 10 |
| A quarter of grade A and B disputes end in a compact or arbitration | most | dynamics section 10, as lowered after 1.0d |
| Washington survives 1936 | most | FED section 7 |
| Washington reaches 40 legitimacy | some | FED section 7 |
| Washington does not reunify the country | 19 in 20 | FED section 7 |
| At most two secession wars | most | movements.md |
| Every annexation has a line in the log | all | New Mexico in 0.9e |
| No state's AI falls far behind the others in its tree | all | tools/audit_trees.py |
| No Divided States errors in error.log | all | |
| At least two states enter a federation by 1945 | most | design/federation.md |
| Fifteen to thirty-two of the lower 48's nations left in 1945 | most | design/federation.md |
| No state holds a quarter of the lower 48 by 1945 | most | design/federation.md |

Washington reaching 80 legitimacy is not scored: dynamics section 10 records that the target was too strict.

### What to look at in the first run

The scorer cannot see these. The first run is the first time most of this is on screen.

- **The new trees.** Open each one once: titles that overlap, lines that cross, a branch that belongs to another state.
  Alabama, California, Illinois, Indiana, Kentucky, Massachusetts, Michigan, Minnesota, Missouri, Montana, New Jersey,
  New York, North Carolina, Oklahoma, Pennsylvania, Tennessee, Utah, Virginia, Washington, West Virginia, Wisconsin.
  All are stacked in the new layout: is any hard to read, or its lines hard to follow?
- **Leaders after an election or a coup.** A state with its own tree now gets one of its own people. A made-up name in
  office is a fault, except for a fascist Utah, which has no real candidate.
- **Texas** has named leaders, advisors and generals for the first time.
- **Growth.** In the 0.9e run states with their own tree had 3.2 factories from focuses by October 1943 and the others
  7.1. Their AI now leans towards industry. The strongest states should not fall behind Wyoming.

- **Federations** ([design/federation.md](../design/federation.md)). From 1940, the first league to become one nation: its new
  name and flag, the member's land and troops, and what its neighbours do next.

### A game played to win

An observer run cannot show whether the giants rule holds a player back. Play one strong state (New York or Texas) and
expand as fast as you can to about 1943: do the neighbours league together, arm and federate, and is it still fun?

## Part 2: a multiplayer game

Two players or more, two hours, to about 1938. Take states that touch, one with its own tree and one without.

- [ ] Everyone starts on the same checksum, and nobody loses sync. Note the date and the last event of any desync.
- [ ] No event decides for a player: each one offers a choice, and nobody's focus, government or faction changes on its own.
- [ ] A dispute between two players goes from pressing to a compact, and another to war, with both asked at each step.
- [ ] A player can refuse a bloc, leave one, and be asked before being bound to a war.
- [ ] A player who loses a war can still play, or has clearly been annexed.
- [ ] Someone leaves and rejoins.

## Part 3: screenshots for the Workshop page

Take these during the runs, with the interface at its normal scale: the map in January 1936 with every state's colours;
one large tree (California or New York); a historical event; the Disputes decisions; a bloc on the faction map; a war
between states about 1941; Washington's tree.

## Part 4: decisions

Settled on 22 December 2026 and recorded in [standards.md](../standards.md) section 13. Nothing is left to decide here.

## When it is done

1.0 is ready when the scorer passes over five runs to 1945, the multiplayer list is ticked, and
`python3 tools/release.py` says READY with the version raised. A target that fails is either fixed, or changed in its own document with the reason.

## What to look at in run 1.0c

New in 1.0.1. Each leaves a `DSA-LOG` line in game.log unless noted.

- **Regiments:** "regiment raised by". AI armies should not swell. Compare armies in 1941 with run 0.10g.
- **Volunteers and legislature:** "volunteers called by" should show a number of men above 2,000; "legislature addressed by"
  should be rare.
- **Conventions:** "admission to the Union offered / admitted / declined". Up to three offers at once. Washington should merge
  with more than the two of 1.0b, without holding a quarter of the lower 48, and "giant FED" should worry its neighbours.
- **Civil Rights:** "rights civil_rights granted / refused / suppressed in". Refusal should be the commonest answer, and
  suppression should not leave a state better off.
- **Conquest:** "proclamation of ... begun by", "proclaimed ... by conquest" and "delegates seated by". One or two in a run
  is plenty. If none appear, look first at whether any state holds enough regions.
- **Focus spirits (no log line):** the `political_power` column of states.csv, recorded since 1.0b, is what each state has
  unspent. There is no earlier run to compare it with. The growing spirits can add 15%.
- **The Philippines** and whether the landless United States still counts as existing (lines starting with those words).
