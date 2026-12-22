# The Massachusetts focus tree (New England)

Status: **first version built (0.10), untested in game.** The roadmap's "New England" tree, in data/focus/MAS.toml,
with spirits in data/ideas/MAS.toml, events in data/events/MAS.toml and characters in data/characters/MAS.toml.
Sources: the New England dossier [docs/research/us/NWE.md](../research/us/NWE.md), cited below as [NWE n] for its
numbered sources and "NWE section n" for its sections. Rules: [standards.md](../standards.md), [lore.md](../lore.md).
Shared mechanics it leans on: machine politics ([machines.md](machines.md)), inherited federal installations
([installations.md](installations.md)), disputes, blocs and charters ([blocs.md](blocs.md)).

## 0. Why the New England tree is Massachusetts's

The dossier was written for one nation, NWE, covering the six states, and proposes a Council of Governors as its one
unique mechanic (NWE section 10). The mod no longer has that nation: regions.md splits the region into Maine, New
Hampshire, Vermont, Massachusetts, Rhode Island and Connecticut (NWE section 12), and blocs.md turns the six into the
New England Confederation bloc with Massachusetts as its leader (blocs.md section 5; data/blocs.toml). So "New
England" in the roadmap's list can only mean one of two things: a tree for the bloc's leader, or a tree shared by all
six. This tree is the first.

- **Massachusetts is the Confederation's centre of weight.** It holds 4,249,614 of the region's 8,166,341 people
  (NWE section 1) [NWE 4], the capital the dossier proposes (Boston), the Boston Navy Yard, the Fore River yard and
  Springfield Armory (NWE sections 3 and 4), and the dossier's starting leader for the whole region, Curley, "the
  leader a Boston-centred confederation would actually start with" (NWE section 2).
