# Testing the rest of the world

**Status: planned 31 December 2026. Step 1 is read, except its item 4. No game has been run.** Games start only when the maintainer says so, in a session of their own.

## 1. The question

Does the mod work for a player who picks a country outside the United States and Canada's provinces? The base game's map has 89 such countries
at the start, Canada itself and Mexico included. Most tests so far were played as a state or a province, or watched. Outside them, only Brazil, France and
Mexico have test notes from a player's seat (`testing_1_4.md`), none of them to 1945.

We are looking for faults the mod causes. We are not rebalancing the base game or rewriting its focus trees.

| What we find | What we do |
| --- | --- |
| A crash, a script error, an empty or broken screen, a missing text | Fix |
| A focus or decision that can never be taken because `USA` is gone, with others behind it | Fix with a decision of our own that opens it (`design/world.md`, rule 3) |
| The same, at the end of a branch | List it. Fix only if a player would expect it to work |
| Our events or panels reaching a country they are not meant for, or too often | Fix |
| The fault is there without the mod too | Leave it. It is the base game's |
| The war goes differently because America is divided | Leave it. That is the mod |

**The control.** Nearly every step compares against the base game without the mod. Without that we would spend time on Paradox's own faults: the logs of
our eight 1.8 games name dozens of base game files.

## 2. Where faults are likely

**The mod replaces little.** 99 base game files: 76 state files, 8 country files, 4 unit files (Canada), 5 map files, two bookmarks, Japan's two AI
plans, Georgia's country file and the country selection screen. No base focus tree, decision or event file is replaced.

**So the risk is in what the base game expects to find.** `USA` holds no land in the mod, and 76 base regions have a new owner or new borders. Step 1 read
**192 focuses** of the base trees that name `USA` or one of those regions, or stand behind one that does. (This plan first said 144, which missed checks inside
scripted triggers.) 71 of them can never be taken. The rest accept another country, ask only that something is *not* so, or need a game to judge.

| Country | Can never be taken | Why |
| --- | --- | --- |
| Philippines | 18 | The colony tree. Partly repaired in 1.0.1 and 1.1 |
| China, in the shared trees | 8 or 9, by expansion, and 1 in the newest tree | Missions to America, Chennault, the Hump |
| Britain | 7, and 2 more while the provinces hold land | Tizard and the anglosphere; the Imperial Conference |
| Brazil, Argentina | 6 each | The wartime alliance |
| Iceland, Netherlands | 4 and 3 | American protection |
| ABDACOM | 3, two of them opened by our decision | American destroyers |
| Persia | 2 | The nuclear programme |
| Japan, France, Romania, Australia | 1 each | Ends of branches |

Decisions are the second place: Chile's, Germany's and Britain's, resource prospecting and the formable nations name our changed regions most. Events are the third.

**What the mod adds for everybody:** the peace conference rules and the spared countries, the truce rules, headlines, the common front and foreign guests, the openings and
decisions of nine countries, and Hawaii's league in the Pacific.

**Leads from saves we already have** (`idle.py`, four of the 1.8 games):

- In 1.8g, with historical AI off, Germany had no focus running in January 1941 or January 1945 (46 and 47 done), and the Soviet Union none in 1945 (48 done).
- In 1.8f the Soviet Union had none in January 1945 (68 done).
- Several Chinese warlords had none in January 1941 in all four games.
- 34 to 52 countries of 73 to 80 had none in January 1945. Most use the generic tree, which is about finished by then, so this is probably normal.

One day in a save can fall between two focuses, and the base game may do the same. Step 3 answers both.

## 3. The steps

### Step 1: read, no game needed

1. Turn the search above into a tool, `tools/audit_world.py`: every base focus, decision and event option that names `USA` or a changed region. For each: closed for good, open another way, or
   harmless. Also whether other focuses depend on it.
2. Read the closed ones by hand, worst first: how many focuses stand behind each.
3. Look for effects that do harm when `USA` is missing: ships, land or units given to or taken from it, and peace terms.
4. Compare the logs of the 1.8 games with step 3's control when it exists.

**Done when** every focus on the list has a verdict. Items 1 to 3 are done; see section 5.

### Step 2: all 89 countries on the first day

Hidden games, in batches. For each country: the political screen, the decisions and the focus tree as pictures, then a week of play. Checked for: missing flags, portraits and
texts; our panels where they do not belong; the wrong tree; errors that name the country; and a closed focus at the root of a tree.

