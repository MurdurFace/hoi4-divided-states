# The Michigan focus tree

Status: **first version built (0.11), untested in game.** The sixth state tree after Texas ([TEX_tree.md](TEX_tree.md)),
Louisiana ([LOU_tree.md](LOU_tree.md)), Washington ([FED_tree.md](FED_tree.md)), Georgia ([GRG_tree.md](GRG_tree.md))
and Ohio ([OHI_tree.md](OHI_tree.md)), in data/focus/MCH.toml, with spirits in data/ideas/MCH.toml, events in
data/events/MCH.toml and characters in data/characters/MCH.toml. Sources: the Michigan dossier
[docs/research/us/MCH.md](../research/us/MCH.md), cited below as [MCH n] for its numbered sources and "MCH section n"
for its sections. Rules: [standards.md](../standards.md), [lore.md](../lore.md).

Michigan is tier 1, a member of the Great Lakes Council (home bloc; the Ohio Valley League is its alternative), with
the `expand` agenda and no hand-assigned traits; steel (60) and a little oil are read from the game files, so it sees
the shared Coal and Steel and Black Gold branches. It starts with three state spirits, The Silent Lines, Arsenal in
Waiting and The Service Department, and a fourth added by this tree, Hooded Men. Governor Frank D. Fitzgerald, a
Republican administrator of balanced budgets, holds Lansing with a House split 51 to 49 [MCH 3][MCH 5].

**The idea of the tree.** The collapse began in Michigan: the banks of Detroit closed on 14 February 1933 and, in the
lore, never reopened (MCH section 10). The state has the largest machine shops on earth and a third of them idle,
and the question that decides everything else is who runs the plants: the companies, the state, or the men sitting
down inside them (MCH section 10, branch 1). The tree is built around that question. The Sit-Down is its centre; the
four political paths are four answers to it (Murphy's Guard between the sides, Ford's company state, Royal Oak's
corporate state, the plant committees); the Motor City is what the plants can build once someone runs them.

## 1. What Michigan keeps and what it replaces

| Shared area | For Michigan | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by Lansing: four Michigan paths, and Fitzgerald's governorship beside them | The dossier names real people for every ideology (MCH section 2) |
| Economy (20) | **Kept** | The Great Collapse answer is shared and began in Detroit; Coal and Steel and Black Gold are Michigan's by its resources. The Motor City hangs off it |
| Military (17) | **Kept**, less the three air focuses | Selfridge Field and the 1st Pursuit Group give Michigan its own air claim (MCH section 4) |
| Foreign policy (13) | **Kept**, less Old Claims | Bloc and Washington mechanics stay identical; Tuebor replaces the generic claim with the Toledo Strip, Green Bay, Canada and the Council |
| Agendas (15) | **Kept** | Driven by tools/agendas.py; Michigan's `expand` agenda opens Our Rightful Borders |

