# The Minnesota focus tree

Status: **first version built (0.10), untested in game.** A state tree after Texas, Louisiana, Georgia, Ohio, Illinois,
Michigan, New York and Pennsylvania, in data/focus/MIN.toml, with spirits in data/ideas/MIN.toml, events in
data/events/MIN.toml and characters in data/characters/MIN.toml. Sources: the Minnesota dossier
[docs/research/us/MIN.md](../research/us/MIN.md), cited below as [MIN n] for its numbered sources and "MIN section n" for
its sections. Rules: [standards.md](../standards.md), [lore.md](../lore.md), [blocs.md](blocs.md),
[movements.md](movements.md).

Minnesota is tier 3, leader of the Cooperative Commonwealth (Wisconsin, the Dakotas and Iowa at home), with the
`build_bloc` agenda and the traits `farm_unrest`, `mining` and `emergency_rule` (data/blocs.toml); `steel` comes from
the Mesabi. It starts democratic under Governor Floyd B. Olson (democratic 72, communist 14, non-aligned 8, fascist 6)
with three state spirits: The Skipper, The Range and the Steel Trust, and The Truce of 1934 (data/ideas/start_MIN.toml).
Farmer-Labor stands at 60, the Range secession movement at 15 (data/movements.toml). Its elections fall on 3 November
1936, 1938 and 1940 (data/politics.toml); Minneapolis is a general strike city (data/strikes.toml); its one dispute is
foreign, the Western Boundary Waters with Canada (data/foreign.toml). The map splits the state into the Twin Cities
(391, the capital), the Iron Range and Arrowhead (1189, all the steel), the Southern Farm Belt (1190) and Central and
Red River (1191).

**The idea of the tree.** Minnesota is the only state governed by a third party, with its own platform for replacing
capitalism (MIN section 5) [MIN 8][MIN 9], and its governor is dying. Olson was diagnosed at the Mayo Clinic in December
1935 and was not told how serious it was; he dies on 22 August 1936 [MIN 5]. The tree asks who inherits the Farmer-Labor
state, Petersen's moderates, Benson's Popular Front, Stassen's young Republicans, Shipstead's isolationists, Riley's
pulpit or the Range halls, and what the state does with the one thing every neighbour needs: the Mesabi ore, owned by
the steel trust and smelted out of state [MIN 41][MIN 44][MIN 45]. It makes St. Paul the capital of a cooperative
commonwealth of the farm states, built on the shared 34th Division and the Nonpartisan League tradition [MIN 8][MIN 31].

## 1. What Minnesota keeps and what it replaces

| Shared area | For Minnesota | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by After Olson: four Minnesota paths | Real people for every ideology and a succession crisis on a date (MIN section 2) |
| Economy (20) | **Kept**, less Mining Boom and Coal and Steel, with The Range and Mill City beside it | The Great Collapse answer is shared; the ore and the Twin Cities plants are Minnesota's own (MIN section 3) |
| Military (17) | **Kept**, less the three air focuses, with Guard of the North and Holman Field beside it | The 109th Observation Squadron at Holman Field is the state's air claim (MIN section 4) |
| Foreign policy (13) | **Kept**, less Old Claims, with the Cooperative Commonwealth beside it | Bloc and Washington mechanics stay identical; Minnesota has no state dispute to press |
| Agendas (15) | **Kept** | Driven by tools/agendas.py; the `build_bloc` agenda opens Lead the Region |

Kept from the shared tree: the recovery chain, scrip or gold and the state bank, Farm Relief (the trait), the
factories and research, the Guard, the regional conference that creates the Cooperative Commonwealth, its joint command
and common market, Answer Washington, and Lead the Region. Hidden: Mining Boom and Coal and Steel (replaced by The
Range), A State Air Service with Pursuit and Attack Squadrons (replaced by Holman Field) and Old Claims. The machine,
the ports, oil, the navy and the federal installations stay hidden by their own trait conditions.

