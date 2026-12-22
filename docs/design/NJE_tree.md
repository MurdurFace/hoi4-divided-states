# The New Jersey focus tree

Status: **first version built (0.10), untested in game.** In data/focus/NJE.toml, with spirits in data/ideas/NJE.toml,
events in data/events/NJE.toml and characters in data/characters/NJE.toml. Sources: the New Jersey dossier
[docs/research/us/NJE.md](../research/us/NJE.md), cited below as [NJE n] for its numbered sources and "NJE section n"
for its sections. Rules: [standards.md](../standards.md), [lore.md](../lore.md). Shared mechanics it leans on: machine
politics for Hague's organisation ([machines.md](machines.md), `[machines.NJE]`), inherited federal installations
([installations.md](installations.md)), disputes (the Twelve-Mile Circle and the Hudson Waterfront), blocs and the
harbour compact New York's tree offers ([NYK_tree.md](NYK_tree.md) section 2.7).

New Jersey is tier 2, a member of the Port Compact with the Delaware Valley as its alternative, with the `join_bloc`
agenda and the `machine` trait; this tree adds `federal_installation` (data/blocs.toml). It starts with three state
spirits: The Empty Relief Chest, Hudson County Delivers and The Corridor State, beside the shared Great Collapse.

**The idea of the tree.** New Jersey in 1936 is four million people, first-rank industry and no money: the relief
sales tax was repealed in red ink in October 1935 and the relief administration shuts in April, a Republican governor
can pass nothing without the Jersey City boss who tried to beat him, and two great neighbours each hold half the
state's economy (NJE sections 3, 5 and 10) [NJE 6][NJE 10][NJE 23]. The dossier's own question heads the tree: who
rules in Trenton? Around it sit the relief question that brings the unemployed into the State House, the yards and
works with no navy to build for, half a Guard division, and a state between two rivers that must deal with New York
and Pennsylvania or be divided between them.

## 1. What New Jersey keeps and what it replaces

| Shared area | For New Jersey | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by Who Rules in Trenton?: four New Jersey paths, the democratic one ending in a choice between Hoffman and Edison | The dossier names real people for every ideology (NJE section 2) |
| Economy (20) | **Kept** | The Great Collapse answer is shared; Feed the Organisation begins Hague's machine. The Relief Question and Yards and Works hang off it |
| Military (17) | **Kept** | The State Navy branch stays hidden as before (New Jersey has no naval base); the Jersey Blues sit beside the Guard |
| Foreign policy (13) | **Kept**, less Old Claims | Between Two Rivers replaces the generic claim with the Twelve-Mile Circle and the two compacts |
| Agendas (15) | **Kept** | Driven by tools/agendas.py; the `join_bloc` agenda opens Look to Our Neighbours |

Hidden shared focus: Old Claims. Size: 58 new focuses, about 45 shared ones New Jersey can see in the economy,
military and foreign policy (the navy and the dockyard and steel branches stay closed to it), and the three of its
agenda: about 106 in all, within the standards' 80 to 120. The four exclusive paths, the Hoffman or Edison choice, the
relief choice, the schools choice, Atlantic City and Hangar One keep one game to about half.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. The AI's default path follows the history as the lore
bends it: Hoffman governs on his bargain with Hague and the Clean Government Republicans push reform, the relief
money comes from the inheritance windfall, the schools are left to the districts' policy until the law is enforced (the
AI enforces it; the real state did so between 1944 and 1947 [NJE 35][NJE 62]), Johnson's Atlantic City is left alone,
the airships give way to Newark Field, and New Jersey signs the harbour compact.

### 2.1 Who Rules in Trenton? (politics, 26)

| Focus | Effect | Source |
| --- | --- | --- |
| **Who Rules in Trenton?** (root, 5) | 50 PP, +5% stability | the Legislature of 1936: Republican Senate 13 to 8 and Assembly 42 to 18 (unverified seat counts), the real balance being faction, not party [NJE 9][NJE 6][NJE 10] |

**The Clean Government (democratic): Hoffman, Vanderbilt and Edison.** The AI's default.

