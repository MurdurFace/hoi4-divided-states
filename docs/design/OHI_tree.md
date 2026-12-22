# The Ohio focus tree

Status: **first version built (0.9), untested in game.** The fourth state tree after Texas ([TEX_tree.md](TEX_tree.md)),
Louisiana ([LOU_tree.md](LOU_tree.md)) and Washington ([FED_tree.md](FED_tree.md)), in data/focus/OHI.toml, with
spirits in data/ideas/OHI.toml, events in data/events/OHI.toml and characters in data/characters/OHI.toml. Sources:
the Ohio dossier [docs/research/us/OHI.md](../research/us/OHI.md), cited below as [OHI n] for its numbered sources and
"OHI section n" for its sections. Rules: [standards.md](../standards.md), [lore.md](../lore.md). The Columbus
Restoration mechanic: [dynamics.md](dynamics.md) section 7, built by tools/columbus.py from data/columbus.toml.

Ohio is tier 1, leader of the Ohio Valley League (Indiana, Kentucky, West Virginia), with the `restore` agenda and
no hand-assigned traits; steel is read from the game files. It starts with three state spirits: The Idle Mills,
Blood at the Auto-Lite Gates and Cradle of Aviation. Governor Martin L. Davey, a Democrat, holds Columbus with a
legislature split almost seat for seat [OHI 2][OHI 3].

