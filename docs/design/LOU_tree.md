# The Louisiana focus tree

Status: **design approved 21 December 2026; first version built, untested in game.** The second state tree after Texas ([TEX_tree.md](TEX_tree.md)), to be built in
data/focus/LOU.toml, with spirits in data/ideas/LOU.toml, events in data/events/LOU.toml and characters in
data/characters/LOU.toml. Sources: the Louisiana dossier [docs/research/us/LOU.md](../research/us/LOU.md), cited
below as [LOU n] for its numbered sources and "LOU section n" for its sections. Rules: [standards.md](../standards.md),
[lore.md](../lore.md), [movements.md](movements.md).

Louisiana is tier 3, leader of the Share Our Wealth League, with the `build_bloc` agenda, the traits `machine`,
`jim_crow` and `emergency_rule`, and oil and a naval base read from the game files. It starts with three state
spirits: The Kingfish's Machine, Standard Oil's State and A Closed Ballot. Share Our Wealth starts at 70 in
Louisiana; in 0.7 observer runs it climbs to 99, Louisiana stays non-aligned, and it fights dispute wars with
Mississippi and its neighbours over the Share Our Wealth sphere.

**The lore's starting point.** Huey Long was shot in the Capitol on 8 September 1935 [LOU 1][LOU 2]. In this mod he
survives (lore.md, timeline and decided points) and rules from Baton Rouge with Governor O. K. Allen as his front
man. The tree begins there: a machine whose boss came back from the corridor wounded, a movement of millions of
claimed members with no money behind it, and a state that already governs like a nation.

## 1. What Louisiana keeps and what it replaces

| Shared area | For Louisiana | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by the Kingfish's Commonwealth: four Louisiana paths | The dossier names real people for every ideology and the richest internal politics of any Southern state (LOU sections 2, 5 and 10) |
| Economy (20) | **Kept**, less Black Gold and State Refineries | The Great Collapse answer is shared; Standard Oil and Share Our Wealth are Louisiana's own story |
| Military (17) | **Kept**, less the three air focuses | Barksdale gives Louisiana its own air claim (LOU section 4) |
| Foreign policy (13) | **Kept**, less Old Claims | Bloc and Washington mechanics stay identical; the West Florida claim and the river mouth replace the generic claim |
| Agendas (15) | **Kept** | Driven by tools/agendas.py |

Kept from the shared tree: the recovery chain (Emergency Relief, Reopen the Mills, The Slump Ends), money and the
state bank, Feed the Organisation (the machine trait), the factory and research focuses, the Guard and the navy
(Louisiana is coastal), the regional conference that creates the Share Our Wealth League, Recognise or Reject
Washington, and the Lead the Region agenda. Hidden shared focuses: Black Gold, State Refineries, A State Air
Service (with Pursuit and Attack Squadrons), Old Claims.

Size: 67 new focuses plus about 40 shared ones visible to Louisiana, roughly 106 in all, within the
standards' 80 to 120. About half are reachable in one game.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. "SOW" is the Share Our Wealth movement's strength
(movements.md), changed through the `dsa_mv_share_our_wealth` variable. The AI's default path follows the history
as the lore bends it: the Kingfish's Commonwealth, Share Our Wealth paid for by the oil tax, the 20th Pursuit
Group, Higgins's boats, and the league built by consent.

### 2.1 The Kingfish's Commonwealth (politics, 27)

