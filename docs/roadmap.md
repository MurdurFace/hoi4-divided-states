# Roadmap: 0.7 to 1.0

Status: **agreed 21 December 2026**, after the 0.6.0 release. It replaces the release order in the
README's "Roadmap for the first release" and in [design/dynamics.md](design/dynamics.md) section 10, which put
Washington's tree in 0.7.

**1.0 means the lower 48 are finished as a game:** every system the design notes promise is built and balanced,
Washington and ten states have their own trees, every other state meets the shared-tree standard
(below), and the whole passes observer and multiplayer tests. Alaska, Hawaii, Canada, Mexico, the Caribbean and
the Pacific stay later expansions, as the README's scope table says.

**The ten state trees before 1.0:** Texas (0.7), Louisiana (0.8), Georgia and Ohio (0.9), New York and Pennsylvania
(0.10), Illinois and Michigan (0.11), California and Virginia (1.0). The first five are the most game-changing starts
(dynamics.md section 10); the next five are the tier 1 and 2 states whose dossiers ask for a full tree, so every
regional power has its own by 1.0. Version numbers run 0.9, 0.10, 0.11, then 1.0.

Each release follows the same pattern: build on branches, merge into `dev/0.x.0`, observer runs until the targets
hold, then release. Targets are in [standards.md](standards.md) section 3 and [design/dynamics.md](design/dynamics.md)
section 10.

## 0.7: the regional map (released 21 December 2026)

Built on four branches and merged into `dev/0.7.0` on 21 December 2026, none tested in game yet:

| Work | Branch | Design |
| --- | --- | --- |
| Large states split into regions; dispute stakes cut out of the map as regions | `claude/dev-0-7-0-8bfab5` | [design/regions.md](design/regions.md) |
| Six secession movements (Absaroka, Jefferson, Sequoyah, Iron Range, Egypt, New York City) and the Navajo as a nation, designed only, not built (moved to 0.8); Native research | same | [design/movements.md](design/movements.md), regions.md section 8 |
| Consolidation: wars settle disputes, defeat accumulates from 1940, the Compact stands aside from members' border wars, admission to the Union by consent | `claude/dev-0-7-consolidation-2c1237` | dynamics.md section 12 |
| The first unique tree: Texas, and `shared_focus` support in the generator | `claude/dev-0-7-texas-tree-b7fce7` | design/TEX_tree.md |
| Mexico and Canada research (dossiers and a foreign disputes design, nothing built) | `claude/dev-0-7-mexico-canada-f00503` | design/foreign.md |

**Targets:** some annexation or subjugation after 1940 but no state holding more than a
quarter of the lower 48 by 1945; dispute wars still two to three a year; the Compact no longer turning border wars
continental; the world-war fronts between states in the Allies and the Axis kept in check.

**Observer runs** (21 December 2026, all to 1942 to 1944, no Divided States errors in error.log):

| Run | To | What it found | Fixed |
| --- | --- | --- | --- |
| 0.7a | March 1942 | Crashed on day one twice: a split region's air base sat outside it. Then wars ended with no result, and the Compact's leader changed to Oklahoma | Building sites kept inside their region; Washington takes back the Compact's lead monthly; dispute wars move territory on the lines as they stand |
| 0.7b | November 1944 | Compact wars ended within days (Washington, as war leader, made the peace); readmission at the armistice failed; joiners got a fresh year, so the Compact was at war June 1941 to 1944 | Members leave the Compact for a dispute war and are readmitted once at peace; the war limit counts from the first declaration |
| 0.7c | December 1944 | Everything above working: readmission, Washington's lead, the stalemate peace, the AI-only capitulation guard, and three states made subjects (Michigan, Idaho, Kentucky) | Readmissions now logged |

Wars outside the disputes now end, while no player is in them, on stalemate after six months or on the lines as
they stand after two years (the second never fired in 0.7c), and a capitulation is a white peace. The Compact backs
members' wars outside the disputes, attacking or defending, by design. In 0.7c each such war ended within about three
months; Indiana in the Allies and Kentucky in the Axis fought each other and the Pacific Union, and the stalemate peace
ended those too.