**The idea of the tree.** Ohio never asked for sovereignty and is the most reluctant of the new nations (OHI
section 7). Its answer to the collapse is not independence but a rival road back to the Union: Columbus as the
keeper of the Union's forms, against Washington's caretakers. The tree is built around that rivalry. Every
branch either feeds the Columbus Restoration (legitimacy, recognitions, the compact, the Fifth Corps Area) or is
the price of it (the labour question that decided Ohio's politics from 1934 to 1937, the Black Legion, the river).

## 1. What Ohio keeps and what it replaces

| Shared area | For Ohio | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by The Statehouse: four Ohio paths, and Davey's governorship beside them | The dossier names real people for every ideology (OHI section 2) |
| Economy (20) | **Kept** | The Great Collapse answer is shared; the steel branch (Coal and Steel) is Ohio's by its resources. The Arsenal of the Lakes hangs off it |
| Military (17) | **Kept**, less the three air focuses | Wright Field gives Ohio its own air claim (OHI section 4) |
| Foreign policy (13) | **Kept**, less Old Claims | Bloc and Washington mechanics stay identical; the Toledo Strip replaces the generic claim, and the Columbus Restoration stands beside it |
| Agendas (15) | **Kept** | Driven by tools/agendas.py; Ohio's `restore` agenda opens Keep the Union's Forms |

Kept from the shared tree: the recovery chain, money and the state bank, the factories and research, Coal and
Steel, the Guard, the regional conference that creates the Ohio Valley League, Recognise or Reject Washington, and
the restore agenda's three focuses. Hidden shared focuses: A State Air Service (with Pursuit and Attack Squadrons)
and Old Claims. Ohio has no naval base, so the state navy branch stays hidden by its own condition.

Size: 72 new focuses and about 40 shared ones visible to Ohio, about 113 in all, within the standards' 80 to 120.
Four exclusive political paths, the three-way labour choice, the choice between rivalry and concord with Washington
and the choice over the Toledo Strip keep one game to about half.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. "Legitimacy" is Columbus's restoration legitimacy
(`dsa_col_legitimacy`, 0 to 100, dynamics.md section 7). The AI's default path follows the history as the lore
bends it: Davey's Democrats until the Republican recovery, the Restoration under Bricker, the Guard sent to the
mills in 1937, Wright Field and the Buckeye Division, and Columbus proclaimed as the rival of Washington.

### 2.1 The Statehouse (politics, 27)

The root replaces The Union Is Gone. Four mutually exclusive paths follow, each of six or more focuses, ending in a
change of government and a spirit. They call the shared movement effects as the shared paths do.

| Focus | Effect | Source |
| --- | --- | --- |
| **Sovereignty Returned** (root, 5) | 50 PP, +5% stability | the reluctant state (OHI section 7); the Toledo War of 1835, the last time Ohio's militia took the field as if sovereign [OHI 40] |

**The Restoration (democratic): Bricker, Taft and Burton.** The AI's default. Davey governs until it ends.

| Focus | Effect | Source |
| --- | --- | --- |
| The Attorney General's Case | +10% democratic, movement boost | Bricker, attorney general from January 1933 [OHI 64] |
| Burton Cleans Up Cleveland | +5% stability, 50 PP; recruits Burton as an advisor | Burton, reform mayor from November 1935 [OHI 52] |
| Taft's Balanced Budget | Spirit A Balanced Budget (+10% PP gain, -3% stability); recruits Taft | Taft, former Speaker, the fiscal conservative of the 1938 recovery [OHI 53] |
| Open the City Wards | Civil Rights +10; +3% stability; recruits Holly as an advisor | Cleveland's segregated hospital wards and the Future Outlook League's boycotts [OHI 56] |
| Prosecute the Patronage | Removes The Statehouse Scandals if held; +3% stability, -25 PP | Davey's patronage scandals and his 1938 primary defeat [OHI 3][OHI 4] |
| The Restoration Government | Not before 8 November 1938, unless Bricker won the 1936 election; democratic government with elections; Bricker leads; spirit The Restoration Statehouse (+10% stability, +5% PP gain); legitimacy +5 | Bricker's election in 1938 [OHI 5][OHI 64]; the Republican House of 1939 [OHI 2] |
| A Constitution for the States | Legitimacy +8, or 100 PP before the Restoration is proclaimed | the dossier's constitutional convention (OHI section 10, branch 2); invented |

**The Buckeye Commonwealth (non-aligned): Coxey, paper money and the farm counties.** Coxey is 81: a figurehead for
a money-reform government, as the dossier suggests. Donahey is its honest face.

| Focus | Effect | Source |
| --- | --- | --- |
| The Union Party | +10% non-aligned, movement boost | the Union Party's 4.39 percent in Ohio [OHI 41][OHI 68] |
| Coxey of Massillon | 50 PP; Social Justice +5 | Coxey's Army of 1894, Massillon's mayor in the early 1930s [OHI 51] |
| The North-West Counties | +5% stability; Social Justice +10 | Putnam 20.5, Mercer 18.0, Seneca 14.9 percent for Lemke [OHI 41] |
| Non-Interest-Bearing Bonds | Spirit Coxey's Paper (+10% construction speed, -5% stability) | Coxey's lifelong programme of public works paid with new paper money [OHI 51] |
| The Buckeye Commonwealth | Not before 1937; non-aligned government, no elections; Coxey leads, Davey goes home to Kent; spirit The Buckeye Commonwealth (+10% PP gain, democratic drift -0.02) | the dossier's country name (OHI section 10); the takeover is invented |
| Veto Vic's Council | Recruits Donahey; +5% stability, 50 PP | Donahey's 76 vetoes of every tax rise [OHI 54] |

**The Night Riders (fascist): the Black Legion, written critically.** No fascist party of any size existed (OHI
section 2). The path is the Legion's own talk of seizing power, made real at a cost carried by its targets
(Catholics, Jews, Black Ohioans, immigrants, union members), with Effinger's weak hold on his chapters shown as
lasting instability. Taking it closes Unmask the Legion (section 2.2).

| Focus | Effect | Source |
| --- | --- | --- |
| The Legion in Lima | +10% fascist, movement boost | Effinger's Legion, run from Lima since about 1931 [OHI 16] |
| The Allen County Courthouse | 50 PP, -5% stability | the county prosecutor initiated in 1934 who never charged Effinger [OHI 18] |
| The Patriotic Legion | +10% fascist, -5% stability | Effinger's failed 1938 successor, here not failing [OHI 16] |
| The Night Riders | -5% stability; spirit The Flight from Ohio (monthly population -10%, factory output -5%); Michigan, Pennsylvania and Indiana -15 opinion | the floggings and intimidation of Catholics, Jews, Black people, immigrants and unions [OHI 16][OHI 17]; written as a cost |
| The Legion State of Ohio | Fascist government, no elections; Effinger leads; spirit The Legion State (+10% war support, -10% stability) | the dossier's country name (OHI section 10); invented |
| The Commanding General | Army experience 20, 2,000 manpower, -5% stability | Effinger's title and his weak real control [OHI 16]; invented |

**The Workers' Commonwealth (communist): the leagues and the sit-downs.** Firmly alt-history: Browder took 0.17
percent in 1936 (OHI section 2). It comes through the unions and the unemployed, not the ballot; the takeover is not
available before 1938.

| Focus | Effect | Source |
| --- | --- | --- |
| Remember the Auto-Lite | +5% communist, movement boost | Toledo, 24 May 1934 [OHI 12] |
| The Unemployed Leagues | +5% communist; Industrial Unions +5 | the Ohio Unemployed League, founded at Columbus in February 1933 [OHI 24] |
| The Sit-Down Spreads | Not before 1937; +10% communist, -5% stability | Akron 1936 and Fisher Body 1936 [OHI 23][OHI 20] |
| Williamson's District | +10% communist; recruits Mortimer as an advisor | the party's Ohio district, 600 to 3,500 members from 1933 to 1940 [OHI 19][OHI 22] |
| The Ohio Workers' Commonwealth | Not before 1938; communist government, no elections; Williamson leads, Davey goes into exile | the dossier's country name (OHI section 10); invented |
| The Councils Run the Mills | Shared Workers' Commonwealth spirit; -5% stability | invented |

### 2.2 The Tree Surgeon (flavour, 6)

Davey's own governorship, open whatever path is taken (OHI section 10, branch 1). It gives early power and a
scandal that must be paid for.

| Focus | Effect | Source |
| --- | --- | --- |
| The Tree Surgeon's Governor | 25 PP | Davey, head of the Davey Tree Expert Company, governor from January 1935 [OHI 3][OHI 4] |
| Repeal the Food Tax | +5% stability, -50 PP | the sales tax on food, beaten by initiative petition [OHI 3] |
| Schools and Pensions | +3% stability; Townsend Clubs +5 | state school funding and wider old-age pensions [OHI 3] |
| The Governor's Guard | Army experience 10, +3% war support | Guard money spent on a limousine; the Guard and the new Highway Patrol as the governor's own [OHI 3][OHI 27] |
| The Patronage Rolls | 100 PP; spirit The Statehouse Scandals (-5% stability, democratic drift -0.01), removed by Prosecute the Patronage or any change of government | the patronage scandals that cost him renomination [OHI 3][OHI 4] |
| Unmask the Legion | Removes The Night Riders of Lima; -50 PP; Michigan +15 opinion; closed on the Night Riders path | the Poole murder and the Detroit trials, the Allen County prosecutor's refusal to extradite [OHI 16][OHI 18] |

### 2.3 Where the Guard Goes (the labour question, 7)

Ohio's history from 1934 to 1937 was decided by where it sent the Guard (OHI section 10, the proposed Labour Peace
mechanic). Ohio already has its one unique mechanic (the Restoration, standards section 9), so the labour question
is a branch and a forced choice, not a mechanic. No choice rewards violence against strikers: the employers' option
pays in factory output and takes its cost in stability and the communist drift.

