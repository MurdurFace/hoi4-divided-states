# The Missouri focus tree

Status: **first version built (0.10), untested in game.** In data/focus/MSO.toml, with spirits in data/ideas/MSO.toml,
events in data/events/MSO.toml and characters in data/characters/MSO.toml. Sources: the Missouri dossier
[docs/research/us/MSO.md](../research/us/MSO.md), cited below as [MSO n] for its numbered sources and "MSO section n"
for its sections. Rules: [standards.md](../standards.md), [lore.md](../lore.md), [blocs.md](blocs.md),
[machines.md](machines.md). Models: [ILL_tree.md](ILL_tree.md) and [GRG_tree.md](GRG_tree.md).

Missouri is tier 2, leader of the Missouri Valley Pact (Kansas at home; Nebraska and Arkansas as their alternative),
with the Great Lakes Council as its own alternative, the `build_bloc` agenda and the trait `machine`
(data/blocs.toml). It starts democratic under Governor Guy B. Park (democratic 60, non-aligned 30, fascist 5,
communist 5) with three state spirits: The Boss in Kansas City, Three Missouris and Gateway Without a Country
(data/ideas/start_MSO.toml). Its election falls on 3 November 1936 (data/politics.toml). Kansas claims Kansas City
(`kansas_city`) and Arkansas the Bootheel (`bootheel`) (data/disputes.toml); its machine is the Pendergast Organization
(`[machines.MSO]` in data/machines.toml, starting strength 70). The map splits the state into North and Central
Missouri (373, the capital), Ozarks and the Lead Belt (1142), Kansas City (1091), St. Louis (1094) and the Bootheel
(1095).

**The idea of the tree.** On 1 January 1936 the Republic of Missouri is a sovereign state whose governor takes his
instructions from a party office in Kansas City, with an election due in November that the boss means to win (MSO
section 10). Park was Pendergast's substitute nominee [MSO 3][MSO 5]; the Organization runs the Kansas City police,
pours the concrete and decides the Democratic primaries [MSO 6][MSO 56]. St. Louis, with 30 percent unemployment in
1933, gets nothing from Jefferson City [MSO 12]; the farm counties resent both cities and follow William Hirth [MSO 20].
The tree asks who will govern Missouri after Park, the boss or the man he endorses, and what each answer costs the
other two Missouris; and it makes Missouri the gateway of a Missouri Valley pact built on the quarrelsome 35th
Division [MSO 44].

## 1. What Missouri keeps and what it replaces

| Shared area | For Missouri | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by The Boss's Capitol: four Missouri paths | The dossier names a real political crisis under way and real people on every side (MSO sections 2, 5, 10) |
| Economy (20) | **Kept**, less Feed the Organisation, with Gateway to the West beside it | The Organization has its own path; the rails, river and St. Louis plants are Missouri's own (MSO section 3) |
| Military (17) | **Kept**, less the three air focuses, with Lambert Field and the Army of the Gateway beside it | The 110th Observation Squadron and Lambert Field give Missouri its own air claim (MSO section 4) |
| Foreign policy (13) | **Kept**, less Old Claims, with The Missouri Valley beside it | Missouri presses no claim of its own: it is the side being claimed from, over Kansas City and the Bootheel |
| Agendas (15) | **Kept** | Missouri's `build_bloc` agenda opens Lead the Region |

Hidden shared focuses: Feed the Organisation (the machine branch of the economy), A State Air Service (with Pursuit and
Attack Squadrons) and Old Claims. Farm Relief, the ports, Coal and Steel, mining, oil, the navy and Seize the Federal
Installations stay hidden by their own trait conditions.

Size: 80 new focuses and about 37 shared ones visible to Missouri, about 117 in all, within the standards' 80 to 120.
Four exclusive political paths, the three-way choice of which Missouri comes first, the choice over Gaines and the
colour line, the choice over the 35th Division's command, the Kansas City choice and the Bootheel choice keep one game
to about half.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. Movement strengths are the variables `dsa_mv_<id>`
(movements.md). The AI's default path follows the history as the lore bends it: Stark with Pendergast's blessing, then
the break with the boss and Milligan as special prosecutor; Dickmann's St. Louis; the doors opened; the command of the
35th taken in turn; the Kansas City compact; the Bootheel garrisoned.