**Against the targets, after 0.7c:**
- **Secessions:** not testable. The six secession movements are designed ([design/movements.md](design/movements.md),
  "Secession movements") but were never built, so 0.7 has none. Moved to 0.8, with the target.
- **Subjugation after 1940:** met, three subjects; no state near a quarter of the lower 48.
- **Dispute wars:** six in 1937, then three, two, none, two, none, none. Below target after 1940, because a war
  settles its dispute for good for the winner and the loser waits five years, and most other disputes end in a compact.
- **The Compact:** dispute wars stay between the two parties. Wars outside the disputes still draw in the whole Compact,
  but end within months.
- **Open:** a few unexplained drops of 8 to 12 points in Washington's legitimacy in 1942 (no logged cause); the two-year
  settlement untested; whether a state in a great power's faction should fight in the American wars at all.

## 0.8: Washington and its neighbours (released 21 December 2026)

Built on three branches and merged into `dev/0.8.0` on 21 December 2026:

- **Washington's own tree and nation** ([design/FED.md](design/FED.md)): the succession crisis and its five paths,
  the three acts, Federal Pay, federal claims, the autonomy ladder for Compact members and a short Reconstruction
  tree, with real leaders, advisors, generals and admirals from a new D.C. dossier.
- **Foreign disputes with Mexico and Canada** ([design/foreign.md](design/foreign.md)): fifteen disputes on the
  mod's own war goals, Canada acting through Britain, and Mexico's Cárdenas-Calles civil war.
- **Louisiana's tree** ([design/LOU_tree.md](design/LOU_tree.md)), with generic support for real characters.

**Observer runs** (21 December 2026):

| Run | To | What it found | Fixed |
| --- | --- | --- | --- |
| 0.8a | January 1943 | Washington stuck at 15 recognitions and never proclaimed; 16 errors from characters recruited outside the history files; few wars after 1940, the loser of a war waiting five years; the foreign disputes' log named no countries; Moseley could lead Washington and Georgia at once | Washington's envoys; the loser waits three years; every character recruited at start, with an arrival effect to give it its roles later; countries named in the log; Moseley serves one or the other |
| 0.8b, first start | February 1936 | Six of the thirteen arrival effects rejected on loading | Written in the form the base game's own take |
| 0.8b | January 1943 | No Divided States errors. Stimson's succession; the envoys brought in Arkansas and Montana and Washington proclaimed in September 1938; Maryland and Louisiana pressed their lost disputes again after three years; California won the first foreign dispute, against the Callista junta; Washington state's war on Idaho drew in both blocs and ended at the two-year limit, the settlement's first firing; Washington's falls in legitimacy came from its offers of admission | Offers of admission logged when made |

Foreign nations join the American blocs through the base game's diplomacy (Mexico in the Compact, five in the
Columbia Federation). Kept by decision; dynamics.md section 8 records the rule that would limit them to the Americas.

**After 0.8b:** six regions changed hands by 1943 and no state was annexed or made a subject; Washington proclaimed
in 1938 and did not reunify; the legitimacy falls left open in 0.7 are explained.

**Moved to 0.9, not built in 0.8:**
- **The secession movements and the Navajo** ([design/movements.md](design/movements.md), "Secession movements";
  regions.md section 8). Target: zero to two secessions per observer run, though more is acceptable when AI hosts let regions go
  (0.9c). Built in 0.9 (below).
- **Balance questions left by 0.6** (regions.md section 10, questions 4 and 5): extremist movements growing where
  they are out of power, so demands for power can happen; Washington's legitimacy pace against FED.md section 7's
  targets.

## 0.9: people and politics (released 22 December 2026)

Six branches merged into `dev/0.9.0` on 21 December 2026 (characters, events, the left's road and movements in
politics, bloc charters, Georgia's tree, Ohio's tree), then the secession movements and the Navajo nation and two
governor portraits.

