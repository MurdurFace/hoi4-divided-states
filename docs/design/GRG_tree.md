# The Georgia focus tree

Status: **design written 21 December 2026; first version built, untested in game.** The third state tree, after Texas
([TEX_tree.md](TEX_tree.md)) and Louisiana ([LOU_tree.md](LOU_tree.md)), built in data/focus/GRG.toml, with spirits in
data/ideas/GRG.toml, events in data/events/GRG.toml and characters in data/characters/GRG.toml. Sources: the Georgia
dossier [docs/research/us/GRG.md](../research/us/GRG.md), cited below as [GRG n] for its numbered sources and "GRG
section n" for its sections. Rules: [standards.md](../standards.md), [lore.md](../lore.md), [dynamics.md](dynamics.md),
[blocs.md](blocs.md).

Georgia is tier 3, leader of the Southeastern Conference, with the `build_bloc` agenda and the traits
`federal_installation`, `jim_crow` and `emergency_rule`. It starts non-aligned under Eugene Talmadge (neutrality 58,
democratic 30, fascist 9, communist 3) with three state spirits: Government by Talmadge, County Unit Rule and the White
Primary, and Home of the Infantry. Its disputes are the 35th Parallel with Tennessee and the Savannah River with South
Carolina (data/disputes.toml); its coup faction is the Black Shirts (data/politics.toml); its election falls on 9
September 1936, decided by county unit votes. Washington's property register lists Fort Benning (data/washington.toml).
In every observer run so far Georgia stayed non-aligned to 1942 (dynamics.md section 1).

**The starting point.** Talmadge is in his second and constitutionally last term [GRG 2][GRG 10]. He already governs
around the legislature: the three-dollar car tag by proclamation, the Highway Board put out under martial law in 1933,
4,000 Guardsmen against the textile strike in 1934 [GRG 3][GRG 68]. The 1935 legislature went home without passing an
appropriations act, and on 24 February 1936 he has the treasurer and the comptroller general carried out of their
offices [GRG 69]. With the Union gone, the question the tree asks is whether the term limit still binds him, and who
in Georgia will make it bind.

## 1. What Georgia keeps and what it replaces

| Shared area | For Georgia | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by The Governor's State: four Georgia paths | The dossier names real people for every ideology and the most personalised state government in the South (GRG sections 2, 5 and 10) |
| Economy (20) | **Kept**, with the Mills and the Fields and Pine and Port beside it | The Great Collapse answer is shared; the mills, cotton, Savannah's pine and Atlanta's railways are Georgia's own |
| Military (17) | **Kept**, with Home of the Infantry beside it | Fort Benning and the 30th Division are Georgia's one standout asset (GRG section 4) |
| Foreign policy (13) | **Kept**, less Old Claims | The 35th Parallel replaces the generic claim; bloc and Washington mechanics stay identical |
| Agendas (15) | **Kept** | Driven by tools/agendas.py |

Kept from the shared tree: the recovery chain, money and the state bank, the factory and research focuses, the Guard,
the air service and the navy (Georgia is coastal), Seize the Federal Installations (the trait), the regional
conference that creates the Southeastern Conference, Answer Washington, and the Lead the Region agenda. Hidden shared
focus: Old Claims. Restore the Franchise and the shared political paths go with the politics branch; the starting
spirits get new ways out (section 3).

Size: 66 new focuses plus about 40 shared ones visible to Georgia, roughly 106 in all, within the standards' 80 to
120. About half are reachable in one game.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. Movement strengths are the variables of movements.md
(`dsa_mv_far_right`, `dsa_mv_civil_rights`, `dsa_mv_share_our_wealth`). The AI's default path follows the history as
the lore bends it: Talmadge keeps the Capitol, the mill towns are held under the Guard, Benning becomes the state's
army school, and the Southeastern Conference is built by consent.

### 2.1 The Governor's State (politics, 27)

