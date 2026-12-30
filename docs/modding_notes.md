# Notes for Hearts of Iron IV modders

What we learned about the game while making Divided States, written for people who make other mods. None of it depends on ours.
Everything was found on version 1.20 (December 2026) on Linux, and a patch can change any of it.

Each finding says how we know:

- **Tested:** we changed one thing and compared games, or tried it until it worked.
- **Seen:** it happened in our games or logs. The cause is our best reading.
- **Read:** it is in the game's own files. We have not tried to break it.

Corrections are welcome as issues. `my_mod` and `XXX` below stand for your own prefix and tag.

## The short list

1. Dice rolled at the start of a game fall the same way in every new game. Roll them in a daily or weekly pulse. ([1](#1-chance))
2. An AI weight set to 0 stays 0, whatever you add after it. ([2](#2-the-ai))
3. The AI may never take a decision that weighs far less than its others. ([2](#2-the-ai))
4. Equipment given to a country that has not researched it is dropped, and nothing is logged. ([3](#3-effects-that-fail-quietly))
5. A country cannot have two civil wars at once. ([4](#4-civil-wars-and-new-countries))
6. A new country without land is gone before your next line runs. ([4](#4-civil-wars-and-new-countries))
7. Without Steam running, the game has none of the DLCs you bought. ([6](#6-dlcs))

## 1. Chance

**Dice at the start are not dice.** Tested, in short games from one start with only the game's seed changed:

| Roll | Differs from game to game |
| --- | --- |
| A plain `random_list` from a daily, weekly or monthly pulse, or in an event that such a pulse fires | Yes |
| The same with `seed = random`, or `set_variable_to_random` | No: the result followed the country and the date |
| Anything rolled in an event scheduled from `on_startup`, however far ahead | No: the event keeps a random state that is the same in every new game |

This holds for players too. In our first releases the same six states changed hands, in the same order, in six test games out of
twelve, because every election day had been scheduled at the start.

What works is to let the scheduled event set only a flag, and to roll from the next pulse:

```
# common/on_actions
on_actions = {
	on_daily_XXX = {
		effect = {
			if = {
				limit = { has_country_flag = my_mod_election_day }
				clr_country_flag = my_mod_election_day
				random_list = {
					60 = { country_event = my_mod.1 }
					40 = { country_event = my_mod.2 }
				}
			}
		}
	}
}
```

The AI's own choice between the options of an event scheduled at the start does vary. Only the dice inside the script do not.

**Hands-off games start from the same seed.** Tested: two of our test games were the same game until 1938. If you compare
several, give each its own seed in the save ([section 7](#7-testing-without-playing)).

## 2. The AI

**Never clear a weight with 0 and add to it.** Tested. The game keeps the 0, so this never fires:

```
ai_will_do = {
	base = 5
	modifier = { factor = 0 is_historical_focus_on = no }
	modifier = { add = 10 is_historical_focus_on = no }      # still 0
}
```

Write the difference: `modifier = { add = 5 is_historical_focus_on = no }`. We lost a whole test game to this. No country took
any political path, and nothing was logged.

**A decision has to compete.** Seen, twice. A country whose other decisions weighed 5 to 50 almost never took ours at 1 to 3,
even with the political power to spare. At 10 to 25 it did. If the AI ignores a decision, look at the weights around it before its triggers.

Watch the other side too. At 25, one cheap decision with a small gain used up a country's political power and starved the
dear ones that mattered at 5. Give such a decision a floor: `modifier = { factor = 0 has_political_power < 125 }`.

**To keep an AI country out of an ally's war, refuse the calls, from every ally.** Tested, ten short games. This works, and can be
taken back with the opposite value:

```
add_ai_strategy = { type = diplo_action_acceptance id = ENG target = call_allies value = -1000 }
add_ai_strategy = { type = diplo_action_desire id = ENG target = join_allies value = -1000 }
```

Set it for each member of the faction. An ally that is called in calls its own allies at once, so refusing only the leader does
nothing. `dont_join_wars_with` did nothing at any value, and neither did the rule `can_decline_call_to_war`. The modifier
`ai_join_ally_desire_factor` works too, but against every war.

**The AI does not weigh the charge for breaking a truce.** Tested. With `TRUCE_BREAK_COST_PP` at 200 and at 10, the same countries
answered the same call at the same hour. The charge can put a country hundreds of points in debt. In `on_war_relation_added`
`has_truce_with` is still true, so a mod can find the breach there and give its own answer.

**`NOT` with several entries means none of them.** Read, and easy to get wrong in tools: `NOT = { tag = AAA tag = BBB }` is true for a
country that is neither. For "not both at once", write `NOT = { AND = { ... } }`.

**The setting for historical focuses can be read** with `is_historical_focus_on`, in triggers and in AI weights. You do not need a game rule of
your own for "historical or random AI".

## 3. Effects that fail quietly

**Give the technology before the equipment.** Tested. `add_equipment_to_stockpile` with something the country has not researched does
nothing and logs nothing. Put `set_technology` in front of it. Tanks are the usual trap, as the technology differs with and
without No Step Back.

**`add_tech_bonus` does nothing for doctrines.** Read, and corrected in our mod after an audit: the base game never uses it for them. Use
`add_doctrine_cost_reduction`.

**`create_unit` wants a state scope.** Tested. The documentation allows any scope, but from a country the game logs an invalid scope. Go through a state
and name the country as the owner:

```
capital_scope = {
	create_unit = {
		division = "name = \"Militia\" division_template = \"Militia\" start_experience_factor = 0.1 start_equipment_factor = 0.5"
		owner = PREV
	}
}
```

**Recruit characters in the history files.** Seen: recruiting advisors from `on_startup` logged an error for each, and none could be appointed.
In `history/countries` the same characters worked.

**A country at war cannot leave or join a faction.** Seen: a scripted merger left both sides outside every faction, as they were at war that
week. Check `has_war = no` first, and try again later if it fails.

**Files load in alphabetical order.** Tested, for equipment. A hull in `my_mod_boats.txt` could not find its archetype in `ship_hull_light.txt`, and lost
an inherited module slot. In `ship_hull_patrol_my_mod.txt` it worked. The log said "Malformed token" and named only our file.

**A new equipment type logs a reminder** that it is missing from `script_enums.txt`. Seen: the equipment loaded all the same. A mod can
only replace that file whole, so we leave the reminder alone.

**A country that joins a faction by script may leave within a week.** Tested. `add_to_faction` works, and then the AI, which never wanted the alliance, walks
out. Give each member an AI strategy that runs while it is in: `alliance` toward the leader at 200 and `befriend` at 100 kept every member in.

**A faction's leader can join another faction, and takes its members along.** Tested. The base game's templates have
`can_leader_join_other_factions = yes`, and a faction made with the old `create_faction` acts the same: its leader asks to join, its own faction
dissolves, and the members are invited too. Five of five forced leaders did so within a day. With `can_leader_join_other_factions = no` in a
template of your own, none of five did.

**Take a dominion out of its faction in steps.** Tested with New Zealand, a British dominion in the Allies: `set_autonomy` to free with
`end_wars = yes` and `end_civil_wars = no`, then `white_peace` with every enemy, then `leave_faction`, and `add_to_faction` for the new one some hours later.

**A white peace inside `on_capitulation_immediate` leaves the loser capitulated.** The game marks a country as capitulated
just after that hook has run. If the hook has already ended the war, the mark stays with no war to clear it: the country
owns its regions, the victor controls them, and nothing ever gives them back. Waiting an hour with the peace is no cure:
where nobody else fights on, the game's own peace conference runs in the same hour as the surrender and can annex the
whole country first. Make the peace in the hook, and fire a hidden event from it with `hours = 1` that gives every region
back with `set_state_controller_to`: the mark clears and the country is free the same day. Event targets saved in the hook
carry over to the event, but measure who controls what in the hook itself and keep it in a variable of the country (not a
temporary one).

**A shared focus with its own `allow_branch` shows even when the focus above it is hidden.** It is then drawn at its raw
position, over whatever is there. Exclude the country on every such focus below the hidden one.

**A country tag that is also a word breaks saves.** Tested in 1.20.2.1. An infiltration leaves an operation token on its target, and the save writes
the target's tag through a table of words that ignores case and keeps the first spelling. `MIN` came out as `min` (a word of the engine) and
`MAS` as `mas` (an idea of the base game's France). Loading that save blanks the target, the next save writes `={ token_army }`, and loading
that one loses every country after it and crashes the game within a day. Avoid three-letter tags that are words anywhere in the game. To look
for the damage, search a save for `^\s+=\{`. To repair it, delete those lines,
and any that begin with the lower-case tag: script cannot clear a blank target (`remove_operation_token` found nothing under any scope we tried). Our way round it is [spies.py](../tools/spies.py).

## 4. Civil wars and new countries

**The rebels take the name and party of their new ideology.** Seen: planters who rose under neutrality fought as our kingdom, led by its royalists.
`set_cosmetic_tag` and `set_party_name` work inside the `start_civil_war` block, next to `set_country_flag`.

**`change_tag_from` ends its scope.** Seen: in `NEW = { change_tag_from = OLD annex_country = { target = OLD } }` the annexation had no scope, and the
old country lived on beside the new one. Close the block after `change_tag_from` and open another.

**One civil war at a time.** Tested: `start_civil_war` is refused if the country is already in one. We only noticed that a second rising never
came because its ten divisions had gone to the first. For a third side, create a country and declare war.

**A dynamic country needs land at once.** Tested. Without a state and a reservation it was gone before the next line, which then had an invalid target.
This worked:

```
create_dynamic_country = {
	original_tag = MEX
	copy_tag = MEX
	reserve_dynamic_country = yes
	transfer_state = 479
	save_global_event_target_as = my_mod_rebels
}
event_target:my_mod_rebels = { ... }
```

**Give every new country a leader with a picture**, or the game logs an error for each one. Seen.

**Keep buildings on the map.** A line in `map/buildings.txt` whose position lies past the edge of the map crashes the game as it starts,
with nothing in the log. We met it when a new state in Alaska reached the northern edge.

**A wrong start can crash the game.** Seen on the first day: a fleet without ships, and a dockyard in a state whose only shore is a lake. The
coastal column in `map/definition.csv` tells you which provinces count.

**Two mods with the same map file.** The game takes one mod's `map/buildings.txt` whole. If it lacks the states another mod added, the game
crashes before the first day. Script cannot help: map files are read before any script runs, and script cannot see which mods are loaded.
A line in `descriptor.mod` can: `dependencies={ "Exact Name Of The Other Mod" }` makes yours load after it, whatever order the player
sets, and we saw no harm when the other mod was missing. With several mods loaded, being last in the list was not enough. Seen.

## 5. Text and pictures

**`GetNameDef` and `GetNameDefCap`** give a country's name with "the" where it belongs, and with a capital to open a sentence. `GetName`
does not. Read, and used in all our text.

**Effects in `immediate` are printed under the event.** Seen: whatever stands there outside `hidden_effect` is listed below the description, as if it
were an option's result.

**A requirement on an event target shows its raw name.** Seen: a decision's tooltip read "my_mod_target is set". Put such conditions in `visible`, not `available`.

**A mission is easy to miss.** Seen: a player at full speed did not notice a warning that ran for 120 days. If the player must act, open an event as well,
for `is_ai = no` only.

**Name your visible flags.** A requirement that shows `has_country_flag = my_mod_x` shows the bare id unless the localisation has a line
`my_mod_x: "..."`. The game puts "Not:" in front of a negated one, so write a statement that reads well both ways.

**Commanders without a portrait are half blank.** Seen: the game fills in a face on some screens and leaves others empty. Name a generic portrait yourself.

**Many base game icons carry a flag or an emblem.** Look at the picture and not at the name before you borrow one.

**A government needs some support to last.** Tested: `set_politics` to an ideology with 4% support was undone within a month, back to the party with the
most. With 29% it held for as long as we watched, two months. Give the new party `add_popularity` in the same effect.

**A custom decision cost needs three texts.** Seen: a decision with `custom_cost_text = my_cost` shows the bare key `my_cost_blocked` to anyone who cannot
pay. Write `my_cost`, `my_cost_blocked` and `my_cost_tooltip`, and keep the first two short: they sit on top of the decision's name.

**Text in one language only is missing in the others.** Tested: with the game in French, our English-only mod had countries with no name at all and a leader
called `dsa_nyk_herbert_lehman`. The game does not fall back to English. Copy your files for every language, with the folder, the file name's ending
and the first line changed (`l_french:`). [languages.py](../tools/languages.py) does it at each build.

**Base game text can be replaced** from `localisation/english/replace/`, one line at a time.

**Some files can only be replaced whole**, `.gui` files among them. We generate ours from the installed game, so that a patch is picked up, and stop
the build when the part we change no longer looks the same.

**A deep focus tree covers the continuous focuses.** Set `continuous_focus_position` below your last row. The grid is 96 by 130 pixels.

## 6. DLCs

**Every DLC's script ships with the base game.** Read. You can read all of it, and write for a DLC, without owning it. The purchase only switches it on.

**The game asks Steam.** Tested: with Steam closed it starts with only the built-in expansions. The one sign is "Could not find DLC" in
the log.

**Test combinations, not only all and none.** With twelve DLCs, 26 short games are enough: none, all, each alone, and all but each. Any three are
then seen in every combination of on and off. It takes us about five minutes, three games at a time. `disabled_dlcs` in
`dlc_load.json` does the switching.

**Run the same games without your mod too.** The base game logs errors of its own, and some depend on the DLC. You need the list to subtract.

## 7. Testing without playing

The game can play itself, and most of the above was found that way. A game from 1936 to 1945 takes us about half an hour.

```
./hoi4 -userdir="/somewhere/else/" -start_tag=XXX -debug_mode -start_speed=5 -mr_hands_off -nofilewatcher
```

- **`-userdir`** keeps settings, saves and logs away from your own. Put a `dlc_load.json` there with your mod in `enabled_mods`.
- **Copy the mod first**, so that you can go on working while the game runs.
- **Speed:** put a file in the copy's `common/defines` with
  `NDefines.NGame.GAME_SPEED_SECONDS = { 0.0, 0.0, 0.0, 0.0, 0.0 }`, then turn off vsync and use a small window.
- **It may sit paused.** We press space when the log has been silent for a while.
- **A hands-off game switches historical AI on**, whatever the settings file says. Let it write its first autosave, change `historical=1` to `0` in it, and start
  again with `-continuelastsave`. The seeds are in the first lines of the same file (`game_unique_seed`, `multiplayer_random_seed`,
  `multiplayer_random_count`): give each game its own.
- **Autosaves are plain text** unless you have changed the setting, so a script can read who holds what.
- **Three games at a time** need about 16 GB of memory between them.

**Log what you want to know.** `log = "MYMOD [GetDateText] [ROOT.GetTag] took the loan"` in an effect lands in `logs/game.log`. For numbers, an event
that fires itself again every 60 days can print variables: `[?my_variable|0]`. We score each long game against written targets, such as
"26 to 32 countries left in 1945", and only then decide what to change.

**Judge by several games.** One game says very little. When a result repeats to the day, suspect the script and not the AI.

**A clean error log is not proof.** The worst faults here logged nothing: the zero weights, the lost equipment, the
identical dice, the second civil war. Ask of every feature whether it ever happened.

## 8. Tools you can take

Everything in [tools/](../tools/) is under the MIT licence. It is written for this mod, so expect to adapt it.

| Tool | What it does |
| --- | --- |
| [check_script.py](../tools/check_script.py) | Walks the script with its scopes, and finds unknown triggers, flags nothing sets, spirits never given and gifts without their technology |
| [audit_trees.py](../tools/audit_trees.py) | Plays focus trees on paper by the AI's weights, and counts factories, research and idle days |
| [observe.py](../tools/observe.py), [score_run.py](../tools/score_run.py) | Record a hands-off game and score it against targets |
| [random_ai.py](../tools/random_ai.py) | "Historical or random AI" for political paths |
| [requirements.py](../tools/requirements.py) | Readable words for flags and numbers in tooltips |

For checking script while you write, there is also [CWTools](https://marketplace.visualstudio.com/items/tboby.cwtools-vscode), which is not ours.

## A panel inside a decision category

- `scripted_gui = <name>` in the category attaches a GUI with `context_type = decision_category`. It is drawn below the category's
  description and above its decisions. The base game does it for the Soviet paranoia meter and the United States Congress.
- An icon's `frame` has to be a variable of the country. A text box can hold live values and scripted localisation, so only the
  picture needs an effect (`on_daily_<TAG>`) to keep it up to date.
- `[?var|+=2]` shows a plus sign and two decimals; `[?var|2+]` only colors the number.
- A list whose length or order changes: a `gridboxType` in the window and a `dynamic_lists` entry over an array. `entry_container`
  takes scripted localisation, which can read the entry (`check_variable = { v = 3 }`) and name a window for it. Moving or hiding a
  nested window with `properties` and `triggers` did nothing in our test (1.20).
- `<button>_click` under `effects` and `<button>_click_enabled` under `triggers` make a button act. Check the conditions again inside
  the effect: a second click can arrive before the panel has refreshed. The tooltip has to say the cost and the reason for a lock itself.
- A sprite with `effectFile = "gfx/FX/buttonstate.lua"` greys out while its button is locked.
- `$other_key$` is not filled in inside a `pdx_tooltip` that also calls scripted localisation. Write the text out.
- `NOT = { A B }` in a scripted localisation's trigger means that neither holds, as everywhere. A lock that should show when one of them
  fails is `NOT = { AND = { A B } }`.
- `visible_when_empty = yes` keeps a category on screen when none of its decisions is visible.
- The window of a category has a fixed height. For a panel that grows and shrinks, make one category for each number of rows, each with its own
  window, and let a variable choose the one that is visible.
- A text box laid over a button takes the pointer from it but passes a click on. Give the text the button's tooltip as well. An icon laid over a
  button takes the click too, unless it has `alwaystransparent = yes`.
- A flag from `[TAG.GetFlag]` or `[?var.GetFlag]` works inside a text box.
- The effects of a button get no automatic tooltip, unlike those of a decision. Everything it does has to be put into words.
- Measure a label before you place it: the `.fnt` files under `gfx/fonts` give the width of each letter (`xadvance`).