| Focus | Effect | Source |
| --- | --- | --- |
| The Labour Question (root) | 25 PP | Akron, Toledo and the Mahoning Valley (OHI section 5) |
| An Inquiry into the Auto-Lite | Removes Blood at the Auto-Lite Gates; -50 PP | the Guard's shooting of Hubay and Cyigon [OHI 12][OHI 13] |
| The Highway Patrol, Not the Guard | +3% stability; the Little Steel event gains a cheaper peaceful option | Black's patrol, first class sworn in November 1933 [OHI 27] |
| **Where the Guard Goes** (choice of three) | | |
| Recognise the Unions | Spirit The Labour Settlement (+5% stability, +5% recruitable population, -5% PP gain); Industrial Unions +10 | Akron's settlement of 1936 and the Fisher Body agreement [OHI 23][OHI 20] |
| A State Labour Board | -75 PP; spirit Industrial Mediation (+3% stability, +3% factory output) | invented: the middle of the dossier's bar |
| The Little Steel Way | Spirit The Employers' Peace (+10% factory output, -5% stability, communist drift +0.02); recruits Girdler | Girdler's refusal to recognise the union, the companies' private arms [OHI 14][OHI 15]; the historical choice |
| The Akron Settlement | Needs Recognise the Unions or the Labour Board; +3% stability; recruits Dalrymple | the six-hour shift and seniority won in March 1936 [OHI 23] |