The root replaces The Union Is Gone. Four mutually exclusive paths follow, each of six or more focuses, ending in a
change of government (or, for Talmadge's own path, an end to the term limit) and a spirit. Talmadge is the non-aligned
leader; on the other three paths the takeover removes him, as Louisiana's tree removes Long, and each focus says how.

| Focus | Effect | Source |
| --- | --- | --- |
| **The Last Term** (root, 5) | 50 PP, +5% stability | Talmadge's second term, to January 1937, and the third-term bar [GRG 2][GRG 10] |

**The Governor's State (non-aligned): Talmadge, his Guard and the county unit.** The AI's default.

| Focus | Effect | Source |
| --- | --- | --- |
| The Three-Dollar Tag | +10% non-aligned, movement boost | the licence fee cut by proclamation [GRG 2][GRG 3] |
| The Highway Board Under Guard | 50 PP, -5% democratic | martial law over the Highway Department, 19 June to 20 July 1933 [GRG 68] |
| Spend Without the Legislature | 100 PP, -3% stability | the treasurer and comptroller removed, 24 February 1936 [GRG 69] |
| The Public Service Commission | 25 PP, +3% stability | the elected commission replaced when it would not cut rates [GRG 2][GRG 3] |
| No Third-Term Bar | Non-aligned government, no elections; swaps Government by Talmadge for The Governor's State (+15% PP gain, +3% stability, democratic drift -0.03, -5% consumer goods for the lost services) | the term limit that really ended his governorship [GRG 10]; the suspension is invented |
| Redwine's Senate or Camp's Guard (choice of two) | Redwine's Senate: +10% PP gain; or Camp's Guard: +5% stability, +5% war support | Redwine, Senate president and chosen successor [GRG 11][GRG 57]; Camp, adjutant general and the instrument of martial law [GRG 25][GRG 68] |

**The Regulars (democratic): Russell, Rivers and the constitution.**

| Focus | Effect | Source |
| --- | --- | --- |
| The Anti-Talmadge Democrats | +10% democratic, movement boost | the Talmadge against anti-Talmadge division inside one party [GRG 2][GRG 15] |
| Russell's Reorganisation | 50 PP, +3% stability | 102 agencies cut to 18 in 1931 [GRG 12]; the Reorganization Act [GRG 81] |
| Hold the Primary | +5% democratic, +3% stability | the 9 September 1936 primary: Russell 344 unit votes to Talmadge's 66 [GRG 77][GRG 11] |
| Restore the Treasurer | Removes Government by Talmadge; -50 PP, +5% stability | Hamilton restored by the 1937 legislature [GRG 69] |
| The Regulars Take the Capitol | Democratic government with elections; Talmadge goes home to Sugar Creek; spirit The Constitution Restored (+10% stability, +5% PP gain) | invented end state for the faction |
| The Little New Deal | Spirit Rivers's Programme (+10% stability, +10% consumer goods) | Rivers's 1937 programme: the State Patrol, the seven-month term, free textbooks, unfunded [GRG 10][GRG 79][GRG 80] |
| Arnall's Reforms | Not before 1939; 100 PP, +5% stability; recruits Arnall | Arnall attorney general from 1939, later the chain gang and poll tax reforms [GRG 15] |

The Little New Deal costs consumer goods on purpose: the dossier's Rivers spent federal money he will not have here
(GRG section 2, lore note).

**The Georgia National State (fascist): the Black Shirts, the Klan and the general, written critically.** No fascist
party of any size existed (GRG section 2). The path rests on the 1930 Black Shirts, the shrunken Klan in Atlanta, and
Moseley, the senior Regular in the state, whose political views became public only in 1939 [GRG 20][GRG 21][GRG 23].

| Focus | Effect | Source |
| --- | --- | --- |
| The Black Shirts March Again | +10% fascist, movement boost; far right +5 | the Order of Black Shirts, Atlanta 1930, 21,000 claimed, aimed at Black workers' jobs [GRG 20] |
| The Klan's Courthouse Men | +5% fascist, -3% stability | about 1,400 members in 1930 but woven into courthouse politics [GRG 21][GRG 22] |
| The General at the Biltmore | +10% war support, -5% stability | Moseley in Atlanta, the plots courted around him after 1938 [GRG 23][GRG 24]; moved earlier, invented |
| The Georgia National State | Fascist government, no elections; Talmadge is put out of the Capitol; Moseley becomes regent (Evans leads if Washington already has Moseley); -5% stability | the dossier's country name (GRG section 10); invented |
| The Antitoxin Speeches | +10% war support, -5% stability, -10 opinion from every democratic neighbouring state | Moseley's 1939 words on fascism as an "antitoxin" [GRG 23]; written as a cost |
| The Regulars at McPherson | Army experience 25, 2,000 manpower, -5% stability | the 22nd Infantry at Fort McPherson [GRG 67]; invented |

**The Workers' and Farmers' Commonwealth (communist): a long, very hard chain.** The real party numbered perhaps ten
in Atlanta [GRG 16]; the path needs communism above 2% to open and its takeover is not available before 1938.

| Focus | Effect | Source |
| --- | --- | --- |
| Free Angelo Herndon | +5% communist, movement boost | the Herndon case, free on bail since December 1935 [GRG 17][GRG 60] |
| The Mill Hands Remember | +5% communist; not before July 1936 | the 1934 strike and the internment at Fort McPherson [GRG 36][GRG 78] |
| The Sharecroppers' Locals | +10% communist, -5% stability | two-thirds of farmland sharecropped; 12 percent of Black farmers owning land [GRG 8] |
| Davis Comes Home | +10% communist, -10% stability; not before 1937; recruits Davis | Benjamin Davis Jr., Herndon's lawyer, to Harlem in 1935 [GRG 18] |
| The Workers' and Farmers' Commonwealth | Communist government, no elections; Talmadge flees Atlanta; not before 1938 | the dossier's country name (GRG section 10) |
| Break the County Unit | Shared Workers' Commonwealth spirit; removes County Unit Rule; -5% stability | the 1917 system [GRG 9] |

### 2.2 The Colour Line (sensitive history, 7)

The two directions the lore requires (GRG section 10, branches 2 and 3). Entrenchment is penalty-only, written from the
point of view of those it is done to, and never yields factories or manpower.

| Focus | Effect | Source |
| --- | --- | --- |
| The County Unit Vote | 25 PP; opens the branch | 410 unit votes, rural counties outvoting the cities [GRG 9] |
| Ten Thousand Names | Removes County Unit Rule and the White Primary (or Entrenchment) and adds the shared Franchise Restored spirit; -5% stability (-10% if Entrenchment was taken); civil rights +10; recruits Dobbs; backlash tooltip; not on a fascist government | Dobbs's 1936 drive to register 10,000 [GRG 48][GRG 61]; the white primary and poll tax [GRG 45] |
| End the Chain Gang | +3% stability, -25 PP | the county chain gangs and Arnall's reforms [GRG 46][GRG 15] |
| The Anti-Lynching Pledge | +5% stability, +3% democratic | Ames's association, founded in Atlanta in 1930 [GRG 47][GRG 44] |
| The University System | Spirit: research speed +3% | the Board of Regents from 1932 [GRG 81] |
| Entrenchment | Swaps County Unit Rule for Entrenchment (conscription -15%, factory output -10%, stability -5%, monthly population -10% for emigration), 50 PP; backlash tooltip; never efficient; closed once Ten Thousand Names is taken | the 1946 "restore the white primary" platform moved forward ten years [GRG 2][GRG 3] |
| Purge the Regents | Requires Entrenchment; not before 1940; event *The Regents and the Dean* | the Cocking affair of 1941 and the lost accreditation [GRG 82][GRG 83] |

Ten Thousand Names is the way out of Entrenchment as well, at a higher price, so no exception to standards section 6
is needed.

### 2.3 The Mills and the Fields (economy and flavour, 8)

The founding labour crisis: two years after 44,000 Georgia mill hands walked out and the Guard interned pickets at
Fort McPherson, the mills are open and nothing is settled.

| Focus | Effect | Source |
| --- | --- | --- |
| The Mill Hands of 1934 | 25 PP; opens the branch | the general strike in Georgia, 60 locals, the deaths at Trion and Augusta [GRG 36][GRG 37] |
| Martial Law in the Mill Towns (choice) | Spirit Martial Law in the Mill Towns: +5% PP gain, war support +3%, stability -5%; event *Labour Day, Two Years On* | the 17 September 1934 proclamation and the Fort McPherson internment [GRG 78][GRG 32] |
| A State Textile Board (choice) | Spirit The Textile Board: stability +5%, consumer goods +3% (a cost: the wage awards); -50 PP; same event, its second option cheaper | invented, after the strike's demand for arbitration [GRG 37] |
| Five-Cent Cotton | 50 PP to relief, +3% stability | cotton at 5.66 cents in 1931, the boll weevil, the drought [GRG 8] |
| Diversify the Fields | Spirit for two years: stability +3%, consumer goods +3% (a cost) | the boll weevil since 1915 and the one-crop South [GRG 8] |
| Bibb's Uniform Contracts | 1,500 infantry equipment, 300 support equipment | Bibb Manufacturing at Macon, uniforms and netting [GRG 36] |
| Rayon at Rome | One civilian factory in North-West Georgia; Italy +15 opinion | the Italian-owned American Chatillon plant [GRG 36] |
| Woodruff's Coca-Cola | Spirit: trade opinion +15%; recruits Woodruff | Coca-Cola under Woodruff from 1923 [GRG 40] |

### 2.4 Pine and Port (economy, 7)

Hangs off Charter a State Bank in the kept economy.

| Focus | Effect | Source |
| --- | --- | --- |
| Herty's Laboratory | Industry research bonus (50%) | newsprint from Southern pine at Savannah [GRG 84] |
| The Union Bag Mill | One civilian factory in Savannah and the Coast; not before July 1936 | the kraft mill that started in July 1936 [GRG 85] |
| Savannah Machine and Foundry | One dockyard in Savannah and the Coast | the yard since 1912 [GRG 7] |
| The Port of Brunswick | Naval base +1 in Savannah and the Coast, 10 convoys | the second port [GRG 6][GRG 7] |
| Candler Field | Air base +1 in Atlanta, transport research bonus | third busiest airport in the country by 1930, Eastern and Delta [GRG 35] |
| The Western and Atlantic | +1 infrastructure in Atlanta and in North-West Georgia | the state-owned railway to Chattanooga [GRG 38] |
| A Bomber Plant at Marietta | Not before 1940; strategic bomber research bonus, air base +1 in Atlanta | the Bell plant of 1943 [GRG 41]; moved earlier |

### 2.5 Home of the Infantry (military, 10)

Beside the kept Guard branch.

| Focus | Effect | Source |
| --- | --- | --- |
| Benning Is Georgia's | Requires The Guard Answers to the State; army experience 25; tooltip on Washington's property claim | the Infantry School [GRG 31]; Fort Benning in data/washington.toml |
| The 30th Division at Macon | Army experience 15, 1,000 infantry equipment | Henry D. Russell's division headquarters [GRG 26][GRG 63] |
| The Infantry School Faculty | Land doctrine -50% once | the centre of US infantry doctrine since the late 1920s [GRG 31] |
| Lawson Field | Air base +1 in Atlanta, air experience 15 | Benning's airfield [GRG 31] |
| Vinson's Navy | Requires A State Navy; naval research bonus, navy experience 25; recruits Vinson as a theorist | Vinson, Naval Affairs chairman from 1931 [GRG 14] |
| Hunter Comes Home | Requires A State Air Service; fighter research bonus; recruits Hunter as air chief | Frank O'D. Hunter, Savannah-born ace [GRG 51] |
| Camps at Hinesville and Augusta | Not before 1940; 2,000 manpower, army experience 20 | Camp Stewart and Camp Gordon [GRG 41] |
| Hodges Comes Home | Recruits Hodges as general and theorist, army experience 10 | Perry-born, Infantry School instructor [GRG 49][GRG 64] |
| The 24th Infantry | 3,000 manpower, army experience 15, -3% stability; not on a fascist government or under Entrenchment | the segregated regiment at Benning, and the deaths of 1941 [GRG 31] |
| The Test Platoon | Not before August 1940; army experience 25, land doctrine -25% once | the Parachute Test Platoon at Lawson Field, August 1940 [GRG 31] |

The dossier offered a choice for the 24th Infantry, integrate or disband. Only the first is built: disbanding a
regiment because of its soldiers' race is not given a button with a reward.

### 2.6 Capital of the South (foreign, 7)

Beside the kept foreign branch, built on the three ready-made arguments for a south-eastern bloc: the Fourth Corps
Area, the 30th Division's four states and Atlanta's railways (GRG section 8). One forced choice: press the 35th Parallel
claim on Tennessee, or settle it by compact.

| Focus | Effect | Source |
| --- | --- | --- |
| Capital of the South | Spirit: trade opinion +10%; every state of the Southeastern Conference's home list +10 opinion | the rail hub, the corps area headquarters, Candler Field [GRG 38][GRG 24][GRG 35] |
| Old Hickory's Four States | Offer event to North Carolina, South Carolina and Tennessee: if accepted, a non-aggression pact and +25 opinion both ways; each player decides | the 30th Division, headquarters at Macon [GRG 26]; dynamics.md section 3.5 |
| The Savannah River Commission | Offer event to South Carolina: a joint harbour commission, a non-aggression pact and +25 opinion both ways; dispute `savannah_river` stays open | the 1797 line and the 1923 case [GRG 5] |
| Talmadge and the Kingfish | +15 opinion both ways with Louisiana, Share Our Wealth +5 in Georgia | the brief alliance with Long in 1935 [GRG 3] |
| The Fourth Corps Area | Requires Convene the Regional Conference and faction leadership; army experience 15; members +10 opinion and +3% war support | the corps area that tied eight states to Atlanta [GRG 24] |
| The Chattanooga Compact (choice) | Offer event to Tennessee: river access, a non-aggression pact and +25 opinion; dispute `thirty_fifth_parallel` stays open | the 1818 survey [GRG 5] |
| The 35th Parallel Claim (choice) | Shared Prepared Claims spirit; not before 1937; tooltip to the Disputes decisions | dispute `thirty_fifth_parallel` [GRG 5] |

No focus takes territory or gives a war goal. As with Texas's Bridge at Denison, the offers make pacts and improve
relations only; a scripted effect that settles a dispute by compact is still a follow-up (TEX_tree.md section 7).

## 3. Spirits

New spirits in data/ideas/GRG.toml: The Governor's State, Redwine's Senate, Camp's Guard, The Constitution Restored,
Rivers's Programme, Entrenchment, The University System, Martial Law in the Mill Towns, The Textile Board, Diversified
Fields, Coca-Cola's Network, Capital of the South.

Changes to the starting spirits in data/ideas/start_GRG.toml: Government by Talmadge is removed by Restore the
Treasurer or turned into The Governor's State (it was removed by the shared Reconvene the Legislature and Rule by
Proclamation, which Georgia no longer sees); County Unit Rule and the White Primary by Ten Thousand Names, Entrenchment
(a swap) or Break the County Unit (it was the shared Restore the Franchise). Home of the Infantry is positive and stays.