- **Real leaders after a change of government**, for every state and ideology, from the dossiers (standards section
  8). Today the game invents them. This is the largest research task left: leaders, about six advisors and three to
  six generals per state.
- **Historical events**: three to six per state from each dossier's timeline (standards section 7), as a shared
  event library driven by data, so states without a unique tree get them too.
- **The left's own road to power**: councils and general strikes, alongside the coups.
- **Movements in politics**: the shared tree's political paths drawing on movement strength; movement leaders as
  advisors; movements pulling a state towards a bloc (Share Our Wealth states towards Louisiana's league).
- **Bloc charters** ([design/blocs.md](design/blocs.md) section 7.2): articles a founder chooses (customs union,
  joint Guard command, shared currency, mutual defence), and the remaining fault lines (a larger neighbour's pull,
  resources).
- **Governor portraits**: South Carolina (Johnston) and Arizona (Moeur) added. Connecticut (Wilbur Cross) has none: Commons holds only CC BY-SA and CC BY
  photographs of him and the Library of Congress has none, so he keeps the generic portrait until a public-domain
  one turns up.
- **The secession movements and the Navajo** ([design/movements.md](design/movements.md), "Secession movements
  (0.9)"; [design/regions.md](design/regions.md) section 8, "Built"): six movements (Absaroka, Jefferson, Sequoyah,
  the Range, Egypt, the Free City of New York) that can take their regions out as new nations, and the Navajo nation
  at start. Tuned on a model for zero to two
  secessions per observer run (about one run in five with one); the observer runs should count the `secession` log
  lines.
- **Georgia's and Ohio's trees** (Talmadge; the Columbus Restoration). Georgia's is designed in
  [design/GRG_tree.md](design/GRG_tree.md).

**Observer runs** (21 and 22 December 2026):

| Run | To | What it found | Fixed |
| --- | --- | --- | --- |
| 0.9a | March 1944 | Members of the regional leagues could never join the Union Compact; Ohio's later leaders promoted before they existed | League members may join the Compact; Ohio's leaders brought in first |
| 0.9b | August 1939 | No movement ever demanded power; disputes given up and standoffs abandoned too readily; the Compact's pull too strong; seceded leaders had no portrait | Lower demand thresholds; fewer surrenders without war; a weaker Compact pull; a portrait for the first leader |
| 0.9c | December 1944 | Washington never proclaimed (its political power stayed under 100); dispute wars folded into wars already running; Michigan's Axis war ran from 1939 into 1942 with no clock; five secessions, kept by decision | A cheaper proclamation; escalation needs a target at peace; a clock for any war between states, and states released from wars the world war swallows |
| 0.9d | July 1941 | Washington proclaimed and lost the war of the restorations to Ohio in three months, and the white peace left it untouched; one dispute settled twice | The loser of the restorations' war annexed; only the first answer settles a dispute war |
| 0.9e | August 1943 | No Divided States errors. Washington proclaimed in 1938 and grew its Compact to 13; Ohio refused the restoration in 1938 and declared war only in 1943; Texas beat the Mexican junta; Alabama overrun three times without consequence; Colorado annexed New Mexico by an unexplained path; the stalemate rule ended the restorations' war | Annexation after an overrun, in place of the defeat count; the restorations' war out of the stalemate rule |
| 0.9e, from its last save | January 1945 | The restorations' war ran to the two-year limit and was settled there; with forced collapses, Washington annexed Ohio, and Maryland's overrun was measured correctly but blocked by the winner's stability floor | The floor dropped; each capitulation logs what it measured |

**After 0.9e:** the overrun rule is checked in code and in forced tests, not yet in an ordinary run. How New Mexico
was annexed in 0.9e is still unexplained; the new log line should show it next time.

## 0.10: the industrial North

- **New York's and Pennsylvania's trees**: the two largest states, with machine politics, the industrial unions and
  the Atlantic yards.
- **The shared mechanics their trees lean on** where the shared library still lacks them (standards section 9:
  machine politics, inherited federal installations), so other states gain them too.
- An observer run with the two largest states on their own trees, to check that no tier 1 state runs away.

**Status:** merged into `dev/0.10.0` on 22 December 2026, not yet tested in game: New York's tree and the shared
machine politics mechanic ([design/NYK_tree.md](design/NYK_tree.md), [design/machines.md](design/machines.md)), and
Pennsylvania's tree with the inherited federal installations ([design/PEN_tree.md](design/PEN_tree.md),
[design/installations.md](design/installations.md)).