The root replaces The Union Is Gone. Four mutually exclusive paths follow, each of six or more focuses, ending in
a change of government (or, for Long's own path, a new constitution) and a spirit. They call the shared movement
effects as the shared paths do. Long himself is the non-aligned leader; how he leaves power on the other three
paths was decided by the user (section 8): the takeover removes him.

| Focus | Effect | Source |
| --- | --- | --- |
| **The Kingfish Returns** (root, 5) | 50 PP, +5% stability | the shooting of 8 September 1935 [LOU 1][LOU 2]; survival per lore.md |

**The Kingfish's Commonwealth (non-aligned): Long, his managers and his Guard.** The AI's default.

| Focus | Effect | Source |
| --- | --- | --- |
| The Organisation | +10% non-aligned, movement boost | the Louisiana Democratic Association [LOU 13] |
| The State Boards | 50 PP, -5% democratic | the 1934 and 1935 boards over local bonds, taxes, elections and printing [LOU 2] |
| The Deduct Box | 100 PP, -3% stability | the levy on state salaries, Weiss's fund [LOU 13] |
| Starve the City | Event *Walmsley Must Go* (section 4) | the 1934 stand-off and Walmsley's fall in 1936 [LOU 12][LOU 8] |
| The Cossacks and the State Police | +5% stability, +5% war support | the bodyguards, the 1936 merged State Police under Guerre [LOU 1][LOU 30][LOU 71] |
| The Commonwealth of Louisiana | Non-aligned government, no elections; swaps The Kingfish's Machine for The Commonwealth (+15% PP gain, +5% stability, +5% consumer goods, democratic drift -0.02) | the dossier's country name if Long remakes the constitution (LOU section 10); invented |
| The Managers or the Loyalists (choice of two) | The Managers: +10% PP gain, +3% consumer goods; or The Loyalists: +5% stability, +3% war support, SOW +5 | the 1935 succession quarrel: Leche the managers' compromise, Noe the passed-over loyalist [LOU 5][LOU 6] |

**Home Rule (democratic): Dear, the Old Regulars and the Square Deal.**

| Focus | Effect | Source |
| --- | --- | --- |
| The Home Rule Ticket | +10% democratic, movement boost | Dear's 1936 ticket, 32.6 percent [LOU 4][LOU 39] |
| The Old Regulars | 50 PP, +3% stability | Walmsley and the Choctaw Club [LOU 12] |
| The Square Deal Companies | +5% war support, -5% stability, suppresses the non-aligned movements | the armed Square Deal Association, January 1935 [LOU 2][LOU 42] |
| Undo the Boards | Removes The Kingfish's Machine; -50 PP, +5% stability | the special-session laws of 1934 and 1935 [LOU 2] |
| A Free Press | +5% stability, +5% democratic | the advertising tax, state printing, the expelled LSU students [LOU 2] |
| The Home Rule Government | Democratic government with elections; Long retires; spirit: The Home Rule Constitution (+10% stability, +5% PP gain) | invented end state for the faction |
| Clean Government | Not before 1939; 100 PP, +5% stability | Sam Jones's 1940 platform after the scandals [LOU 38][LOU 41] |

**The Christian Commonwealth (fascist): Smith's capture of the clubs, written critically.** No fascist party of any
size existed (LOU section 2); the path is the dossier's demagogue who "turned a redistribution movement into a
vehicle for hatred", with Perez's parish oligarchy as its muscle. Its costs are the lore's.

| Focus | Effect | Source |
| --- | --- | --- |
| The Preacher from Shreveport | +10% fascist, movement boost | Smith, national organiser from 1934 [LOU 7] |
| Seize the Society's Lists | Fascist +5%; event *The Preacher Makes His Bid* | Smith's bid for the lists after the shooting [LOU 7][LOU 43] |
| The Parish Bosses | 100 PP, -5% stability; recruits Perez as an advisor | Perez's Plaquemines and St. Bernard [LOU 28] |
| The Christian Commonwealth | Fascist government, no elections; Long stays as a figurehead; -5% stability | the dossier's country name after Smith's later movements [LOU 7]; the seizure is invented |
| Name the Enemy | +10% war support, -5% stability, -10 opinion from every democratic neighbouring state | Smith's later antisemitic agitation [LOU 7]; written as a cost |
| The Clubs Under Arms | Army experience 25, 2,000 manpower, -5% stability | invented: the clubs as a militia |

**The Farmers' and Workers' Republic (communist): a long, hard labour chain.** Firmly alt-history (LOU section 2);
the path needs communism above 5% to open and its takeover is not available before 1938.

| Focus | Effect | Source |
| --- | --- | --- |
| Remember the Carmen | +5% communist, movement boost | the 1929 streetcar strike [LOU 54] |
| The Share Croppers Come to New Orleans | +5% communist; not before 1936 | the Share Croppers' Union's move, Clyde Johnson [LOU 45] |
| The Idle Docks | +10% communist, -5% stability | dock labour idle since 1929 [LOU 32] |
| The Cane and Cotton Locals | +10% communist, -10% stability; not before 1937 | the Louisiana Farmers' Union, Pointe Coupee [LOU 45] |
| The Louisiana Farmers' and Workers' Republic | Communist government, no elections; Long retires; not before 1938 | the dossier's country name (LOU section 10) |
| Break the Plantations | Shared Workers' Commonwealth spirit, -5% stability | the planters who broke the union [LOU 45] |

### 2.2 Who Is a Citizen (sensitive history, 5)

The two directions the lore requires (LOU section 10, branch 5). A Closed Ballot is removed only by the
dismantling focus.

| Focus | Effect | Source |
| --- | --- | --- |
| The Registrars' Rolls | 25 PP; opens the branch | 130,334 Black voters in 1896, 730 in 1910 [LOU 23] |
| Register Every Citizen | Removes A Closed Ballot (or A Closed State) and adds the shared Franchise Restored spirit; -5% stability (-10% if A Closed State was taken); recruits Tureaud as an advisor; neighbours' backlash tooltip; not on a fascist government | Tureaud and the NAACP [LOU 40]; the 1898 constitution and the white primary [LOU 23] |
| Reform Angola | +3% stability, -25 PP | the penitentiary "as near to slavery" [LOU 29] |
| French in the Schools | +3% stability; spirit: research speed +2% | the 1921 constitution's English-only schools [LOU 61] |
| The Perez Programme | Swaps A Closed Ballot for A Closed State (conscription -15%, factory output -10%, stability -5%, population growth -10% for emigration), 50 PP; recruits Perez; backlash tooltip; never efficient; closed once Register Every Citizen is taken | Ellender and Perez [LOU 37][LOU 28]; the wartime exodus [LOU 23] |

Register Every Citizen is the way out of A Closed State as well, at a higher price, so no exception to standards
section 6 is needed.

### 2.3 Share Our Wealth (economy and flavour, 10)

The dossier's honest design: the programme cannot be afforded inside one poor state (LOU section 10, branch 2). The
branch makes the player answer who pays, and it gives the movement somewhere to go other than up.

| Focus | Effect | Source |
| --- | --- | --- |
| Share Our Wealth in One State | Spirit Share Our Wealth (+10% stability, +10% consumer goods); 25 PP | the 1934 programme [LOU 43] |
| The Homestead Grant | +5% stability, SOW +5 | the $5,000 household estate [LOU 43] |
| Old-Age Pensions | +5% stability, -75 PP | the pension plank; Leche's pensions [LOU 43][LOU 5] |
| Schoolbooks and Night Schools | Industry research bonus (50%), +3% stability | free schoolbooks, 100,000 adults taught to read [LOU 2] |
| A Greater LSU | Research speed +3% (spirit) | the larger LSU [LOU 2] |
| Tax the Refinery (choice: Who Pays) | Requires the Homestead Grant or Pensions; removes Standard Oil's State; spirit The Oil Tax: +10% PP gain, consumer goods -5%, oil -10%; event *The Square Deal Rises Again* | the five-cent tax of 1929 and the 1935 fight [LOU 2][LOU 33] |
| Seize the Refinery (choice: Who Pays) | Removes Standard Oil's State; spirit The State Refinery: fuel +20%, stability -5%, trade opinion -15%; one synthetic refinery; same event | dossier: the strongest reason to seize Standard Oil (LOU section 10) |
| Make Peace with the Oil Men (choice: Who Pays) | Removes Standard Oil's State; spirit Industrial Peace: oil +10%, trade opinion +10%; one civilian factory; removes Share Our Wealth and SOW -20 | Leche's peace with the oil industry and his tax exemptions for new industry [LOU 5] |
| The Clubs Go Out | SOW -10 in Louisiana, +10 in every neighbouring state; Arkansas and Mississippi +10 opinion of Louisiana | 27,000 clubs across the South [LOU 43]; Long's 1932 Arkansas campaign [LOU 2] |
| The Kingfish on the Air | SOW +5 in Louisiana and in every state where it is at 20 or more; 50 PP | the February 1934 broadcast [LOU 43] |

### 2.4 The River and the Port (economy, 7)

Hangs off Charter a State Bank in the kept economy.

| Focus | Effect | Source |
| --- | --- | --- |
| The Huey P. Long Bridge | +1 infrastructure in New Orleans and Baton Rouge regions | opened December 1935, two tracks and road lanes [LOU 59] |
| Long's Roads | +1 infrastructure in North Louisiana and the Acadian Parishes; -25 PP | 331 to 2,301 miles of paved road [LOU 2] |
| The Bonnet Carré Spillway | +3% stability; changes the event *The River Rises* | built 1929 to 1931, first opened January 1937 [LOU 60] |
| Reopen the Algiers Yard | One dockyard in New Orleans | the naval station in caretaker status since 1933 [LOU 19] |
| The Public Belt and the Wharves | One civilian factory | the port and its railroad [LOU 59] |
| Gas at Monroe | One civilian factory; not before 1937 | United Gas, Shreveport and Monroe [LOU 25] |
| Rubber at Baton Rouge | Synthetic rubber research bonus, one synthetic refinery; not before 1940 | wartime synthetic rubber at Baton Rouge, marked unverified [LOU 33] |

### 2.5 Barksdale (air, 6)

Replaces the shared air service: Barksdale was one of the Air Corps's main combat bases (LOU section 4).

| Focus | Effect | Source |
| --- | --- | --- |
| Barksdale Field | Requires The Guard Answers to the State; air experience 25; air base +2 in North Louisiana | dedicated 1933, 22,000 acres [LOU 15] |
| The 20th Pursuit Group (choice) | Fighter research bonus, air experience 15 | P-12s and P-26s [LOU 15] |
| The 3rd Attack Group (choice) | Close air support research bonus, air experience 15 | A-12s, from February 1935 [LOU 15][LOU 72] |
| Chennault Comes Home | Air doctrine -50% once; recruits Chennault as air chief | raised in Louisiana, the pursuit section's advocate [LOU 22] |
| The Wedell-Williams Shops | Fighter research bonus (50%); not before 1937 | the Patterson racer builders [LOU 51] |
| Delta at Monroe | Transport plane research bonus, 25 PP | the Monroe crop dusters and airmail line [LOU 52] |

Texas's tree has a Chennault's Pursuit School focus; the TEX design already notes that Louisiana may claim him
(TEX_tree.md section 2.5). Only Louisiana gets him as a character.

### 2.6 The Guard and the Boats (military, 6)

Beside the kept Guard branch.

| Focus | Effect | Source |
| --- | --- | --- |
| Fleming's Guard | Requires The Guard Answers to the State; army experience 15, 1,000 infantry equipment | Fleming at Jackson Barracks [LOU 10][LOU 18] |
| The Cadet Corps at LSU | Spirit for two years: -10% army training time; recruits Middleton as a general | Middleton, commandant of cadets [LOU 21] |
| Camp Beauregard | Army experience 15, 2,000 manpower | the Guard's summer camp [LOU 48] |
| Mr Higgins's Boat | Requires A State Navy; marine research bonus (two uses), 25 navy experience | the Eureka marsh boat [LOU 14] |
| Lejeune's Counsel | Marine doctrine -50% once; recruits Lejeune as a theorist | Lejeune, Commandant 1920 to 1929 [LOU 34] |
| The Piney Woods Manoeuvres | Army experience 50; not before 1940 | the 1941 Louisiana Maneuvers [LOU 20] |

### 2.7 The River Mouth and the League (foreign, 6)

Beside the kept foreign branch. One more forced choice: press the West Florida claim, or build the league by
consent.

| Focus | Effect | Source |
| --- | --- | --- |
| Mouth of the Mississippi | Spirit: +10% trade opinion, +10% dockyard construction speed; every state upriver (Arkansas, Mississippi, Tennessee, Kentucky, Missouri, Illinois, Iowa, Wisconsin, Minnesota) +10 opinion | the port, the river trade [LOU 59][LOU 32] |
| The Lower River Commission | Offer event to Arkansas and Mississippi; each player decides: if accepted, +25 opinion both ways and a non-aggression pact | flood control as a standing conflict [LOU 31][LOU 60] |
| Hattie Caraway's Arkansas | +15 Arkansan opinion, SOW +5 in Arkansas | Long's 1932 campaign for Caraway [LOU 2] |
| The West Florida Claim (choice) | Shared Prepared Claims spirit; not before 1937; tooltip to the Disputes decisions | the 1810 Republic of West Florida [LOU 57]; dispute `share_our_wealth` |
| A League by Consent (choice) | Requires Convene the Regional Conference and faction leadership; -25 PP; members +3% stability and +10 opinion of Louisiana | invented, after the league's name in data/blocs.toml |
| The Fruit Fleets | 20 convoys, Honduras +15 opinion of Louisiana | Standard Fruit and United Fruit in New Orleans [LOU 46][LOU 47] |

No focus takes territory or gives a war goal.

## 3. Spirits

New spirits in data/ideas/LOU.toml: The Commonwealth, The Managers, The Loyalists, The Home Rule Constitution, Share
Our Wealth, The Oil Tax, The State Refinery, Industrial Peace, A Greater LSU, French in the Schools, A Closed State,
The Cadet Corps, Mouth of the Mississippi.

Changes to the starting spirits in data/ideas/start_LOU.toml: The Kingfish's Machine is removed by Undo the Boards
or turned into The Commonwealth (it was removed by the shared Honest Elections and Civil Service Reform, which
Louisiana no longer sees); Standard Oil's State by the three Who Pays choices (it was the shared Black Gold and
State Refineries); A Closed Ballot by Register Every Citizen (it was the shared Restore the Franchise).