### 2.4 The Arsenal of the Lakes (economy, 7)

Hangs off the kept economy's Reopen the Mills and State University Research.

| Focus | Effect | Source |
| --- | --- | --- |
| Willys Out of Receivership | Motorised research bonus; +1 infrastructure in Toledo | Willys-Overland in receivership 1933 to 1936 [OHI 45] |
| White Motor's Trucks | 150 trucks | White Motor at Cleveland [OHI 20] |
| The Mahoning Mills | Steel +4 in the Mahoning Valley | Republic and Youngstown Sheet and Tube [OHI 14] |
| The Rubber Capital | Synthetic rubber research bonus | Goodyear, Firestone, Goodrich and General Tire at Akron [OHI 23] |
| Kettering's Laboratory | Electronics research bonus; recruits Kettering | GM Research at Dayton under Kettering [OHI 49] |
| Lima's Tanks | Not before 1940; armour research bonus | Lima Locomotive's M4A1 production from 1942 [OHI 48] |
| The Ravenna Ordnance Works | Not before 1940; one military factory | the Ravenna plant, production from August 1941 [OHI 57] |

### 2.5 Wright Field (air, 6)

Replaces the shared air service.

| Focus | Effect | Source |
| --- | --- | --- |
| The Materiel Division | Needs The Guard Answers to the State; air experience 25; recruits Robins as air chief | Wright Field, Robins commanding 1935 to 1939 [OHI 30][OHI 31][OHI 65] |
| Patterson Field | Air base +2 in Cincinnati, Dayton and the West | the Fairfield Air Depot [OHI 30] |
| The Bomber Trials | Heavy bomber research bonus | the Boeing 299 trials of 1935, the XB-15 in December 1936 [OHI 30] |
| The Wright Brothers' City | Recruits Orville Wright as a theorist; air experience 10 | Orville Wright in Dayton [OHI 59] |
| LeMay the Navigator | Recruits LeMay as air chief | LeMay, born in Columbus, first lieutenant from 1935 [OHI 35] |
| Goodyear Aircraft | Not before 1940; air experience 25 | Goodyear Aircraft formed at Akron, December 1939 [OHI 43] |

### 2.6 The Buckeye Division (military, 6)

Beside the kept Guard branch.

| Focus | Effect | Source |
| --- | --- | --- |
| Fort Hayes and Camp Perry | Needs The Guard Answers to the State; army experience 15, 1,000 infantry equipment | the 37th Division's camp and the Fifth Corps Area headquarters [OHI 8][OHI 32][OHI 33] |
| Beightler Comes Home | Recruits Beightler as a general | Beightler, back from the General Staff in 1936 [OHI 10] |
| The National Matches | Infantry weapons research bonus | Camp Perry's rifle ranges [OHI 33] |
| The 107th Cavalry | Army experience 15; Kentucky +10 opinion | brigaded with Kentucky's 123rd, the 1936 Fort Knox trials [OHI 29] |
| Eichelberger Comes Home | Recruits Eichelberger as a general | Eichelberger, born at Urbana [OHI 36]; the lore's home-state rule |
| The Buckeye Field Army | Not before 1939; 5,000 manpower, army experience 25 | the division inducted under Beightler in 1940 [OHI 8][OHI 10] |