### 2.1 The Boss's Capitol (politics, 29)

The root replaces The Union Is Gone. Four mutually exclusive paths follow, each of six or more focuses, ending in a
change of government (or, for Stark, an election won) and a spirit. Every path's turning point removes **The Boss in
Kansas City**: the question of who governs is settled.

| Focus | Effect | Source |
| --- | --- | --- |
| **The Boss's Capitol** (root, 5) | 50 PP, +5% stability | Park's capitol nicknamed after the boss [MSO 4][MSO 6]; the verification pass's suggested name for the starting spirit |

**Clean House (democratic): Stark, Milligan and the merit system.** The AI's default. Stark won the 1936 primary
with Pendergast's endorsement and then turned on the machine [MSO 7][MSO 6].

| Focus | Effect | Source |
| --- | --- | --- |
| The Nurseryman from Louisiana | +10% democratic, movement boost | Stark of Stark Brothers' Nursery, Louisiana, Missouri; Naval Academy 1908, Meuse-Argonne 1918 [MSO 7] |
| The Boss's Blessing | 50 PP; the machine begins and is fed (`dsa_machine_begin`, `dsa_machine_feed`) | Stark elected with Pendergast's endorsement [MSO 7][MSO 6] |
| Governor Stark | Not before the November 1936 election; democratic government with elections; Stark arrives and leads; Park's term ends | Stark beat Barrett 1,037,133 to 772,934 [MSO 8]; Park barred from a second term [MSO 3] |
| Break with the Boss | Removes The Boss in Kansas City; -50 PP, +5% stability; `dsa_machine_reform` | Stark turned on the machine in 1937 [MSO 7] |
| Open the State Lines | 50 PP; every neighbour +10 opinion | Stark removed interstate trade barriers [MSO 7] |
| A Special Prosecutor | -25 PP; `dsa_machine_expose`; Milligan's office | Milligan's 259 convictions in 278 [MSO 19]; routed through a state special prosecutor, as the dossier asks (MSO section 2) |
| The Police Bill | +3% stability; `dsa_machine_starve` | Stark's police reorganisation bill [MSO 7]; the machine's hold on the Kansas City police [MSO 56] |
| The Merit System | Spirit The Merit System (+5% stability, +5% PP gain) | Stark's merit system for state employees [MSO 7] |
| A New Constitution | Not before 1939; spirit A New Constitution (+5% stability, +5% PP gain, replaces The Merit System with a stronger one) | the new state constitution of 1945 (MSO section 6) [MSO 39]; brought forward, invented date |

**The Organization Endures (non-aligned): Pendergast and McElroy.** The machine takes the state openly. Its second
focus begins the shared machine (machines.md); its turning point makes the machine the government.

| Focus | Effect | Source |
| --- | --- | --- |
| The Organization | +10% non-aligned, movement boost | the Jackson Democratic Club [MSO 5][MSO 6] |
| Ready Mixed Concrete | `dsa_machine_begin`, `dsa_machine_feed`; infrastructure +1 in Kansas City; 25 PP | Pendergast's Ready Mixed Concrete Company poured City Hall and the Courthouse [MSO 6] |
| Country Bookkeeping | 100 PP; `dsa_machine_feed` | McElroy's accounting that hid the city's finances [MSO 17] |
| The North Side Club | 75 PP; spirit The Open Town (-5% stability, -3% research speed), removed by Close the Open Town | Lazia's North Side Democratic Club and Carrollo's succession [MSO 40]; the Union Station killings [MSO 58]; written as what it was |
| The Padded Rolls | +10% non-aligned; Ghost Votes in Kansas City (event 5) is likelier to be let stand | near-total turnout in machine precincts [MSO 5]; 259 convictions [MSO 19] |
| Kansas City Governs | Not before the August 1936 primary; non-aligned government, no elections; Pendergast arrives and leads, Park retires; removes The Boss in Kansas City; `dsa_machine_rule`; spirit The Organization's State (+10% PP gain, +5% construction speed, democratic drift -0.02) | the dossier's "State of Missouri (machine path)" (MSO section 10); invented |
| A Ten-Year Plan for the State | Two extra building slots in Kansas City, one in the capital; -3% stability | Kansas City's bond-funded public works programme [MSO 31][MSO 6] |