## 4. Events

Six historical events (standards section 7 asks for three to six) and one cross-nation offer, in data/events/LOU.toml:

1. **The Ticket** (21 January 1936, dated on start-up): Long picks the governor: Leche, the managers' compromise
   (+50 PP), or Noe, the loyalist (+3% stability, SOW +5). The real primary went to Leche, 67 to 33 [LOU 4][LOU 5][LOU 6].
2. **Governor Allen Is Dead** (28 January 1936): the front man dies of a brain haemorrhage; a state funeral (+3%
   stability) or Long takes the chair in his own name (+50 PP, -5% stability) [LOU 3].
3. **The Preacher Makes His Bid** (from Seize the Society's Lists): let
   Smith run the clubs (fascist +5%, SOW +10) or expel him as Weiss really did (+25 PP, fascist -3%) [LOU 7].
4. **Walmsley Must Go** (from Starve the City): Maestri installed without an election (+50 PP, -3% stability), or
   home rule for the city (+3% stability, democratic +3%) [LOU 12][LOU 8].
5. **The River Rises** (28 January 1937, dated): open the spillway at a cost in PP, or blow a levee below the city
   as at Caernarvon in 1927 and pay in stability and the downriver parishes' anger. With The Bonnet Carré Spillway
   complete, the first option is cheaper [LOU 60][LOU 31].
6. **The Square Deal Rises Again** (a week after Tax the Refinery or Seize the Refinery): martial law (-5% stability,
   +5% war support) or negotiate (-50 PP) [LOU 42][LOU 2].
7. **The Lower River Commission** (offer to Arkansas or Mississippi, with replies): the other player decides.

## 5. Characters

Until this tree the generator had no character system: country leaders came from `create_country_leader` in the
history files, and Texas left its leaders to the game. Louisiana's tree adds one, in tools/characters.py:
data/characters/<TAG>.toml, written to common/characters/, recruited in the state's history file (characters
marked `recruit = false` are recruited by a focus instead), with the starting leader taken from it instead of
nations.toml when it defines one for the starting ruling party. Traits and sub-ideologies are checked against the
base game. Portraits: Long keeps the existing photograph; the others use the
game's generic portraits until public-domain photographs are found and recorded (standards section 8).