| Focus | Effect | Source |
| --- | --- | --- |
| Hoffman's Bargain | +10% democratic, movement boost | Hoffman governed with Hague's votes after beating his candidate by 12,434 [NJE 6][NJE 7] |
| The Clean Government Revolt | +5% democratic; machine exposure +10 | Vanderbilt's Clean Government Group, which beat Hoffman's allies in the 1935 primaries [NJE 6][NJE 11] |
| The Hudson Inquiry | Machine exposure +20, the government turns reformer (machine -15); -3% stability | the 1930s legislative probe of Hague, which found sharp practice [NJE 10]; the burned poll books of 1937 [NJE 8][NJE 13] |
| Vanderbilt's Courts | +5% stability; 25 PP | the unified court system of the 1947 constitution, Vanderbilt its first chief justice [NJE 11][NJE 63] |
| A New Constitution | Democratic government with elections; spirit The New Constitution (+8% stability, +5% PP gain) | the 1947 constitution brought forward: a strong governor and unified courts (NJE section 10) [NJE 63] |
| **Who Governs** (choice of two) | | |
| The Governor Stays | Spirit The Regulars (+10% PP gain, -3% stability); 50 PP | Hoffman and the Republican regulars [NJE 6]; the AI's choice |
| Edison's Reform | Not before 1937; Edison takes a leader role and is promoted (his advisor role goes); Hoffman retires; machine -10; spirit Edison's Administration (+5% stability, +5% factory output) | Charles Edison, the industrialist governor who broke with Hague and campaigned for a new constitution [NJE 14]; brought forward from 1941 |

**The Organization (non-aligned): Hague's Jersey City.** Hague is "the obvious boss-rule leader: not a fascist, not
a democrat in any meaningful sense" (NJE section 2). The path is the dossier's boss route, with Moore as the
organisation's respectable face.

| Focus | Effect | Source |
| --- | --- | --- |
| Hudson County Delivers | +10% non-aligned, movement boost; **the machine begins**, strength +10 | the decisive Hudson pluralities [NJE 10][NJE 13] |
| The Three Percent | 50 PP; machine strength +10, exposure +10 | the 3 percent levy on city salaries [NJE 10] |
| Moore Comes Home | A. Harry Moore arrives (advisor); +5% non-aligned | Moore, Hague's ally, whose Senate seat has lapsed with the Union (NJE section 10) [NJE 13] |
| The Medical Center | +3% stability; machine strength +5 | the Jersey City Medical Center, dedicated 2 October 1936, mostly free care [NJE 10]; in the lore paid by city and state alone |
| The Organization State | Not before November 1937; non-aligned government, no elections; Hague arrives and leads, Hoffman retires; the machine rules; spirit The Organization State (+10% PP gain, -10% construction speed) | the dossier's country name (NJE section 10); Moore's 1937 victory on Hudson's plurality [NJE 8]; invented |
| Hudson County Justice | Machine +10; +3% stability; Industrial Unions -10 | Hague's judges, prosecutors and informer squad, and the CIO ban of 1937 [NJE 10]; written as what it cost |

**The Jersey National State (fascist): the Bund and the Klan, written critically.** The dossier says this should be
the hardest path, since both were marginal (NJE section 10), and that the fascist movement was "minor and mostly
imported" (NJE section 2). In January 1936 the organisation is still the Friends of New Germany; the Bund is founded
on 19 March 1936 and Camp Nordland opens on 18 July 1937 [NJE 18][NJE 17]. Arthur Bell, the native Klan leader, heads
the coalition as the data already has him.

| Focus | Effect | Source |
| --- | --- | --- |
| The Friends of New Germany | +5% fascist, Far Right +5 | the Friends in Newark and Irvington from 1933, the Griggstown boys' camp of 1934 [NJE 32][NJE 60] |
| The Old Realm | +5% fascist; -2% stability | the Klan's New Jersey realm, strongest in Monmouth [NJE 20] |
| Camp Nordland | Not before 18 July 1937; Far Right +10; Germany +10 opinion | Camp Nordland at Andover [NJE 16][NJE 17] |
| The Joint Rally | Not before 1938; +10% fascist; -5% stability | the joint Klan and Bund rally at Nordland, really 1940, under 3,000 against 50,000 predicted [NJE 17] |
| The Race-Hatred Law Repealed | Spirit The Flight from Newark (monthly population -15%, research -10%, factory output -5%; no focus removes it); New York and Pennsylvania -15 opinion; Civil Rights -10 | the 1934 to 1935 race-hatred law [NJE 60]; the Klan's targets, Catholics, Jews and Black residents [NJE 20]; written as a cost |
| The Jersey National State | Not before 1938; fascist government, no elections; Bell arrives and leads, Hoffman goes into exile; spirit The National State (+10% war support, -10% stability) | the dossier's country name (NJE section 10); invented |

**The Workers' Commonwealth (communist): from the unemployed, not the party.** The party polled a fifth of one
percent; the path grows out of the State House occupation (NJE sections 2 and 10) [NJE 7][NJE 23]. Lore caution: the
Workers' Alliance drew its real base from federal relief workers, so here it grows from state and town relief rolls
(NJE, lore check).

