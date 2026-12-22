# Decisions for 1.0

Status: **for the user to decide.** [roadmap.md](roadmap.md) asks 1.0 to settle the open questions in
[standards.md](standards.md) section 13, and the game rule for historical or random AI if wanted. Nothing here is
decided yet. Each question gives the options, what the code does now, and a recommendation; an answer of one line
each (for example "1a, 2b, 3a, 4 closed, 5 no") is enough, and the answers then go into standards.md section 13 as
settled.

Checked against `dev/0.10.0` on 22 December 2026.

## 1. How equal should states be?

Standards section 3 keeps the real inequality of 1936 and balances through catch-up and niches.

| Option | What it means |
| --- | --- |
| **1a. Real inequality, balanced by niches and catch-up** | As now. Tier 1 states stay far stronger; weak states survive through defence, diplomacy, blocs and the limits on war. |
| 1b. A flatter start | Raise weak states' factories (and perhaps manpower) at game start, so tier 4 and 5 states can stand alone. |
| 1c. Both, by game rule | The host chooses at setup. |

**What the code does now (1a).** Factories, population and victory points come from the base game's states, cut
into regions by `data/splits.toml`. Guards are real and very unequal (`data/guard.toml`: Texas two brigades and two
cavalry regiments, Nevada one police company). The tier in `data/blocs.toml` sets how many dispute claims a state
can press at once (`claim_budget` in `data/disputes.toml`; tier 5 none of its own), and shows the shared tree's
small-state branch to tiers 4 and 5. The war rules protect small states: a dispute war settles only the dispute,
and a state is annexed only when overrun with three regions or fewer. The reward budgets in standards section 3
give weaker tiers relatively more factories and research.

**Recommendation: 1a.** The 0.7 to 0.9 observer runs found no runaway state (none near a quarter of the lower 48)
and few annexations, so the limits on war already do the balancing a flatter start would. Flattening would cut
against the "grounded" principle and change every state's history file for a problem the runs have not shown.
Revisit only if the 1.0 balance runs miss the tier 4 and 5 survival target (past 1938 in half the runs). 1c adds a
second balance to test and is not worth it before 1.0.

## 2. Should the AI follow history by default?

| Option | What it means |
| --- | --- |
| **2a. Yes: the AI follows each state's dossier, with the game's own chances** | As now. |
| 2b. No: the AI picks paths at random by default | Every game differs; Texas may go communist. |

**What the code does now (2a, loosely).** The AI is not scripted to history, but it leans that way:

- Every focus has an AI weight (`ai` or `ai_raw` in `data/focus/*.toml`, written by `tools/content.py`). The
  political path roots weigh the state's current government twenty times (`modifier = { factor = 20
  has_government = democratic }` and the like), so a state usually keeps the ideology it starts with.
- Each state starts with its dossier's agenda (`agenda` in `data/blocs.toml`), which sets its AI strategies
  (`tools/agendas.py`) and its weights in disputes. A coup, a suspended constitution or a lost war can change it.
- Elections, coups, movements and strikes use the game's own random effects (`random_list`, `ai_chance`), weighted
  by popularity and stability, so governments do change. That is why games already differ.

**Recommendation: 2a**, with question 5 as the switch for players who want otherwise. The standards checklist asks
that "the AI's default path matches the history", and the balance targets were tuned on that behaviour.

## 3. Expansion requirements

| Option | What it means |
| --- | --- |
| **3a. Base game alone; expansions add to it** | Nothing requires an expansion. Where an owned expansion's feature does a job better, it is used behind an expansion check. |
| 3b. Require some expansions | Use faction goals and upgrades, intelligence, special projects and the like freely. |
| 3c. Base game only, never expansion features | Simplest to test; loses even the forces players own. |

**What the code does now (3a).** dynamics.md section 11, point 5 already chose this for the dynamics, and the code
keeps to it: the only expansion checks are the starting tank technology (`has_dlc = "No Step Back"` in
`data/nations.toml`) and the naval and air orders of battle under Man the Guns and By Blood Alone, which
`tools/forces.py` keeps from the base game's own US history. The bloc charters use only base-game features
(blocs.md, "Bloc charters", point 5). The Workshop page says no expansions are required.

**Recommendation: 3a**, recorded as settled. It is what the mod already is and what the Workshop page promises, and
in multiplayer it means anyone can join. Any new expansion check must be tested in multiplayer, as dynamics.md says.

## 4. Shared tree first, or one unique tree first?

**What happened.** The shared tree came first (0.2), Texas's tree second (0.7), and nine unique trees follow.

**Recommendation: close it as answered.** No decision is needed; standards section 13 should record what was done.

## 5. A game rule for historical or random AI

Not needed for 1.0. If wanted, here is how it would work and what it would cost.

### Two ways to switch it

| Option | How the host sets it |
| --- | --- |
| **5a. The base game's "historical focuses" setting** | The setting already on the game's rules screen. Script reads it with the trigger `is_historical_focus_on` (in the game's `documentation/triggers_documentation.md`; the base US tree uses it). No new rule or localisation. |
| 5b. A rule of the mod's own | A new file `common/game_rules/dsa_rules.txt` with a rule `dsa_ai_paths` (options `HISTORICAL`, the default, and `RANDOM`), read with `has_game_rule = { rule = dsa_ai_paths option = RANDOM }`. Shown under its own group in the rules screen; needs a name and descriptions in localisation. |
| 5c. No rule | As now. |

The mod uses neither trigger today.

### What "random" would change

1. **Political paths** (`tools/content.py`, where it writes `ai_will_do` at about line 433). Mark the four path roots
   of each tree with a new focus field, for example `path = true`. For those focuses, the generator adds the switch
   to each `modifier` of the `ai_raw` block, so that under "random" the government factor drops away and only the
   base weight is left: `modifier = { factor = 20 has_government = democratic is_historical_focus_on = yes }`. The
   four roots then weigh the same, and the AI picks among those its `available` conditions allow. Roots weighted with a plain `ai = N` need nothing. About 30 lines in
   `content.py`, and `path = true` on the four or five path roots in each of the twelve focus files (the shared
   tree, Washington's and the ten state trees, CAL and VIR included).
2. **Starting agendas** (`tools/agendas.py`, the `on_startup` block). Under "random", each AI state draws its agenda
   with `random_list` from the five starting agendas, weighted towards its dossier's (for example 50 for it and
   12 or 13 for each of the others), instead of taking the one in `data/blocs.toml`. Washington stays "restore". About
   20 lines. A player's state keeps its dossier agenda.
3. **Left alone:** elections, coups, movements, strikes and secessions are already chance-driven; disputes follow the
   agenda, so they change with it.

### Cost and risks

- **Code:** about 50 lines in two tools, the `path` field in each tree file, a check in `content.py` that every tree
  marks its roots. Half a day.
- **Testing:** one observer run under "random" to 1945, against the same balance targets, and the multiplayer test
  run once with the setting changed. Game rules and the historical focus setting are the host's and stay in sync.
- **Risks:** whether `is_ai` is already true for every AI state at `on_startup` in a multiplayer game must be
  checked, or a player could get a random agenda. Random agendas will put "expand" on small states that cannot use
  it, so the weights should stay towards the dossier. The trees were balanced on their historical paths, and
  random runs will reach paths that have had less testing.

**Recommendation: 5a after 1.0, or not at all.** If wanted, use the base game's setting rather than a new rule:
players already know it, its default ("historical" on) leaves today's behaviour unchanged, and it costs no
interface work. It should not delay 1.0, because it adds a second set of balance runs; schedule it with the first
release after 1.0.

## Other open points the user may want to settle with these

Not in standards section 13, but left open by the design notes and the roadmap:

- **Foreign nations in American blocs** (dynamics.md section 8): open by decision after 0.8; revisit if a foreign
  member brings a great power's war to America in the 1.0 runs.
- **States in a great power's faction fighting the American wars** (roadmap, 0.7, "Open").
- **Connecticut's governor portrait** (roadmap, 0.9): none in the public domain yet; 1.0 ships without one unless one
  turns up.
