# Contributing to Divided States

Thank you for helping. This mod depends on careful research and on content that is written with care, so please
read this page before opening a pull request.

## Ways to help

- **Report a bug.** Open an issue with what happened, the game version, your mod list, and the relevant lines of
  `error.log` (in `Documents/Paradox Interactive/Hearts of Iron IV/logs/`).
- **Correct the research.** The dossiers in `docs/research/` are drafts; claims marked **(unverified)** need a
  source. A correction with a link to a reliable source is one of the most useful contributions there is.
- **Write a state's tree.** Eighteen states still use the shared tree, with a branch for their region
  ([docs/design/regional_branches.md](docs/design/regional_branches.md)). Nebraska is the next candidate. Open an issue
  first to say which state you are taking on, so two people don't write the same one.
- **Improve the tools.** The generator and checks in `tools/`. [docs/architecture.md](docs/architecture.md) explains how they work.

## How the repository works

Most of the mod is generated. Change the data or the tools, never the generated files.

| To change | Edit | Not |
| --- | --- | --- |
| A nation's name, leader, politics, states | `data/nations.toml` | `mod/history/countries/` |
| Blocs, tiers, agendas, traits | `data/blocs.toml` | `mod/common/scripted_*` |
| Focus trees, spirits, events | `data/focus/`, `data/ideas/`, `data/events/` | `mod/common/national_focus/` and the like |
| A state's historical events | `data/history/` | `mod/events/` |
| Leaders, advisors, generals | `data/characters/` | `mod/common/characters/` |
| Disputes, movements, machines, installations and the other shared systems | the matching file in `data/` | anything in `mod/` |
| State splits and regions | `data/splits.toml` | `mod/history/states/`, `mod/map/` |
| The starting Guard, and corrections to the inherited US forces | `data/guard.toml`, `data/forces.toml` | `mod/history/units/` |

Every generated file is listed in `data/generated_files.txt` and is overwritten on each run. Each `data/` file
starts with comments that say what it holds and which tool reads it; the design behind each system is in
`docs/design/`.

### Building

You need Hearts of Iron IV (the generator reads the game's own files) and Python 3.11 or newer.

```
python tools/generate.py      # build mod/ from data/ and your game install
python tools/check.py         # validate; this also runs on every push and pull request
python tools/check_script.py  # check how the script uses the game's effects and triggers; needs the game
python tools/install_dev.py   # once: make the local copy appear in the launcher
```

If the game is not in a standard Steam location, copy `local.example.toml` to `local.toml` and set the paths.

`generate.py` checks every piece of game script in the data files against the game's own documentation of effects,
triggers and modifiers, and refuses to write anything if a check fails. `check.py` needs no game install and catches
most crash-on-launch mistakes: unbalanced braces, byte-order marks, missing localisation and the like.

Commit the regenerated `mod/` files together with your data changes, so the pull request shows what changes in game.

Before opening a pull request, generate, run the checks, and load the game far enough to play a few in-game weeks
with a state your change affects. Include anything new in `error.log` in the pull request description.

`python tools/release.py` is for the maintainer's Workshop uploads ([docs/workshop/releasing.md](docs/workshop/releasing.md)).

## Writing a state tree

A state tree keeps whole branches of the shared tree and replaces the rest with the state's own. Texas was the first
and is the model to copy.

1. **Read the standards.** [docs/standards.md](docs/standards.md) sets the size (80 to 120 focuses, about half
   reachable in one game), the five branches, the reward budgets for the state's tier, and the checklist in section
   12 that a finished tree must pass.
2. **Start from the dossier.** Every unique focus, spirit and event traces to a fact in
   `docs/research/us/<TAG>.md` or to [docs/lore.md](docs/lore.md).
3. **Write a design note first**, as `docs/design/<TAG>_tree.md`: the starting crisis, the branches, each focus with
   its reward and its source, and the layout. The existing notes ([TEX_tree.md](docs/design/TEX_tree.md),
   [LOU_tree.md](docs/design/LOU_tree.md), [PEN_tree.md](docs/design/PEN_tree.md) and the others) show the form.
   The shared tree's design is in [docs/design/shared_tree.md](docs/design/shared_tree.md).
4. **Write the data.** `data/focus/<TAG>.toml` holds the tree. The comments at the top of
   [data/focus/TEX.toml](data/focus/TEX.toml) explain its format: `[tree]` names the tree and the state and lists
   the shared focuses to hide, `[[include]]` keeps a shared branch and moves it sideways, and `[[focus]]` adds the
   state's own, with the same fields as [data/focus/shared.toml](data/focus/shared.toml). Spirits go in
   `data/ideas/<TAG>.toml`, events in `data/events/<TAG>.toml`, and real people in `data/characters/<TAG>.toml`. If
   the state's historical events in `data/history/<TAG>.toml` belong in the tree, move them there rather than firing
   them twice.
5. **Use the shared systems** instead of writing new ones: disputes, movements, machine politics, federal
   installations, charters, agendas. Standards section 9 lists them; at most one mechanic per nation is its own.
6. **Generate, check, and play it.** Give every focus an AI weight, so the AI's default path follows the dossier.

## Standards

All content must follow:

- **[docs/standards.md](docs/standards.md)**: what makes a finished nation, power tiers and reward budgets, focus
  tree shape, and the checklist a nation must pass.
- **[docs/lore.md](docs/lore.md)**: the shared alternate history. Real history runs unchanged until July 1932;
  after that there is no New Deal, and Roosevelt never becomes president.
- **[docs/conventions.md](docs/conventions.md)**: file names, prefixes and technical rules.
- **[docs/design/dynamics.md](docs/design/dynamics.md)**: the rules for disputes, wars, politics and agendas that
  every state's content must respect.

### Accuracy

- Real people, places, organisations and dates wherever possible, each traced to a source in the state's dossier.
- Anything you could not confirm is marked **(unverified)**, not presented as fact.
- Invented events are allowed where the lore needs them, but are described as invented in the design notes.
- Write in your own words. Do not paste text from sources.

### Sensitive history

The mod deals directly with segregation, disfranchisement, political violence and the extremist movements of the
1930s. The portrayal rules in [docs/lore.md](docs/lore.md) are not optional:

- Both reform and entrenchment can be playable, but the writing is critical: it says what a policy did to the
  people subject to it.
- Nothing is presented as admirable, heroic or funny. No slurs.
- Entrenchment carries real, lasting costs. Violence against civilians is never a resource.
- Steam page text and screenshots follow Steam's content rules.

Pull requests that glorify racism, fascism or political violence, or that use the mod's history as cover for
present-day hate, will be closed without discussion.

### Multiplayer

- Nothing removes a player's nation or decides for them without their consent. An event that affects another
  nation gives that nation's player the choice.
- No randomness outside the game's own random effects, which stay in sync between machines.
- Everything works with the base game alone. Expansion features go behind an expansion check.

## Assets

Only use images you made yourself, public domain works, or base game art. Do not copy art, text or code from
other mods without their authors' written permission. Record the source of any image you add.

## Review

Every pull request is reviewed by the maintainer before it is merged. Large content, such as a full focus tree,
is easier to review if it arrives as a design note first (branches, key focuses and their sources), then as data.

By contributing, you agree that your contribution is released under the terms in [LICENSE.md](LICENSE.md).
