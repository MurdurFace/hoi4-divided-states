# How the code works

A guide to `tools/` for anyone who wants to change the generator or add a system. To write content only, you need the data files and
[CONTRIBUTING.md](../CONTRIBUTING.md), not this.

## The idea

Everything in `mod/` is generated. `tools/generate.py` reads `data/` and the installed game, builds every file in memory, checks it, and
only then replaces the contents of `mod/`. A failed check leaves `mod/` as it was.

```
data/nations.toml, splits.toml, hubs.toml ...   ──>  generate.py      the map and the countries' own files
data/focus/, ideas/, events/, *.toml            ──>  content.py       focus trees, spirits, events, leagues
                                                       └─ one module per system: disputes.py, federal.py, ...
```

The tools are plain Python with no framework. Most of the output is game script, so most of a module is text templates with the numbers and
names from its data file put in.

## What a build does

`main()` in [generate.py](../tools/generate.py), in order:

1. **Settings and map.** Reads `data/nations.toml`, splits regions (`splits.py`), moves borders (`borders.py`) and adds supply hubs (`hubs.py`).
2. **Forces.** Shares out the American forces of 1936 by where each unit was based (`forces.py`), and reads the Guard and the unit names
   (`guard.py`, `unit_names.py`).
3. **Portraits.** Copies the leaders' photographs and makes the small versions for advisors.
4. **Content.** Makes one `Content` object ([content.py](../tools/content.py)) and calls `build()`, which runs every system's module.
   Problems collected in `errors` stop the build here, all listed at once.
5. **The nations.** One pass that writes each nation's regions, definition, army, history, names and flags.
6. **The Canadian provinces** (`canada.py`), then the region files, fleets and air wings.
7. **What needs everything else.** The country selection screen (`start_screen.py`), and readable words for the requirements in tooltips
   (`requirements.py`), which reads all the script queued so far.
8. **Writing.** Deletes the files of the last build, writes the new ones, copies the English texts for the game's other languages
   (`languages.py`), and records the list in `data/generated_files.txt`.

The modules never write to `mod/` themselves. They hand each file to `emit(path, text)`, which queues it.

## The object every module gets

Each system is a module in `tools/` with a function `build(c)`. `c` is the `Content` object. These are the parts a module normally uses:

| Name | What it is |
| --- | --- |
| `c.emit(path, text)` | Queue a file. The path is relative to `mod/` |
| `c.loc` | A list of localisation lines, such as `' dsa_my_key: "My text"'`. They end up in one file |
| `c.check_script(script, where)` | Check script against the game's documentation. `where` is named in the message |
| `c.errors`, `c.warnings` | Lists of messages. An error stops the build, a warning is only printed |
| `c.prefix` | `dsa`. Every id, flag and file name of ours starts with it |
| `c.nations` | Tag to table, for the nations of `data/nations.toml` that have content of their own |
| `c.provinces`, `c.breakaways` | The same for the Canadian provinces with Newfoundland, and for the nations a secession creates |
| `c.countries` | All of these, and the Canadian breakaways |
| `c.blocs` | `data/blocs.toml`: the leagues, and each nation's tier, traits and agenda |
| `c.traits(tag)` | A country's traits, from that file and from the map |
| `c.known_ideas`, `c.known_events`, `c.known_characters` | Ids defined so far. Add your own events here, and check the ids you refer to |
| `c.refs` | What the game itself has: effects, triggers, modifiers and pictures |
| `c.out` | Every file that the modules have queued so far, by path |
| `c.state_text`, `c.game` | The region files as the map step left them, and the path of the installed game |

## The order of the modules

`Content.build()` lists the modules one by one, because some need what an earlier one leaves behind. These are the links to respect when you
move or add a call:

| First | Then | What is passed on |
| --- | --- | --- |
| `build_ideas` | the modules that grant spirits | `c.known_ideas` |
| `militia`, `leagues`, `capitol`, `works` | `own_feet` | The buttons of the panel Affairs of State: `c.feet`, `c.feet_league`, `c.feet_rows`, `c.feet_for` |
| `rights` | `movement_panel` | `c.rights`: when a demand stands |
| `movement_panel` | `own_feet` and every panel below | `c.in_words`, which says what a spirit does, and `c.mv_calls` |
| `disputes` | `dispute_panel` | `c.disputes` |
| `foreign` | `border_panel` | `c.foreign` |
| `politics` | `emergency_panel` | `c.emergency` |
| `proclaim` | `proclaim_panel` | `c.proclaims`, `c.proclaim_tags`, `c.proclaim_settings` |
| `washington` | `federation_roads` | `c.member_state`, which Columbus copies |
| `federation_roads` | `federation_panel` | `c.road_acts` |
| the modules whose decisions become buttons | `country_panels` | `c.out`, from which it reads the decisions |
| `build_events` | `pacific`, `islands` | `c.known_events` |
| `pacific` | `canada` (called by `generate.py`) | `c.cosmetic_flags` |
| all of these | `build_focus_trees` | Every id that a focus may refer to |