## 0.11: the Great Lakes

- **Illinois's and Michigan's trees** ([design/ILL_tree.md](design/ILL_tree.md), [design/MCH_tree.md](design/MCH_tree.md)):
  Chicago and downstate, the Black Legion, the auto plants, the Upper Peninsula and the Great Lakes Council. Merged
  into `dev/0.10.0` with New York's and Pennsylvania's on 22 December 2026, so they ship in 0.10; untested in game.
  Illinois's machine is the shared one, as the Kelly-Nash organisation.
- **Follow-ups from the observer runs** of 0.8 to 0.10, before the final balance pass.

## 1.0: the lower 48, finished

**Released 22 December 2026**, with everything built for 0.10 and 0.11 in it, ahead of the full test: seven observer runs
(0.10a to 0.10g) found faults that were fixed, but no five on one version, and there has been no multiplayer test. The last
two fixes, after 0.10g, have not been run in the game. [testing_1_0.md](testing_1_0.md) still holds for the first update.

- **California's and Virginia's trees** (the Pacific fleet; the Byrd machine and Norfolk), the last two of the ten.
  Built and merged into `dev/0.10.0` on 22 December 2026 ([design/CAL_tree.md](design/CAL_tree.md),
  [design/VIR_tree.md](design/VIR_tree.md)), so they ship in 0.10; untested in game.
- **The shared-tree standard** (below) met by every state without a unique tree. Met on 22
  December 2026, apart from the observer run ([shared_standard_audit.md](shared_standard_audit.md)); tools/check.py
  keeps it met.
- **A full balance pass**: at least five observer runs to 1945 meeting standards section 3 (no state annexed before
  mid-1937; every tier 4 and 5 state past 1938 in half the runs; no state over a quarter of the lower 48 by 1940),
  dynamics.md section 10 and FED.md section 7.
  One plan covers the runs, the multiplayer game and the screenshots: [testing_1_0.md](testing_1_0.md), with a recorder
  (`tools/observe.py`) and a scorer (`tools/score_run.py`).
- **Federations and giants** ([design/federation.md](design/federation.md)): leagues that become nations by consent from 1940, and
  states that league together or arm when a neighbour outgrows them. Built on 22 December 2026 after the 0.10a run, where
  the map settled by 1942; first run in 0.10b, where five states federated.
- **A multiplayer test** with several players: no desyncs, no event deciding for a player.
- **Standards section 13's questions**: settled on 22 December 2026, with the reasons in
  [decisions_for_1_0.md](decisions_for_1_0.md).
- **Workshop page**: in-game screenshots, images, the description rewritten for 1.0; README and CONTRIBUTING brought
  up to date.

## After 1.0

Agreed on 22 December 2026, after the 1.0.0 release. It all stays one mod: the regions share the same countries, events and
map files, and two mods that change the same file cannot both load.