### 2.7 The Toledo Strip (foreign, 2)

Replaces Old Claims, beside the kept foreign branch. A forced choice over the dispute `toledo_strip` with
Michigan (data/disputes.toml).

| Focus | Effect | Source |
| --- | --- | --- |
| Hold the Toledo Strip (choice) | Two bunker levels in Toledo; +3% war support | the Toledo War of 1835 to 1836 [OHI 40][OHI 78] |
| A Lake Erie Commission (choice) | Offer to Michigan: if accepted, the dispute is settled as by compact (closed for `compact_days`, three years) and both sides gain +25 opinion; Michigan's player decides | the water line left open until 1973 [OHI 40] |

### 2.8 The Columbus Restoration (foreign, 12)

The heart of the tree. The proclamation moves from a decision into the branch's root focus: a nation's founding
claim reads better as a focus, and the AI takes focuses as reliably as decisions. Everything after it is the
existing mechanic (legitimacy, the three repeatable decisions, the states' recognition decision, the compact at
40, the proclamation at 80, the two-Union crisis), which the focuses feed rather than replace.

| Focus | Effect | Source |
| --- | --- | --- |
| **Proclaim the Columbus Restoration** (root) | Not before June 1936, with the restore agenda; begins the Restoration (legitimacy 5, any recognition of Washington ends) | dynamics.md section 7; OHI section 10, branch 2 |
| The Fifth Corps Area | Legitimacy +3, army experience 10 | Fort Hayes, headquarters for Ohio, Indiana, Kentucky and West Virginia [OHI 32][OHI 66] |
| A Convention at Columbus | Legitimacy +6 | invented, after the dossier's constitutional convention |
| Envoys to the Valley | Offer to Indiana, Kentucky and West Virginia: recognise Columbus, or decline; each player decides | the Fifth Corps Area's states [OHI 32] |
| **Answer the Caretakers** (choice of two) | | |
| No Caretakers in Columbus | Washington's legitimacy -5, Columbus +5; +5% war support | invented |
| The Concord of the Restorations | Offer to Washington: if accepted, a non-aggression pact, +25 opinion both ways, and whichever restoration proclaims first, the other is strongly inclined to merge into it; if refused, Columbus +3 | invented; the dossier's "rival road back to the Union" (OHI section 10) |
| The Compact's Charter | Needs the Columbus Compact led by Ohio; members +10 opinion; legitimacy +3 | dynamics.md section 7 |
| Envoys to the Lakes | Michigan, Pennsylvania, Illinois and New York +10 opinion; legitimacy +2 | the ore, coal and parts trades (OHI section 8) |
| A Common Defence under Columbus | Needs The Compact's Charter; army experience 25; every member +10 army experience | the Fifth Corps Area as the compact's command [OHI 32] |
| The Union Restored in Columbus | Needs the Union proclaimed in Columbus; spirit The Restored Union (+10% stability, +10% PP gain, +5% factory output) | invented |
| There Is Only One Union | Needs the Union proclaimed and Washington outside Ohio's faction; +10% war support, army experience 25 | the two-Union crisis (dynamics.md section 7) |
| The Union's Old Departments | Needs The Union Restored in Columbus; industry and electronics research bonuses (50%) | invented |

## 3. Spirits

New spirits in data/ideas/OHI.toml (values in the file and in section 2): A Balanced Budget, The Restoration
Statehouse, Coxey's Paper, The Buckeye Commonwealth, The Flight from Ohio (a lasting cost of the Night Riders path:
no focus removes it), The Legion State, The Statehouse Scandals, The Labour Settlement, Industrial Mediation, The
Employers' Peace and The Restored Union; and four timed spirits from events: The Whole Division on Flood Duty (-5%
factory output, 90 days), The Mills Reopened (+5% factory output, -5% stability, a year) and Steel Recognised (-5%
factory output, +3% stability, a year).