Size: 80 new focuses and about 36 shared ones visible to Minnesota, about 116 in all, within the standards' 80 to 120.
Four exclusive political paths, the three-way choice inside the Farmer-Labor path, the three-way choice over the mines,
the choice over the ore, the Minneapolis Question, the choice over the Ojibwe allotments, the choice over the boundary
waters and the choice between Moscow and the neutral north keep one game to about half.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. Movement strengths are the variables `dsa_mv_<id>`
(movements.md). The AI's default path follows the history as the lore bends it: Olson dies in August 1936, Petersen
serves out the term, Benson wins in November and governs with the Communists inside the party, the state leases the
mines, sells its ore to the lower lakes, opens Minneapolis, and convenes the Cooperative Commonwealth.

### 2.1 After Olson (politics, 30)

The root replaces The Union Is Gone. Four mutually exclusive paths follow, each of six or more focuses. Every path's
turning point removes **The Truce of 1934**: the quarrel between the Teamsters and the employers is settled one way or
the other. No new government takes office while Olson lives: every path's change of government waits for his death (event
2).

| Focus | Effect | Source |
| --- | --- | --- |
| **The Skipper's Last Year** (root, 5) | 50 PP, +3% stability | Olson's cancer, diagnosed December 1935 and kept from him [MIN 5] |

**The Cooperative Commonwealth (democratic): Farmer-Labor after Olson.** The AI's default. A three-way choice decides who
governs after him: Benson with the Communists inside the party (the history), Petersen with the Conservative caucus, or
Stassen's Republicans once the 1938 election has been held.

| Focus | Effect | Source |
| --- | --- | --- |
| The Farmer-Labor Ticket (5) | +10% democratic, movement boost | the party's three victories, 1930 to 1934 [MIN 5][MIN 13] |
| Benson Comes Home (5) | Farmer-Labor +5, 25 PP | Benson's Senate appointment of 27 December 1935, to a body that dissolved four days later (MIN section 10) [MIN 11] |
| The Income Tax | Spirit The Income Tax (+5% stability, +5% consumer goods) | Petersen's income tax law and Olson's pensions [MIN 5][MIN 10] |
| **The Succession** (choice of three) | | |
| Benson's Popular Front | After Olson's death and the November 1936 election; Benson governs; Bernard's Range: The Range -10, +5% communist; spirit The Popular Front (+10% PP gain, communist drift +0.02, -3% stability) | Benson's 60.7 percent, his use of executive power for strikers, and the Communists admitted to the party from 1936 [MIN 8][MIN 11][MIN 12] |
| Petersen's Moderates | After Olson's death; Petersen governs; spirit The Askov Compromise (+10% stability, -10% PP gain) | the moderate wing and its 1938 primary fight [MIN 10] |
| The Young Republicans | After the November 1938 election, or with Farmer-Labor below 40; Stassen governs; Farmer-Labor -10 | Stassen's record win in 1938 [MIN 14][MIN 8] |
| Public Ownership of the Utilities | Needs the Popular Front; -50 PP; Business Federation -5; spirit The Public Power Act (+5% factory output) | Olson's public-ownership bill, killed by the Conservative legislature [MIN 5][MIN 9] |
| The Conservative Caucus Bargain | Needs Petersen's Moderates; 50 PP; Business Federation +5 | the Conservative-held legislature of 1935 to 1936 [MIN 6][MIN 7] |
| The Civil Service Law | Needs The Young Republicans; +5% stability, +5% PP gain (spirit The Merit System) | Stassen's 1939 civil service law [MIN 14] |
| L'Étoile du Nord | Needs one of the three; democratic government with elections; removes The Truce of 1934; spirit The Commonwealth of Minnesota (+10% stability, +5% PP gain) | the state motto (MIN section 7) [MIN 53]; the Commonwealth country name (MIN section 10) |

**Minnesota First (non-aligned): Shipstead and the Conservative caucus.** An agrarian, isolationist government. Its
leader's prejudices are written into it plainly, as the dossier asks.