**Done when** all 89 have been looked at and the error log has nothing the control lacks.

### Step 3: the world on its own, against the control

- Two games of the **base game without the mod** to January 1945, historical AI on and off.
- Two of 1.8 with the same settings, which also log every country's focus and political power monthly.

Compared: focuses done and months without one, when the wars start, who falls and when, factions, unspent political power, and kinds of errors. Then the same two questions for
the leads in section 2.

**Done when** every country that stalls in ours and not in the control has a cause.

### Step 4: force what the AI seldom does

A probe, as for our own panels (`tools/press_buttons.py`):

1. Complete each focus from step 1's list, and each focus of the trees with the most of them, and read the log. The same in the control.
2. Run each decision and event option on the list once.
3. Set up the countries that appear later: Free France, Vichy, independent India, Indonesia, Congo and Iceland, and both halves of a civil war in Spain and in China.

**Done when** no error is ours, and every closed focus with others behind it has been opened or written off.

### Step 5: foreign powers in America

Staged from saves, each once with a player in the seat:

| Scene | Seat | What to see |
| --- | --- | --- |
| Invade a state and win | Germany | The common front rises against the player, the peace table, the spared states, conquered land's rules |
| War with a league | Japan | California and Hawaii; who joins; a peace with part of a league |
| Make a subject of a state, then release it | Soviet Union | Its panels and tree still work; it can leave |
| Send guests | Soviet Union | The foreign side of *Ask Our Allies for Divisions* |
| Invite a state to the faction | Britain | The state's own league steps aside; war calls work |
| Trade and contracts | Britain, France | Offers, prices, replies, a buyer that is annexed |
| A border war | Mexico | London's answer, and an ending |
| Take back or lose a province | Canada | Confederation from Ottawa's side |
| Meet a restored Union | Any major | Whether the base game's own content for `USA` is missed |

### Step 6: by hand

Five short sessions, only for what a log cannot judge: is it clear, and is there too much news from America?

| Seat | Until | Look at |
| --- | --- | --- |
| Germany | 1939 | How many pop-ups about America, the 1937 question, Poland |
| Britain | 1939 | Contracts, Canada, Hawaii and New Zealand |
| Japan | 1941 | The Southern Plan, and the base tree around it |
| Philippines | 1938 | Whether the tree has anything to do |
| A small country far away, such as Sweden or Persia | 1938 | Whether the mod stays out of the way |

## 4. Order, time and release

| Step | Machine time, estimated | Needs a person |
| --- | --- | --- |
| 1 | None | No |
| 2 | 1 to 2 hours | No |
| 3 | 2 to 3 hours | No |
| 4 | 2 to 3 hours | No |
| 5 | About 3 hours | No |
| 6 | | About 20 minutes a seat |

**For 1.8:** steps 1 to 3, and the first two scenes of step 5, because the common front and the spared states are new in 1.8 and concern foreign powers directly. Crashes and errors found
there are fixed first. **After 1.8:** the rest, with the closed focuses repaired country by country in 1.8.x.

**How it runs.** In a fork of the main session, with a worktree and branch from `dev/1.8`. Only one hidden game at a time on the machine, and none while the maintainer plays, so
the four saves for `testing_1_8.md` come first. A game needs about 9 GB free. Each step ends with a short report, and results go in section 5. Fixes are merged into
`dev/1.8` only on the maintainer's word.

## 5. Results

### Step 1, 31 December 2026

Every focus has a verdict, in [world_audit.md](../research/foreign/world_audit.md), with the decisions, the events and a proposed fix for each fault. The list can be made
again with `python tools/audit_world.py`. Worst first:

1. **China** loses its American missions, and most of its navy branch unless Japan helps.
2. **Britain** loses Tizard and MAUD, and with them its nuclear research focus. Its Imperial Conference is closed while the Canadian provinces hold land.
3. **The Philippines** lose 18 focuses. The Garrison Question replaces part of them.
4. **Indonesia** can ask America to mediate its war of independence, and nobody answers. The AI's historical plan heads for it.
5. **Brazil, Argentina and Iceland** lose their American alliances.
6. **The Soviet-Japanese pact** declares war on a country without land. Step 4 must show whether such a war can end.

Decisions and events are mostly harmless. Item 4, comparing logs, waits for step 3's control games.