| Release | Theme | What is in it |
| --- | --- | --- |
| **1.0.1** | Repairs, and the first players' requests | **Released on 22 December 2026.** The two fixes made after 0.10g and the independent Philippines; Washington's conventions; two of the five counted runs, with the other three and the multiplayer test still to come ([testing_1_0.md](testing_1_0.md)); a stronger Civil Rights movement; more units, new decisions, better focus rewards and nations formed by conquest (below) |
| **1.1** | The World Without America: the Pacific | Japan, the Philippines and China ([design/world.md](design/world.md)); five movements for rights and self-government. **Released on 23 December 2026**, after runs 1.1a to 1.1c; the multiplayer test is still to come |
| **1.2** | Canada | Ten playable provinces, then ten breakaways and free cities and Columbia in 1.2.1, all with their own trees ([design/canada.md](design/canada.md)). **Released on 23 December 2026**, 1.2.1 included; the runs are in [testing_1_2.md](testing_1_2.md) |
| **1.3** | Local companies | Eight companies of its own for every state and province, and one home firm each that can rise ([design/state_companies.md](design/state_companies.md)). **Released on 23 December 2026**; the run is in [testing_1_3.md](testing_1_3.md) |
| **1.4** | The World Without America: the rest | Britain, France, Germany, the Soviet Union, Mexico's AI and Latin America; historical or random AI, Washington's recognition campaign and a three-sided war in Mexico. **Released on 24 December 2026**; the runs are in [testing_1_4.md](testing_1_4.md) |
| **1.5** | Alaska, Hawaii and the Pacific islands | Built and tested: Hawaii ([design/HAW_tree.md](design/HAW_tree.md)), Alaska ([design/ALK_tree.md](design/ALK_tree.md)), Guam and Samoa. **Released on 25 December 2026** |
| **1.6** | The other half of the map | Focuses for the 23 states that had none: four regional branches ([design/regional_branches.md](design/regional_branches.md)) and trees for Arizona, Connecticut, Florida, Kansas and Maryland; 102 real officers of 1936 ([design/officers.md](design/officers.md)); real names for divisions ([design/unit_names.md](design/unit_names.md)); news, cables and orders in the style of the time. Built and tested; the runs are in [testing_1_6.md](testing_1_6.md). **Released on 26 December 2026** |
| **1.7** | New breakaways | Superior, Franklin, Lincoln and Chicago, each with its own tree; federations that can split ([design/breakaways_1_7.md](design/breakaways_1_7.md)). A federation chooses what it is for. Leagues a player founds, peace conferences led by the players, protection for threatened states, and a panel for what a new country needs first ([design/works.md](design/works.md)); for 1.7.1 every rule of the mod with a number or a ladder has a panel drawn with bars and buttons, built and tested ([design/panels.md](design/panels.md)). Built; the runs are in [testing_1_7.md](testing_1_7.md) |
| **1.8** | The long game | Something to do after 1945: a contest over who is the Union's heir, the end of the war economy, late focuses; the common front against an overseas army ([design/common_front.md](design/common_front.md)). Both are on `dev/1.8`, and have run together in five games to January 1955 ([testing_1_8.md](testing_1_8.md)) |
| **After 1.8, not yet numbered** | Foreign focuses without America | Base game focuses of other countries that lead nowhere because America is gone, China, Britain and the Philippines first (chosen by the user on 1 January 2027; still to be planned). The list with a proposed fix for each is [research/foreign/world_audit.md](research/foreign/world_audit.md) |
| **2.0** | The Caribbean | Puerto Rico, Cuba, Hispaniola and the Canal |

**1.0.1, the first players' requests.** From friends playing solo on 1.0.0, Virginia among their states. Built before the five
counted runs, so that the balance is tested once.

All of it is built and none of it has been run in the game yet.

- **More units to command.** Guard regiments stand alone, and every state has one or two small militia units (**invented**).
  Nearly all start with three or more ([design/dynamics.md](design/dynamics.md) section 3.6).
- **Four decisions for every state:** Raise a Regiment, Call for Volunteers, Address the Legislature and Call in Favors (same section).
- **Focuses that leave something behind.** 12 on the shared tree and 224 in the state trees now take a step on one of eight
  shared spirits (`tools/growth.py`), three steps at most, or move a movement.
- **Nations formed by conquest** ([design/federation.md](design/federation.md) section 3).

**From the players' talk** of 22 December 2026:

- **Georgia turns fascist in most games,** by a coup in six of the seven 0.10 runs. The user is fine with that, so it stays.
- **Choosing should cost something.** At 70 days a focus, a player finishes about 20 before 1940, so a tree should make them specialise.
  A test for the trees of 1.2 and 1.6: could a player take everything worth having?