| Focus | Effect | Source |
| --- | --- | --- |
| Minnesota First (5) | +10% non-aligned, movement boost | Shipstead's opposition to every foreign commitment [MIN 15] |
| The Conservative Caucus | 50 PP; Business Federation +5 | the caucus that organised both houses in 1935 [MIN 6] |
| The Kandiyohi Dentist | Shipstead comes home from the dissolved Senate; +3% stability | Shipstead, senator from 1923 [MIN 15] |
| The Senator's Conspiracy Talk | 25 PP; The Far Right +5, Civil Rights -5 | his anti-Jewish conspiracy talk and the Protocols treated as fact [MIN 15]; written as a cost |
| The North Star Republic | After Olson's death; non-aligned above 30 percent or in government; non-aligned government, no elections; Shipstead leads; removes The Truce of 1934; spirit The North Star Republic (+5% stability, +10% PP gain, democratic drift -0.02) | the non-aligned country name (MIN section 10); invented |
| Lundeen's Speeches | Germany +15 opinion; -3% stability; Lundeen's office writes the foreign policy | Lundeen and Viereck's ghost-written speeches [MIN 16]; scripted event 7 of MIN section 10 |

**The Christian Commonwealth (fascist): Riley's pulpit and the Silver Shirts, written critically.** No fascist party
existed (MIN section 2). The path is an employer class that has just lost a street war, a fundamentalist pulpit and a
secret order allowed to grow, at a cost carried by its targets: Jewish and Black Minnesotans and Local 544.

| Focus | Effect | Source |
| --- | --- | --- |
| The Christian Fundamentals (5) | +5% fascist, movement boost | Riley's World Christian Fundamentals Association [MIN 28] |
| The Alliance Remembers | 25 PP; Business Federation +5, The Far Right +5 | the Citizens Alliance and its deputies of 1934 [MIN 24][MIN 21] |
| The Silver Legion's Halls | +10% fascist, -5% stability; The Far Right +5 | the Legion's boast of 6,000 members, 800 in Minneapolis [MIN 26] |
| Protocols from the Pulpit | Spirit The Exclusion (monthly population -10%, research speed -5%), which no focus removes | Riley's tracts and his praise of the Silver Shirts [MIN 28]; the cost falls on its targets |
| The Christian Commonwealth | After Olson's death; fascism above 30 percent or in government; fascist government, no elections; Riley leads; removes The Truce of 1934; spirit The Christian Commonwealth (+10% war support, -10% stability) | the dossier's country name (MIN section 10); invented |
| Break Local 544 | Army experience 10; Industrial Unions -10, Communist Left +5, -5% stability | Zachary's 1938 call to attack Local 544 and its Union Defense Guard [MIN 26]; a cost, not a reward |

**The Workers' and Farmers' Republic (communist): the halls, the Teamsters and Gus Hall.** Firmly alt-history: the party
polled under one percent (MIN section 2). It comes through the Finnish halls, the Minneapolis unemployed and Local
574's veterans; the takeover is not available before 1938.

| Focus | Effect | Source |
| --- | --- | --- |
| The Finnish Halls (5) | +5% communist, movement boost | the Range's Finns and the Mesaba Co-op Park [MIN 30][MIN 41] |
| The Minneapolis Unemployed | +5% communist; Communist Left +5 | the party's base in the unemployed movement (MIN section 2) |
| The Men of Local 574 | Industrial Unions +5, Communist Left +5 | the Dunnes, Skoglund and Dobbs [MIN 21][MIN 23]; Dunne is the movement's leader (data/movements.toml) |
| Gus Hall Comes Home | Not before 1937; Hall comes home from Ohio; +10% communist | Hall of Cherry Township, organising steel in Ohio in 1936 [MIN 29] |
| The Defence Guards | 1,000 manpower, -3% stability | the Union Defense Guard of 1938 [MIN 26] |
| The Workers' and Farmers' Republic | Not before 1938; communism above 30 percent or in government; communist government, no elections; Hall leads; removes The Truce of 1934; shared spirit The Workers' Commonwealth | the party's own two words (MIN section 10) [MIN 8]; invented |
| The Council of the Range | The Range -20, +3% stability | the Range's left against Twin Cities control (MIN section 5) |

### 2.2 The North Star (flavour, 10)

The state's own story, open on every path: the Liggett killing, the farm revolt, the Minneapolis Question, the Ojibwe
lands and the memory of 1917.