- **Most of the dossier's proposed branches are Massachusetts's own** once the region is split: the Hartford Compact
  becomes the Confederation branch, Mill and Machine and the Yankee Division are Massachusetts's mills, yards and
  Guard, and the radical side paths (Coughlin's Union Party, the Christian Front) are Boston's (NWE section 10).
- **The partners stay on the shared tree.** Each of the other five already has its own starting spirits, characters
  and historical events from the 0.9 passes, and a shared tree that can join its home bloc. A set of shared New
  England focuses for the five would have to go into data/focus/shared.toml, which every other state reads and
  another session is editing tonight; and the dossier's Council of Governors would be a second mechanic spread over
  six nations, against standards section 9 (at most one per nation). Instead the partners take part through choices
  Massachusetts offers them by event, which their players always decide: the federal union, the Portsmouth
  arbitration and the Governors' Conference. Partner content of their own is an open question (section 10).

Massachusetts is tier 2, leader of the New England Confederation, alternative bloc the Port Compact, with the
`build_bloc` agenda and the traits `machine` and `federal_installation` (data/blocs.toml). It starts with three state
spirits, The Curley Machine, Arsenal of the Old Union and The Mills Are Closing, beside the shared Great Collapse.

**The idea of the tree.** Massachusetts in 1936 is a rich state with nothing in the ground, a dying staple industry
and a governor its own legislature distrusts: an Irish Democratic boss in the State House facing a Republican General
Court run by Yankee Speaker Saltonstall (NWE section 5) [NWE 5][NWE 16]. Five small neighbours look to Boston, and none
of them trusts it. The tree asks who rules Beacon Hill (Curley's machine, the Yankee Republicans, the radio priest's
followers or the mill-town left), what to do with the mills and the yards, and whether Boston can hold New England
together without making it a Massachusetts empire.

## 1. What Massachusetts keeps and what it replaces

| Shared area | For Massachusetts | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by Beacon Hill: four Massachusetts paths, the democratic one ending in a choice between Curley's machine and the Yankee Republicans | The dossier names real people for every ideology (NWE section 2) |
| Economy (20) | **Kept** | The Great Collapse answer is shared; Feed the Organisation begins Curley's machine. Mill and Machine hangs off it |
| Military (17) | **Kept** | The State Navy and the installations focus stay; the Yankee Division and Yards Without a Fleet sit beside them |
| Foreign policy (13) | **Kept**, less Old Claims | The dossier finds no live claim for Massachusetts (NWE section 8); the Confederation replaces it |
| Agendas (15) | **Kept** | Driven by tools/agendas.py; the `build_bloc` agenda opens Lead the Region |

Hidden shared focus: Old Claims. Size: 63 new focuses, 49 shared ones in the economy, military and foreign policy,
and the three of whichever agenda Massachusetts follows: 115 in all, within the standards' 80 to 120. The four
exclusive paths, the Shamrock or Beacon Hill choice, the mills choice, the shape of the Compact and the sea or
neutrality choice keep one game to about half.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. The AI's default path follows the history as the lore
bends it: Curley governs through his machine, the Yankee Republicans take Beacon Hill after the November 1936
election (as Lodge and Saltonstall really carried the state's Republicans back [NWE 6][NWE 19]), the mills are left
to re-let as Amoskeag's were, Boston convenes the Confederation as a council of governors, and the Front is closed.

### 2.1 Beacon Hill (politics, 27)

The root replaces The Union Is Gone. Four mutually exclusive paths follow.

| Focus | Effect | Source |
| --- | --- | --- |
| **The General Court Convenes** (root, 5) | 50 PP, +5% stability | the 149th General Court's 1936 session opened on 1 January 1936: Republican Senate 21 to 19, Republican House under Speaker Saltonstall [NWE 16] |

**Curley's Commonwealth (democratic): the machine and the Yankees.** The AI's default.

| Focus | Effect | Source |
| --- | --- | --- |
| Curley's State House | +10% democratic, movement boost | Curley, governor from 3 January 1935, four times mayor of Boston [NWE 5] |
| The Quabbin Contracts | **The machine begins**; strength +10; +1 infrastructure in Central and Western Massachusetts | Curley's Quabbin Reservoir contracts "in his usual style" [NWE 5] |
| The Finance Commission | 50 PP; -2% stability; machine exposure +10 | Curley packed and turned the Boston Finance Commission investigating him [NWE 5] |
| The Cardinal's Word | +3% stability; 25 PP | Cardinal O'Connell, "Number One", who killed the 1935 lottery bill [NWE 29] |
| The Commonwealth of Massachusetts | Democratic government with elections; spirit The Commonwealth (+8% stability, +5% PP gain) | the dossier's democratic country name (NWE section 10), the state's own constitutional name |
| **Who Holds Beacon Hill** (choice of two) | | |
| The Purple Shamrock | Not after Beacon Hill Restored; machine strength +10 and the machine rules; spirit The Purple Shamrock (+10% PP gain, -5% construction speed); removes The Curley Machine | the dossier's sub-path of that name: Curley's machine keeps power through patronage and public works, at a corruption cost [NWE 5] |
| Beacon Hill Restored | Not before November 1936; Saltonstall takes a leader role and is promoted; Curley retires from the government; the government turns reformer (machine -15); removes The Curley Machine; spirit Yankee Government (+5% stability, +10% trade opinion) | Lodge's defeat of Curley in November 1936 [NWE 6] and Saltonstall's governorship from 1939 [NWE 19], brought forward. The historical choice, and the AI's |

**The Union Party (non-aligned): Coughlin's Boston, under Thomas O'Brien.** Boston was one of the strongest Coughlin
cities in the country; Lemke's ticket took 6.45 percent in Massachusetts, three times its national share, with a
Boston man as its vice-presidential candidate (NWE section 5) [NWE 15][NWE 20]. Social Justice is a shared movement.

| Focus | Effect | Source |
| --- | --- | --- |
| Social Justice in Boston | +10% non-aligned, Social Justice +10 | the Coughlin following [NWE 15][NWE 20] |
| The Railroad Brotherhoods | +5% non-aligned; Industrial Unions +5 | O'Brien, counsel to the railroad unions [NWE 20] |
| The Union Party Ticket | O'Brien arrives; +5% non-aligned | O'Brien's Union Party candidacies of 1936 [NWE 20] |
| The Commonwealth of the Bay | Not before November 1936; non-aligned government, elections suspended; O'Brien leads, Curley retires; spirit Social Justice Commonwealth (+10% stability, -10% trade opinion) | the country name in data/nations.toml; invented |
| The Monetary Reform | -75 PP; removes The Mills Are Closing; -5% stability | the National Union for Social Justice's money programme (NWE section 2, name unverified); invented as policy |
| The Radio Parishes | +5% stability; Far Right +5 (the cost: the movement's later turn) | the movement's antisemitic turn after 1938 (blocs.md section 3) |

**The Christian Front (fascist): Francis Moran, written critically.** The dossier is firm that no fascist party of
weight existed in New England in January 1936 and that Moran, aged 26, should appear later and only through events
(NWE section 2). The path therefore cannot reach its takeover before November 1938, when the Front was founded
[NWE 22], and its costs are carried by its targets, as the dossier's fascist path requires: the emigration of Jewish
and other targeted residents, the universities' research, relations with Britain, and resistance (NWE section 10).

| Focus | Effect | Source |
| --- | --- | --- |
| The Copley Square Committee | +5% fascist, Far Right +5 | Moran's isolationist committee at the Copley Square Hotel [NWE 94] |
| Sympathisers in the Ranks | -3% stability; +5% fascist | Front sympathisers among Boston police and Guardsmen [NWE 23] |
| The Consul's Money | Not before 1938; +5% fascist; Germany +10 opinion | Consul Herbert Scholz, who recruited Moran and funded the Front [NWE 22][NWE 23] |
| The Front in the Arena | Not before November 1938; +10% fascist, -5% stability | the Boston Arena rally of a reported 8,000 to 12,000 [NWE 23] |
| Boycotts and Beatings | Spirit The Flight from Boston (monthly population -15%, research speed -10%, factory output -5%; no focus removes it); Britain, New York, Connecticut and Rhode Island -15 opinion | the Front's antisemitic campaigns and gang attacks [NWE 22][NWE 23]; written as a cost |
| The Massachusetts National State | Not before November 1938; fascist government, no elections; Moran arrives and leads, Curley goes into exile; spirit The National State (+10% war support, -10% stability) | the country name in data/nations.toml; invented |

**The Workers' Commonwealth (communist): the mill cities and the yard.** Firmly alt-history: Otis Hood took 6,026
votes for governor in 1936, 0.28 percent [NWE 33]. The path grows out of the dying mills and the laid-off yard, not
out of the party's own strength, and cannot take power before 1938.

| Focus | Effect | Source |
| --- | --- | --- |
| The Mill Cities | +5% communist, movement boost | Fall River, New Bedford and Lowell (NWE section 5) [NWE 18] |
| Sacco and Vanzetti | +5% communist; Communist Left +5 | the 1927 executions still dividing Boston (NWE section 9) [NWE 73] |
| The Textile Locals | +5% communist; Industrial Unions +5 | the 1934 textile strike in New England [NWE 58] |
| Fore River Walks Out | Not before 1937; +10% communist, -5% stability | Fore River down from 4,900 to 812 men [NWE 50]; invented strike |
| Hood's Campaign | Hood's standing grows: +5% communist; 25 PP | Hood, Communist candidate in 1936 and 1938 [NWE 33][NWE 28] |
| The Massachusetts Workers' Commonwealth | Not before 1938; communist government, no elections; Hood leads, Curley goes into exile; shared Workers' Commonwealth spirit | the country name in data/nations.toml; invented |
| The Councils Run the Yards | +1 dockyard in Greater Boston; -5% stability | invented |

### 2.2 The Bay State (flavour, 6)

Path-free. The Sacco and Vanzetti choice and the French parishes are the two forced choices outside the politics.

| Focus | Effect | Source |
| --- | --- | --- |
| The Old Colony (root) | 25 PP | the period name for the south shore and the mill coast (NWE section 12) [NWE 88] |
| **The Dedham Verdict** (choice of two) | | |
| A Proclamation for Sacco and Vanzetti | -50 PP; +3% stability; Communist Left -5; Italy +10 opinion | the 1977 proclamation that they had been unfairly tried, brought forward [NWE 73]; Mussolini sought clemency [NWE 73] |
| Let the Verdict Stand | +25 PP; -2% stability; Communist Left +5 | what the establishment did in 1927 [NWE 73] |
| French Parishes | +3% stability; Canada +10 opinion | the Franco-American mill towns and the Sentinelle quarrel over French-language parishes [NWE 18] |
| Old Ironsides | +3% war support; navy experience 10 | USS Constitution home in Boston from 1934 after her 90-port cruise [NWE 65] |
| The State Police | +3% stability; army experience 5 | the State Police, from the 1865 State Constabulary [NWE 69]; Needham was Commissioner of Public Safety [NWE 34] |

### 2.3 Mill and Machine (economy, 13)

Hangs off the kept economy, open whatever path is taken.

| Focus | Effect | Source |
| --- | --- | --- |
| The Mill Question | 25 PP | Fall River, New Bedford, Lowell; Amoskeag closed on 24 December 1935 [NWE 44] |
| **What to Do with the Mills** (choice of two) | | |
| Let the Floors Out | Removes The Mills Are Closing; -3% stability; spirit Mill Floors to Let (+10% civilian factory construction speed) | Amoskeag Industries re-letting the mills in 1936, half in use by 1937 [NWE 44] |
| Subsidise the Mills | Removes The Mills Are Closing; -100 PP; +3% stability; spirit Mill Subsidies (+5% stability, +5% consumer goods) | the dossier's alternative (NWE section 10) |
| The Shoe Towns | +2% stability; 25 PP | Brockton, "City of Shoes", Lynn and Haverhill [NWE 88] |
| The Port of Boston | +1 infrastructure in Greater Boston; +10% trade opinion for a year (spirit) | Boston above all the region's ports (NWE section 3) |
| Flood Control on the Connecticut | +1 infrastructure in Central and Western Massachusetts; +2% stability | the March 1936 flood, 15,000 homeless at Springfield [NWE 49] |
| The Quincy Yard | +1 dockyard in Greater Boston | Fore River, the cruisers Quincy and Vincennes [NWE 50] |
| The Charlestown Yard | Reopens the Boston Navy Yard (installation) | 1,580 men in 1929, destroyers from 1931 [NWE 64] |
| Springfield Armory | Reopens Springfield Armory (installation, new in data/installations.toml) | the national armoury [NWE 43] |
| Garand's Rifle | Infantry weapons research bonus; 1,000 infantry equipment | the M1 adopted in 1936, in production 1937 [NWE 43]; replaces the library's event 2 |
| Bush's Laboratory | Computing research bonus | the differential analyser, MIT [NWE 40] |
| Goddard Comes Home | Rocketry research bonus | Goddard's first liquid-fuelled rocket at Auburn, 1926; in Roswell from 1934 on private money, which the lore's collapse puts at risk (NWE section 2) [NWE 41] |
| The Raytheon Works | Radar research bonus | Raytheon, co-founded by Bush in 1922 [NWE 40] |

### 2.4 Yards Without a Fleet (navy, 4)

Hangs off the kept State Navy. Massachusetts builds ships but inherited few (NWE section 4): the dossier found no
warship based at Boston in January 1936.

| Focus | Effect | Source |
| --- | --- | --- |
| Destroyers from Charlestown | Needs The Charlestown Yard; destroyer research bonus; navy experience 10 | destroyers built in Dry Dock 2 from 1931 [NWE 64] |
| A Carrier at Quincy (15) | Needs The Quincy Yard; carrier research bonus; navy experience 25 | the dossier's Confederation carrier at Fore River; the real Wasp was a federal order laid down after the start, so no hull exists (NWE section 10) [NWE 50] |
| Walsh's Naval Affairs | Needs A State Navy; navy experience 15 | Senator Walsh, naval affairs specialist [NWE 30] |
| The Harbour Forts | Two coastal fort levels at Boston | the Harbor Defenses of Boston: Fort Duvall's 16-inch guns, Fort Ruckman [NWE 57] |

### 2.5 The Yankee Division (army, 6)

Beside the kept Guard branch.

| Focus | Effect | Source |
| --- | --- | --- |
| The Yankee Division | Army experience 15; 1,000 infantry equipment | the 26th Division under Needham [NWE 34][NWE 35] |
| Fort Devens | Reopens Fort Devens (installation, new); 1,000 manpower | the region's main training ground, the 13th Infantry from 1931 [NWE 60][NWE 61] |
| Camp Edwards | +1 air base in the Old Colony; army experience 10 | the Massachusetts Military Reservation at Falmouth [NWE 35] |
| The Army Base at South Boston | Needs Recruit the Regulars; army experience 15; planning +5% (spirit for a year) | First Corps Area headquarters, which administered exactly the six states [NWE 37] |
| The Guard in the Floods | Needs The Yankee Division; +3% stability; army experience 5 | Adjutant General Rose directing the Guard in the spring 1936 floods [NWE 97][NWE 98] |
| The 241st Coast Artillery | Needs The Harbour Forts; 1,000 manpower; navy experience 5 | the Guard half of Boston's harbour defences [NWE 57] |

### 2.6 The Confederation (foreign, 7)

Replaces Old Claims, beside the kept foreign branch, which already holds Convene the Regional Conference (the faction,
the invitations and the charter's two articles).

| Focus | Effect | Source |
| --- | --- | --- |
| The Governors' Conference | Maine, New Hampshire, Vermont, Rhode Island and Connecticut +15 opinion | the New England Governors' Conference, founded in 1937 [NWE 74][NWE 75]; the lore's 1935 regional conferences |
| **The Hartford Compact** (choice of three, needs Convene the Regional Conference) | | |
| A Council of Governors | 50 PP; every member of our faction +10 opinion; spirit Council of Governors (+5% stability, -10% PP gain) | the dossier's loose council (NWE section 10); the Hartford Convention echo [NWE 79] |
| A Federal New England | Needs three faction members; each member is offered a federal union (event; its player decides): if it accepts, both gain the Federal New England spirit (+5% factory output, +5% construction speed) | the dossier's federal New England with an elected executive (NWE section 10); Cross's floated merger (unverified [NWE 76]) |
| Massachusetts Primacy | +5% war support; 50 PP; Maine, New Hampshire, Vermont, Rhode Island and Connecticut -10 opinion | the dossier's third option; Massachusetts with more than half the people [NWE 4] |
| The Portsmouth Arbitration | New Hampshire is offered Boston's arbitration of the navy yard (its player decides); if it accepts, the dispute is settled for three years and both claimants +15 opinion of us | New Hampshire's claim to Seavey's Island, dismissed only in 2001 [NWE 66] |
| **The Sea or the Neutrals** (choice of two) | | |
| Lean to the Sea | Britain +20 opinion; spirit Atlantic Trade (+10% trade opinion) | the Yankee elite's Atlantic, Anglophile trade (NWE section 8) |
| Walsh's Neutrality | Spirit Bay State Neutrality (+10% stability, -10% war support); Germany and Britain +5 opinion | Walsh, firm isolationist [NWE 30]; Irish Boston's hostility to Britain (NWE section 8) |

## 3. Spirits

New spirits in data/ideas/MAS.toml (values in section 2 and in the data): The Commonwealth, The Purple Shamrock,
Yankee Government, Social Justice Commonwealth, The Flight from Boston (a lasting cost of the National State: no focus
removes it), The National State, Mill Floors to Let, Mill Subsidies, The Port of Boston, The Army Base, Council of
Governors, Federal New England (also given to members who accept), Atlantic Trade and Bay State Neutrality.

Changes to the starting spirits (data/ideas/start_MAS.toml), because Massachusetts no longer sees the shared politics
branch: The Curley Machine is now removed by The Purple Shamrock (folded into its spirit), Beacon Hill Restored and
the three other paths' takeovers, and still by Feed the Organisation; The Mills Are Closing also by Let the Floors Out,
Subsidise the Mills and The Monetary Reform.

## 4. Events

Four historical events move from the shared library into the tree; the library keeps the hurricane and the
Cocoanut Grove fire (data/history/MAS.toml events 3 and 6). In data/events/MAS.toml:

1. **The Connecticut Valley Floods** (18 March 1936, from the library's event 1) [NWE 49]: open the treasury (-50 PP,
   +3% stability; Flood Control on the Connecticut then gives +2% more stability and draws the AI) or leave it to the towns
   (+15 PP, -3% stability, Social Justice +4).
2. **The Christian Front Fills the Arena** (8 September 1939, from the library's event 4; not under the National
   State): purge the Front's men from the police and the Guard, or let them meet [NWE 22][NWE 23]. Under The Radio
   Parishes the purge costs more.
3. **The Front's Office at Copley Square** (1942, from the library's event 5): close it and expel the consul's agents,
   or not [NWE 22][NWE 23].
4. Offer: **The Portsmouth Arbitration** (to New Hampshire, with replies). New Hampshire's player decides.
5. Offer: **A Federal New England** (to each member of the faction, with replies). Each member's player decides.

Garand's rifle (the library's event 2) is now the focus Garand's Rifle.

## 5. Characters

Through tools/characters.py, in data/characters/MAS.toml, which keeps every person of the 0.9 pass unchanged.

- **Country leaders:** James Michael Curley (democratic, start) [NWE 5]; Leverett Saltonstall (democratic, by Beacon
  Hill Restored: his leader role is added by the focus with `add_country_leader_role`, so his advisor entry is not
  rewritten) [NWE 19]; Thomas C. O'Brien (non-aligned, arrives with The Union Party Ticket) [NWE 20]; Francis P. Moran
  (fascist, arrives with the National State) [NWE 94]; Otis A. Hood (communist, arrives with the Workers'
  Commonwealth) [NWE 33].
- **Advisors, chiefs and generals:** unchanged (O'Connell, Walsh, Saltonstall, Lodge, Hurley, Bush; Needham,
  Eckfeldt, Garand; Rose and Cole). Saltonstall's advisor role is removed when he becomes governor.

## 6. Budget

Factories gained across the tree: 8 from the kept shared economy plus one dockyard from The Quincy Yard, and one
from The Councils Run the Yards on the communist path only: 9 in a normal game, the top of the tier 2 budget of 7 to
9. The mills choice gives construction speed or stability, not factories. Research bonuses: 6 (infantry weapons,
computing, rocketry, radar, destroyers, carriers), at the budget. Free war goals or claims: none; Massachusetts has no
live claim (NWE section 8).

## 7. Layout

Columns as Massachusetts sees them, left to right, with every pair on a row at least two columns apart: Beacon Hill 0
to 14, the Bay State 17 to 21, the kept economy moved right by 6 (24 to 36) with Mill and Machine (38 to 48), the
kept military moved right by 15 (51 to 61) with the Yankee Division and Yards Without a Fleet (63 to 69), the kept
foreign policy moved right by 23 (72 to 85) with the Confederation (87 to 91), and the agendas moved right by 29 (94
to 112). States: 357 Greater Boston, 1175 the Old Colony, 1176 Central and Western Massachusetts.

## 8. Changes elsewhere

- **data/history/MAS.toml:** events 1, 2, 4 and 5 removed (numbers left unused).
- **data/ideas/start_MAS.toml:** new ways out of the starting spirits (section 3).
- **data/machines.toml:** `[machines.MAS]`, the Curley organisation, so its events name it (start 55: Curley holds
  the State House but faces a Republican General Court [NWE 16]).
- **data/installations.toml:** Springfield Armory (arsenal, state 1176) and Fort Devens (army post, state 357).

## 9. Decided

Decided by the building session on 22 December 2026, open to the user's review:

1. **The New England tree is Massachusetts's** (section 0), with the partners on the shared tree and offered choices
   by event.
2. **Curley and Saltonstall share the democratic path**, as Lehman and La Guardia do New York's: the dossier's
   Purple Shamrock and Beacon Hill Restored are both democratic sub-paths.
3. **The Union Party is the non-aligned path** and the Christian Front the fascist one, split from the dossier's
   single "Radio Priest's Parish" so that the standards' four paths each have their own leader.
4. **No Council of Governors mechanic.** The machine is Massachusetts's mechanic; the Council is a spirit chosen in the
   Hartford Compact.
5. **Fox Conner and Kalbfus are not used**: they belong to Mississippi and Rhode Island under the one-state rule
   (data/characters/MAS.toml note).

## 10. Open questions

- **Shared New England focuses for the partners.** Maine, New Hampshire, Vermont, Rhode Island and Connecticut could
  get a small branch of their own (the Forty-Third Division, the New Haven Railroad, the Portsmouth yard), once the
  shared tree is stable; the dossier's design would also support unique trees for Connecticut and Rhode Island.
- **Anne Burlak** would suit the communist path, but she is already a movement leader elsewhere.
- **The 1936 election** is left to tools/politics.py, as in other trees; Beacon Hill Restored stands for its result.
- **Ships.** The yards give output and research, not hulls; the dossier asks for a follow-up pass on 1936 fleet
  stations before setting a starting navy (NWE section 4).