A fourth starting spirit is added in data/ideas/start_OHI.toml: **The Night Riders of Lima** (-3% stability, fascist
drift +0.02), the dossier's hidden Black Legion spirit made visible, removed by Unmask the Legion or turned into the
Legion State on the Night Riders path (OHI section 10, start spirits) [OHI 16][OHI 18]. Four is the standards'
limit.

Changes to the starting spirits: Blood at the Auto-Lite Gates was removed by the shared State Bill of Rights, which
Ohio no longer sees; it is now removed by An Inquiry into the Auto-Lite, and still by The Guard Answers to the State.

## 4. Events

Six historical events (standards section 7) and four cross-nation offers (eight events with their replies), in data/events/OHI.toml:

1. **The Tire Builders Sit Down** (14 February 1936, dated): mediate (-50 PP, +3% stability, Industrial Unions +5),
   back the sheriff and the Law and Order League (+50 PP, -5% stability, communist +2%, The Far Right +5), or leave
   it to Akron (-3% stability) [OHI 23][OHI 84].
2. **The Legion Exposed** (25 May 1936, while The Night Riders of Lima is held): Detroit asks for Effinger. Extradite him (-50 PP, removes The Night
   Riders of Lima, Michigan +15 opinion) or let Allen County protect him (+25 PP, fascist +3%) [OHI 16][OHI 18].
3. **The Great Lakes Exposition** (27 June 1936): invite the neighbours (-50 PP, +10 opinion from Michigan, Indiana,
   Kentucky, West Virginia and Pennsylvania, +3% stability) or a Cleveland fair (+2% stability) [OHI 42].
4. **The November Election** (3 November 1936, democratic Ohio only): Davey re-elected (+50 PP, +3% stability) or
   Bricker wins (Bricker leads from now, Davey retires, -2% stability, and the Restoration Government opens early) [OHI 5][OHI 41].
5. **The River Takes Cincinnati** (24 January 1937): call out the whole division (-5% factory output for 90 days,
   +5% stability), propose an Ohio River commission to Kentucky and West Virginia (an offer; -25 PP, +2% stability),
   or leave the river towns to themselves (-10% stability) [OHI 37][OHI 8][OHI 85].
6. **Little Steel** (26 May 1937): the outcome follows the labour choice. Send the Guard to reopen the mills (+5%
   factory output and -5% stability for a year, a further -5% stability and communist +3%; the Youngstown and
   Massillon deaths are its cost),
   keep the peace with the Highway Patrol (only after The Highway Patrol, Not the Guard; -50 PP), or recognise the
   union (Industrial Unions +10, -5% factory output for a year). With The Labour Settlement in force, the strike is
   settled without a fight (+3% stability) [OHI 14][OHI 15][OHI 86].
7. Offers: **Columbus Asks for Recognition** (to Indiana, Kentucky and West Virginia), **The Concord of the
   Restorations** (to Washington, with a reply), **A Lake Erie Commission** (to Michigan, with a reply), **An Ohio
   River Commission** (to Kentucky and West Virginia). The other player always decides.

## 5. Characters

Through tools/characters.py, in data/characters/OHI.toml. Every person is real and cited; where a dossier fact
was thin, section 13 of the dossier now adds sources [OHI 81] to [OHI 92]. Portraits: Davey keeps the existing photograph; the others
use the game's generic portraits until public-domain photographs are recorded (standards section 8).

- **Country leaders:** Martin L. Davey (democratic, start) [OHI 3]; John W. Bricker (democratic, by the
  Restoration Government or the 1936 election) [OHI 64]; Jacob S. Coxey (non-aligned) [OHI 51]; Virgil H. Effinger
  (fascist) [OHI 16]; John Williamson (communist) [OHI 19].
- **Political advisors:** Robert A. Taft [OHI 53], Harold H. Burton [OHI 52], A. Victor Donahey [OHI 54], Paul W.
  Litchfield [OHI 44], Tom M. Girdler [OHI 58], Charles F. Kettering [OHI 49], Wyndham Mortimer [OHI 22], John O.
  Holly [OHI 83], Sherman H. Dalrymple [OHI 82], Charles Sawyer [OHI 81].
