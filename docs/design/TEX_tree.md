# The Texas focus tree

Status: **first version built, untested in game.** The first state-specific tree, in
[data/focus/TEX.toml](../../data/focus/TEX.toml), with spirits in [data/ideas/TEX.toml](../../data/ideas/TEX.toml) and
events in [data/events/TEX.toml](../../data/events/TEX.toml). Sources: the Texas dossier
[docs/research/us/TEX.md](../research/us/TEX.md), cited below as [TEX n] for its numbered sources and
"TEX section n" for its sections. Rules: [standards.md](../standards.md), [lore.md](../lore.md).

Texas is tier 2, leader of the Oil Compact bloc, with the `expand` agenda, the traits `federal_installation`,
`jim_crow` and `emergency_rule`, and oil, aluminium and a naval base read from the game files. It starts with
three state spirits: The Centennial Year, The Hot Oil Problem and Solid One-Party State.

## 1. What Texas keeps and what it replaces

The tree keeps whatever the shared tree already does well and every state needs, and replaces the parts where
the dossier has something specific to say.

| Shared area | For Texas | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by the Second Republic: four Texas paths | The dossier names real factions for three of the four ideologies (TEX section 2) |
| Economy: recovery, money, factories, research (20) | **Kept**, less Black Gold and State Refineries | The Great Collapse answer is the same for every state; oil is Texas's own story |
| Military: the Guard to a state army (17) | **Kept**, less the four air focuses | The Guard path is shared; Texas's air claim is unique (TEX section 4) |
| Foreign policy: blocs, Washington (13) | **Kept**, less Old Claims | The bloc and Washington mechanics must stay identical across states; the Republic's claims replace the generic one |
| Agendas (15) | **Kept** | Driven by tools/agendas.py; the tree must follow agenda changes |

Kept from the shared tree, then: the recovery chain that removes The Great Collapse (Emergency Relief, Reopen the
Mills, The Slump Ends), money and the state bank, the factory and research focuses, the Guard and the navy (Texas
is coastal), the regional conference that creates the Oil Compact, Recognise or Reject Washington, and the
agenda branches. Seven hidden shared focuses: Black Gold, State Refineries, A State Air Service, Pursuit
Squadrons, Attack Squadrons, Old Claims and (as now, by trait) the farm, machine, mining, steel and dockyard
branches.

Size: about 62 new focuses plus about 41 shared ones visible to Texas, roughly 100 in all, within the standards'
80 to 120 for a unique tree. About half are reachable in one game, because the four political paths and three
other choices are mutually exclusive.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. Every focus gets an AI weight; the AI's default path
follows the history: Allred's reform path, the Railroad Commission, the Fort Bliss cavalry, Chennault, and the
peaceful settlement at Denison.

### 2.1 The Second Republic (politics, 27)

The root replaces The Union Is Gone. Four mutually exclusive paths follow, each with at least six focuses, ending
in a change of government and a spirit. They call the shared movement effects (`dsa_movements_boost_*`,
`_suppress_*`) as the shared paths do.

| Focus | Effect | Source |
| --- | --- | --- |
| **The Second of March** (root, 5) | 50 PP, +5% stability. Proclaims the Republic on the centenary of independence | [TEX 55][TEX 7]; 2 March 1836 and its centenary |

**Reform (democratic): Allred, Maverick and the LULAC founders.**

| Focus | Effect | Source |
| --- | --- | --- |
| The Allred Programme | +10% democratic, movement boost | Allred, reform governor and former prosecutor [TEX 1] |
| The Department of Public Safety | +5% stability, 50 PP | Rangers and Highway Patrol merged in 1935, merit hiring [TEX 46] |
| End the Pardon Mill | +5% stability, -5% non-aligned | Ferguson's nearly 4,000 pardons; pardon power removed 1936 [TEX 9] |
| Rangers Under Law | +5% stability, +5% democratic | Porvenir 1918 and the Canales inquiry of 1919 [TEX 72][TEX 46] |
| Open the Primary | Removes Solid One-Party State; adds the shared Franchise Restored spirit; -5% stability; tooltip on neighbours' backlash | Nixon v. Herndon, Nixon v. Condon, Grovey v. Townsend [TEX 71][TEX 47] |
| One School System | Spirit: research speed +3%; -3% stability once | LULAC's Salvatierra suit, 1930 [TEX 49] |
| The Constitution of the Second Republic | Democratic government with elections; spirit: The Second Republic's Constitution (+10% stability, +5% PP gain) | the 1836 constitution as precedent [TEX 55]; invented |