**The Provisional Government (fascist): the machine and the police, written critically.** No fascist movement of any
size existed; the Bund had about 100 members and was shut out of the German halls [MSO 22]. The dossier's honest
proposal is a machine-and-police regime that suspends the election (MSO section 10, on the fascist slot). Its leader is
a collective, **the Provisional Committee**, named after the 1861 provisional government [MSO 57], since no real person
led such a regime (standards section 8). It is the weakest path: its government needs the far right strong and The Boss
in Kansas City still held, and it costs St. Louis, the unions and Mayor Dickmann.

| Focus | Effect | Source |
| --- | --- | --- |
| The Police Board | +5% fascist, movement boost; needs The Boss in Kansas City | the Kansas City police under machine control and tied to Lazia's organisation [MSO 56][MSO 40] |
| The Highway Patrol | Army experience 10; +5% fascist | the State Highway Patrol, formed 1931 [MSO 55] |
| Suspend the Election | +10% fascist, -5% stability; the machine begins | MSO section 10, the fascist slot; four dead at the 1934 polls [MSO 56]; invented |
| Martial Law in St. Louis | Industrial Unions -10, communist -5%; spirit The Flight from St. Louis (monthly population -10%, factory output -5%), lasting | the St. Louis unemployed broken up in 1932 [MSO 31]; the cost falls on its targets |
| The Provisional Government | Needs fascism above 30 percent or in government, and The Boss in Kansas City still held; fascist government, no elections; the Provisional Committee leads, Park retires; removes The Boss in Kansas City; `dsa_machine_rule`; spirit The Provisional Government (+10% war support, -10% stability) | the dossier's country name, from 1861 [MSO 57]; invented |
| The State Guard of 1861 | Army experience 15, 2,000 manpower, -5% stability; Mayor Dickmann refuses the regime and leaves the government | the Missouri State Guard of 1861 [MSO 57]; Dickmann [MSO 18]; invented |

**The Workers' and Croppers' Commonwealth (communist): the nut pickers, the electrical workers and the Bootheel.**
Firmly alt-history: the party was small (MSO section 2). It comes through the St. Louis unions allied with the Bootheel
croppers; the takeover is not available before 1938. Owen Whitfield is a union preacher, not a communist, and is written
that way (MSO section 10).

| Focus | Effect | Source |
| --- | --- | --- |
| The Nut Pickers' Strike | +5% communist, movement boost; Civil Rights +5 | the Funsten strike of 1933, won by Black women under Communist leadership [MSO 12] |
| The Electrical Workers | Not before July 1936; +5% communist; Industrial Unions +5 | Sentner's organising at Emerson, 1936 [MSO 25] (unverified date) |
| Croppers and Workers | Not before 1937; +10% communist; Whitfield arrives as an advisor | Whitfield joined the tenant farmers' union in 1937 [MSO 27]; three Bootheel farms in four run by tenants [MSO 29] |
| The Unemployed March | +10% communist, -5% stability | the July 1932 demonstration of the unemployed [MSO 31]; 80 percent Black unemployment in 1933 by one table [MSO 12] |
| The Workers' and Croppers' Commonwealth | Not before 1938; communist government, no elections; Sentner arrives and leads, Park retires; removes The Boss in Kansas City; `dsa_machine_break` | the dossier's country name (MSO section 10); invented |
| Land to the Croppers | Shared Workers' Commonwealth spirit; -5% stability | the Bootheel plantations (MSO section 9) [MSO 29]; invented |

### 2.2 Three Missouris (flavour, 12)

The state's own story, open on every path: which Missouri comes first, the colour line, the open town and the Bund.