| Focus | Effect | Source |
| --- | --- | --- |
| Star of the North (root) | 25 PP | the North Star State (MIN section 7) |
| A Special Prosecutor | Removes The Underworld's Protection (event 1), or +3% stability; -50 PP | Liggett's murder and Blumenfeld's acquittal [MIN 52] |
| The Farm Holiday | Bosch comes in as an advisor; +3% stability | Bosch's Farmers' Holiday Association and the 1933 march [MIN 25] |
| A Permanent Moratorium | Needs The Farm Holiday; spirit The Moratorium (+5% stability, -5% construction speed) | Olson's 1933 foreclosure order and the Mortgage Moratorium Act [MIN 9][MIN 25] |
| **The Minneapolis Question** (choice of two) | | |
| Open the City | Not on the fascist path; -50 PP; Civil Rights +15; -3% stability (the backlash) | the exclusion of Jewish and Black residents from work, housing and clubs [MIN 62] |
| The Restricted City | 50 PP; Civil Rights -15; spirit The Restricted City (monthly population -5%, research speed -3%, -3% stability), which no focus removes | MIN section 10, the Minneapolis Question; written as a cost, never a reward |
| Remember Duluth | Needs Open the City; Civil Rights +5; spirit An Open City (+3% research speed) | the 1920 lynchings and the Francises' anti-lynching law of 1921 [MIN 58][MIN 59] |
| **The Ojibwe Lands** (choice of two) | | |
| Restore White Earth | -50 PP; Civil Rights +5; +2% stability | the Nelson Act and the loss of White Earth's allotments [MIN 61]; the Dakota expulsion [MIN 60] |
| Sell the Allotments | 25 PP; -5% stability; Civil Rights -5 | continued allotment sales yield nothing but unrest (MIN section 10) [MIN 61] |
| Never Another Commission | Not on the fascist path; +5% democratic; -25 PP | the Commission of Public Safety, 1917 to 1918 [MIN 55][MIN 56][MIN 57] |

### 2.3 The Range (economy and the secession, 11)

The ore and the movement that wants to take it. Each of the three choices over the mines removes **The Range and the
Steel Trust**; the shared Mining Boom and Coal and Steel no longer do. The Range secession (data/secessions.toml: the
Range Commonwealth at Duluth) feeds on that spirit and on a weak Farmer-Labor; these focuses move `dsa_mv_iron_range`
directly.

| Focus | Effect | Source |
| --- | --- | --- |
| The Range (root) | 25 PP | the Mesabi, Vermilion and Cuyuna ranges [MIN 41][MIN 73] |
| **The Mines** (choice of three) | | |
| Lease the Oliver Mines | -50 PP; spirit State Ore Leases (+10% local resources); The Range -5 | MIN section 10, branch 2; invented middle course |
| Public Ownership of the Mines | Not on the fascist path; -100 PP; spirit The People's Mines (+15% local resources, -5% stability); The Range -15, Business Federation -10 | Olson's failed public-ownership bill [MIN 5] |
| Oliver's Terms | 50 PP; spirit Oliver's Terms (+10% local resources, -5% stability, communist drift +0.02); The Range +10 | the Oliver Iron Mining Company, U.S. Steel's arm [MIN 41]; the trust keeps the pits |
| The Head of the Lakes | Infrastructure +1 on the Range | the ore docks at Duluth and Two Harbors [MIN 44][MIN 46] |
| The Range Co-operatives | Not after Oliver's Terms; The Range -10, +3% stability | the Range's co-operatives and halls [MIN 30] |
| A Voice for the Range | Needs The Range Co-operatives; -50 PP; The Range -15; Bernard's Range sits in the government | Bernard, the Range's congressman of 1936 [MIN 17] |
| **The Ore** (choice of two) | | |
| Ore for the Lower Lakes | Spirit The Ore Contracts (+15% trade opinion, +5% local resources); Ohio, Pennsylvania, Illinois, Indiana and Michigan +15 opinion | the mills are all out of state and the ore needs the Soo (MIN sections 3 and 8) [MIN 45] |
| Hold the Ore | 100 PP; +5% war support; the same five -15 opinion; timed spirit Idle Pits (-10% local resources, a year) | the ore contract proposal (MIN section 10, unique mechanics) [MIN 42][MIN 44] |
| The Duluth Works | One military factory on the Range | the Duluth Works at Morgan Park [MIN 45] |
| Ore into Steel | Needs The Duluth Works; steel +8 on the Range | blast furnaces at Duluth (MIN section 10, branch 2) [MIN 44] |

### 2.4 Mill City (industry, 7)