**Fergusonism (non-aligned): Ma and Pa Ferguson, then O'Daniel by radio.**

| Focus | Effect | Source |
| --- | --- | --- |
| The Ferguson Organisation | +10% non-aligned, movement boost | Ferguson faction [TEX 9] |
| Pardons and Patronage | 100 PP, -5% stability | nearly 4,000 pardons [TEX 9] |
| Discharge the Rangers | 50 PP, -5% stability, suppresses the democratic movement | January 1933 dismissal of the serving force [TEX 9][TEX 46] |
| The Lone Star Organisation | Non-aligned government, no elections; spirit: shared The Strong State | invented end state for the faction |
| The Hillbilly Flour Hour | +10% non-aligned, 25 PP; not before 1938, when O'Daniel entered politics | O'Daniel's noon radio show and flour company [TEX 10] |
| Pensions and No Sales Tax | Spirit: +5% stability, +5% consumer goods | O'Daniel's 1938 platform [TEX 10][TEX 4] |

**The Regulars (fascist): Kirby and Muse, written critically.** No real Texas fascist leader existed (TEX
section 2); the path is the business right turned authoritarian, and the entrenchment focus carries the lore's
costs.

| Focus | Effect | Source |
| --- | --- | --- |
| The Southern Committee | +10% fascist, movement boost | Kirby and Muse's committee, outside money [TEX 12][TEX 13]; founding year not printed (unverified) |
| Break the Dock Unions | -3% communist, suppresses the communist movement, -5% stability, no economic gain | Gulf Coast dock strikes 1935 and 1936 [TEX 41]; Muse's anti-union campaigns [TEX 13] |
| The Christian American Association | +10% fascist, 50 PP | Muse's organisation and paper [TEX 13]; founding date unverified, not printed |
| The Regulars Take Austin | Fascist government, no elections; -5% stability | the 1944 Texas Regulars as model [TEX 14]; the seizure is invented |
| Entrench the White Primary | Swaps Solid One-Party State for A One-Party Republic (conscription -15%, factory output -10%, stability -5%), which no focus removes, and 50 PP; neighbours' backlash tooltip. Never efficient | Regulars' white-supremacy plank [TEX 14]; section 9 |
| The Christian American State | +10% war support, army experience 25 | Muse's organisation [TEX 13] |

**The Workers' and Farmers' Republic (communist): a long, hard labour chain.** The party polled 283 votes in 1936
[TEX 3]; the path needs communism above 5% to open and its takeover is not available before 1938.

| Focus | Effect | Source |
| --- | --- | --- |
| Remember the Finck Strike | +5% communist, movement boost | 1933 Finck cigar strike, San Antonio [TEX 15] |
| The Unemployed of the West Side | +5% communist | Tenayuca's unemployed organising in San Antonio [TEX 15] |
| The Gulf Docks | +10% communist, -5% stability | dock strikes 1935 and 1936 [TEX 41] |
| The Pecan Shellers Walk Out | +10% communist, -10% stability; not before 1938 | the 1938 strike, up to 12,000 workers [TEX 15] |
| The Texas Workers' and Farmers' Republic | Communist government, no elections | dossier's country name, TEX section 10 |
| Seize the Ship Channel | Shared Workers' Commonwealth spirit, -5% stability | refineries along the Houston channel [TEX 41] |

### 2.2 Black Gold (oil and the hot oil problem, 8)

Hangs off Charter a State Bank in the kept economy. One three-way choice decides who rules the East Texas field;
each option removes The Hot Oil Problem and puts a different spirit in its place.