Kept from the shared tree: the recovery chain, money and the state bank, the factories and research, Coal and Steel,
Black Gold and the state refineries, the Guard, Send Delegates and Look to Another League, Armed Neutrality,
Recognise or Reject Washington, and the expand agenda's three focuses. Hidden shared focuses: A State Air Service
(with Pursuit and Attack Squadrons) and Old Claims. Michigan has no naval base, so the state navy stays hidden by its
own condition, and no federal installation trait, so Federal Installations stays hidden too (Selfridge is in
Michigan's own air branch instead).

Size: 79 new focuses and about 36 shared ones visible to Michigan, about 115 in all, within the standards' 80 to 120.
Four exclusive political paths, the three-way labour choice, the Radio Priest's fork, the Superior question and the
three neighbour choices (Toledo, Green Bay, the distillers) keep one game to about half.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. Movement strengths are the `dsa_mv_<id>` variables
(movements.md). The AI's default path follows the history: Murphy wins the 1936 election and keeps the Guard between
the sides at Flint, General Motors and Chrysler settle in 1937, Selfridge and the Red Arrow are built up, and the
plants are turned to war work from 1940.

### 2.1 Lansing (politics, 25)

The root replaces The Union Is Gone. Four mutually exclusive paths follow, each of six or more focuses, ending in a
change of government and a spirit. They call the shared movement effects as the shared paths do.

| Focus | Effect | Source |
| --- | --- | --- |
| **The Banks Broke First** (root, 5) | 50 PP, +5% stability | Comstock's bank closure of 14 February 1933, the lore's opening event of the collapse [MCH 58] |

**The People's Governor (democratic): Frank Murphy.** The AI's default. Fitzgerald governs until it ends, or until the
1936 election event hands Lansing to Murphy.

| Focus | Effect | Source |
| --- | --- | --- |
| Murphy Stays in Detroit | +10% democratic, movement boost | Murphy left for Manila only because Roosevelt sent him; under the lore he stays (MCH section 10) [MCH 7] |
| The Mayor's Unemployment Committee | +5% stability, 25 PP | Murphy's city relief on Detroit's own credit, 1930 to 1933 [MCH 7][MCH 28] |
| The Judge of the Sweet Trial | Civil Rights +10, +3% stability | Murphy presided over the Sweet trials of 1925 and 1926 [MCH 59] |
| Couzens's Programme | Spirit Public Ownership of the Utilities (+5% stability, -5% PP gain) | Couzens's public ownership of utilities and steep income tax [MCH 39] |
| Governor Murphy | Not before 3 November 1936, unless Murphy won the election; democratic government with elections; Murphy leads, Fitzgerald retires; spirit The People's Governor (+10% stability, +5% PP gain) | Murphy's election of November 1936 [MCH 4] |
| Van Wagoner's Highways | +1 infrastructure in Detroit, Lansing and Flint | Van Wagoner, elected highway commissioner 1933 to 1940 [MCH 43] |

**The Company State (non-aligned): Henry Ford and the Big Three.** Ford is 72: a figurehead for a government of the
companies, as the dossier suggests; Harry Bennett is its instrument. Written critically: the companies' peace is
paid for by the men in the plants.

| Focus | Effect | Source |
| --- | --- | --- |
| Ford for the Senate | +10% non-aligned, movement boost | Ford came within about 7,000 votes of a Senate seat in 1918 [MCH 29] |
| No Bankers in Lansing | 50 PP; Social Justice +5 | Ford's quarrel with Couzens over the Guardian group's rescue in 1933 [MCH 58] |
| The Big Three's Council | Spirit Government by the Companies (+5% factory output, -3% stability) | Ford, General Motors and Chrysler, the three largest vehicle makers in the world (MCH section 3) |
| Bennett's Men | Bennett arrives as an advisor; 50 PP, -5% stability; Industrial Unions -5 | Bennett's Service Department, about 3,000 men [MCH 30][MCH 74] |
| The Peninsular State | Not before 1937; non-aligned government, no elections; Ford leads, Fitzgerald retires; spirit The Peninsular State (+10% PP gain, -3% stability, democratic drift -0.02) | the dossier's neutral country name (MCH section 10); the takeover is invented |
| Edsel's Compromise | +5% stability, 25 PP; Industrial Unions +3 | Edsel Ford, president of the company and overruled at will by his father [MCH 29]; invented |

**Royal Oak's Corporate State (fascist): the Legion and the Christian Front.** No fascist party of any size existed
(MCH section 2). The dossier's judgement is followed: a fascist Michigan arrives through Coughlin's turn after 1938,
with the Black Legion's hooded men and Bennett's servicemen as its muscle. Coughlin, a Canadian-born priest who never
stood for office, stays the voice behind it and does not lead it; Bennett does. Written from the position of its
targets (Jews, Catholics outside the movement, Black Detroiters, immigrants, union men), with lasting costs and no
reward taken from them. Taking it closes Unmask the Legion (section 2.3).

| Focus | Effect | Source |
| --- | --- | --- |
| Lupp's Legion | +10% fascist, movement boost; Lupp arrives as an advisor | Arthur Lupp's Highland Park chapter, founded 1931 [MCH 8] |
| Highland Park's City Hall | 50 PP, -5% stability | Mayor Markland, a police chief and a councilman in the Legion [MCH 8] |
| The Christian Front | Not before 1938; +10% fascist; Social Justice -5, The Far Right +10; closed by Leave Him to His Archbishop | Coughlin's turn and the Christian Front from 1938 [MCH 10] |
| The Flight from Detroit | -5% stability; spirit The Flight from Detroit (monthly population -10%, research speed -5%); Ohio, Illinois, New York and Canada -15 opinion | the dossier's costs for this path: residents driven out, relations with Ontario and the east wrecked (MCH section 10, branch 3) |
| The Christian Corporate State | Fascist government, no elections; Bennett leads, Fitzgerald retires; spirit The Corporate State (+10% war support, -10% stability) | the dossier's fascist country name (MCH section 10); invented |
| The Servicemen in Uniform | Army experience 20, 2,000 manpower, -5% stability | the Service Department's boxers and river gangs [MCH 30][MCH 31]; invented |

**The Plant Committees (communist): Weinstone and the councils.** Firmly alt-history: Browder took 0.19 percent in
1936 [MCH 11]. It comes through the plants and the unemployed, not the ballot; the takeover is not available before
1938.

| Focus | Effect | Source |
| --- | --- | --- |
| Remember the Hunger March | +5% communist, movement boost | the Ford Hunger March, 7 March 1932, five dead [MCH 28] |
| The Unemployed Councils | +5% communist; Industrial Unions +5 | Goetz's and Schmies's councils [MCH 28] |
| Every Plant a Fort | Not before 1937; +10% communist, -5% stability | Weinstone, an early advocate of the sit-down [MCH 12] |
| Weinstone's District | +10% communist; Sugar arrives as an advisor | the party's Michigan district under Weinstone, 1934 to 1938 [MCH 12]; Sugar's united labour campaign of 1935 [MCH 35] |
| The Michigan Workers' Republic | Not before 1938; communist government, no elections; Weinstone leads, Fitzgerald leaves the state | the dossier's country name (MCH section 10); invented |
| The Committees Run the Rouge | Shared Workers' Commonwealth spirit; -5% stability; removes The Service Department | invented |

### 2.2 The Grand Ledge Administrator (flavour, 5)

Fitzgerald's own governorship, open whatever path is taken, as Davey's is in Ohio. Early power at a small cost.

| Focus | Effect | Source |
| --- | --- | --- |
| The Grand Ledge Administrator | 25 PP | Fitzgerald, a career state official, governor from January 1935 [MCH 3] |
| Balance the Budget | Spirit The Balanced Ledger (+10% PP gain, -3% stability) | his balanced budget [MCH 3] |
| Consolidate the Agencies | 50 PP, +3% stability | his consolidation of state agencies [MCH 3] |
| Sales Tax Relief | +3% stability, -25 PP | his tax relief for farm and factory sales [MCH 3] |
| Vandenberg's Neutrality | +3% stability, -3% war support | Vandenberg, the leading Republican isolationist [MCH 38] |

### 2.3 Royal Oak and Highland Park (flavour, 6)

The radio priest and the hooded men: the dossier's branches 3 and 4 as one flavour branch, with two forced choices.

| Focus | Effect | Source |
| --- | --- | --- |
| The Shrine of the Little Flower (root) | 25 PP; Social Justice +5 | Coughlin's broadcasts from Royal Oak since 1926 [MCH 10] |
| The National Union | +3% stability; Social Justice +5 | the National Union for Social Justice, 1934 [MCH 10] |
| Leave Him to His Archbishop (choice) | Not before 1937; Social Justice -10, The Far Right -5, +3% stability; closes The Christian Front | Mooney, first Archbishop of Detroit from 1937, who reined Coughlin in [MCH 10] |
| No Government Silences a Priest (choice) | 50 PP; Social Justice +10, The Far Right +5 | Gallagher's protection of Coughlin until 1937 [MCH 10] |
| Unmask the Legion | Removes Hooded Men; -50 PP; Ohio +15 opinion; closed on the fascist path | McCrea's prosecutions after the Poole murder, nearly 50 trials [MCH 8][MCH 9] |
| Purge Highland Park | +5% stability, -25 PP; The Far Right -5 | the Legion's mayor, police chief and councilman [MCH 8] |

### 2.4 The Sit-Down (labour, 9)

The centre of the tree (MCH section 10, branch 1). Michigan's one mechanic slot is left empty (section 9 below): the
labour question is a branch and a forced choice, as in Ohio. No route rewards violence against strikers: the
companies' route ends the stoppage and pays in factory output only, with its cost in stability and the communist
drift, as the dossier's verification asks.

| Focus | Effect | Source |
| --- | --- | --- |
| The Sit-Down (root) | 25 PP | Kelsey-Hayes and Flint, December 1936 (MCH section 6) |
| Local 174 | 25 PP; Industrial Unions +5 | the Reuthers' Kelsey-Hayes sit-down and Local 174's growth [MCH 33] |
| Judge Black's Shares | +3% stability, -25 PP; the Flint event's peaceful answer costs no PP | Judge Black's injunction and his 3,000 General Motors shares [MCH 32] |
| **Who Runs the Plants** (choice of three) | | |
| The Guard Between the Sides | Spirit The Flint Settlement (+5% stability, +5% recruitable population, -5% PP gain); Industrial Unions +10; Homer Martin arrives | Murphy's Guard, sent to keep the peace and not to evict [MCH 14][MCH 32]; the historical choice |
| The Companies' Way | Spirit The Open Shop (+5% factory output, -5% stability, communist drift +0.02); Industrial Unions -5, Business Federation +5 | the companies' route of Sloan, Knudsen and Bennett (MCH section 10) |
| The Plant Committees | +10% communist, -5% stability; Industrial Unions +10 | the radical route: plant committees take the factories (MCH section 10) |
| Settle with Chrysler | Needs the Guard; not before March 1937; +3% stability; Industrial Unions +5 | Chrysler's recognition in spring 1937 [MCH 34] |
| Ford Signs | Needs the Guard or the committees; not before 1939; -100 PP; removes The Service Department; Industrial Unions +5 | Ford's contract of June 1941 [MCH 29], moved earlier |
| Open the Upgrading Lists | Spirit The Open Lines (+3% recruitable population, +3% factory output); Civil Rights +10; -3% stability | Black workers kept off skilled work and the Packard hate strike of 1943 [MCH 61]; the dossier's civil rights sub-branch |

### 2.5 The Motor City (economy, 7)

Hangs off the kept economy's Reopen the Mills and State University Research. The 1940 to 1942 plants were federal war
projects; here they are state or company projects, as the dossier's verification asks.

| Focus | Effect | Source |
| --- | --- | --- |
| Knudsen's Production Office | Swaps Arsenal in Waiting for The Arsenal Awake (-20% conversion cost, +15% arms factory construction speed) | Knudsen, in charge of all General Motors manufacturing from 1933 [MCH 44][MCH 70] |
| The River Rouge | Steel +4 in Detroit | the Rouge, the largest industrial complex in the world, making its own steel [MCH 29] |
| Dow's Magnesium | Aluminium +4 in Flint, Saginaw and the North | Dow's magnesium from Midland brine [MCH 49] |
| Packard's Engines | Air equipment research bonus | Packard's Liberty engine and later Merlins [MCH 48] |
| Dow's Styrene | Not before 1939; synthetic rubber research bonus | Dow, the country's only styrene maker in 1942 [MCH 49] |
| The Detroit Tank Arsenal | Not before 1940; armour research bonus | the Chrysler-built arsenal at Warren [MCH 50] |
| Willow Run | Not before 1940; one military factory, air experience 10 | Ford's bomber plant [MCH 51] |

### 2.6 Two Peninsulas (flavour, 6)

The Upper Peninsula's ore, copper and locks, and the old talk of a State of Superior (MCH section 7).

| Focus | Effect | Source |
| --- | --- | --- |
| Two Peninsulas (root) | 25 PP | the two peninsulas joined only by ferry in 1936 (MCH section 3) |
| The Soo Locks | Two bunker levels at Sault Ste. Marie (province 5205); +3% war support | Fort Brady and the locks, through which all the Lake Superior ore passes [MCH 25][MCH 54] |
| The Iron Ranges | Steel +6 in the Upper Peninsula | the Upper Peninsula, the largest ore supplier by the 1890s [MCH 54] |
| The Copper Country | One more building slot in the Upper Peninsula | Calumet and Hecla, Quincy and Copper Range, shut in the Depression [MCH 53] |
| **The Superior Question** (choice of two) | | |
| Invest in the North | -75 PP; +1 infrastructure in the Upper Peninsula; +3% stability | the Superior statehood talk, driven by distance from Lansing [MCH 54][MCH 55] |
| Police the Ranges | 50 PP, -3% stability; Industrial Unions -3 | the State Police's early strike duty in the iron country [MCH 27] |

### 2.7 Selfridge Field (air, 5)

Replaces the shared air service.

| Focus | Effect | Source |
| --- | --- | --- |
| The 1st Pursuit Group | Needs The Guard Answers to the State; air experience 25 | Royce's 1st Pursuit Group at Selfridge, the Army's premier fighter group [MCH 17][MCH 77] |
| The Arctic Patrol | Air doctrine research bonus | the winter Arctic Patrol flight of January 1930 [MCH 17][MCH 18] |
| Grosse Ile | Air base +2 in Detroit | the Naval Reserve air base, commissioned 1929 [MCH 21] |
| The 107th Observation Squadron | Air experience 10 | the Guard squadron at Wayne County Airport [MCH 19] |
| The New Pursuit Ships | Not before December 1937; light fighter research bonus | the Seversky P-35s that reached Selfridge at the end of 1937 [MCH 20] |

### 2.8 The Red Arrow (military, 5)

Beside the kept Guard branch.

| Focus | Effect | Source |
| --- | --- | --- |
| Camp Grayling | Needs The Guard Answers to the State; army experience 15, 1,000 infantry equipment | annual training at Grayling, and the manoeuvre grounds added in 1934 [MCH 26] |
| The Red Arrow | Army experience 10; Wisconsin +10 opinion | the 32nd Division, shared with Wisconsin [MCH 13] |
| Camp Custer | 2,000 manpower, army experience 10 | Custer, built for 35,000 men in 1917; the 1936 manoeuvres [MCH 24][MCH 13] |
| The Polar Bears | Land doctrine research bonus | the Michigan men trained at Custer and sent to north Russia in 1918 [MCH 24] |
| The Wolverine Field Army | Not before 1939; 5,000 manpower, army experience 25 | the Wolverine Division of 1918 [MCH 24] |

### 2.9 Tuebor (foreign, 11)

Replaces Old Claims, beside the kept foreign branch. "Tuebor" (I will defend) is the motto on the state's shield
[MCH 56].

| Focus | Effect | Source |
| --- | --- | --- |
| Tuebor (root of the branch) | Needs A Sovereign State; 25 PP, +3% war support | the state's arms and motto [MCH 55][MCH 56] |
| **The Toledo Strip** (choice of two) | | dispute `toledo_strip` with Ohio |
| Reopen the Toledo Question | Not while the strip is settled; +5% war support, army experience 5; Ohio -10 opinion; the claim is pressed through the Disputes decisions | Mason's militia of 1835 and the law against Ohio's officials [MCH 57] |
| The Frostbitten Bargain | Offer to Ohio: if accepted, the strip is settled as by compact (three years) and both sides gain +25 opinion; bypassed if the strip is already settled | the Frostbitten Convention of 1836, which took the western Upper Peninsula for Toledo [MCH 57] |
| The Lake States' Suit | Wisconsin, Minnesota, Ohio, Pennsylvania, New York and Canada +10 opinion | the lake states that sued Illinois over the Chicago diversion (data/foreign.toml) |
| **The Council** (choice of two) | | |
| A Seat on the Council | Needs membership of Illinois's league; army experience 15; Illinois +10 opinion | the Sixth Corps Area at Chicago for Illinois, Michigan and Wisconsin (blocs.md section 2) |
| The Lakes Without Chicago | Not before 1938, outside any league and with no league led by Illinois; Michigan founds the Great Lakes Council and invites Wisconsin, Ohio and Indiana | the dossier's "fight over who leads it" (MCH section 8) |
| The Windsor Crossing | Canada +15 opinion; +3% stability | the bridge, the tunnel and Windsor's branch plants (MCH section 8) |
| **The Distillers' Claims** (choice of two) | | foreign dispute `distillers` with Canada |
| Settle the Distillers' Claims | Offer to Canada: if accepted, the dispute is settled (three years), +25 opinion both ways | the Treasury's claims and Canada's protest of January 1936 (data/foreign.toml) |
| Seize the Distillers' Goods | 75 PP; Canada -25 opinion; the claim is pressed through the decisions | the same |
| **Green Bay** (choice of two) | | dispute `green_bay` with Wisconsin |
| A Green Bay Commission | Offer to Wisconsin: if accepted, the dispute is settled as by compact (three years), +25 opinion both ways | the islands suit waiting on a ruling (data/disputes.toml) |
| Hold the Green Bay Islands | +3% war support; Wisconsin -10 opinion; the claim is pressed through the decisions | the same |

## 3. Spirits

New spirits in data/ideas/MCH.toml (values in the file and in section 2): Public Ownership of the Utilities, The
People's Governor, Government by the Companies, The Peninsular State, The Flight from Detroit (a lasting cost of the
fascist path: no focus removes it), The Corporate State, The Balanced Ledger, The Flint Settlement, The Open Shop,
The Open Lines and The Arsenal Awake.