Hangs off the kept economy's Reopen the Mills.

| Focus | Effect | Source |
| --- | --- | --- |
| Mill City | Infrastructure +1 in the Twin Cities | flour milling, grain and food processing in Minneapolis [MIN 44][MIN 50] |
| The Great Northern | Infrastructure +1 on the Range and in Central and Red River | Hill's railway, headquartered in St. Paul [MIN 46] |
| Minneapolis-Honeywell | Electronics research bonus | Honeywell under Sweatt, later autopilots and periscopes [MIN 47] |
| Minneapolis-Moline | Motorised equipment research bonus | the tractor maker of Lake Street and Hopkins [MIN 48] |
| Bread for the Commonwealth | +3% stability, 25 PP | General Mills, Pillsbury and Cargill [MIN 44][MIN 50] |
| Hormel at Austin | Army experience 10, 25 PP | Hormel's tins for the War Department [MIN 44][MIN 50] |
| The New Brighton Works | Not before 1940; one military factory in the Twin Cities | the Twin Cities Ordnance Plant, 26,000 workers at its peak [MIN 51] |

### 2.5 Guard of the North (military, 8)

Beside the kept Guard branch.

| Focus | Effect | Source |
| --- | --- | --- |
| Camp Ripley | Needs The Guard Answers to the State; army experience 15 | Walsh's training ground near Little Falls, opened 1931 [MIN 36] |
| The Snelling Regulars | Needs Recruit the Regulars; 2,000 manpower, army experience 10 | the 3rd Infantry at Fort Snelling on the state payroll (MIN section 10) [MIN 38] |
| The Red Bull Division | Army experience 15; Iowa and the Dakotas +10 opinion | the 34th Division shared with Iowa and the Dakotas [MIN 31] |
| The Brainerd Tanks | Armour research bonus | the 34th Tank Company, later on Bataan [MIN 35] |
| The Gopher Gunners | 1,000 artillery | Leach's 151st Field Artillery and the 59th Brigade [MIN 19] |
| To the Last Man | Spirit To the Last Man (+5% defence) | the First Minnesota at Gettysburg [MIN 34] |
| The Northern Field Army | Not before 1939; 5,000 manpower, army experience 25 | the 34th's move to Camp Ripley in 1940 [MIN 31] |
| The Armory on Lake Street | 1,000 infantry equipment, +2% war support | the Minneapolis Armory, completed 1935 [MIN 37] |

### 2.6 Holman Field (air, 4)

Replaces the shared air service.

| Focus | Effect | Source |
| --- | --- | --- |
| Holman Field | Needs The Guard Answers to the State; air experience 25; air base +2 in the Twin Cities | the 109th Observation Squadron at St. Paul [MIN 33] |
| The 109th Squadron | Light fighter research bonus | the squadron's O-38s and its 1920 recognition [MIN 33] |
| Northwest Airways | Air experience 10; infrastructure +1 in the Twin Cities | Brittin's airline of 1926 and the northern route [MIN 49] |
| Norstad Comes Home | Not before 1937; Norstad arrives as air chief | Norstad of Red Wing, adjutant of the 9th Bomb Group in 1936 [MIN 63][MIN 70] |

### 2.7 The Cooperative Commonwealth (foreign, 10)

Beside the kept foreign branch.

| Focus | Effect | Source |
| --- | --- | --- |
| The League's Heirs | Wisconsin, the Dakotas and Iowa +10 opinion | the Nonpartisan League tradition [MIN 8] |
| The Holiday Across the Line | Farmer-Labor +5 in Wisconsin, the Dakotas and Iowa | the Farm Holiday movement across the plains [MIN 25] |
| Madison and St. Paul | Wisconsin +15 opinion | the La Follettes' Progressives, Farmer-Labor's nearest kin [MIN 8] |
| The Superior Harbour | Wisconsin +10 opinion; infrastructure +1 on the Range | the shared harbour and the Great Northern's ore branch to Superior [MIN 46]; an interest, not a claim |
| A Prairie Command | Needs the Commonwealth convened and led by Minnesota; every member +10 army experience | the 34th Division's four states [MIN 31] |
| Through the Soo | Michigan +10 opinion | the ore's only lake route through Michigan (MIN section 8) |
| **The Boundary Waters** (choice of two) | | |
| A Boundary Waters Commission | Offer to Canada: if accepted, the dispute is settled as by treaty (three years) | `western_waters` in data/foreign.toml; invented |
| Hold the Red River Gates | +3% war support; Canada -15 opinion | `western_waters`; invented |
| **North or East** (choice of two) | | |
| Friends in Moscow | Not on the fascist path; Soviet Union +15 opinion; +3% communist | the Range Finns and the party members inside Farmer-Labor [MIN 8][MIN 30] |
| The Neutral North | +5% war support; +3% stability | Shipstead's and the Lindberghs' isolation [MIN 15][MIN 65] |