## 4. Events

Six historical events (standards section 7 asks for three to six) and three cross-nation offers, in
data/events/GRG.toml:

1. **The Grass Roots Convention** (29 January 1936, dated): Talmadge speaks at Macon to a crowd a third the size he
   promised. Seek a Southern league (+10 opinion from the Conference's home states), a platform of his own (+5%
   non-aligned, -3% stability for the ridicule), or come home (+25 PP) [GRG 75][GRG 76][GRG 3].
2. **The Treasurer Is Carried Out** (24 February 1936, dated): the treasurer and comptroller removed (+75 PP, -5%
   stability, -3% democratic), or the governor waits for the courts (+3% stability, -25 PP) [GRG 69].
3. **Gainesville** (6 April 1936, dated): the tornado. State relief (-50 PP, +3% stability), the Guard to Gainesville
   (-25 PP, +3% war support), or leave it to the county (-5% stability) [GRG 42].
4. **The Term Runs Out** (1 August 1936, dated; only while Talmadge leads and No Third-Term Bar is not taken): hold the
   primary (+5% stability, +5% democratic), run Redwine (+5% non-aligned, +25 PP), or postpone it (+50 PP, -10%
   stability, -5% democratic). The real primary on 9 September stays in data/politics.toml [GRG 10][GRG 11][GRG 77].