A fourth starting spirit is added in data/ideas/start_MCH.toml: **Hooded Men** (-3% stability, fascist drift +0.02),
the dossier's hidden Black Legion spirit made visible from the start, as Ohio did [MCH 8]. It is removed by Unmask the
Legion or by giving McCrea every name when Charles Poole is found (event 1). Four is the standards' limit.

Changes to the starting spirits: The Service Department was removed by four shared political focuses Michigan no
longer sees; it is now removed by Ford Signs and The Committees Run the Rouge. On the company state and the fascist
path it stays: the servicemen are what those governments rest on, and fear is not a resource.

## 4. Events

Six historical events and three cross-nation offers, in data/events/MCH.toml. Five of the historical events were in
the shared history library (data/history/MCH.toml, events 1, 2, 3, 4 and 6) and are moved here because the tree now
covers them; their numbers stay unused in the library. The library keeps event 5, Ford and the German Eagle (30 July
1938), which no branch covers. Seven historical events in all, one more than standards section 7 asks: the election is
the one the dossier names first, and the library event is not the tree's.

1. **A Body on Gulley Road** (12 May 1936; was dsa_hist_mch.1): the Poole murder exposes the Legion. Give McCrea
   every name (-50 PP, -2% stability, removes Hooded Men, The Far Right -6) or try only the gunmen (+2% stability, The
   Far Right +4). Poole is a city relief worker, not a WPA man [MCH 8][MCH 9][MCH 71]. Ohio's own Legion Exposed
   event asks Allen County for Effinger; Michigan sends no second request.
