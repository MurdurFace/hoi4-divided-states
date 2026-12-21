# Divided States

A Hearts of Iron IV mod where every US state is its own playable nation, built to stay stable in multiplayer.

**Play it:** [Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3860129801) · **Source:** [github.com/MurdurFace/hoi4-divided-states](https://github.com/MurdurFace/hoi4-divided-states)

Working title. Targets game version 1.20.

## How it is organised

| Folder | What it holds |
| --- | --- |
| `data/nations.toml` | The table of state-nations. Edit this to add or change a nation. |
| `data/blocs.toml` | The sixteen regional blocs, each nation's tier, home and alternative bloc, and hand-assigned traits. |
| `data/focus/`, `data/ideas/`, `data/events/` | Focus trees, national spirits and events, turned into game script by `tools/content.py` and checked against the game's documentation. |
| `data/flags.toml`, `assets/flags/` | Which 1936 flag each nation flies, and the converted images. `tools/import_flags.py` downloads them from Wikimedia Commons (public domain only; needs Pillow) and records sources in `assets/flags/SOURCES.md`. |
| `data/portraits.toml`, `assets/portraits/` | Leader portraits from public-domain photos, imported by `tools/import_portraits.py` (needs Pillow; sources in `assets/portraits/SOURCES.md`). |
| `data/ideas/start_*.toml` | Each state's starting national spirits, drafted from its dossier. |
| `assets/workshop/` | Promotional images for the Workshop page, rendered by `tools/make_workshop_images.py`. |
| `data/movements.toml`, `data/federal.toml` | The cross-state movements, and Washington's legitimacy and Union Compact (`tools/movements.py`, `tools/federal.py`). |
| `data/splits.toml` | Base game states split into new ones (New England into six, Maryland into Maryland, Delaware and D.C.). |
| `tools/` | Scripts: `generate.py` builds mod files from the table, `check.py` validates them, `install_dev.py` links the mod into the game. |
| `mod/` | What the game loads. Generated files and hand-written content live side by side. |
| `docs/` | Conventions for hand-written content. |

Generated files are listed in `data/generated_files.txt`. The generator only ever overwrites or deletes files on that list, so hand-written focus trees, events and decisions in `mod/` are safe.

## Everyday use

Requires Python 3.11 or newer, no extra packages.

```
python tools/generate.py      # rebuild generated files (reads your game install)
python tools/check.py         # validate; also runs on every push
python tools/install_dev.py   # one-time: make the mod show up in the launcher
```

If the game is not in a standard Steam location, copy `local.example.toml` to `local.toml` and set the paths.

After a game patch, re-run `generate.py` so the state files pick up the base game's changes, then check the result in game.

## Multiplayer and releases

Every player needs identical files, so play from the Steam Workshop release, not from a working copy.
To publish a release: `docs/workshop/releasing.md` (checks with `python tools/release.py`). Page text and change notes are in `docs/workshop/`.

## Scope

The first release covers the **lower 48 states** only. Everything else is a later expansion.

| Phase | Area | Status |
| --- | --- | --- |
| 1 | Lower 48 states | In progress. Research done (`docs/research/us/`). |
| 2 | Alaska and Hawaii | Research done; content later. |
| 3 | Canada | Not started. |
| 4 | Mexico | Not started. |
| 5 | Caribbean: Puerto Rico, Cuba, Hispaniola, the British, French and Dutch islands, and the US Virgin Islands | Not started. Puerto Rico research done. |
| 6 | Pacific territories: Guam, Wake, American Samoa and the Hawaiian outlying islands | Research done; content later. |

Until their phase arrives, places outside the lower 48 that the USA held in 1936 start as independent countries with no custom content (the base game already defines Hawaii, Puerto Rico, Guam and Samoa). Canada, Mexico and the Caribbean stay as in the base game.

**The base game map has 42 regions for the lower 48.** All six New England states are one region, and Maryland's region also covers Delaware and Washington, D.C. Reaching 48 means splitting those two regions into new states, and Washington, D.C. becomes its own one-province state as well. No map image editing is needed, because the split follows existing provinces, but it adds new state files and building positions.

## Roadmap for the first release

1. Pipeline proof: one state (Texas) independent and playable.
2. MVP: all 42 mainland regions playable with the generic focus tree, flags and starting armies.
3. Split New England and Maryland to reach 48, and split out Washington, D.C. for the federal remnant.
   Built (untested in game): `data/splits.toml` defines the new states; the generator writes their state files,
   building positions (`map/buildings.txt`) and names.
4. Balance pass, including the inherited US Army and Navy, and one shared custom focus tree for all states.
5. Unique focus trees, starting with the states marked "full custom tree" in their dossiers.
   Washington, D.C. (the federal remnant that can rebuild the Union) comes first, planned for 0.7: see
   `docs/design/FED.md`, and `docs/design/dynamics.md` section 10 for the order after it.
6. Workshop release.

## Contributing and licence

Contributions are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md). The research dossiers are working drafts ([docs/research/README.md](docs/research/README.md)).

Tools are MIT-licensed; the mod's original writing and design are CC BY-NC-SA 4.0; game-derived files belong to Paradox Interactive and the flags are public domain. Details: [LICENSE.md](LICENSE.md). Divided States is a fan-made mod, not affiliated with or endorsed by Paradox Interactive.