| Focus | Effect | Source |
| --- | --- | --- |
| The Unemployed Councils | +5% communist, movement boost | the unemployed of the relief collapse [NJE 23][NJE 25] |
| The Workers' Alliance | David Lasser arrives (advisor); +5% communist | Lasser, national president of the Workers Alliance from 1935, credited with directing the occupation [NJE 24][NJE 25] |
| The Shipbuilders' Union | +5% communist; Industrial Unions +10 | the Industrial Union of Marine and Shipbuilding Workers, founded at Camden [NJE 26] |
| The People's Bills | Not before 1937; +10% communist, -5% stability | the mock legislature's bills for a wealth tax, a thirty-hour week and unemployment insurance [NJE 23] |
| The Workers' Commonwealth of New Jersey | Not before 1938; communist government, no elections; the Workers' Alliance leads, Hoffman goes into exile | the dossier's country name (NJE section 10); invented |
| The Councils Run the Works | Shared Workers' Commonwealth spirit; -5% stability | invented |

### 2.2 The Garden State (flavour, 6)

| Focus | Effect | Source |
| --- | --- | --- |
| The First Constitution (root) | 25 PP | New Jersey's constitution of 2 July 1776, two days before the Declaration [NJE 44] |
| **The Law of 1881** (choice of two) | | |
| Enforce the Law of 1881 | -75 PP; Civil Rights +10; +2,000 manpower; -2% stability | the 1881 law against excluding children by race, ignored in South Jersey; Hedgepeth and Williams (1944); the Guard integrated in 1947 [NJE 35][NJE 62][NJE 65]; the AI's choice |
| Leave It to the Districts | Civil Rights -5; spirit Separate Schools (-5% recruitable population, -3% stability); New York -10 opinion. Gives nothing | the dossier's sub-choice; the portrayal rules say entrenchment costs and gives nothing (NJE section 10) |
| The Bordentown School | Needs Enforce the Law; +3% stability; army experience 5 | the Manual Training School at Bordentown under William Valentine [NJE 65] |
| **The Boardwalk** (choice of two) | | |
| Nucky's Resort | 50 PP; -2% stability; Johnson can be hired | Enoch Johnson's Atlantic City machine [NJE 15] |
| Close the Boardwalk Rackets | -50 PP; +3% stability | Johnson's conviction for tax evasion in 1941, brought forward [NJE 15] |

### 2.3 The Relief Question (economy, 6)