2. **General Wilson Is Dead** (16 August 1936; was dsa_hist_mch.2): Wilson retires from the roster on either answer.
   Finish the manoeuvres (army experience 10, -25 PP) or send the men home (+2% stability, 15 PP) [MCH 13][MCH 67].
3. **The November Election** (3 November 1936, democratic Michigan only): Murphy wins (Murphy leads from now,
   Fitzgerald retires, Governor Murphy opens early) or Fitzgerald holds on (+3% stability, 25 PP). The Coughlin vote
   is named as the swing [MCH 4][MCH 11]. The election in data/politics.toml still decides the party.
4. **Sit-Down at Flint** (30 December 1936; was dsa_hist_mch.3): the outcome follows Who Runs the Plants. With The
   Flint Settlement the Guard keeps the peace and General Motors signs (+3% stability, Industrial Unions +5); with The
   Open Shop the injunction is enforced (-5% stability, communist +3%, Industrial Unions -5); after The Plant
   Committees the occupation spreads (communist +5%, -3% stability). With no choice made, the original three answers
   stand; after Judge Black's Shares the peaceful one costs no PP [MCH 14][MCH 32].
5. **The Battle of the Overpass** (26 May 1937; was dsa_hist_mch.4): only while The Service Department stands. Charge
   Bennett's men or leave it to Dearborn [MCH 31].