5. **Labour Day, Two Years On** (a week after either mill choice): the mills walk out again. Intern the pickets
   (-5% stability, +5% war support) or negotiate (-75 PP, or -25 with The Textile Board)
   [GRG 36][GRG 78].
6. **The Herndon Verdict** (26 April 1937, dated; the day of the real Supreme Court ruling): with no Supreme Court
   above it, Georgia's court decides. Uphold the insurrection law (+25 PP, -3% communist, civil rights -5) or strike it
   down (+3% stability, +3% democratic, +2% communist) [GRG 16][GRG 17][GRG 60].
7. **The Regents and the Dean** (from Purge the Regents): dismiss Cocking and Pittman and lose the colleges' standing
   (+50 PP, removes The University System, research speed -5% for two years) or let the regents stand (-50 PP, +3%
   stability) [GRG 82][GRG 83].
8. **Offers** (Old Hickory, the Savannah River Commission, the Chattanooga Compact), with shared accepted and refused
   replies: the other player decides.

## 5. Characters

Through tools/characters.py, in data/characters/GRG.toml. Talmadge keeps the existing photograph; the others use the
game's generic portraits until public-domain photographs are found and recorded (standards section 8).

- **Country leaders:** Eugene Talmadge (non-aligned, start) [GRG 2][GRG 3]; Richard B. Russell Jr. (democratic) [GRG
  12]; Hiram Wesley Evans (fascist, the Klan's Imperial Wizard in Atlanta) [GRG 22]; George Van Horn Moseley (fascist,
  recruited by the takeover) [GRG 23]; Angelo Herndon (communist) [GRG 17][GRG 60].