## 3. Spirits

New spirits in data/ideas/MIN.toml (values in the file and in section 2): The Income Tax, The Popular Front, The Askov
Compromise, The Public Power Act, The Merit System, The Commonwealth of Minnesota, The North Star Republic, The
Exclusion (a lasting cost of the fascist path), The Christian Commonwealth, The Underworld's Protection (event 1,
removed by A Special Prosecutor), The Moratorium, The Restricted City (a lasting cost), An Open City, State Ore Leases,
The People's Mines, Oliver's Terms, The Ore Contracts, Idle Pits (timed) and To the Last Man.

Changes to the starting spirits (data/ideas/start_MIN.toml), because Minnesota no longer sees the shared politics
branch, Mining Boom or Coal and Steel: **The Skipper** is removed by Olson's death (event 2); **The Range and the Steel
Trust** by any of the three choices over the mines; **The Truce of 1934** by L'Étoile du Nord, The North Star Republic,
The Christian Commonwealth and The Workers' and Farmers' Republic.

## 4. Events

Six historical events in data/events/MIN.toml (namespace `dsa_min`), dated from game start, and one cross-nation offer
with its replies. The other player always decides.

1. **The Liggett Verdict** (February 1936; adapted, the dossier gives no trial date): accept the acquittal (25 PP, spirit
   The Underworld's Protection, -5% stability, removed by A Special Prosecutor) or open a special prosecution (-50 PP,
   Farmer-Labor -3, +2% stability) [MIN 52].
2. **The Governor Goes to Rochester** (22 August 1936): Olson dies. If he still leads, Petersen takes the oath, and the
   choice is whether the party names Benson for November (the history) or Petersen fights for the nomination; if
   another government rules, the state mourns him. Removes The Skipper [MIN 5][MIN 10][MIN 12].
3. **Local 544** (August 1936) [MIN 21]. Moved from the history library.
4. **Secret Meetings in Minneapolis** (September 1936) [MIN 26][MIN 27]. Moved from the history library.
5. **Associated Industries** (December 1936) [MIN 24]. Moved from the history library.
6. **The Union Defense Guard** (29 July 1938); on the fascist path the government sides with Zachary instead
   [MIN 26]. Moved from the history library.
7. Offer: **Minnesota Proposes a Boundary Waters Commission** (to Canada, with replies).

The history library (data/history/MIN.toml) keeps two episodes the tree does not write: A New Tin from Austin (Spam,
1937) and the Anoka tornado (1939). Its events 1, 2, 3 and 5 are gone; their numbers stay unused. With the library's
two, Minnesota has eight dated events, above the standards' six; the exception is written down here, as for Illinois.

## 5. Characters

In data/characters/MIN.toml (existing entries kept as they were; Norstad and Bosch appended). Every person is real
and cited.