6. **The Radio Priest** (about 20 November 1938; was dsa_hist_mch.6): only if neither side of the Radio Priest's fork
   was taken, and not on the fascist path [MCH 10].
7. Offers: **The Frostbitten Bargain** (to Ohio), **A Green Bay Commission** (to Wisconsin), **The Distillers'
   Claims** (to Canada), each with accepted and refused replies; and the Lakes Without Chicago invitations, which use
   the shared bloc invitation (dsa_bloc.1). The other player always decides.

**Answering Ohio.** Ohio's A Lake Erie Commission sends Michigan Ohio's own event (dsa_ohi.11), which is unchanged and
still answered by Michigan's player or AI. Accepting it sets the strip settled; Michigan's Reopen the Toledo Question
is then unavailable while it lasts, and The Frostbitten Bargain is bypassed. If Ohio chose Hold the Toledo Strip
instead, Michigan may still offer the bargain, and Ohio decides.

## 5. Characters

Through tools/characters.py, in data/characters/MCH.toml. Every person is real and cited. Fitzgerald keeps the
existing photograph; the others use the game's generic portraits until public-domain photographs are recorded
(standards section 8). The 0.9 people are kept; changes:

- **Frank Murphy** gains a democratic leader role (liberalism) beside his advisor and general roles, promoted by
  Governor Murphy or the election [MCH 7].
