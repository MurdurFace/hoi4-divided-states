# Conventions for hand-written content

These keep one state's content from breaking another's, and keep multiplayer in sync.

- **One file per state per kind of content.** For example `mod/common/national_focus/dsa_TEX.txt`, `mod/events/dsa_TEX.txt`.
- **Prefix everything with `dsa_` or the tag.** File names, focus IDs (`TEX_...`), event namespaces (`dsa_tex`), idea names, flags and variables.
- **Never edit a generated file by hand.** They are listed in `data/generated_files.txt` and get overwritten. Change `data/nations.toml` or the generator instead.
- **Avoid replacing base game files.** Add new files where the game allows it. The generated state history files are the one deliberate exception.
- **Gate expansion-only features** with `has_dlc` checks so players without an expansion can still join.
- **The base game is enough, and every DLC should work.** Nothing in the mod may need a DLC. Where one changes a system the mod uses (tanks, aircraft,
  ships, firms, spies), handle both cases. Everything so far was tested with the base game and the expansions now built into it, and briefly
  with Trial of Allegiance. The other DLCs have only been checked by reading the script.
- **No randomness outside the game's own random effects.** Anything that could differ between players' machines causes desyncs.
- **Localisation files** are UTF-8 with BOM and start with `l_english:`.
