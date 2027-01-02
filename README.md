# Divided States

[![check](https://github.com/MurdurFace/hoi4-divided-states/actions/workflows/check.yml/badge.svg)](https://github.com/MurdurFace/hoi4-divided-states/actions/workflows/check.yml)

A Hearts of Iron IV mod in which every US state and Canadian province is a playable nation, built to stay stable in multiplayer.

[Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3860129801) ·
[Player's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=3865062519) ·
[Documentation](docs/README.md) ·
[Change notes](docs/workshop/changelog.md) ·
[Roadmap](docs/roadmap.md)

The released version is 1.8.0, for game version 1.20. No expansions are required.

![Map of the states at the start of the game](assets/workshop/map_states.jpg)

## About the mod

Real history runs unchanged until July 1932, when a deadlocked Democratic convention lets Herbert Hoover win a second term. There is no New
Deal, and by the end of 1935 a convention of the states has returned sovereignty to each of them. On 1 January 1936 only a caretaker
government is left in Washington, too weak to govern anyone else.

The mod adds nations with real leaders and 1936 forces, unique focus trees for thirty of the lower 48 states and for Washington, Alaska, Hawaii and each Canadian
province, and shared systems for disputes, leagues, movements, elections and the road back to a Union.
[docs/features.md](docs/features.md) describes all of it.

## How it works

The mod is generated. Content is written as TOML in `data/`, and a set of Python tools combines it with the player's installed game files to produce
the script, localisation and map files in `mod/`.

```
data/*.toml  +  installed game files  ──  tools/generate.py  ──>  mod/  ──>  Steam Workshop
```

- **One source per fact.** A state's name, leader, forces or dispute is written once, and every file that needs it is generated from there.
- **Errors surface early.** The generator checks script in the data files against the game's own documentation of effects, triggers
  and modifiers, and writes nothing if a check fails.
- **`mod/` is committed.** Each change shows what it does to the shipped files, and the checks run without a copy of the game.

[docs/architecture.md](docs/architecture.md) explains how the code is put together and how to add a system.

| Folder | Contents |
| --- | --- |
| `data/` | All content and balance values. Each file starts with a comment on its format and the tool that reads it |
| `tools/` | The generator (`generate.py`, with one module per system), checks, test tools, and release and asset scripts |
| `mod/` | Generated output, which the game loads. Not edited by hand |
| `assets/` | Source flags, portraits and images, with their origins recorded in `SOURCES.md` files |
| `docs/` | Standards, design notes, research and release documents ([index](docs/README.md)) |

## Getting started

You need Hearts of Iron IV and Python 3.11 or newer. The tools below use only the standard library.

```
python tools/generate.py       # build mod/ from data/ and the installed game
python tools/check.py          # validate mod/; needs no game
python tools/check_script.py   # check effects and triggers against the game's documentation
python tools/install_dev.py    # once: add the working copy to the game's launcher
```

If the game is not in a standard Steam location, copy `local.example.toml` to `local.toml` and set the paths.

`import_flags.py` and `import_portraits.py` need Pillow, and the scripts that render images need Blender.

## Testing

| Level | What runs |
| --- | --- |
| Every push | `tools/check.py`, in [GitHub Actions](.github/workflows/check.yml): syntax, encodings, localisation, panels, spelling, and requirements for each state |
| Every build | `tools/generate.py` and `tools/check_script.py`, which need the installed game |
| Releases | Observer games played by the AI, recorded by `tools/observe.py` and scored against balance targets by `tools/score_run.py` |
| New panels | `tools/press_buttons.py` makes a test copy in which each country presses its buttons at random |

Plans and results are in [docs/testing/](docs/testing/). What we learned about the game's behaviour is in
[docs/modding_notes.md](docs/modding_notes.md), which may be useful to other modders. What to do after a game update, and how we deal with other mods, is in
[docs/maintenance.md](docs/maintenance.md).

## Contributing

Bug reports, corrections to the research and pull requests are welcome. [CONTRIBUTING.md](CONTRIBUTING.md) explains the workflow and
the content standards. For multiplayer, play from the Workshop release, since every player needs identical files.

Thanks to **TheMetalWaffle**, for most of the ideas behind [Hawaii](docs/design/hawaii.md).

## Licence

The tools are under the MIT licence, and the mod's original writing and design under CC BY-NC-SA 4.0. Files derived from the game belong to Paradox
Interactive. See [LICENSE.md](LICENSE.md). Divided States is a fan-made mod, not affiliated with or endorsed by Paradox Interactive.

The mod is free. You can support it on [Ko-fi](https://ko-fi.com/murdurface).