| Focus | Effect | Source |
| --- | --- | --- |
| Three Missouris (root) | 25 PP | St. Louis, Kansas City and outstate (MSO section 5) [MSO 20][MSO 21] |
| **Which Missouri First** (choice of three; each removes Three Missouris) | | |
| Dickmann's St. Louis | One building slot in St. Louis, infrastructure +1 there; `dsa_machine_starve`; -2% stability outstate grumbling | Dickmann's riverfront clearance and city budget [MSO 18][MSO 12] |
| Kansas City's Ten-Year Plan | Infrastructure +1 in Kansas City and the capital; `dsa_machine_feed`; 25 PP | the bond-funded public works programme [MSO 31][MSO 6] |
| Hirth's Exchanges | Spirit The Farmers' Exchanges (+5% stability, -5% PP gain); Farmer-Labour +5; `dsa_machine_starve` | Hirth's Missouri Farmers Association: 75 elevators, 125 exchanges, about 100 shipping associations [MSO 20] |
| The Other Missouri | 25 PP; Civil Rights +5 | Chester Franklin's Kansas City Call [MSO 39]; Jordan Chambers's St. Louis wards [MSO 18] |
| **The Colour Line** (choice of two) | | |
| Open the Doors | Not on the fascist path; -50 PP; Civil Rights +15; -3% stability; 2,000 manpower; Gaines is admitted (event 2) | the Gaines case [MSO 59]; Lincoln University (MSO section 9) |
| Hold the Line | 50 PP; Civil Rights -15; spirit The Colour Line (monthly population -5%, recruitable population -5%, -3% stability), lasting | MSO section 10, branch 5: entrenchment written as a cost, never a reward |
| An Anti-Lynching Law | Needs Open the Doors; +3% stability; The Far Right -5 | Maryville, 1931: sixty guardsmen stood by because the sheriff never made the written request [MSO 52] |
| Tenant Security in the Bootheel | Needs Open the Doors; Civil Rights +5; Camped on the Highway (event 6) offers a negotiated settlement | the tenant settlement Whitfield later negotiated (MSO section 10, branch 5) [MSO 27][MSO 29] |
| Close the Open Town | Removes The Open Town, or +3% stability; -50 PP; `dsa_machine_expose`; on the Organization path -5% stability | Lazia, Carrollo and the Union Station killings [MSO 40][MSO 58] |
| Show Me | Spirit Show Me (+20% resistance to ideological drift) | the nickname and the German community's rejection of the Bund [MSO 11][MSO 22]; the dossier's spirit 4 |
| No Hall for the Bund | Needs Show Me; The Far Right -5; 25 PP | the St. Louis German societies shut the Bund out and its convention was abandoned [MSO 22] |

### 2.3 Gateway to the West (economy, 12)

Hangs off the kept economy. Factories: two military factories, both not before 1940.

| Focus | Effect | Source |
| --- | --- | --- |
| Gateway to the West | Needs The Great Collapse; infrastructure +1 in St. Louis, Kansas City and the capital | the rail gateways of St. Louis and Kansas City [MSO 37][MSO 39]; the dossier's spirit 2 |
| The Missouri Pacific in Trust | Infrastructure +1 in the Ozarks and the Bootheel; 50 PP | the Missouri Pacific, bankrupt in 1933, 10,431 route miles [MSO 37] |
| A Second Osage Dam | Not before 1937; one building slot in the Ozarks and one in the capital | Bagnell Dam, Union Electric, 1929 to 1931 [MSO 45] |
| Clear the Riverfront | -25 PP; one building slot in St. Louis | Dickmann's riverfront clearance, here with city bonds alone [MSO 18][MSO 12] |
| The Kansas City Stockyards | Spirit The Stockyards (-3% consumer goods factor) | the second meatpacking city [MSO 39] |
| The Old Lead Belt | Infrastructure +1 in the Ozarks; 25 PP | St. Joseph Lead and the Bonne Terre mine [MSO 32]; the game has no lead resource |
| The St. Louis Car Company | Needs Reopen the Mills; armour research bonus | streetcars and later tracked landing vehicles [MSO 47] |
| Emerson Electric | Needs Reopen the Mills; electronics research bonus | Emerson, later the largest maker of aircraft armament [MSO 49] |
| Monsanto Chemical | Needs State University Research; industry research bonus | Monsanto under Queeny [MSO 38][MSO 12] |
| The Cartridge Works | Needs The Old Lead Belt; not before 1940; one military factory in St. Louis | the United States Cartridge plant, over 35,000 workers [MSO 12] |
| Lake City | Needs The Kansas City Stockyards; not before 1940; one military factory in Kansas City | the Lake City plant at Independence, 1940 to 1941 [MSO 48] |
| Mallinckrodt's Refinery | Needs Monsanto Chemical; not before 1941; nuclear research bonus | Mallinckrodt refined uranium from 1942 [MSO 12] |