| Focus | Effect | Source |
| --- | --- | --- |
| The Relief Question (root, 5) | 25 PP | the sales tax repealed in October 1935; relief closed 15 April 1936 [NJE 6][NJE 23] |
| **Paying for Relief** (choice of two) | | |
| Bring Back the Sales Tax | Removes The Empty Relief Chest; machine strength +10 (Hague's votes); spirit The Sales Tax (+5% stability, -5% political power; removed by The Hudson Inquiry) | Hoffman's sales tax, passed with Hague's votes [NJE 6] |
| The Inheritance Windfall | Removes The Empty Relief Chest; -50 PP; +2% stability | the six million dollars from an inheritance-tax windfall [NJE 23]; the AI's choice |
| Port Newark | +1 infrastructure in Newark and North Jersey; 25 PP | Port Newark, a city project slack between the wars [NJE 46] |
| The Bayway Refinery | +1 fuel silo and +1 refinery in Newark and North Jersey | Standard Oil of New Jersey's Bayway refinery at Linden, its research centre [NJE 45] |
| The Morris Mines | +2 steel in Newark and North Jersey | the Morris County iron mines [NJE 43] |

### 2.4 Yards and Works (industry, 8)

| Focus | Effect | Source |
| --- | --- | --- |
| New York Shipbuilding | +1 dockyard in South Jersey | the Camden yard, builder of the Indianapolis [NJE 48] |
| Federal at Kearny | +1 dockyard in Newark and North Jersey | Federal Shipbuilding and Drydock, Kearny [NJE 49] |
| The Cruisers on the Slips | Needs New York Shipbuilding; cruiser research bonus | the cruisers building at Camden in 1936, ordered under federal programmes, so a research bonus and no hull (NJE section 4) [NJE 48] |
| Wright at Paterson | Air equipment research bonus | the Cyclone radials [NJE 41] |
| Picatinny Arsenal | Reopens Picatinny Arsenal (installation, new) | the Army's fuze, powder and ammunition arsenal [NJE 40] |
| Hale's Explosives | Needs Picatinny Arsenal; artillery research bonus | George C. Hale, Picatinny's chief chemist [NJE 40] |
| The Signal Corps Laboratories | Radar research bonus | Fort Monmouth, where the Army's first radar was built by 1938 [NJE 42] |
| The Princeton Circle | Computing research bonus | the Institute for Advanced Study: Einstein, Veblen, Weyl and von Neumann [NJE 39] |

### 2.5 The Jersey Blues (military, 7)

| Focus | Effect | Source |
| --- | --- | --- |
| The First New Jersey | Army experience 15; 1,000 infantry equipment | the 113th Infantry and the New Jersey half of the 44th Division [NJE 52][NJE 54] |
| The Essex Troop | Army experience 10; 200 support equipment | the 102nd Cavalry, later horse and mechanised [NJE 55] |
| The State Police | +3% stability; army experience 5 (and 10 more if Schwarzkopf was kept) | the State Police organised on military lines by Schwarzkopf [NJE 31][NJE 59] |
| Camp Dix | Reopens Camp Dix (installation, new); 1,000 manpower | the 44th's mobilisation centre, nearly empty without the CCC [NJE 57] |
| Sandy Hook | Navy experience 10; 1,000 manpower | Fort Hancock and the Harbor Defenses of Sandy Hook [NJE 56] |
| **Hangar One** (choice of two) | | |
| The Airship Patrol | Reopens Lakehurst (installation, new); navy experience 15; one naval air research bonus of 100% | Rosendahl and Hangar One [NJE 36][NJE 58] |
| Newark Field | +2 air base in Newark and North Jersey; air experience 15 | the 119th Observation Squadron at Newark [NJE 38]; the AI's choice |

### 2.6 Between Two Rivers (foreign, 5)

Replaces Old Claims, beside the kept foreign branch.

| Focus | Effect | Source |
| --- | --- | --- |
| Between Two Rivers | New York and Pennsylvania +10 opinion | the land bridge between the two (NJE section 8) [NJE 44] |
| A Harbour Compact | Offer to New York (its player decides): if accepted, the Hudson Waterfront is settled for three years and both sides +25 opinion | the Port Authority, a bi-state compact of 1921 [NJE 44][NJE 46] |
| A Delaware Compact | Offer to Pennsylvania (its player decides): if accepted, a non-aggression pact and +25 opinion both ways | the Delaware as the whole border, Camden and Philadelphia one economy [NJE 44] |
| The Twelve-Mile Circle | Not before 1937; +3% war support; Delaware -15 opinion; the claim is pressed through the Disputes decisions | New Jersey v. Delaware, 1934 [NJE 64] |
| The Workshop of Both | Needs both compacts' focuses; spirit The Workshop (+10% trade opinion, +5% factory output) | the dossier's armed neutrality "as the workshop both neighbours need" (NJE section 10) |

## 3. Spirits

New spirits in data/ideas/NJE.toml: The New Constitution, The Regulars, Edison's Administration, The Organization
State, The Flight from Newark (a lasting cost: no focus removes it), The National State, Separate Schools, The Sales
Tax and The Workshop. Separate Schools is removed by A New Constitution, whose ban on segregation in schools and
the militia the dossier gives as well known but unverified [NJE 11]; The Sales Tax by The Hudson Inquiry.

Changes to the starting spirits (data/ideas/start_NJE.toml), because New Jersey no longer sees the shared politics
branch: The Empty Relief Chest is now removed by Bring Back the Sales Tax and The Inheritance Windfall (and still
Emergency Relief and Issue State Scrip); Hudson County Delivers by The Hudson Inquiry, Hudson County Delivers (the
focus, which folds it into the machine), the fascist and communist takeovers, and still Feed the Organisation.

## 4. Events

Five of the six historical events move from the shared library into the tree; the library keeps the explosion at
Kenvil (data/history/NJE.toml event 6). In data/events/NJE.toml:

1. **The Governor and the Condemned Man** (mid-January 1936, from the library's event 1) [NJE 6][NJE 31]: the
   reprieve now also costs Hoffman his State Police superintendent, as it did in 1936: Schwarzkopf's advisor role
   goes and The State Police gives less.
2. **The Army of Unoccupation** (21 April 1936, from the library's event 2) [NJE 23][NJE 47]: fires only while The
   Empty Relief Chest holds, so a state that has paid for relief by then is spared it, as the dossier asks ("fires
   when relief is unfunded").
3. **Fire at Lakehurst** (6 May 1937, from the library's event 3) [NJE 58]: under The Airship Patrol, keeping the field
   open also keeps the airship men's experience.
4. **Camp Nordland** (18 July 1937, from the library's event 4) [NJE 16][NJE 17][NJE 60]: unchanged.
5. **I Am the Law** (autumn 1937, from the library's event 5) [NJE 10]: not once the Organization governs.
6. Offer: **A Harbour Compact** (to New York, with replies). New York's player decides.
7. Offer: **A Delaware Compact** (to Pennsylvania, with replies). Pennsylvania's player decides.

New York's own harbour compact offer (dsa_nyk.5) still reaches New Jersey's player as before.

## 5. Characters

Through tools/characters.py, in data/characters/NJE.toml, which keeps every person of the 0.9 pass unchanged.

- **Country leaders:** Harold G. Hoffman (democratic, start) [NJE 6]; Charles Edison (democratic, by Edison's Reform:
  his leader role is added by the focus, so his advisor entry is not rewritten) [NJE 14]; Frank Hague (non-aligned,
  arrives with The Organization State) [NJE 10]; Arthur H. Bell (fascist, arrives with the National State) [NJE 20];
  the Workers' Alliance of New Jersey (communist, a collective name, arrives with the Workers' Commonwealth) [NJE 23].
- **New:** A. Harry Moore (advisor, arrives with Moore Comes Home) [NJE 13]; David Lasser (advisor, arrives with The
  Workers' Alliance) [NJE 24].
- **Unchanged:** Vanderbilt, Johnson, Norton, Barbour, Edison, Thomas, Schwarzkopf; Higgins, Powell, Barber,
  Rosendahl; Rose and Bowers.

## 6. Budget

Factories gained across the tree: the kept shared economy gives New Jersey six (it has no dockyard or steel for the
Ports and Yards or Coal and Steel focuses), the `join_bloc` agenda one more, and Yards and Works two dockyards: 9, the
top of the tier 2 budget of 7 to 9. The dossier asks for the yards the base game leaves out (NJE section 3). Research
bonuses: 6 (cruisers, air equipment, artillery, radar, computing, and naval air through the airship patrol, or none
through Newark Field), at the budget. Free war goals or claims: none; the Twelve-Mile Circle is pressed through the
Disputes decisions.

## 7. Layout

Columns as New Jersey sees them, left to right, with every pair on a row at least two columns apart: Who Rules in
Trenton? 0 to 14, the Garden State 17 to 23, the kept economy moved right by 7 (25 to 37) with the Relief Question and
Yards and Works (39 to 48), the kept military moved right by 16 (52 to 62) with the Jersey Blues (64 to 68), the kept
foreign policy moved right by 24 (73 to 86) with Between Two Rivers (88 to 92), and the agendas moved right by 30 (95
to 113). States: 359 Trenton and the Raritan, 1216 Newark, the Hudson and North Jersey, 1111 South Jersey.

## 8. Changes elsewhere

- **data/history/NJE.toml:** events 1 to 5 removed (numbers left unused).
- **data/ideas/start_NJE.toml:** new ways out of the starting spirits (section 3).
- **data/blocs.toml:** New Jersey gains the `federal_installation` trait.
- **data/installations.toml:** Picatinny Arsenal (arsenal, state 1216), Lakehurst (air station, state 359) and Camp
  Dix (army post, state 359).

## 9. Decided

Decided by the building session on 22 December 2026, open to the user's review:

1. **Hoffman and Edison share the democratic path**: the dossier's reform route ends in the new constitution, and
   Edison, who campaigned for it, is its natural second governor.
2. **Hague leads the non-aligned path himself**, with Moore as an advisor rather than the figurehead leader the
   dossier suggests: Moore has no leader role in the data, and adding one would rewrite his entry's purpose.
3. **Bell leads the fascist path**, as the 0.9 data has it; Klapprott's dates and 1936 role were not found.
4. **No Organization influence track.** The shared machine mechanic is that track (strength and exposure), so New
   Jersey has no mechanic of its own.
5. **Rosendahl stays** as the airship patrol's chief, as in the 0.9 data; the dossier leaves the home-state question
   to the design lead.

## 10. Open questions

- **Partition.** blocs.md names partition between a New York and a Philadelphia sphere as New Jersey's fear; the
  compacts answer it peacefully, but no event yet reacts when both neighbours press their claims at once.
- **The Hindenburg season of 1936** and the Lakehurst airship programme before the fire are unverified in the dossier
  and are not used.
- **Zwillman's Minutemen** are left out: the dossier asks that he be written without glamour, and the Camp Nordland
  event covers the Bund without him.
