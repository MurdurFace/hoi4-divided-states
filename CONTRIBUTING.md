# Contributing to Divided States

Thank you for helping. This mod depends on careful research and on content that is written with care, so please
read this page before opening a pull request.

## Ways to help

- **Report a bug.** Open an issue with what happened, the game version, your mod list, and the relevant lines of
  `error.log` (in `Documents/Paradox Interactive/Hearts of Iron IV/logs/`).
- **Correct the research.** The dossiers in `docs/research/` are drafts; claims marked **(unverified)** need a
  source. A correction with a link to a reliable source is one of the most useful contributions there is.
- **Write a state's content.** Unique focus trees, national spirits and events, built from that state's dossier.
  Open an issue first to say which state you are taking on, so two people don't write the same one.
- **Improve the tools.** The generator and checks in `tools/`.

## How the repository works

Most of the mod is generated. Change the data or the tools, never the generated files.

| To change | Edit | Not |
| --- | --- | --- |
| A nation's name, leader, politics, states | `data/nations.toml` | `mod/history/countries/` |
| Blocs, tiers, traits | `data/blocs.toml` | `mod/common/scripted_*` |
| Focus trees, spirits, events | `data/focus/`, `data/ideas/`, `data/events/` | `mod/common/national_focus/` and the like |
| Leaders, advisors, generals | `data/characters/` | `mod/common/characters/` |
| State splits | `data/splits.toml` | `mod/history/states/`, `mod/map/` |
| Corrections to the inherited US forces | `data/forces.toml` | `mod/history/units/` |

Every generated file is listed in `data/generated_files.txt` and is overwritten on each run.

### Building

You need Hearts of Iron IV (the generator reads the game's own files) and Python 3.11 or newer.

```
python tools/generate.py      # build mod/ from data/ and your game install
python tools/check.py         # validate; this also runs on every pull request
python tools/install_dev.py   # once: make the local copy appear in the launcher
```

If the game is not in a standard Steam location, copy `local.example.toml` to `local.toml` and set the paths.
Commit the regenerated `mod/` files together with your data changes, so the pull request shows what changes in game.

Before opening a pull request, generate, run the checks, and load the game far enough to play a few in-game weeks
with a state your change affects. Include anything new in `error.log` in the pull request description.

## Standards

All content must follow:

- **[docs/standards.md](docs/standards.md)**: what makes a finished nation, power tiers and reward budgets, focus
  tree shape, and the checklist a nation must pass.
- **[docs/lore.md](docs/lore.md)**: the shared alternate history. Real history runs unchanged until July 1932;
  after that there is no New Deal, and Roosevelt never becomes president.
- **[docs/conventions.md](docs/conventions.md)**: file names, prefixes and technical rules.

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

## Assets

Only use images you made yourself, public domain works, or base game art. Do not copy art, text or code from
other mods without their authors' written permission. Record the source of any image you add.

## Review

Every pull request is reviewed by the maintainer before it is merged. Large content, such as a full focus tree,
is easier to review if it arrives as a design note first (branches, key focuses and their sources), then as data.

By contributing, you agree that your contribution is released under the terms in [LICENSE.md](LICENSE.md).