### 2.4 Lambert Field (air, 4)

Replaces the shared air service.

| Focus | Effect | Source |
| --- | --- | --- |
| Lambert Field | Needs The Guard Answers to the State; air experience 25; air base +2 in St. Louis | Lambert Field, municipal from 1928, the Guard squadron and the Naval Air Reserve base [MSO 36][MSO 35] |
| Lindbergh's Squadron | Air experience 15 | the 110th Observation Squadron, Lindbergh's from 1925 to 1929, O-38s from 1933 [MSO 35] |
| Curtiss-Wright's St. Louis Plant | Air research bonus (air equipment) | Curtiss-Robertson merged into Curtiss-Wright, 1929 [MSO 46] |
| McDonnell Comes Home | Not before 1939; fighter research bonus | McDonnell Aircraft founded in St. Louis, 6 July 1939 [MSO 33] |

### 2.5 Army of the Gateway (military, 11)

Beside the kept Guard branch. Pershing and Bradley are already Missouri's under the lore's home-state rule; Maxwell
Taylor was at the Tokyo embassy and must come home by focus [MSO 63].

| Focus | Effect | Source |
| --- | --- | --- |
| The Santa Fe Brigades | Needs The Guard Answers to the State; army experience 15, 1,000 infantry equipment | the 70th Brigade, 138th and 140th Infantry of the 35th "Santa Fe" Division [MSO 44] |
| Jefferson Barracks | 2,000 manpower, army experience 10 | the 6th Infantry at Jefferson Barracks, passing to Missouri under the lore [MSO 53][MSO 54] |
| Camp Clark | Army experience 15 | the Guard's training site near Nevada [MSO 34][MSO 51] |
| The Houn' Dawg Regiment | Army experience 10; 100 anti-aircraft guns | the 203rd Coast Artillery (Antiaircraft), "Don't Kick Our Dog" [MSO 34] |
| Call Pershing Home | +5% war support, 50 PP | General of the Armies, born near Laclede [MSO 41] |
| Bradley's Staff | Army experience 10; a land doctrine at half cost | Omar Bradley of Randolph County [MSO 42] |
| Taylor Comes Home from Tokyo | Not before 1937; Maxwell Taylor arrives as a general | captain at the Tokyo embassy 1935 to 1939 [MSO 63] |
| The 110th Engineers | Army experience 10; a level 1 bunker in Kansas City and St. Louis | the 110th Engineer Regiment, Kansas City; Stayton an engineer officer [MSO 44] |
| A River Flotilla | Navy experience 15 | river craft and Stark, the one Annapolis man [MSO 7]; MSO section 4 |
| An Engineer School in the Ozarks | Not before 1940; army experience 20, 3,000 manpower | Fort Leonard Wood, the engineer training centre from 1940 [MSO 60] |
| The Gateway Field Army | Not before 1939; needs Camp Clark; 5,000 manpower, army experience 25 | the 35th Division's induction, 1940 [MSO 44] |

### 2.6 The Missouri Valley (foreign, 12)

Beside the kept foreign branch.