- **Harry Bennett** gains a political advisor role (prince_of_terror), recruited by Bennett's Men; he still leads the
  fascist path [MCH 30].
- **Maurice Sugar** now arrives by Weinstone's District instead of being recruited at the start [MCH 35].
- New: **Homer Martin** (UAW president from April 1936; advisor, union_man; by The Guard Between the Sides) [MCH 34];
  **Arthur F. Lupp Sr.** (the Legion's Michigan organiser; advisor, fascist_demagogue; by Lupp's Legion; birth date
  not found) [MCH 8].
- **Guy M. Wilson** retires by event 2, as the dossier asks.
- Father Coughlin stays a movement leader in data/movements.toml, an advisor while Social Justice is strong; he leads
  no government (MCH section 2).

Country leaders: Fitzgerald (democratic, start), Murphy (democratic), Henry Ford (non-aligned), Bennett (fascist),
Weinstone (communist). Generals: Wilson (until August 1936), Brucker, Bersey and Murphy, four in all.

## 6. Budget

Factories gained across the tree: 8 from the kept shared economy (Reopen the Mills 2, Industrial Expansion 1, A State
Arsenal 2, Arsenal of the State 2, Coal and Steel 1), plus Willow Run 1, not before 1940: 9, against the tier 1
budget of 6 to 8. The exception is Ohio's, for the same reason: Michigan starts with The Silent Lines (-15% factory
output) and its own branch adds a single factory late in the decade. If test games show Michigan running away, Willow
Run becomes a building slot. Research bonuses: six (air equipment, synthetic rubber, armour, air doctrine, light
fighter, land doctrine), the tier 1 budget. Free war goals or claims: none from a focus; the Toledo Strip, Green Bay
and the distillers are pressed through the existing dispute decisions.