- **Chiefs:** Emil F. Marx, chief of army [OHI 9]; Augustine Warner Robins, chief of air (The Materiel Division)
  [OHI 65]; Curtis E. LeMay, chief of air (LeMay the Navigator) [OHI 35]; Orville Wright, theorist [OHI 59].
- **Generals (four):** Dudley J. Hard and Gilson D. Light at the start [OHI 8][OHI 88]; Robert S. Beightler and Robert L.
  Eichelberger by focus [OHI 10][OHI 36].

## 6. Budget

Factories gained across the tree: 8 from the kept shared economy (Reopen the Mills 2, Industrial Expansion 1, A
State Arsenal 2, Arsenal of the State 2, Coal and Steel 1), plus the Ravenna Ordnance Works 1, not before 1940: 9,
against the tier 1 budget of 6 to 8. The exception is written down: Ohio starts with The Idle Mills and its own
branch adds a single factory late in the decade. If test games show Ohio running away, Ravenna becomes a building
slot. Research bonuses: 6 in Ohio's own branches (motorised, synthetic rubber, electronics, armour, heavy bomber,
infantry weapons) and two after the proclamation (The Union's Old Departments), against a budget of 6; the last
two need the Union proclaimed and are the reward for the whole mechanic. Free war goals or claims: none from a
focus; the two-Union crisis gives its war goals through the existing event.

## 7. Layout

Columns as Ohio sees them, left to right, with every pair on a row at least two columns apart: the Statehouse 0 to
15, the Tree Surgeon 17 to 21, Where the Guard Goes 23 to 29, the kept economy moved right by 14 (32 to 44) with
the Arsenal of the Lakes beside it (46 to 52), the kept military moved right by 20 (56 to 66) with Wright Field (68
to 72) and the Buckeye Division (74 to 78), the kept foreign policy moved right by 33 (82 to 95) with the Toledo
Strip (97 to 99) and the Columbus Restoration (102 to 110), and the agendas moved right by 48 (113 to 131).

## 8. Changes elsewhere

- **tools/columbus.py and data/columbus.toml:** the beginning of the Restoration is a scripted effect,
  `dsa_col_begin`, run by the root focus, and a state's recognition of Columbus is another, `dsa_col_recognise`, run
  by the states' decision and by accepting Envoys to the Valley; `begin_focus` in data/columbus.toml names that focus, and when it is set
  the begin decision is not generated. The two-Union crisis event (`dsa_columbus.3`) weighs the AI's answer by the
  Concord (global flag `dsa_restorations_concord`): merging becomes ten times likelier and refusing a tenth as likely.
  A player still decides.
- **data/ideas/start_OHI.toml:** the fourth spirit, and Auto-Lite's new way out.

## 9. Decided

Decided by the building session on 21 December 2026, as the user's sessions for Louisiana and Washington decided
theirs, and open to the user's review:

1. **The proclamation is a focus.** The decision went because Ohio is the only nation that could take it.
2. **Coxey leads the non-aligned path** as an 81-year-old figurehead; Donahey is its advisor. Davey cannot lead two
   ideologies (the character system gives one leader role to a character), and the dossier's own Davey branch is
   kept as a path-free flavour branch instead.
3. **Davey leaves power** on every path's takeover: Bricker's Restoration Government or his 1936 election retires
   him, Coxey's Commonwealth sends him home to Kent, the Legion turns him out, the councils drive him from the state.
   All invented. No event kills him.
4. **No Labour Peace mechanic**: Ohio's one mechanic is the Restoration; the labour question is a forced choice.

## 10. Not in this tree, written down for later

- **Admission by consent for Columbus** (dynamics.md section 12.4, D4), declined on 21 December 2026 for 0.7.
  A Restored Union that cannot grow except by its compact may need it after the observer runs.
- **Arbitration by Columbus** (dynamics.md section 7), not built.
- **A Lake Erie flotilla under King** (OHI section 4) if the Lakes are ever made navigable.
- **Portraits** for Bricker, Taft, Burton and the rest: the 0.9 people pass.