| Focus | Effect | Source |
| --- | --- | --- |
| The East Texas Field | +10 oil, 25 PP; requires Charter a State Bank | Joiner's well, October 1930; largest field in the lower 48 [TEX 38] |
| Rule of the Railroad Commission (choice) | Hot Oil → Prorationing: +5% stability, +10% trade opinion, +5% oil | Thompson; the 1931 order and the Market Demand Act [TEX 11][TEX 37] |
| Open the Field (choice) | Hot Oil → Open Production: +25% oil, -5% stability, -10% trade opinion | independents and royalty owners wanted open production [TEX 37] |
| Humble and the Majors (choice) | Hot Oil → Outside Capital: one civilian factory, +10% oil, -5% PP gain | Humble Oil, half-owned by Standard of New Jersey since 1919 [TEX 39] |
| Close the Sabine Crossings | Louisiana, Oklahoma and New Mexico gain +15 opinion of Texas; -25 PP | hot oil run across state lines [TEX 37] |
| Refineries on the Ship Channel | One synthetic refinery, +1 infrastructure | the Houston ship channel refineries [TEX 41] |
| Hughes Tool | Industry research bonus | the roller-cutter bit [TEX 40] |
| Oil Pays the State | Spirit: +10% PP gain, -5% consumer goods | petroleum taxes were over half of state revenue [TEX 37] |

### 2.3 The Centennial (flavour, 8)

| Focus | Effect | Source |
| --- | --- | --- |
| The Centennial Exposition | Turns The Centennial Year into The Second Republic (+5% stability, +5% war support, permanent); costs 50 PP; only in 1936 | Fair Park, Dallas, June to November 1936, the $7,791,000 bid; funded by the state and Dallas alone, per the dossier's lore note [TEX 51] |
| The Hall of Negro Life | +5% democratic, +3% stability | among the most visited exhibits [TEX 51] |
| San Jacinto Day | +5% war support | 21 April holiday [TEX 55] |
| The Lone Star Flag | +3% stability, 25 PP | flag readopted 31 August 1933 with a pledge [TEX 54] |
| Houston, Dallas and San Antonio | One building slot and one civilian factory | the three-city rivalry in the Centennial bidding [TEX 51] |
| The Sage of Uvalde | 100 PP | Garner as elder statesman, lore placement [TEX 17]; dossier judgement 3 |
| Jesse Jones's Bankers' Pool | Requires Charter a State Bank; 10% faster factory construction for a year | the 1931 Houston bank rescue [TEX 18] |
| The Panhandle Dust | Requires Emergency Relief; +5% stability, +2,000 manpower | Dust Bowl out-migration [TEX 7]; Texas lacks the farm-unrest trait, so the shared Farm Relief stays hidden |

### 2.4 Army of the Republic (military, 6)

Extends the kept Guard branch; nothing in the shared military is replaced except the air focuses.

| Focus | Effect | Source |
| --- | --- | --- |
| The Lone Star Division | Army experience 15; spirit for a year: +5% organisation | 36th Division, all-Texas [TEX 20] |
| The Regulars at Fort Sam Houston | Army experience 25 | the 2nd Division less a brigade [TEX 26] |
| The Fort Bliss Cavalry (choice) | Army experience 15, recon research bonus (the base game has no cavalry research) | 1st Cavalry Division at Fort Bliss, 56th Cavalry Brigade [TEX 27][TEX 21] |
| Motorise on Texas Fuel (choice) | Motorised research bonus, 300 trucks | own oil [TEX 38]; invented choice |
| The Camp Bullis Trials | Land doctrine cost -50% once; not before 1937 | the 1937 triangular-division trials [TEX 26] |
| Camp Mabry Depot | 1,000 infantry equipment | Guard headquarters and depot, Austin [TEX 20] |

### 2.5 West Point of the Air (air, 6)

Replaces the shared air service: Texas has the strongest air-training claim on the continent.

| Focus | Effect | Source |
| --- | --- | --- |
| The 111th Observation Squadron | Air experience 15 | Houston Guard squadron [TEX 25] |
| The West Point of the Air | Spirit (dossier spirit 4): +10% air experience gain, faster pilot training; air base +2 | Randolph Field trained nearly every new Army pilot [TEX 28][TEX 29] |
| Chennault's Pursuit School (choice) | Fighter research bonus, air doctrine -50% once | fighter defence [TEX 35] |
| Eaker and the Bombers (choice) | Bomber research bonus, air doctrine -50% once | instrument flight, bombing [TEX 32] |
| Blind Flying at Kelly Field | Air experience 25 | Ocker and Crane's instrument syllabus [TEX 29] |
| An Aircraft Plant at Fort Worth | One military factory; fighter research bonus, or bomber after Eaker; not before 1938 | the 1941 Consolidated plant brought forward, Hughes Aircraft [TEX 42][TEX 40] |

