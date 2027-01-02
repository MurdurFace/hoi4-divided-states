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

- [x] Open the decisions. *The Question of the Union* is there, and every requirement that is not met reads in plain words.
- [x] Ask Alabama and Tennessee for recognition. Both answer within a few days.
- [x] After a refusal, the decision to ask that state again is gone. It stays away for three years.
- [x] In *Public Programs*, start one of the five that begin with *This Year*. The other four are greyed out for a year. The public works, such as
  *Raise the Great Terminal*, have no such limit, and Georgia is already building its laboratories.

### Scene 2. Georgia, January 1946: a landing

Japan is ashore at Savannah.

- [x] *Foreign Army on Our Ground* appears within a week. Call on the neighbors.
- [x] Within two weeks some of them join, send rifles or stay out, and there is peace with those that join.
- [ ] If a member has the larger army, it may ask for the command. Answer it.
- [x] Retake Savannah. About two weeks later *Invader Is Gone* appears, with the choice to go home or fight on.

Played on 1 January 2027: Tennessee joined and led, Alabama and Washington sent arms, and the front was won on 19 February. It ended before a member could ask for the command.

### Scene 3. Georgia, January 1946: guests

Georgia has joined the Soviet Union's alliance.

- [x] Take *Ask Our Allies for Divisions*. Moscow answers in two days, with a message either way. It may refuse, and then we cannot ask again for a year: load
  the save again and ask on another day. If it agrees, the divisions land after thirty days.
- [x] A neighbor may demand that they leave. Refuse once, and look at the answer.
- [x] Take *Send the Foreign Troops Home*. The Soviet divisions leave Georgia.

Played on 1 January 2027. Moscow refused twice and then agreed, and ten divisions landed on 15 February. No neighbor made a demand. Found and changed since:

- No message came when the ally agreed. Now *Divisions Are on Their Way* comes a day later.
- The landing event listed the divisions taken from the Soviet army. The list is hidden now.
- A general's headquarters was taken as one of the ten. Headquarters are left out now, in the common front too.
- Sending the troops home also took Georgia out of the Soviet alliance and its war, because a common front against Britain was on in California and Georgia was at war with some of
  its members. Now that only happens when the front is against our own alliance.
- In a country at peace the divisions left again within days, before any neighbor heard of them. Now an AI keeps a twentieth of its army with a host at peace.

Played again in a hidden game with these changes, Georgia at peace and the voyage cut to five days: the message came, the landing showed no list, both Soviet headquarters were
kept, six of the ten divisions stayed for the seven weeks, Alabama made its demand and was refused. Sent home during a front against Britain, the troops left and Georgia stayed in
the alliance and its wars. Sent home during a front against the Soviet Union, they left and Georgia was out of both. The two fronts were set by script.

### Scene 4. State of Washington, January 1948: the Congress

The State of Washington holds a claim, and the democratic states back it.

- [x] *Call the Continental Congress* can be taken, and the numbers in its description make sense.
- [x] After it is called, the states that back us answer one by one, and the rival claimants acknowledge us or stand apart.
- [x] A state that accepts becomes part of our country, with its regions and its army.

Played on 1 January 2027: of twelve states asked, Hawaii, Delaware, Oklahoma, Oregon and South Dakota entered and seven declined. Georgia and Minnesota gave up their claims, and
Ohio and the government in Washington stood apart. All 22 regions of the five and all 87 of their divisions came over.

## Before the release, 1 January 2027

Hidden games with the final 1.8 files.

- **Other mods.** Three new games to May 1936: 1.8 alone, with the three mods of level 1, and with all nine on the list plus Player-Led Peace Conferences. No crash, and no
  error names a file of ours. The other mods bring 4 and 82 error lines of their own.
- **A player at the peace table.** Nevada, played by a person, and California beat Utah in a staged war. Each region cost one point, Nevada demanded all four, California
  asked for nothing, and the treaty gave Nevada all of Utah.
- **Guests on both sides** of a war raise no common front any more ([design/common_front.md](../design/common_front.md)). The staged game loaded a save made with a 1.7 test build.
