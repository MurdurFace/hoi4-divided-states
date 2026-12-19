# Divided States

A Hearts of Iron IV mod where every US state is its own playable nation, built to stay stable in multiplayer.

Working title. Targets game version 1.20.

## How it is organised

| Folder | What it holds |
| --- | --- |
| `data/nations.toml` | The table of state-nations. Edit this to add or change a nation. |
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

## Multiplayer

Every player needs identical files. Play from a tagged release, not from a working copy.

## Roadmap

1. Pipeline proof: one state (Texas) independent and playable.
2. MVP: every state playable with the generic focus tree, flags and starting armies.
3. Balance pass and one shared custom focus tree for all states.
4. Unique focus trees per state.
5. Optional: split the merged states (New England, Maryland/Delaware), Workshop release.
