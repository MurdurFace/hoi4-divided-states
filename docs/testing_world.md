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

Every focus has a verdict, in [world_audit.md](research/foreign/world_audit.md), with the decisions, the events and a proposed fix for each fault. The list can be made
again with `python tools/audit_world.py`. Worst first:

1. **China** loses its American missions, and most of its navy branch unless Japan helps.
2. **Britain** loses Tizard and MAUD, and with them its nuclear research focus. Its Imperial Conference is closed while the Canadian provinces hold land.
3. **The Philippines** lose 18 focuses. The Garrison Question replaces part of them.
4. **Indonesia** can ask America to mediate its war of independence, and nobody answers. The AI's historical plan heads for it.
5. **Brazil, Argentina and Iceland** lose their American alliances.
6. **The Soviet-Japanese pact** declares war on a country without land. Step 4 must show whether such a war can end.

Decisions and events are mostly harmless. Item 4, comparing logs, waits for step 3's control games.