Chennault and Eaker were stationed in Alabama in January 1936 and come to Texas only under the lore's rule that
officers followed their home states; Louisiana may claim Chennault (dossier judgement 6).

### 2.6 The Republic's Claims and the Border (foreign, 8)

Alongside the kept foreign branch. A choice between pressing the Republic's claims and settling the borders gives
the tree its third forced choice beyond ideology.

| Focus | Effect | Source |
| --- | --- | --- |
| The Republic's Borders | Shared Prepared Claims spirit; not before 1937; tooltip pointing to the Disputes decisions | the Rio Grande-to-its-source claim sold in 1850 [TEX 55]; dispute `texas_republic` |
| Remember the Santa Fe Expedition (choice) | +5% war support, army experience 15 | the failed 1841 expedition [TEX 55] |
| The Bridge at Denison (choice) | Event to Oklahoma offering a Red River Bridge Commission: if accepted, a non-aggression pact and +25 opinion both ways; Oklahoma's player decides | the 1931 bridge confrontation [TEX 45]; dispute `red_river` |
| The Oil Compact Quotas | Requires Convene the Regional Conference and faction leadership; 25 PP; members +3% stability and +10 opinion of Texas | Thompson and the 1934 to 1935 compact, recast as still to negotiate per dossier judgement 1 [TEX 11] |
| A Thousand Miles of Border | +25 opinion with Mexico, 25 PP | the border, consulates and exiles [TEX 48] |
| Honour the 1911 Award (choice) | -25 PP; event to Mexico: if accepted, +50 opinion both ways | the Chamizal and the 1911 arbitration [TEX 56] |
| Hold the Chamizal (choice) | +5% war support, -25 Mexican opinion | the same [TEX 56] |
| A Second Texas Navy | Requires A State Navy; one dockyard, navy experience 25; not before 1938. Drawn beside the navy branch | the Republic's navy and Campeche 1843 [TEX 55]; Nimitz of Fredericksburg [TEX 31] |

No focus takes territory or gives a war goal. Claims go through the existing dispute decisions, which already
give the Oklahoma, New Mexico and Mexican players their answers.

## 3. Spirits

New spirits, in a new file data/ideas/TEX.toml: Prorationing, Open Production, Outside Capital, Oil Pays the
State, The Second Republic (from the Centennial), The Second Republic's Constitution, Pensions and No Sales Tax,
A One-Party Republic (the entrenched version of Solid One-Party State), West Point of the Air, One School System,
The Lone Star Division, The Bankers' Pool.

**Approved exception to [standards.md](../standards.md) section 6.** A One-Party Republic is permanent, against the
rule that "every negative spirit has a way out"; the user approved keeping it so on 21 December 2026. The reasons: the
dossier asks the entrenchment path to carry lasting costs (TEX section 10, spirit 3), and Entrench the White
Primary's tooltip warns that no focus removes the spirit before the player takes it. Open the Primary, the only
focus that could lift it, sits on the exclusive reform path.

Changes to the starting spirits in data/ideas/start_TEX.toml: Solid One-Party State is removed by Open the Primary
instead of the shared Restore the Franchise; The Hot Oil Problem by the three oil choices instead of the shared
Black Gold and State Refineries; The Centennial Year by the Centennial Exposition.

## 4. Budget

Factories gained by Texas across the tree: 7 from the kept shared economy (Reopen the Mills 2, Industrial
Expansion 1, A State Arsenal 2, Arsenal of the State 2), plus Humble and the Majors 1 (one of three), Houston,
Dallas and San Antonio 1, the aircraft plant 1 and the dockyard 1: 10 to 11, against the tier 2 budget of 7 to 9.
**Exception proposed:** the oil-choice factory is exclusive and the aircraft plant and dockyard come late (1938),
so by mid-1938 Texas holds 8 or 9. If test games show Texas running away, drop Houston, Dallas and San Antonio to a
building slot only. Free war goals or claims: none; one prepared-claims spirit.