- **Country leaders:** Floyd B. Olson (democratic, start) [MIN 5]; Hjalmar Petersen (democratic, by event 2) [MIN 10];
  Elmer A. Benson (democratic, Benson's Popular Front) [MIN 11]; Harold E. Stassen (democratic, The Young Republicans)
  [MIN 14]; Henrik Shipstead (non-aligned) [MIN 15]; William Bell Riley (fascist) [MIN 28]; Gus Hall (communist)
  [MIN 29]. Petersen, Benson and Stassen are advisors at the start; the focus or event that makes each governor gives
  him a leader role and removes his advisor role, as New York's tree does for La Guardia.
- **Political advisors:** Petersen, Benson, Stassen, Latimer, Strong, Bernard, Lundeen, and John H. Bosch (by The Farm
  Holiday) [MIN 25]; Vincent Dunne as the Communist Left's movement leader (data/movements.toml).
- **Chiefs and theorists:** Ellard A. Walsh (army chief), Charles A. Lindbergh (theorist), Lauris Norstad (air chief,
  by Norstad Comes Home) [MIN 63][MIN 70].
- **Generals (four):** George E. Leach (field marshal), David L. Stone, John E. Dahlquist and Walsh.

## 6. Budget

Factories gained across the tree: 7 from the kept shared economy (Reopen the Mills 2, Industrial Expansion 1, A State
Arsenal 2, Arsenal of the State 2; Coal and Steel is hidden), plus The Duluth Works 1 and The New Brighton Works 1 (not
before 1940): 9, inside the tier 3 budget of 8 to 10. Research bonuses: 7 (engineering from the shared tree, electronics,
motorised equipment, armour, light fighters, and An Open City's research speed on one path), the tier 3 budget. Free war
goals or claims: none (the budget allows one; Minnesota's interests in Superior are written as opinion, not claims).
Defensive bonuses: To the Last Man and the kept border fortifications, medium. Steel: Ore into Steel +8.

## 7. Layout

Columns as Minnesota sees them, left to right, with every pair on a row at least two columns apart: After Olson 0 to
15, The North Star 17 to 23, The Range 25 to 32, the kept economy moved right by 17 (35 to 47; its hidden mining, oil and
port focuses still hold their columns) with Mill City beside it (49 to 55), the kept military moved right by 22 (58 to
68; the hidden air service and navy hold 62 and 68) with Guard of the North (70 to 76) and Holman Field (78 to 82), the
kept foreign policy moved right by 36 (85 to 98) with the Cooperative Commonwealth (100 to 108), and the agendas moved
right by 46 (111 to 129).

## 8. Where Minnesota meets the other trees

- **Wisconsin** has no tree yet. It is the Cooperative Commonwealth's alternative leader (data/blocs.toml); Madison and
  St. Paul and The Superior Harbour only add opinion, so a later Wisconsin tree can answer them freely.
- **Michigan's tree** gives Minnesota +10 opinion of Michigan through The Lake States' Suit; Through the Soo is the
  reply. If Michigan's tree ever controls the Soo as a mechanic, Ore for the Lower Lakes is where Minnesota should hook
  into it.
- **Ohio, Pennsylvania and Illinois** are the ore's buyers. Their trees do not read Minnesota's choice; a shared ore
  mechanic (the dossier's ore contracts) would make Ore for the Lower Lakes and Hold the Ore its two ends.
- **The Range secession** (data/secessions.toml) is not changed: its grievances read The Range and the Steel Trust and
  Farmer-Labor's strength, and the tree's Range focuses move its strength directly.
- **Montana** (built in this session) shares nothing with Minnesota but the Cooperative Commonwealth, its alternative
  bloc.

## 9. Decided

Decided by the building session on 22 December 2026 and open to the user's review:

1. **Olson dies by event, on his real date.** The history library left his death out because a history event should not
   kill a leader; in the tree it is the starting crisis, and the standards' first ten focuses answer it.
2. **Stassen is a democratic choice, not a fifth path.** He wins the 1938 election in the history; the tree makes him
   one of three Farmer-Labor successions, open only after that election or once Farmer-Labor has collapsed.
3. **Dunne is not a country leader.** He is the Communist Left's movement leader in data/movements.toml, and the
   generator forbids defining him twice; the communist path is led by Gus Hall, the Moscow-line native son.
4. **No ore contract decisions.** The dossier's one unique mechanic becomes the choice between Ore for the Lower Lakes
   and Hold the Ore; a repeatable decision set is left for a shared ore mechanic.
5. **No claims on Superior.** The budget would allow one, but the dossier calls the claims design suggestions, not
   historical claims (MIN section 8).

## 10. Open questions and later work

- The ore contract decision set (MIN section 10), ideally shared with Michigan's iron ranges.
- Portraits for everyone but Olson: the people pass.
- The 1938 election as an event that can bring Stassen in without the focus.
- Lindbergh as a political figure on the non-aligned path (MIN section 2), if a later pass gives him a leader or
  advisor role beyond theorist.