### The war against the landless `USA`, 1 January 2027

A staged game of 1.8 from 1 March 1936 to April 1937 ran the pact's own effects for the Soviet Union and Japan, and a German war goal on `USA` a month later.

- **The war never starts.** `declare_war_on`, `add_to_war` and a used war goal all do nothing, and write no error. None of the three was at war with `USA` in any month.
- **So nothing is blocked.** There is no war to end, no enemy left over, no peace conference, and world tension stayed below 10%.
- The war goal itself is given (`has_wargoal_against = USA` is true), but it can never be used. The focus that gives it is paid for with nothing in return.
- `USA` can hold an opinion above 24. Two large increases were enough, so opinion conditions can be met by script.

Fault 6 of step 1 is therefore not a danger, only a promise that is not kept. Proposed fix: leave the pact; give the focuses that grant a war goal on `USA` a goal on the nearest
league instead, or a line that says there is no America left to fight.

### Step 2, 1 January 2027

All 89 countries were opened late in January 1936 with 1.8 and again without the mod: political screen, first page of the decisions, focus tree. Then the game ran on for about a week.

- **Errors:** nothing new with the mod, apart from three known harmless lines at the start. None came from opening a country.
- **Screens:** no empty panel and no missing text. Flags, leaders and focus trees are the same as in the control for all 89.
- **Differences, all expected:** spirits in the Philippines, Germany, China, Japan, Argentina, Britain and Canada; the naval treaties lack America and offer
  an invitation to California. Japan had already left them in this game and not in the control; the full games will show whether that is chance.
- **To look at by hand:** the Philippines start with 18 political power owed once the computer has answered our first event, against 8 in hand without the mod.
- Not covered: decisions further down the list, tooltips, and what a player sees in our own event windows.

### Step 3, 1 January 2027

Four full games to February 1945, recorded monthly: historical AI on and off, with 1.8 and without the mod. None crashed or stuck.

| | No mod, historical | 1.8, historical | No mod, free | 1.8, free |
| --- | --- | --- | --- | --- |
| Base countries without a focus, January 1941 | 5 of 82 | 5 of 82 | 4 of 80 | 4 of 74 |
| The same, January 1945 | 44 of 77 | 45 of 83 | 46 of 79 | 28 of 50 |
| Share of months without a focus | 15.3% | 15.2% | 14.8% | 12.5% |
| Focuses done, on average | 44.6 | 44.6 | 44.6 | 41.2 |

- **The leads in section 2 are the base game's own.** The same Chinese warlords (Guangxi, Shanxi, Yunnan, Xibei San Ma) and Yugoslavia stand idle by 1941 without the mod,
  and most small countries by 1944. Germany never ran out of focuses. The Soviet Union did once, at 52, in a game without the mod.
- With historical AI on, **no country stands idle longer than in the control**. With it off, Ethiopia, Romania and Yunnan do, each after losing wars or taking another branch.
- In the free 1.8 game Germany held 227 states in 1945, with France, Italy and the Soviet Union gone. One game proves nothing; more free games are needed to tell.
- New kinds of error are the base game's: `news.289` has no answer for a country at war joining an alliance at peace (448 lines in one game).
- Found on the way: *The United Kingdom* never took `tizard_mission_focus` or `maud_focus` in 1.8, as step 1 said.

### Step 3 again: more free games, 1 January 2027

With nine more full games to February 1945 (historical AI off) that makes six with 1.8 (`wm0`, `wm2` to `wm6`) and five without the mod (`wb0`, `wb2` to `wb5`). None crashed or stuck.

| | No mod (5 games) | 1.8 (6 games) |
| --- | --- | --- |
| States Germany owns, January 1945 | 24, 46, 35, 4, 5 | 227, 120, 38, 120, 62, 164 |
| States Britain owns, January 1945 | 82, 90, 110, 29, 88 | 248, 246, 38, 105, 94, 25 |
| Base countries left, February 1945 | 79, 78, 74, 79, 72 | 49, 50, 70, 65, 72, 68 |
| Share of months without a focus | 15.5%, 20.1%, 16.6%, 15.0%, 15.2% | 13.7%, 14.8%, 16.8%, 16.5%, 18.2%, 16.1% |