| Focus | Effect | Source |
| --- | --- | --- |
| The 35th Division Question | Needs A Sovereign State; Kansas and Nebraska +10 opinion | the three states' quarrel over who commanded the 35th [MSO 44] |
| **The Command** (choice of two) | | |
| Missouri Commands the 35th | Army experience 15; Kansas and Nebraska -10 opinion | Missouri held the chief of staff's post through Ralph Truman [MSO 43] |
| A Command in Turn | Kansas and Nebraska +15 opinion | the division staff trained together at Fort Riley, 1933 to 1935 [MSO 44] |
| A Valley Staff | Needs the conference convened and Missouri leading it; every member +10 army experience | the same Fort Riley staff [MSO 44] |
| One City, Two States | Needs A Sovereign State; 25 PP | Kansas City and Kansas City, Kansas (MSO section 8) |
| **Kansas City** (choice of two) | | |
| A Kansas City Compact | Offer to Kansas: if accepted, the Kansas City dispute is settled as by compact (three years), both +25 opinion; Kansas decides | `kansas_city` in data/disputes.toml; invented |
| State Line Road Holds | +3% war support; a level 2 bunker in Kansas City | invented |
| The Bootheel | Needs A Sovereign State; 25 PP | the Bootheel, Missouri's by a planter's lobbying [MSO 29] |
| **The Bootheel** (choice of two) | | |
| A Bootheel Boundary Commission | Offer to Arkansas: if accepted, the Bootheel dispute is settled as by compact (three years), both +25 opinion; Arkansas decides | `bootheel` in data/disputes.toml; invented |
| Garrison the Bootheel | Army experience 5; a level 2 bunker in the Bootheel | the 140th Infantry's home at Caruthersville [MSO 44] |
| The St. Louis Bridges | Illinois +10 opinion; infrastructure +1 in St. Louis | the bridges and the confluence; East St. Louis across the river (MSO section 8) |
| Down the River | Tennessee, Kentucky and Arkansas +10 opinion | the Bootheel tied to the cotton South; the river to Memphis (MSO section 8) |

## 3. Spirits

New spirits in data/ideas/MSO.toml: The Merit System, A New Constitution, The Open Town (removed by Close the Open
Town), The Organization's State, The Flight from St. Louis (a lasting cost of the fascist path), The Provisional
Government, The Farmers' Exchanges (+5% stability, -5% political power gain, from Hirth's Exchanges), The Colour Line (a
lasting cost of Hold the Line), Show Me, The Stockyards, and two timed spirits from events: The Boss's Grip (event 3,
+10% PP gain, -5% stability, a year) and The Ghost Vote (event 5, -5% stability, a year).

Changes to the starting spirits (data/ideas/start_MSO.toml), because Missouri no longer sees the shared politics branch
or Feed the Organisation: **The Boss in Kansas City** is removed by Break with the Boss, Kansas City Governs, The
Provisional Government and The Workers' and Croppers' Commonwealth; **Three Missouris** by Emergency Relief (kept) and
the three choices of Which Missouri First. Gateway Without a Country is unchanged. The dossier's Show Me becomes a focus
spirit, so the start keeps three.

## 4. Events