## 5. How the generator supports a state tree

The game's own mechanism for sharing focuses between trees is `shared_focus`: a focus defined once at the top level
of a national focus file, which a tree pulls in with `shared_focus = <id>`, bringing every shared focus that depends
on it. The base game uses it for the Baltic and Chinese trees. Focus ids must be unique across all trees, so a
copy of a shared focus under the same id in a second tree is not an option.

Built in tools/content.py:

1. **The shared tree is written as shared focuses.** Every focus in data/focus/shared.toml becomes a
   `shared_focus = { ... }` block in mod/common/national_focus/dsa_00_shared_focuses.txt, and the `dsa_shared_tree`
   focus tree lists its nine roots (the focuses with no prerequisite). The shared tree looks and behaves as before
   for every other state. The generator refuses a shared focus that descends from more than one root, so including a
   root always brings a whole branch.
2. **A state tree is a file in data/focus/ whose `[tree]` names a tag**, here data/focus/TEX.toml:
   - `[tree]`: id `dsa_tex_tree`, `tag = "TEX"`, the initial focus, and `hide`, the shared focuses this state does
     not see. The generator adds `NOT = { tag = TEX }` to their `allow_branch`, which hides them and everything
     that depends on them.
   - `[[include]]`: the shared roots it keeps, each with a column offset `dx`, written as
     `offset = { x = dx y = 0 trigger = { tag = TEX } }` on every focus of that branch.
   - `[opinion]`: opinion modifiers its focuses and events use, written to common/opinion_modifiers; a focus that
     names a modifier missing from the table is an error.
   - its own `[[focus]]` entries, which may require shared focuses by id (an error if the state cannot see them).
3. **Tree assignment.** `dsa_uses_shared_tree` leaves out every tag with its own tree, and the state tree is
   assigned by `tag = TEX`.
4. **Checks extended to state trees:** positions are checked on the tree as the state sees it (its own focuses, plus
   included branches after their offsets, less hidden ones); the starting-spirit check looks for a removing focus
   in the tree the state actually uses; search filters are checked against the base game's list.

Fallback, if `shared_focus` misbehaves in testing (not yet tried in game): the generator copies the included shared focuses into the
state's tree under new ids (`dsa_tex_<id>`) and maps the shared spirits' `removed_by` onto the copies. It doubles
some localisation but needs nothing from the game beyond ordinary focuses.

## 6. Layout

Columns as Texas sees them, left to right: the Second Republic (0 to 13), the Centennial (17 to 21), the kept
economy moved right by 4 (22 to 35) with Black Gold beside it (36 to 40) and the Bankers' Pool inside it (30), the
kept military moved right by 10 (44 to 56) with the army (57 to 60) and the air (61 to 63) beside it, the kept
foreign policy moved right by 17 (66 to 79) with the Oil Compact Quotas inside it (67) and the claims and the
border beside it (81 to 87), and the agendas moved right by 25 (90 to 108).

## 7. Not in this tree, written down for later

- **Dated events:** the Exposition, New London, the San Antonio auditorium, Beaumont and Texas City were built for 0.10
  ([data/history/TEX.toml](../../data/history/TEX.toml)). The rest of TEX section 10 (hot oil on the Sabine, the Grovey
  petition) and **the Allowable mechanic** belong in a Texas events and decisions pass.
  This tree adds only the two cross-nation offer events (Denison, the Chamizal).
- **Real leaders after a change of government** were built for 0.10 ([data/characters/TEX.toml](../../data/characters/TEX.toml)):
  Ferguson, then O'Daniel; Vance Muse; Homer Brooks. They still need portraits.
- **The Centennial Year still has no expiry** except through the Exposition focus; a dated removal belongs with
  the events pass.
- **Disputes (consolidation session).** The Bridge at Denison would be better as a real settlement of the
  `red_river` dispute. That needs a scripted effect from tools/disputes.py that settles a dispute by compact
  (for example `dsa_dsp_red_river_settle`), which focuses and events could call. Until then the focus makes a
  pact and improves relations only, and the dispute stays open.
- **Mexico (Mexico and Canada session).** The Chamizal and border focuses use the base game's Mexico tag only
  through opinion and one offer event; they should be checked against that session's Mexico research.