## 7. Layout

Columns as Michigan sees them, left to right, with every pair on a row at least two columns apart: Lansing 0 to 14,
the Grand Ledge Administrator 16 to 20, Royal Oak and Highland Park 22 to 27, the Sit-Down 30 to 36, the kept economy
moved right by 21 (39 to 51) with the Motor City beside it (53 to 59), Two Peninsulas 61 to 65, the kept military moved
right by 32 (68 to 78; the navy is hidden for Michigan but the layout check still counts its column) with Selfridge
Field (80 to 84) and the Red Arrow (86 to 90), the kept foreign policy moved right by 44 (93 to 106) with Tuebor (110 to
120), and the agendas moved right by 56 (121 to 139).

## 8. Where Michigan meets Illinois

Illinois's tree is built in parallel; nothing here edits Illinois's files, and Michigan's focuses read only
Illinois's existing state (`country_exists = ILL`, `ILL = { is_faction_leader = yes }`, `is_in_faction_with = ILL`).

- **What Michigan offers.** Inside Illinois's Great Lakes Council, A Seat on the Council: Michigan's half of the
  Red Arrow and the Sixth Corps Area's old command at Chicago, and +10 opinion towards Illinois.
- **What Michigan expects.** That Chicago cuts the diversion: The Lake States' Suit lines Michigan up with the
  lake states and Canada, not against Illinois's league. If Illinois's tree offers a water settlement, Michigan's AI
  should accept it; that is for Illinois's session to write.