- **Country leaders:** Huey P. Long (non-aligned, start); Cleveland Dear (democratic) [LOU 39]; Gerald L. K. Smith
  (fascist) [LOU 7]; the communist path has no real leader on record, so a collective name, the Farmers' Union
  Council [LOU 45], per standards section 8.
- **Political advisors (eight; Perez and Tureaud recruited by focuses):** Seymour Weiss [LOU 13], Robert Maestri [LOU 8], Allen Ellender [LOU 37], John H.
  Overton [LOU 49], Leander Perez (fascist path) [LOU 28], A. P. Tureaud (after Register Every Citizen) [LOU 40],
  Richard Leche [LOU 5], James A. Noe [LOU 6].
- **Chiefs:** Raymond H. Fleming, chief of army [LOU 10]; Claire Chennault, chief of air (from Chennault Comes Home)
  [LOU 22]; John A. Lejeune, theorist (from Lejeune's Counsel) [LOU 34].
- **Generals (three):** Troy H. Middleton (from The Cadet Corps at LSU) [LOU 21], Louis F. Guerre [LOU 70], Raymond
  H. Fleming [LOU 10], who is also the chief of army.

## 6. Budget

Factories gained across the tree: 7 from the kept shared economy (Reopen the Mills 2, Industrial Expansion 1, A
State Arsenal 2, Arsenal of the State 2), plus 1 from the A Common Market agenda focus, plus the Public Belt 1,
Gas at Monroe 1 and Make Peace with the Oil Men 1 (one of three): 10 to 11, against the tier 3 budget of 8 to 10.
One dockyard (Algiers). If test games show Louisiana running away, drop Gas at Monroe to a building slot. Research
bonuses: 7 (tier 3 budget 7). Free war goals or claims: none; one prepared-claims spirit.

## 7. Layout

Columns as Louisiana sees them, left to right, with every pair on a row at least two columns apart: the
Commonwealth 0 to 15, Who Is a Citizen 17 to 21, Share Our Wealth 23 to 31, the kept economy moved right by 15
(33 to 45) with the river and the port beside it (47 to 53), the kept military moved right by 21 (57 to 67) with
Barksdale (69 to 73) and the Guard and the boats (75 to 79) beside it, the kept foreign policy moved right by 32
(81 to 94) with the river mouth and the league (96 to 100), and the agendas moved right by 39 (104 to 122).

## 8. Decided

The user approved this design on 21 December 2026, with these choices:

1. **How Long leaves power on the other paths: the takeover removes him.** Each takeover focus says how he goes:
   on Home Rule the legislature and the courts strip his boards and he retires to Winnfield; on the Christian
   Commonwealth Smith keeps him as an ailing figurehead; on the Farmers' and Workers' Republic the councils drive
   him out of Baton Rouge. No event kills him. All three exits are invented.
2. **The machine mechanic is deferred** to an events and decisions pass, as Texas's Allowable was. This tree uses
   focuses, spirits and events only.
3. **Characters are built here**, as generic generator support any tree can use (section 5).
4. **The Clubs Go Out moves strength out of Louisiana**: -10 at home, +10 in each neighbour, so exporting the
   movement costs Louisiana some of it.

## 9. Not in this tree, written down for later

- **Movements as a route into the league** (movements.md, "Not built yet"; roadmap 0.9).
- **The Louisiana Scandals** as an internal exposure by Noe or Jones, if the machine mechanic is not built now.
- **Parish bosses** as blocs to be bought or broken (LOU section 10, optional mechanic).