- **Germany passes 100 states in four of six games with 1.8 and in none of five without it**, and more base countries disappear. Unlikely to be chance alone (about 1 in 20), but still few games.
- What the saves of 1941, 1943 and 1945 show: in two of the four (`wm0`, `wm2`) Britain is non-aligned and Germany's ally from the start of the big war, and in a third (`wm4`) fascist Britain joins by 1943.
  In the fourth (`wm6`) Germany wins against Britain and the Soviet Union. Without the mod Britain sided with Germany in one of five (`wb3`), and there the United States fought Germany from 1939.
  The United States also fought Germany in `wb2`. The separate American countries at war with Germany cost it few men in the games looked at.
- So a missing United States is the likeliest reason, with Britain's own free choices on top. This is a reading of the saves, **not proven**. Under section 2's rule a war that goes differently is left alone.
- No country is left without a focus clearly more often than without the mod.
- **A fault of ours: John B. McNair never becomes Premier of New Brunswick.** *An Orderly Succession* (`dsa_nbr_an_orderly_succession`), *What Was Lost* (`dsa_nbr_what_was_lost`) and the event `dsa_nbr.8` give him a leader
  role only if he is not yet in the country, but the country's history file recruits him without one. The role is never given and the promotion fails; the error log says so on 15 March 1940 in all four of the first games,
  and the saves of 1941 show him without a role. Of 363 promotions of this kind in the mod's script, only his three have the fault. Fixed, see below.
- Some of our costs in consumer goods money (`add_cic = -50` to `-150`, in British Columbia, Prince Edward Island and the title decisions) are taken from countries that do not have it.
  The game sets the balance to zero and logs a line, so the choice comes cheaper than it says. Proposed fix, if any: ask for the money first. Small.

With historical AI on there are now three games of each kind, and they end alike. Germany owns 13, 35 and 35 states with 1.8 (`wm1`, `wm7`, `wm8`) and 45, 35 and 16 without (`wb1`, `wb7`, `wb8`);
80 to 83 base countries are left against 77 to 82; months without a focus are 15.3% to 15.8% against 15.6% to 16.2%. So Germany's growth shows only with historical AI off.

### The three small fixes, 1 January 2027

Committed to `dev/1.8` as 58dfd288 at the user's word, after the full game `wm8`. Generating, `check.py` and `check_script.py` pass. Tried in short games from January 1936:

- **New Brunswick:** both focuses and the event now make McNair Premier.
- **War goals on the vanished USA:** checked once a week. The goal moves to the country that holds New York, or California for countries of the Pacific, unless it is a friend, a subject or already an enemy.
  Germany and Spain got New York; Chile, Japan and the Soviet Union got California. An AI Japan declared war on California within a week. The player gets one event, *Return to Sender* (`dsa_europe.39`), and its text and tooltip read well.
- **The Philippines:** paying the Scouts costs 5 political power instead of 50, saving the harvest nothing instead of 25. The Philippines had 3.9 in hand on 12 January and 11.7 on 9 February.

The full historical game with the fixes (`wm8`) reached February 1945 without a crash and with no new kind of error from our files. Six engine assertions were new for 1.8, but all are in logs of older versions of the mod.
California (6 states) and New York (4) both stood at the end. No overseas power attacked California. Germany declared war on New York on 14 February 1940.
That was not a moved war goal: Germany attacked Denmark the hour before, and the war drew in New York, Ohio and others; the same happens in `wm1` and `wm7` with other states. Germany took its first focus with a goal on `USA`
only in 1944, and the two states it could have been moved to were at war with it already or never attacked. So no full game has yet shown a war from a moved goal; the short test did (Japan against California).

Two more full games with the fixes and historical AI off (`wm9`, `wm10`) reached February 1945 without a crash, and no new kind of error names our files.

- **California is now fought over from abroad.** In `wm10` Mexico, a member of the Axis, attacked it on 24 January 1944, and Japan, Italy and Germany followed within three days. California lost about 85,000 to Germany,
  80,000 to Mexico and 27,000 to Japan, and in February 1945 Germany held one of its ten states and Mexico another. In `wm9` Japan and Germany were at war with it from August 1941 and never held a state.