- **If Illinois does not lead.** From 1938, if no league is led by Illinois and Michigan is in none, The Lakes
  Without Chicago founds the Council in Lansing. This is the dossier's quarrel over who leads the Lakes.
- **Green Bay** is Wisconsin's and Michigan's dispute, not Illinois's. If Illinois's tree mediates within the
  Council, a settled `green_bay` flag closes Michigan's two focuses' purpose but not the focuses.

## 9. Decided

Decided by the building session on 21 December 2026, as the sessions for Georgia and Ohio decided theirs, and open to
the user's review:

1. **Murphy is the democratic path**, Fitzgerald the path-free branch. Fitzgerald is the governor at start, as the
   lore requires; Murphy is the dossier's democratic challenger and the governor of Flint.
2. **Ford leads the non-aligned path** as a 72-year-old figurehead, Bennett its instrument, as the 0.9 characters
   pass already set. Social Justice, the dossier's non-aligned party name, stays a movement and a flavour branch,
   because Coughlin led no government and the dossier says to treat him as the power behind one.
3. **Bennett leads the fascist path**, the 0.9 choice, under Coughlin's programme: the Christian Corporate State.
4. **No Company Towns mechanic.** The dossier proposes one; the three companies appear instead as three separate
   settlements in the Sit-Down (General Motors at Flint, Chrysler, Ford). Ohio's labour question is a branch too.
5. **Fitzgerald leaves power** on every takeover; no event kills him. His real death in March 1939 is not scripted.
6. **The tree's six historical events plus the library's one** (section 4).

## 10. Open questions, and what is not in this tree

- **The Company Towns mechanic** (MCH section 10), if test games show the three settlements are too thin.
- **Detroit's other shore**: claims on the Ontario shore and the Canadian Soo if Canada breaks up (MCH section 8).
  There is no dispute for them in data/foreign.toml, and the standards forbid claims from focuses.
- **A Great Lakes flotilla** from the Dubuque and the Naval Militia, if the Lakes are ever made navigable (MCH
  section 4).
- **Wilson's successor** at the head of the 32nd: none was found for 1936 to 1938 (MCH Gaps).
- **The Sojourner Truth Homes and Belle Isle** events (1942 and 1943), firing if the upgrading lists were never
  opened (MCH section 10, events 7). Left out: they fall after most games' decisive years.
- **Portraits** for Murphy, Ford, Bennett and the rest: the 0.9 people pass.