Eight historical events in data/events/MSO.toml (namespace `dsa_mso`), dated from game start, and two cross-nation
offers with their replies. All six of the 0.9 history library's Missouri events move here, as Georgia's and Ohio's did,
and data/history/MSO.toml is removed. Eight is above the standards' six: the six moved events were already in the game,
and the tree adds the two the dossier puts at its centre (the boss's illness and the ghost vote). The exception is
written down here.

1. **Grasshopper Summer** (20 July 1936): buy seed and feed, or leave it to the counties [MSO 31]. From the library.
2. **Gaines against the University** (15 July 1936): after Open the Doors he is admitted; after Hold the Line only the
   fees elsewhere; otherwise either [MSO 59]. From the library.
3. **The Boss Falls Ill** (15 August 1936, while the machine stands): the Organization closes ranks under McElroy (timed
   spirit The Boss's Grip, `dsa_machine_feed`) or the boss's grip slackens (`dsa_machine_starve`, 25 PP) [MSO 5].
4. **The River Comes Up** (25 January 1937): send the 203rd to the river or keep it at drill [MSO 34]. From the library.
5. **Ghost Votes in Kansas City** (10 November 1936, not fascist or communist): prosecute in the state courts
   (`dsa_machine_expose`, -50 PP), let the returns stand (timed spirit The Ghost Vote, `dsa_machine_feed`), or annul
   the Kansas City returns (-5% stability, +5% democratic). The Padded Rolls weights the AI to let them stand [MSO 19][MSO 6].
6. **Camped on the Highway** (12 January 1939): clear the roadside, find land and shelter, or, after Tenant Security,
   hold the planters to the settlement [MSO 27][MSO 29]. From the library.
7. **The Boss Is Indicted** (15 May 1939, democratic): see it through or close the books [MSO 17][MSO 5]. From the
   library; after A Special Prosecutor the first option is weighted.
8. **Smog over St. Louis** (20 November 1939): ban Illinois soft coal (Illinois -10 opinion) or not [MSO 12]. From the
   library.
9. Offers: **A Kansas City Compact** (to Kansas, with replies) and **A Bootheel Boundary Commission** (to Arkansas, with
   replies).

## 5. Characters

Through tools/characters.py, in data/characters/MSO.toml. The existing entries are kept as they are; new entries are
appended. Every person is real and cited.

- **Country leaders:** Guy B. Park (democratic, start) [MSO 3]; Tom Pendergast (non-aligned, Kansas City Governs)
  [MSO 5]; William Sentner (communist, the Commonwealth) [MSO 24]; **Lloyd C. Stark** (democratic, new, arrives by
  Governor Stark) [MSO 7]; **the Provisional Committee** (fascist, new collective, The Provisional Government). Albert
  Mueller stays defined but unused: the Bund is a rejected fringe (MSO section 10).
- **Political advisors:** Truman, McElroy, Dickmann, Hirth, Queeny, Milligan, Bennett Clark (high command), and
  **Owen Whitfield** (new, arrives by Croppers and Workers) [MSO 27].
- **Generals:** Pershing (field marshal), Ralph Truman, Bradley, Stayton, and **Maxwell D. Taylor** (new, arrives by
  Taylor Comes Home from Tokyo) [MSO 63].

## 6. Budget

Factories gained across the tree: 7 from the kept shared economy (Reopen the Mills 2, Industrial Expansion 1, A State
Arsenal 2, Arsenal of the State 2), plus the Cartridge Works 1 and Lake City 1, both not before 1940: 9, the top of the
tier 2 budget. Building slots: A Second Osage Dam 2, Clear the Riverfront 1, Dickmann's St. Louis 1, A Ten-Year Plan 3
(non-aligned only). Research bonuses of Missouri's own: 6 (armour, electronics, industry, nuclear, air equipment,
fighters), the tier 2 budget. Free war goals or claims: none.

## 7. Layout

Columns as Missouri sees them, left to right, with every pair on a row at least two columns apart: The Boss's Capitol
0 to 15, Three Missouris 17 to 26, the kept economy moved right by 16 (34 to 46) with Gateway to the West (48 to 56),
the kept military moved right by 22 (58 to 68) with Lambert Field (70 to 74) and the Army of the Gateway (76 to 84),
the kept foreign policy moved right by 37 (86 to 99) with The Missouri Valley (101 to 111), and the agendas moved right
by 48 (113 to 131).

## 8. Machine politics

The Pendergast Organization is dormant at the start, as for every machine state, while The Boss in Kansas City stands for
it. Each path settles it: Clean House begins it with the boss's blessing, then reforms, exposes and starves it (and
event 7 can break it); the Organization begins it, feeds it and makes it the government; the Provisional Government
begins it and rules through it; the Commonwealth breaks it. Kansas City's Ten-Year Plan feeds it, Dickmann's St. Louis
starves it, Close the Open Town exposes it. Events 3, 5 and 7 feed, starve or expose it.

## 9. Where Missouri meets other trees

- **Kansas** and **Arkansas** have no unique trees yet. Missouri's offers settle `kansas_city` and `bootheel` with
  `dsa_dsp_<id>_settle` and the global flag `dsa_dsp_<id>_settled`, as Illinois's Green Bay offer does; a later Kansas
  or Arkansas tree should check that flag before settling the same dispute.
- **Illinois** has The St. Louis Gateway (Missouri +10 opinion); Missouri's The St. Louis Bridges answers it.
- **Oklahoma** (built in the same session) shares no dispute with Missouri.

## 10. Open questions and later work

- A Republican leader (Barrett or Donnell) for an elected democratic government: neither has dates in the dossier, so
  the game generates one.
- The Pendergast illness is an event, not his death: in fact he lived until 1945 [MSO 5].
- Jefferson Barracks is not in the shared federal installations register (data/installations.toml); if it is added,
  the Jefferson Barracks focus should call its open effect.
- Portraits for everyone but Park: the people pass.