- **Political advisors (eight; Woodruff, Dobbs, Arnall and Davis recruited by focuses):** Eurith D.
  Rivers [GRG 10][GRG 59], Walter F. George [GRG 13], Robert W. Woodruff [GRG 40], Charles D. Redwine [GRG 11][GRG 57],
  Hugh Howell [GRG 3], John Wesley Dobbs (Ten Thousand Names) [GRG 61], Ellis Arnall (Arnall's Reforms) [GRG 15],
  Benjamin J. Davis Jr. (Davis Comes Home) [GRG 18].
- **Chiefs and theorists:** Lindley W. Camp, chief of army [GRG 25]; Frank O'D. Hunter, chief of air (Hunter Comes
  Home) [GRG 51]; Carl Vinson, naval theorist (Vinson's Navy) [GRG 14]; Courtney H. Hodges, theorist and general
  (Hodges Comes Home) [GRG 49][GRG 64].
- **Generals (five):** Henry D. Russell [GRG 26][GRG 63], George H. Estes [GRG 31], Robert O. Van Horn [GRG 32],
  Hodges, and Moseley.

**Moseley and Washington.** Washington's tree recruits its own Moseley for the Directorate
(data/characters/FED.toml). Georgia's takeover promotes him only if Washington has not recruited its Moseley; if it
has, Evans leads the National State. Washington's tree is not changed here, so a later Washington Directorate can
still recruit him after Georgia has; both are alt-history, and a shared check is a follow-up for the people pass.

## 6. Budget

Factories gained across the tree: 7 from the kept shared economy, 1 from the A Common Market agenda focus, Rayon at
Rome 1 and the Union Bag Mill 1: 10, the top of the tier 3 budget of 8 to 10. One dockyard (Savannah). Research
bonuses and doctrine cuts: Herty, Candler Field, Vinson, Hunter, Marietta, the University System spirit and the
Infantry School faculty: 7 (tier 3 budget 7). Free war goals or claims: none; one prepared-claims spirit.

## 7. Layout

Columns as Georgia sees them, left to right, with every pair on a row at least two columns apart: the Governor's
State 0 to 15, the Colour Line 17 to 21, the Mills and the Fields 23 to 31, the kept economy moved right by 15 (33 to
45) with Pine and Port beside it (47 to 53), the kept military moved right by 21 (57 to 67) with Home of the Infantry
(69 to 77), the kept foreign policy moved right by 32 (81 to 94) with Capital of the South (96 to 101), and the agendas
moved right by 41 (106 to 124).

## 8. Decisions taken in this design

1. **How Talmadge leaves power on the other paths: the takeover removes him**, as Louisiana's tree removes Long. On the
   Regulars' path he goes home to Sugar Creek; on the National State he is put out of the Capitol by the men he
   once sent to the treasurer's office; on the Commonwealth he flees Atlanta. No event kills him. All three exits are
   invented.
2. **The county unit mechanic is deferred** (GRG section 10 proposes one), as Texas's Allowable and Louisiana's machine
   were. This tree uses focuses, spirits and events only, and the real election stays with data/politics.toml.
3. **The 24th Infantry has one focus, not a choice** (section 2.5).
4. **Evans, not an invented figure, is the starting fascist leader**; the Black Shirts' Gewinner and Wood are left out
   because their dates and fates were not found (GRG section 2).

## 9. Not in this tree, written down for later

- **The County Unit Vote** as a real mechanic: unit votes across rural, town and urban blocs deciding elections and
  reforms (GRG section 10).
- **Settling a dispute by compact**: the Chattanooga Compact and the Savannah River Commission should close their
  disputes once tools/disputes.py has such an effect.
- **Roosevelt at Warm Springs** as an event character, if the shared lore decides it (GRG section 10).
- **Who Commands Old Hickory?** from the North Carolina side (dynamics.md section 3.5).
