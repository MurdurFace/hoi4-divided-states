# Conventions for hand-written content

These keep one state's content from breaking another's, and keep multiplayer in sync. What the game itself does and does not do is in
[modding_notes.md](modding_notes.md).

- **One file per state per kind of content.** For example `mod/common/national_focus/dsa_TEX.txt`, `mod/events/dsa_TEX.txt`.
- **Prefix everything with `dsa_` or the tag.** File names, focus IDs (`TEX_...`), event namespaces (`dsa_tex`), idea names, flags and variables.
- **Never edit a generated file by hand.** They are listed in `data/generated_files.txt` and get overwritten. Change `data/nations.toml` or the generator instead.
- **Avoid replacing base game files.** Add new files where the game allows it. The generated state history files are the one deliberate exception.
- **Gate expansion-only features** with `has_dlc` checks so players without an expansion can still join.
- **The base game is enough, and every DLC should work.** Nothing in the mod may need a DLC. Where one changes a system the mod uses (tanks, aircraft,
  ships, firms, spies), handle both cases. Tested in combinations on 24 December 2026 ([testing_1_4.md](testing/testing_1_4.md)).
- **Give the technology before the equipment.** A gift of equipment that the country has not researched is dropped, and nothing is logged. No state
  starts with tanks (without No Step Back), anti-aircraft guns or modern aircraft. `check_script.py` asks for `set_technology` just before it.
- **No randomness outside the game's own random effects.** Anything that could differ between players' machines causes desyncs.
- **Localisation files** are UTF-8 with BOM and start with `l_english:`.

## American spelling in the game

Everything the player reads is in American spelling, in Canada too. Names keep their own: the Department of National Defence, Grey County.
`tools/check.py` refuses the British forms listed in `tools/spelling.py`; add a name to `KEEP` there if it needs one. The documentation
stays in British spelling. Script words are not text: the game's resource is called `aluminium`.