**1.0.1 and 1.1, movements for rights and self-government** ([design/movements.md](design/movements.md), "Planned: rights and
self-government"). Minority groups are in many trees and events, but only Civil Rights and Sequoyah speak for them in the
movement system, and Civil Rights can demand nothing. It is repaired in 1.0.1. Five more are researched and built with 1.1,
where China and the Philippines already look to their communities in the American states.

**The Giant Wakes, first quarter of 2027.** Paradox has announced an expansion that reworks the United States, Canada and the Caribbean. Its free
patch changes files this mod replaces, so a release of ours should follow it soon after, whichever version is due then. Until then players can
stay on the earlier game version through Steam's beta branches.

**1.4, historical or random AI,** is switched by the base game's "historical focuses" setting
([decisions_for_1_0.md](decisions_for_1_0.md), question 5), and is built, as is the rest of the release ([design/world.md](design/world.md)
section 10). With the setting off it needs its own balance run and multiplayer check.

**1.8, the long game.** Moved behind 1.7 on 23 December 2026. Its test runs have to reach 1955, which takes about three times as long as
a run to January 1945, and nothing in 1.4 to 1.7 needs it. Coming last, it is also tested once against the finished map: the trees of
1.6 and the federations that can split in 1.7. The provinces got late focuses of their own on 29 December, and everyone a
program to choose each year, for the 1950s.
Built on 28 December 2026 on `dev/1.8`: the states rally when an overseas power takes American ground
([design/common_front.md](design/common_front.md)), also when a state brings a foreign army in as its guest, and a country annexed by the invader's ally comes back. The long game was merged the same day.

**Test runs, from 1.3 on.** One observer run to January 1945 for each release, about 35 minutes, and another after any fix that
changes the balance. The game can run by itself in the background with its own user folder, so nobody has to sit with it, but this machine has
memory for one game at a time. What a run cannot show is looked at by hand: pictures, texts and the layout of new trees.

| Release | Runs to January 1945 |
| --- | --- |
| 1.3 | One |
| 1.4 | One with historical AI on, two with it off, which has never been tried |
| 1.5, 1.6, 1.7 | One or two each; four for 1.7.1 |
| 1.8 | Two to January 1955 |
| 2.0 | Two, and a look at the subjects it touches |

**1.5, the islands and the north.** Built on 23 December 2026, tested on 24 and 25 December. **Hawaii** ([design/HAW_tree.md](design/HAW_tree.md),
from the plan in [design/hawaii.md](design/hawaii.md)): a famine from the first day, and five interests to balance: sugar companies,
garrison, statehood supporters, royalists and unions. A powerful, angry one can start a civil war, the outer islands can leave
together, and a restored kingdom has two roads, one of which takes up the confederation of 1887. Land reform is its theme. The map
state is split into four. **Alaska** ([design/ALK_tree.md](design/ALK_tree.md)) has a tree of 54 focuses. **Guam and Samoa** have
leaders, spirits, events and decisions, and no tree. The ideas for Hawaii are TheMetalWaffle's, to be credited in the Workshop
description and change note when it ships. Still wanted: readers from Hawaii.

**1.6, by region** ([design/regional_branches.md](design/regional_branches.md)). Twenty-three trees would have been slow to
build, and many of these states are absorbed early. So 18 of them share four regional branches on the shared tree (New
England, the Plains, the Mountain West and the Deep South), and five have trees of their own: Maryland, Florida,
Connecticut, Kansas and Arizona. All of it is built, and has been through six full games. Nebraska is the next candidate for
a tree.

**1.6, texts that read like papers of the 1930s.** New texts follow [writing_standard.md](writing_standard.md) from the start. Of the
old ones, World News is rewritten first, then the events between governments and those about troops. Most focuses and spirits stay
plain narration and are only trimmed where a closing line adds nothing.

**1.6, the officers of 1936.** Done for every state ([design/officers.md](design/officers.md)); the plan was: find the people who really commanded the units and posts we start with, and give each a short, true
service note. The Guard's senior officer in each state comes first, then the commanders of regiments already in the mod, then Regular
Army posts such as Chilkoot Barracks, whose commander we have not found. Try three or four states first, Alaska among them, and see how
much turns up before doing all 48.

- **Sources first listed:** Clay's *US Army Order of Battle, 1919-1941*; the Army List and Directory near January 1936; the
  Official National Guard Register, state adjutant generals' reports and Guard yearbooks; the Official Army Register; Cullum's
  Register; local newspapers; the censuses of 1930 and 1940; unit rosters at the National Archives.
- **Rules:** a sourced birth date, death date and post in 1936 for everyone, and no one we cannot confirm. They are written as soldiers: no
  invented politics or misdeeds. Officers follow their home states. Photographs only where the rights are clear.
- **Unit names** (done, except Idaho and Nevada; [unit_names.md](design/unit_names.md)). The same records name the
  regiments: give every state a list (`common/units/names_divisions`), each real name with a line of history, invented names last, and
  no Confederate units. Alaska's are ready in [its dossier](research/us/ALK.md): Chilkoot Barracks, the 297th Infantry, the Alaska
  Scouts, the Territorial Guard, and four invented Division Rifles.
- **For Alaska:** Major Marston of the Territorial Guard could join with that focus, if we can establish where he was before 1942.

**1.7, what a federation is for.** Luigi IV von Limingly suggested in a Steam comment on 25 December 2026 that regional nations be
a stepping stone to something larger, and is to be credited in the 1.7 change notes. A league can already become one nation, by consent from 1940 or by conquest from 1938
([design/federation.md](design/federation.md)), but then has little of its own to do. Its leader now chooses one direction.
Built as in [design/federation_directions.md](design/federation_directions.md):

- **Rejoin the Union:** the whole region enters together, on terms agreed with Washington or Columbus.
- **Lead a new Union** of its own, as Ohio can.
- **Stay a separate nation**, and build a looser confederation with its neighbours.

A revived Confederacy is a different thing and not part of this. It is likely for a later release, not yet placed (27 December 2026):
a narrow path, perhaps at the end of the fascist branch of some Southern states. [lore.md](lore.md) allows it under the portrayal rules, and
[design/blocs.md](design/blocs.md) lists what it has to cost. The panel Our Federation already has a place for a fourth road.

**1.7, from the first multiplayer match** (agreed on 26 December 2026; the notes are in
[multiplayer_notes_1_6_1.md](multiplayer_notes_1_6_1.md)). 1.6.2 is merged first, except for the short focuses, which do not need it.

- **Short focuses:** a 70-day focus that gives only a little takes 35 days (`tools/small_focuses.py`). Number 10.
- **Conquered land** (built 27 December 2026, `tools/conquest.py`): home rule makes a conquered region give more manpower and comply
  sooner, and at 35 compliance any state can take it in as a core. A league's nation needs 25 for its own regions. Number 27.
- **Clearer panels:** each says what raises its number, what comes next and what it costs. Numbers 3, 6, 12, 14, 18, 20 and 22.
- **Player-led peace conferences:** see below. Number 23.

Left until after 1.7: border skirmishes, the all-volunteer army, a Union founded at Philadelphia, and the missing military staff.

**1.7, new breakaways** ([design/breakaways_1_7.md](design/breakaways_1_7.md)). Superior and Franklin have no basis in the 1930s,
so each sleeps until its state gives it a reason. Lincoln and Chicago, asked for in the 1920s, start awake and weak. A player
who loses a region to one of the four may go with it. A member that entered a federation by consent may ask to leave if it is
badly treated, and the federation decides. The design note lists six choices for the user.

**In every release:** a batch of portraits, which nearly every tree's notes still ask for, and small items from those notes, such
as the forts and arsenals missing from the installations list.

**Not planned:** Mexico as a full rebuild, navigable Great Lakes, and a ship-by-ship fleet list. The wartime removal of
Japanese Americans needs its own careful review before anyone writes it.

**Player-led peace conferences** (asked for on 26 December 2026, during the first multiplayer match; built
for 1.7 in `tools/peace.py`). Where players win a war, the players divide the spoils and their AI allies ask for nothing against them. Written by us
from the game's own peace files, not copied from the Workshop mod Player-Led Peace Conferences, which that match used.

- First the fault it must rest on: a state that surrenders to AI winners alone stays occupied for good
  ([multiplayer_notes_1_6_1.md](multiplayer_notes_1_6_1.md), number 16).
- Cover the wars that mod leaves out: a player who loses to AI countries alone gets a real settlement.
- Wars among AI countries keep our own rules.
- Decided on 26 December 2026: it is always on, with no game rule to switch it off; it covers the whole world, not only North America;
  and players' demands cost 1% of the normal price, as in that mod.
- Tested on screen on 27 December 2026 with one player as a winner beside an AI ally, with and without that mod loaded: the ally asked
  for nothing, and all four regions of Utah cost 4 points. Not yet tested: several players at one conference, and a player who loses.

**Leagues the player founds** (asked for on 26 December 2026, after the first multiplayer match; built for 1.7 in `tools/leagues.py`,
with a decision for the permission. Still open: the regional leagues whose names use a word that means something else). The user:
"I want players to be able to found their own faction/alliance/bloc/league, name it, invite other countries to it, etc. The mod
currently feels a bit convoluted in this area." Today only 15 or so leading states can found a league, by one focus, with a fixed
name. Every other state can only join, and Create Faction stays gray all game.

- **The game's own tools first.** A player founds a league with Create Faction, types its name there, and invites countries from the
  diplomacy screen, as in any other game. Ours adds to that and never replaces it.
- **Any state may found one.** A shared focus open to all, early and short, gives the permission. A state alone in the world is the
  case to serve, so no rule about being the leading state of a region.
- **Any country may be invited,** in America or outside it. The other side still decides for itself.
- **The same features for every league:** the charter, inviting the free states on its borders, proposing one nation. They follow the
  founder's mark, not the league's name, so a league made with the button only needs that mark.
- **Naming a federation.** The nation a self-named league becomes needs a name of its own. A script cannot read what the player
  typed as a country's name, so offer three or four for the region.
- **AI states** keep the regional leagues and their names.
- **One word, one meaning.** League: an alliance of states (the game's faction). Compact: Washington's league only. Federation or
  Commonwealth: a merged nation only. Settlement: the end of a border dispute. Built for 1.7.2: the Oil States
  League, the Hudson League, the Deseret League, the Columbia River League, the New England League, the Farm Belt League, the Rocky
  Mountain Pact and the Pacific Coast Pact, and "league" for "bloc" in the game's texts. A deal between two states over a river or a city
  keeps the word compact, as in the 1930s.
- **Say it in the game:** the first league focus tells what a league is, what it can become and what comes next. Built for 1.7.2.
- To test: whether a league made with the button can be given the founder's mark; whether the AI answers an invitation sensibly;
  with and without the DLC that adds the larger faction screen.
- Decided on 26 December 2026: no limit on how many leagues there are, how small they are or whom they drag into a war. In the user's
  words, "If players want a bunch of tiny wars and entangling alliances, that's their prerogative."

**Done in 1.7.2:** the clearer league names, Columbus's gauge, militia names, texts for each movement, an explanation on every panel number,
Rhode Island's border (`data/borders.toml`) and the [guide on Steam](workshop/guide.md). **Left for later:** balance fixes from players' reports.

## The shared-tree standard

Writing a unique tree for every state is not realistic before 1.0, so a state on the shared tree is finished when
it has, from its dossier: two to four starting spirits with ways out (done since 0.3); its agenda, disputes and
movements (done); real leaders for each ideology it can reach, advisors and generals (0.9); three to six historical
events (0.9); and no errors in an observer run. The full checklist in [standards.md](standards.md) section 12 stays
the bar for unique trees.

## Decided

1. **Ten state trees plus Washington before 1.0** (Washington plus five was the alternative), which adds 0.10 and 0.11.
2. **Washington's tree in 0.8**, with people and politics in 0.9.
3. **Alaska and Hawaii after 1.0.**
