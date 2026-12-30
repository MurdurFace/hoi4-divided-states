# Divided States

A Hearts of Iron IV mod where every US state is its own playable nation, built to stay stable in multiplayer.

**Play it:** [Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3860129801) · **Source:** [github.com/MurdurFace/hoi4-divided-states](https://github.com/MurdurFace/hoi4-divided-states)

Targets game version 1.20. No expansions are required.

## The setting

Real history runs unchanged until July 1932. Then a deadlocked Democratic convention lets Herbert Hoover win a
second term, there is no New Deal, and by the end of 1935 a convention of the states has returned sovereignty to
each of them. On 1 January 1936 there is no federal government left, only a caretaker remnant in Washington. The
shared story and its portrayal rules are in [docs/lore.md](docs/lore.md).

## What is in the mod

The released version is 1.7.3. The ten provinces of Canada are playable, each with a focus tree of its own, and ten of their
regions and cities may ask to become countries themselves.
The plan is in [docs/roadmap.md](docs/roadmap.md), and what each release added is in
[docs/workshop/changelog.md](docs/workshop/changelog.md).

- **Every state of the lower 48 as a nation**, plus Washington, D.C. as the federal remnant and the Navajo Nation.
  New England and Maryland are split into their real states, larger states are split into regions along real lines,
  and Toledo, the Upper Peninsula and Kansas City are states of their own. Alaska and Hawaii have
  focus trees of their own, Guam and Samoa their own events and decisions. Puerto Rico starts independent, with no custom
  content yet.
- **The ten provinces of Canada**, Newfoundland included, each with a focus tree and a rule of its own, and a small Ottawa beside them.
- **Unique focus trees** for Washington, Hawaii, Alaska and thirty states of the lower 48: Alabama, Arizona, California, Connecticut,
  Florida, Georgia, Illinois, Indiana, Kansas, Kentucky, Louisiana, Maryland, Massachusetts, Michigan, Minnesota, Missouri, Montana, New Jersey, New York, North Carolina, Ohio, Oklahoma,
  Pennsylvania, Tennessee, Texas, Utah, Virginia, Washington, West Virginia and Wisconsin. The other eighteen use the shared tree, whose
  branches appear only where they fit (oil, steel, shipyards, mining, farm unrest, a machine, an agenda), with a branch for
  their region and focuses for each state by name.
- **Real people**: each state's governor on 1 January 1936, a real leader for each kind of government it can turn
  to, and advisors and generals from its own record. Every state has at least four generals
  ([docs/design/officers.md](docs/design/officers.md)), and nearly every one names its divisions after real regiments
  ([docs/design/unit_names.md](docs/design/unit_names.md)).
- **Politics that change**: elections and Southern primaries on their real dates, emergency rule where governors
  used martial law, coups, and the left's own road, where a general strike can become workers' councils.
- **Movements**: seventeen cross-state movements (Share Our Wealth, Social Justice, Farmer-Labor and others) that
  spread between neighbours, open political paths and can demand power. Six secession movements (Absaroka,
  Jefferson, Sequoyah, the Iron Range, Egypt and the Free City of New York) can take a region out as a new nation.
- **Local companies**: eight for every state and province, nearly half of them real, and one home firm each that can rise.
- **Machine politics**: Tammany, Pendergast's Kansas City, Hague's Jersey City, Crump's Memphis, the Kelly-Nash
  organisation in Chicago, Byrd's Virginia, Gardner's Shelby and three more, each with a strength and an exposure. A machine pays in political power and asks for
  jobs and contracts in return.
- **Inherited federal installations**: twenty-nine navy yards, arsenals, posts, depots and air fields that a state can
  reopen for an upkeep, lay up, or strip for good.
- **Disputes and wars**: twenty-seven real quarrels between states, thirteen old claims and fifteen disputes with Mexico and
  Canada, each pressed up a ladder from claim to standoff to war. Wars between states are limited: they settle the
  dispute, and only a small state that is overrun is annexed. The rules are in
  [docs/design/dynamics.md](docs/design/dynamics.md).
- **Leagues and Washington**: sixteen regional leagues with charters their founders choose, which can break under a
  larger neighbour's pull. Every state has an agenda (survive, restore the Union, expand, build a league, join one).
  Washington earns legitimacy, convenes a Union Compact and can proclaim the restored Union, while Ohio's Columbus
  Restoration offers a rival road back. States can also court a foreign patron.
- **The rest of the world**: Britain, France, Germany, the Soviet Union, Japan, China, the Philippines, Mexico, Brazil, Argentina,
  Cuba and Panama each react to the collapse with events and decisions of their own, and Washington can ask foreign governments to
  recognise it.
- **Federations and giants**: from 1940 a league can become one nation, if its members agree, and states league together or
  arm when a neighbour outgrows them.
- **The real 1936 forces**: every state's National Guard regiment by regiment, and the Army, Navy and air units
  shared out by where they were based.
- **Research dossiers** behind every state, in [docs/research/](docs/research/README.md).

## How it is organised

Most of `mod/` is generated from data files by Python tools. Edit `data/` or `tools/`, never the generated files.

| Folder | What it holds |
| --- | --- |
| `data/nations.toml` | The table of nations: names, leaders, politics, states, and the mod's settings (version, Workshop ID). |
| `data/blocs.toml` | The sixteen leagues (blocs in the files), and each nation's tier, home and alternative league, agenda and traits. |
| `data/focus/`, `data/ideas/`, `data/events/` | Focus trees (the shared tree and one file per unique tree), national spirits and events. |
| `data/history/` | Each state's historical events from its dossier, for states with or without a unique tree. |
| `data/characters/` | Leaders, advisors and generals for each nation. |
| `data/disputes.toml`, `data/foreign.toml` | Disputes between states, and with Mexico and Canada. |
| `data/politics.toml` | Elections on real dates, emergency rule and coups. |
| `data/movements.toml`, `data/secessions.toml`, `data/strikes.toml` | Cross-state movements, secession movements and the nations they create, and general strikes. |
| `data/companies.toml` | Each country's own companies, its home firm, and who has the base game's famous ones. |
| `data/machines.toml`, `data/installations.toml` | Machine politics and the inherited federal installations. |
| `data/charters.toml`, `data/patrons.toml` | League charters and fault lines, and foreign patrons. |
| `data/federation.toml` | Leagues that become nations, and what makes a state a giant. |
| `data/federal.toml`, `data/washington.toml`, `data/columbus.toml` | Washington's legitimacy and Union Compact, its pay, claims and autonomy ladder, and Ohio's Columbus Restoration. |
| `data/splits.toml` | Base game states split into new states and regions. |
| `data/forces.toml`, `data/guard.toml`, `data/shared_divisions.toml`, `data/militia.toml` | Corrections to the inherited US forces, each state's 1936 Guard, the Guard divisions states shared, and calling out the militia. |
| `data/flags.toml`, `data/portraits.toml`, `assets/` | Flags and portraits from public-domain sources, recorded in `assets/flags/SOURCES.md` and `assets/portraits/SOURCES.md`, and the Workshop images. |
| `tools/` | The generator and its modules, the checks, and the release and asset scripts. |
| `mod/` | What the game loads. |
| `docs/` | Standards, conventions, lore, design notes, research dossiers and Workshop text. |

Generated files are listed in `data/generated_files.txt`. The generator only ever overwrites or deletes files on
that list.

## Everyday use

Requires Hearts of Iron IV (the generator reads the game's own files) and Python 3.11 or newer, with no extra
packages.

```
python tools/generate.py      # rebuild mod/ from data/ and your game install
python tools/check.py         # validate; needs no game install and runs on every push
python tools/check_script.py  # check how the script uses the game's effects and triggers; needs the game
python tools/install_dev.py   # once: make the local copy appear in the launcher
```

If the game is not in a standard Steam location, copy `local.example.toml` to `local.toml` and set the paths.

`generate.py` checks the game script written in the data files against the game's own documentation of effects,
triggers and modifiers, so most typos fail there before the game sees them. After a game patch, re-run it so the
state files pick up the base game's changes, then check the result in game.
The full list of steps, and how we deal with other mods, is in [docs/maintenance.md](docs/maintenance.md).

Other tools: `import_flags.py` and `import_portraits.py` fetch public-domain images (they need Pillow), and
`make_workshop_images.py` and `make_thumbnail.py` (which also needs Blender) render the Workshop images.

## Multiplayer and releases

Every player needs identical files, so play from the Steam Workshop release, not from a working copy.
Making a mod of your own? [docs/modding_notes.md](docs/modding_notes.md) has what we learned about the game: dice that never change,
AI weights, effects that fail without a word, DLCs and testing without playing.

To publish a release, follow [docs/workshop/releasing.md](docs/workshop/releasing.md): `python tools/release.py`
regenerates the mod, runs every check and confirms the version, change notes and Workshop ID are ready. Page text
and change notes are in `docs/workshop/`.

## Scope

| Phase | Area | Status |
| --- | --- | --- |
| 1 | Lower 48 states | Playable since 0.2. Finished at 1.0 ([docs/roadmap.md](docs/roadmap.md)). |
| 2 | Alaska and Hawaii | Playable since 1.5, each with a focus tree: [Hawaii](docs/design/HAW_tree.md), [Alaska](docs/design/ALK_tree.md). |
| 3 | Canada | Research done for the foreign disputes; ten [playable provinces](docs/design/canada.md) since 1.2, [breakaways and free cities](docs/design/canada_breakaways.md) since 1.2.1. |
| 4 | Mexico | Research done for the foreign disputes; keeps the base game's civil war, its AI is part of [the World Without America](docs/design/world.md). |
| 5 | Caribbean: Puerto Rico, Cuba, Hispaniola, the British, French and Dutch islands, and the US Virgin Islands | Planned for 2.0. Puerto Rico research done. |
| 6 | Pacific territories: Guam, Wake, American Samoa and the Hawaiian outlying islands | Guam and American Samoa have content since 1.5; the outlying islands have research only. |

Until their phase arrives, places outside the lower 48 that the USA held in 1936 start as independent countries
with no custom content. Mexico and the Caribbean are the base game's, apart from the disputes with the
states and Mexico's civil war of 1936.

## Thanks

- **TheMetalWaffle**, for most of the ideas behind Hawaii ([docs/design/hawaii.md](docs/design/hawaii.md)): the famine, the
  five interests, the garrison's short window, the restored kingdom and its Pacific confederation, and land reform as the theme.

## Contributing and licence

Contributions are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md). The research dossiers are working drafts
([docs/research/README.md](docs/research/README.md)).

Tools are MIT-licensed; the mod's original writing and design are CC BY-NC-SA 4.0; game-derived files belong to
Paradox Interactive and the flags are public domain. Details: [LICENSE.md](LICENSE.md). Divided States is a fan-made
mod, not affiliated with or endorsed by Paradox Interactive.

Divided States is free and always will be. If you'd like to buy me a coffee: [ko-fi.com/murdurface](https://ko-fi.com/murdurface).
