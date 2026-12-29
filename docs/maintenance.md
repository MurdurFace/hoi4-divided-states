# Keeping the mod working

What to do when the base game changes, before a release, and when other mods change. The upload itself is in
[workshop/releasing.md](workshop/releasing.md).

The base game comes first: a patch can break the mod for every player, so it is checked at once. Other mods are optional and change when
their authors like, so they are checked on our own schedule.

## 1. After a game update

**How we hear of it.** Steam's news feed for the game is `https://store.steampowered.com/feeds/news/app/394360/`. On the maintainer's machine a
daily script reads it and sends a notification for a patch, an open beta or a release. When the installed game has changed, the script lists
the files `mod/` replaces that changed or are gone, and the files new in `history/states`.

**Steps, in this order.** Stop at the first one that shows a break and fix it.

1. Read the patch notes. Look for the map, focus trees, peace conferences, factions, autonomy, decisions, the interface, and the United
   States, Canada and Mexico.
2. Go through the changed files. Most are state files, and the generator takes their base game content again when it runs. The two AI strategy
   plans, the bookmarks, the country selection screen and the map files need a look by hand.
3. If the game has new state files, compare their numbers with ours (`data/splits.toml`). State numbers must run without gaps and may
   not clash.
4. Run `python tools/generate.py`, `python tools/check.py` and `python tools/check_script.py`. Read the diff of `mod/`: it shows what the patch
   changed in our files.
5. Start a new game and let it run for a few months. Compare `error.log` with that of an earlier game: only new kinds of errors matter.
6. After a larger patch, run one observer game to January 1945 and score it (`tools/observe.py`, `tools/score_run.py`).
7. Look at the panels, the country selection screen and one focus tree on screen. Scripts do not see a broken layout.

**What size of answer.**

| The game's update | Ours |
| --- | --- |
| Hotfix or small patch (1.20.2 to 1.20.3) | Steps 1 to 5 the same day. A release only if something broke |
| New version (1.20 to 1.21), with or without an expansion | All steps, then a compatibility release with the new `supported_version` |
| Open beta | Steps 1 to 5 on the beta if it touches what we use. No release for it |

`supported_version` is `1.20.*`, so the launcher does not warn players about a small patch even if it breaks the mod. When one does, say so
in the bug thread and at the top of the Workshop description until the fix is out. Saves from before a patch may not load after it;
say that too.

Afterwards, correct the version in [modding_notes.md](modding_notes.md) and any fact there that the patch changed.

## 2. Before a release

1. `python tools/release.py` says **Ready**.
2. A short new game brings no new kinds of errors. For a release with new systems, an observer game to January 1945 as well.
3. For a release with a new second number (1.7 to 1.8), test the mods of level 1 below, and level 2 if `mod/` replaces new files.
4. Update the version and the dates in [workshop/discussion_compatibility.txt](workshop/discussion_compatibility.txt) for what was tested
   again, and leave the old date on what was not. Then post it in the thread.
5. Read the bug thread once more.

## 3. Other mods

Three levels, so that the work stays small:

| Level | Which mods | What we do |
| --- | --- | --- |
| 1 | The ones we play with: 50 Building Slots, State Transfer Tool MP Updated, Core With Compliance++ | A short game with all of them on, before every release with a new second number |
| 2 | Others on the list, and those players ask about | Compare the files. A short game when something overlaps, or when a player reports a problem |
| 3 | Total overhauls, and mods with a province map of their own | Listed as not working. No tests |

**Comparing files.** Two mods clash most often when they replace the same file. From the folder that holds both, this prints the files they share:

```
comm -12 <(cd OURS && find . -type f | sort) <(cd THEIRS && find . -type f | sort)
```

`descriptor.mod` and `thumbnail.png` do not matter. A file of theirs can also redefine something of ours under another file name, and a
`replace_path` line in their descriptor removes whole folders. Search their descriptor for it, and their files for `dsa_`.

**When to test again.** At our releases and after a new game version, not at each update of another mod. The daily script writes down
which listed mods are newer than the date we tested; it reads the dates from the compatibility text, so keep their form
(`updated 22 Dec 2026`).

**When something clashes.** Fix it if the change is small and on our side. Otherwise write down the load order that works, or list the mod
as not working. We make no separate compatibility patches: each would be one more mod to maintain.

**What we say.** "Working with Divided States 1.7.2, tested on this date", never only "compatible". Give the Workshop link, since names
change.