## Panels and decisions

Most systems appear twice. The AI uses ordinary decisions. People get a panel with buttons, and do not see those decisions. Both run the same
effects at the same price, so a change to a decision has to reach its button too. Where the panel reads the decision itself, as in
`country_panels.py`, that happens by itself.

`board.py` draws a panel of rows and buttons, `panels.py` holds the brass gauge, and `check_panels.py` refuses a number that no tooltip
explains. The design is in [design/panels.md](design/panels.md).

## Finding your way in `tools/`

Every file starts with a description, and most name the design note behind them.

| Group | Files |
| --- | --- |
| Entry points | `generate.py`, `check.py`, `check_script.py`, `install_dev.py`, `release.py` |
| Shared code | `common.py` (paths and settings), `content.py`, `focus_layout.py`, `unit_names.py`, `board.py`, `panels.py` |
| Map and countries | `splits.py`, `borders.py`, `hubs.py`, `canada.py`, `forces.py`, `guard.py`, `start_screen.py` |
| Texts | `languages.py`, `requirements.py`, `spelling.py` |
| Systems | The modules that `Content.build()` calls, one for each system. The ones that only draw a panel end in `_panel.py`, or are `own_feet.py` and `claims.py` |
| Checks used by `check.py` | `audit_shared.py`, `check_panels.py`, `dead_ends.py` |
| Balance and test runs | `audit_trees.py`, `audit_world.py`, `small_focuses.py`, `observe.py`, `score_run.py`, `press_buttons.py` |
| Images | `import_flags.py`, `import_portraits.py`, the `make_*.py` scripts, and the Blender scenes in `gauge/`, `promo/` and `thumbnail/` |

## Adding a system

[capitol.py](../tools/capitol.py) is a short module to read first. Then:

1. **Write the design note** in `docs/design/`, and the numbers and texts in `data/<system>.toml`. Start the data file with a comment on
   its format and the tool that reads it.
2. **Write `tools/<system>.py`** with a description at the top and a `build(c)`. A small one looks like this:

   ```python
   """Harvest fairs (docs/design/fairs.md), generated from data/fairs.toml."""
   from __future__ import annotations

   import tomllib

   from common import DATA


   def build(c) -> None:
       """Writes the effect that holds a fair. Checks that its spirit exists."""
       with open(DATA / "fairs.toml", "rb") as fh:
           s = tomllib.load(fh)["settings"]
       p = c.prefix
       spirit = f"{p}_harvest_fair_spirit"
       if spirit not in c.known_ideas:
           c.errors.append(f"tools/fairs.py: spirit {spirit} is missing from data/ideas/")
       effect = f"add_timed_idea = {{ idea = {spirit} days = {s['days']} }}"
       c.check_script(effect, "tools/fairs.py")
       c.emit(f"common/scripted_effects/{p}_fairs_effects.txt",
              f"# Generated by tools/fairs.py. Do not edit.\n\n{p}_hold_a_fair = {{\n\t{effect}\n}}\n")
   ```

3. **Call it** in `Content.build()`, after anything it needs.
4. **Build and check.** Run `generate.py`, `check.py` and `check_script.py`, then read the diff of `mod/`: it is the real result of the change.
5. **Play it**, and read `error.log`. The checks cannot see everything the game objects to.

## Habits worth keeping

- **Stop with a message that says where.** Name the data file and the entry, as in `data/capitol.toml: template 'x' is not in data/guard.toml`.
- **Comments say why.** Many rules exist because of something seen in a test game. The comment beside the rule says what it was, so that nobody
  takes it out again.
- **The same input gives the same output.** Players in one game need identical files, so nothing may depend on the time, on chance or on the
  order of a set. Sort what you take from one.
- **Log what test runs should count.** A line such as `log = "DSA-LOG [GetDateText] ..."` in an effect lands in the game's log, where
  `score_run.py` can find it.
- **Braces are doubled in templates.** In a Python f-string, `{{` and `}}` are the game's own brackets.

A change to the tools that should not change the mod is easy to prove: run `generate.py`, and `git diff --stat -- mod data` shows nothing.

What the game really does with the files is in [modding_notes.md](modding_notes.md), and the naming rules are in [conventions.md](conventions.md).