- New York kept its four states in both. In `wm10` it was at war with the Axis from June 1942 and again from June 1944.
- **None of these wars could be traced to a moved goal.** They came through alliances, the common front and Mexico's own attack. The log does not record a moved goal, so this rests on the order of the declarations.
- Germany owned 269 states at the end of `wm10` and none at the end of `wm9`, where it was beaten. With the mod it is now over 100 in 5 of 8 free games, against 0 of 5 without (about 1 in 23 by chance). Cause still not proven.
- **Eight free games of each kind now** (`wb6`, `wb9` and `wb10` added without the mod, no crash). Germany's states in February 1945, smallest first: 0, 38, 62, 120, 120, 164, 227, 269 with 1.8
  and 4, 5, 20, 24, 34, 35, 46, 147 without. Over 100 in 5 of 8 against 1 of 8 (about 1 in 17 by chance). Without the mod Germany can grow as large too: `wb6` had 215 in 1942. So it is a lean towards a larger Germany, not proof.
- **Japan and the naval treaties: settled, not ours.** Japan had left them by January 1941 in all 22 full games, 11 with the mod and 11 without. The difference in the first sweep was only one of timing.
- The common front put California at war with Washington and New York in June 1941 (`wm10`): Sweden, in Washington's alliance, held Mexican ground, so Washington was the host. This follows the rule in
  `docs/design/common_front.md`, sections 3 and 9, and the front was won in November. Changed since: Mexico had Italian guests of its own, and such a country raises no alarm now.

The pact's own declaration of war on `USA` still does nothing. The focuses that lead nowhere wait for a later release, on the user's word.

### Step 4, part one: the 192 listed focuses, 1 January 2027

Each was completed by script in its own country, with 1.8 and without the mod. Two give an error only with 1.8, and both are already closed in play:

- *Submarine Supplies* (Philippines): `create_ship` has no creator, as `USA` does not exist, so the four boats are not built.
- *Potenji River Conference* (Brazil): `USA` has no faction leader to invite Brazil.

Neither needs a fix by itself. Both must be changed if their branches are opened again. This answers question 6 of the audit: the rest of the Philippine tree pays without errors.

### Step 4, part two: decisions and events, 1 January 2027

416 effects were run, each open decision and each open event option that names `USA` or a changed region. 75 more are closed in play and were left out, and 49 had no clear owner.

- Three errors came only with 1.8, and none needs a fix: Australia adds the landless `USA` to its faction, which does nothing; a German governor in Mexico lacks his role, a
  random choice of the base game; and a pact that already existed.
- An Australian focus invites `USA` to its faction by letter (`AST_diplomatic_events.10`). The letter is never answered. Same kind as the other hollow questions of step 1.

### Step 4, part three: every focus, 1 January 2027

The 10,332 base focuses that belong to a country alive in 1936 were completed by script, 60 a day, with 1.8 and without the mod, except about a dozen
with a hyphen in the name, mostly Ethiopian, which the probe cut short. They were run later, see the end of this part. Both games ran on to 1937 without a crash.

- Forcing everything at once causes civil wars and annexations at random, so the two logs differ by 248 kinds of line. All were
  listed, and each that stands next to America or our countries in the script was looked up.
- **Nothing new of ours.** The same two focuses as in part one, and ABDACOM's American destroyers, which our *Old American Destroyers* already replaces.
- *Declare Military Emergency* (Philippines) sets a portrait for `USA_douglas_macarthur`, who is not there. The focus can only be reached by the base game's own flag.

The focuses with a hyphen in their ids (16, mostly Ethiopia's), which the first run missed, were forced as well, with and without the mod (`wf5`, `wf6`): no error in either.

### Step 5, the first two scenes, 1 January 2027

**Germany in the seat, against a state.**

- In January 1941 Germany attacked Alabama and was given land. The common front rose: it went from 54 enemies to 69 in a month; some states sent arms, some stayed out, and some
  were asked again two weeks later. The news and the alarm came once.
- In a fresh 1936 game the front was only the neighbours: North Carolina, Maryland and Washington joined Virginia. Washington and North Carolina fell, and the peace table opened
  for each in turn. Washington's ended in a white peace and the scene was stopped at North Carolina's, because land given by script brings no score: **taking land at the table is not tested.**
- Annexed by script, Virginia stays German for months: four states with resistance, the headline goes out, and no error.

**Japan in the seat, against a league.**

- In January 1941 Japan attacked Hawaii, a member of the Union Compact. Its enemies rose from 41 to 55 within
  ten days, so the league came in with it.
- A peace with Hawaii alone holds: it left the war and was still out two weeks later, while the others fought on.
- No error of ours. One line, `Unknown promotion "GetLeader"`, came from a text of the base game; ours never use it. Cause not found.
