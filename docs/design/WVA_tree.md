# The West Virginia focus tree

Status: **first version built (0.10), untested in game.** In data/focus/WVA.toml, with spirits in data/ideas/WVA.toml,
events in data/events/WVA.toml and characters in data/characters/WVA.toml. Sources: the West Virginia dossier
[docs/research/us/WVA.md](../research/us/WVA.md), cited below as [WVA n] for its numbered sources and "WVA section n"
for its sections. Rules: [standards.md](../standards.md), [lore.md](../lore.md), [blocs.md](blocs.md). Built beside
Kentucky's tree ([KTY_tree.md](KTY_tree.md)), with which it shares a coalfield and a division.

West Virginia is tier 3, a member of the Ohio Valley League (the Chesapeake League as its alternative), with the
`survive` agenda and the trait `mining` (data/blocs.toml). It starts democratic under Governor H. Guy Kump with three
state spirits, The Tax Limitation Amendment, The Unsettled Coalfields and Absentee-Owned, and this tree adds the
dossier's fourth, The Virginia Debt (data/ideas/start_WVA.toml). Its elections fall on 3 November 1936 and 5 November
1940 (data/politics.toml); its dispute is Virginia's Debt and the Partition, Virginia's claim on the Eastern Panhandle
(data/disputes.toml); its strike is the coalfields' (data/strikes.toml). The map splits the state into Kanawha and the
Southern Coalfields (816, the capital), the Northern Panhandle (1156), the Monongahela Country (1157) and the Eastern
Panhandle (1103).

**The idea of the tree.** West Virginia exists because its counties refused to follow Virginia out of the Union, and
its motto is Montani Semper Liberi (WVA section 7). In 1936 it is the state that already did alone what the lore says
every state must: Kump rebuilt its finances without Washington, on a sales tax and a centralised statehouse, after the
Tax Limitation Amendment left the counties unable to pay their teachers [WVA 2][WVA 5]. With no federal labour law the
southern coalfields are still held by guards and deputies against a union that remembers Blair Mountain (WVA section
10). The Hawks Nest dead have had no hearing [WVA 24]. The debt to Virginia is still being paid, now to a foreign
country, through whose ports every ton of the state's coal reaches the sea [WVA 6].

## 1. What West Virginia keeps and what it replaces

| Shared area | For West Virginia | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by Montani Semper Liberi: four West Virginia paths | Real people for every path but the fascist one, and a real fault line inside the governing party (WVA sections 2 and 5) |
| Economy (20) | **Kept**, with Chemical Valley and the Arsenal beside it | The Great Collapse answer is shared; the ordnance plant, Carbide, Weirton and Huntington are the state's own (WVA section 3) |
| Military (17) | **Kept**, with the Mountaineers beside it | Two Guard regiments, Camp Dawson, and real officers (WVA section 4) |
| Foreign policy (13) | **Kept**, less Old Claims, with A Road to the Sea beside it | The Virginia debt and the coal railways replace the generic claim |
| Agendas (15) | **Kept** | The `survive` agenda opens Weather the Storm |

Kept from the shared tree: the recovery chain, scrip or gold and the state bank, the factories and research, the
mining boom (the trait), the Guard and the air service, the bloc focuses, Answer Washington. Hidden: Old Claims.
Feed the Organisation, Seize the Federal Installations, the navy, oil, farm relief, the ports and Coal and Steel stay
hidden by their trait conditions.

Size: 71 new focuses and about 38 shared ones visible, about 109 in all. Four exclusive political paths, the three
answers to the coalfields, the colour line, and the three answers to the debt keep one game to about half.

## 2. The branches

Costs are in weeks (10 = 70 days). The AI's default path follows the history as the lore bends it: the Statehouse
road from Kump to Holt, the deputy act enforced, Hawks Nest settled quietly, the ordnance plant reopened, and the debt
paid.

### 2.1 Montani Semper Liberi (politics, 26)

| Focus | Effect | Source |
| --- | --- | --- |
| **Montani Semper Liberi** (root, 5) | 50 PP, +5% stability | the motto and the state's birth (WVA section 7) [WVA 6] |

**The Statehouse (democratic): Kump and Holt.** The AI's default.

| Focus | Effect | Source |
| --- | --- | --- |
| The Statehouse Democrats | +10% democratic, movement boost | Kump's conservative faction [WVA 2] |
| The Little Brain Trust | 50 PP, +3% stability | Sly's academics who drafted Kump's programme [WVA 2] |
| State Roads and State Schools | Swaps The Tax Limitation Amendment for The Statehouse State (+5% building speed, +5% PP gain, +5% consumer goods for the sales tax) | Charleston took over schools and roads, paid by a sales tax [WVA 2][WVA 4][WVA 5] |
| The Attorney General | +3% stability; Holt is likelier to win the November election (event 7), and his win there brings a further +3% stability | Holt, attorney general and Kump's closest ally [WVA 4] |
| The Short Ballot | Democratic government with elections; spirit The Mountain State Constitution (+10% stability, +5% PP gain) | the Short Ballot Amendment Holt backed in 1938 [WVA 4]; its adoption is invented |
| Richmond's Example (choice) | Virginia +15 opinion, 50 PP | Kump's advice from Byrd and Pollard [WVA 2] |
| Neely's Terms (choice) | Industrial Unions +10, +5% stability, -50 PP | Neely's labour faction [WVA 2][WVA 17] |

**The Legion (non-aligned): Louis Johnson.** The dossier's route for Johnson without Roosevelt (WVA section 2).

| Focus | Effect | Source |
| --- | --- | --- |
| The Legion | +10% non-aligned, movement boost | the American Legion, Department of West Virginia (WVA section 2, party names) |
| The National Commander | +5% non-aligned, +5% war support | Johnson, national commander 1932 to 1933 [WVA 19] |
| Veterans First | 25 PP, +3% stability, 1,000 manpower | invented |
| Above the Parties | +5% non-aligned, -5% democratic | invented |
| The Mountain State | Non-aligned government, no elections; Johnson leads, Kump goes home to Elkins; spirit The Legion's State (+10% PP gain, +5% war support, democratic drift -0.02) | the dossier's country name (WVA section 10); invented |
| The Free State of Kanawha | +5% stability, 50 PP | the name the 1861 convention first chose [WVA 72] |

**The State Authority (fascist), written critically.** No fascist party of any size existed (WVA section 2). The
dossier asks for an authoritarian operators' and sheriffs' regime, not an invented shirt movement. Its leader is a
collective, the State Authority (the dossier's country name). Deatherage is left out: his 1936 residence is
unverified.

| Focus | Effect | Source |
| --- | --- | --- |
| The Operators' Associations | +5% fascist, movement boost | the Logan County Coal Operators Association [WVA 22] |
| Chafin's Deputies | +5% fascist, -3% stability, Industrial Unions -5 | Sheriff Chafin's force of nearly 2,000 in 1921 [WVA 22][WVA 23] |
| The Guard Agencies | +10% war support, -5% stability | the Baldwin-Felts guards of 1912 [WVA 23] |
| The West Virginia State Authority | Fascist government, no elections; the Authority governs, Kump leaves Charleston; spirit The State Authority (+10% war support, -10% stability) | the dossier's country name (WVA section 10); invented |
| Company Police for the State | 100 PP, -5% stability, -10% democratic | the operators' path (WVA section 10, branch 3) |
| The Treason Laws | +5% war support, -5% stability, -5% communist | the treason indictments after Blair Mountain [WVA 22] |

**The Miners' Commonwealth (communist): Keeney.** No Communist of note; Keeney's union and its Labor Party are the
real material, socialist rather than Communist [WVA 58][WVA 60]. Not before 1938.

| Focus | Effect | Source |
| --- | --- | --- |
| The West Virginia Mine Workers | +5% communist, movement boost | Keeney's union of 1931, 20,000 members in weeks [WVA 58][WVA 59] |
| The Independent Labor Party | +5% communist | its Charleston convention [WVA 60] |
| Scotts Run | +10% communist, -5% stability | the National Miners Union in the northern field, and Scotts Run [WVA 61][WVA 74] |
| Blizzard Rides Again | Not before 1937; +5% communist, -3% stability | Blizzard, field leader of 1921 [WVA 21][WVA 22] |
| The Miners' Commonwealth | Not before 1938; communist government, no elections; Keeney leads, Kump leaves | the dossier's country name (WVA section 10) |
| Burn the Scrip | Shared Workers' Commonwealth spirit; removes Absentee-Owned; -5% stability | company scrip [WVA 23] |

### 2.2 The Memory of Blair Mountain (the coalfields, 9)

Each of the three choices removes **The Unsettled Coalfields**. The operators' choice costs more than it yields.

| Focus | Effect | Source |
| --- | --- | --- |
| The Memory of Blair Mountain (root) | 25 PP | the mine wars, 1912 to 1921 [WVA 22][WVA 23] |
| Open the Southern Fields (choice) | -75 PP; spirit The Organised Fields (+5% local resources, +5% stability); Industrial Unions +5 | the southern fields non-union since 1921 (WVA section 10) |
| Enforce the Deputy Act (choice) | -50 PP; spirit The Sheriffs' Own (+5% stability, +5% local resources, -5% PP gain) | House Bill 408 of March 1935 [WVA 67], here passed and unenforced |
| The Operators' Fields (choice) | 50 PP; spirit The Operators' State (-10% local resources, -5% recruitable population, -5% stability, -5% monthly population) | the guard system [WVA 22][WVA 23]; written as a cost |
| Abolish the Guard System | Removes The Operators' State; -50 PP; Industrial Unions +5 | the private mine guards (WVA section 9) |
| Wages in Cash | -25 PP, +3% stability | wages in scrip [WVA 23] |
| A Mine Safety Law | +3% stability, 500 manpower | Monongah, 362 dead [WVA 42] |
| The Tug Fork Locals | Kentucky +15 opinion | the miners of Kentucky as a labour government's neighbours (WVA section 8) |
| The March on Logan | Not before 1937; event *The March on Logan* | dossier event 5 [WVA 22][WVA 23] |

### 2.3 Equal Before the Law (sensitive history, 7)

Black West Virginians already vote and hold office; the schools are segregated by the 1872 constitution [WVA 43][WVA
44]. Entrenchment is penalty-only.

| Focus | Effect | Source |
| --- | --- | --- |
| Equal Before the Law (root) | 25 PP | WVA section 9 |
| Enforce the Capehart Act | -25 PP, +2% stability, Civil Rights +5 | the 1921 act and the Lewisburg judgment of 1933 [WVA 68][WVA 69] |
| Open Every Library | +2% stability, Civil Rights +5 | Nutter and Kimbrough's 1929 case [WVA 44] |
| Open the Schools | Not on a fascist government; Civil Rights +15, -5% stability (-10% with Entrenchment); removes Entrenchment; spirit The Open Schools (+3% research speed) | invented; the schools integrated after 1954 [WVA 42] |
| A Silicosis Law | -50 PP, +3% stability, Civil Rights +5 | Hawks Nest, most of its dead Black migrant labourers [WVA 24]; invented law |
| Repeal the Sterilisation Act | -25 PP, +2% stability | the act of 5 March 1929 [WVA 70] |
| Entrenchment | 50 PP, Civil Rights -15; spirit Entrenchment (-10% monthly population, -10% recruitable population, -5% stability); closed once the schools are opened | the Klan revival and the Lewisburg lynching (WVA section 9) [WVA 57][WVA 68]; written as a cost |

### 2.4 Chemical Valley and the Arsenal (economy, 10)

| Focus | Effect | Source |
| --- | --- | --- |
| The Ordnance Plant | Needs Reopen the Mills; one military factory in Kanawha | the idle Naval Ordnance Plant at South Charleston [WVA 32][WVA 64] |
| Armour Plate | Not before 1939; one military factory in Kanawha | half the plant leased for armour plate in 1939 [WVA 64] |
| Carbide at South Charleston | Industry research bonus | the first petrochemical plant [WVA 65] |
| Du Pont at Belle | Artillery research bonus | ammonia from coal from 1926 [WVA 65] |
| Rubber from the Valley | Not before 1941; synthetic refinery in Kanawha | the dossier's late synthetic rubber (WVA section 10, branch 4); the Institute plant is unverified and not named |
| Weirton | Steel +6 in the Northern Panhandle; event *Weirton Walks Out* | Weirton Steel and the 1933 strike [WVA 30][WVA 31] |
| Wheeling Steel | Steel +4 in the Northern Panhandle | Wheeling Steel, formed 1920 [WVA 9] |
| Nickel at Huntington | Armour research bonus; Canada +15 opinion | International Nickel's alloys, from Canadian ore [WVA 7] |
| Flood Walls on the Ohio | Infrastructure +1 in Kanawha and the Northern Panhandle | the Huntington walls begun in 1938 [WVA 7] |
| Hallanan's Oil | Oil +1 in the Monongahela Country | 5.7 million barrels in 1928 [WVA 42]; Hallanan, oilman [WVA 49] |

### 2.5 The Mountaineers (military, 8)

| Focus | Effect | Source |
| --- | --- | --- |
| Camp Dawson | Army experience 15 | the state training site from 1928 [WVA 28] |
| The 150th at Welch | Army experience 10, 1,000 infantry equipment | Eubank's regiment [WVA 26][WVA 85] |
| The First West Virginia | Army experience 10, 1,000 manpower | the 201st at Morgantown [WVA 25][WVA 27] |
| The Cyclone Division | Indiana and Kentucky +10 opinion, army experience 10 | the 38th Division [WVA 26] |
| Mountaineers | Spirit Mountaineers (+5% core defence, +5% defence) | the motto [WVA 6] |
| The Department of Public Safety | +3% stability, army experience 5 | the state police, reorganised by Shingleton in 1933 [WVA 29][WVA 66] |
| Patrick's Air Service | Needs A State Air Service; air base +1 in Kanawha, air experience 15 | Patrick, first Chief of the Air Corps [WVA 38]; Charleston's airfield [WVA 8] |
| The Chief of Staff | Army experience 15, land doctrine -25% once | Hines, Chief of Staff 1924 to 1926 [WVA 36] |

### 2.6 A Road to the Sea (foreign, 11)

| Focus | Effect | Source |
| --- | --- | --- |
| A Road to the Sea (root) | 25 PP | three coal railways ending at Virginia's ports [WVA 6] |
| Pay Richmond in Full (choice) | -100 PP; removes The Virginia Debt; Virginia +15 | the 1915 judgment, paid off in 1939 [WVA 6] |
| A Debt Settlement (choice) | Offer to Virginia: if accepted, the debt and the partition dispute are settled for three years, the debt spirit goes, +25 opinion | invented |
| Repudiate the Debt (choice) | Not before 1937; removes The Virginia Debt; 50 PP, +3% war support; Virginia -25 | invented |
| The Coal Piers | Needs payment or settlement; offer to Virginia: free passage to Hampton Roads; if accepted, spirit An Outlet to the Sea (+10% trade opinion) and a non-aggression pact | the railways to tidewater [WVA 6] |
| Hold the Eastern Panhandle | Army experience 10, +3% war support | Berkeley and Jefferson, the 1871 ruling [WVA 83] |
| A Conference at White Sulphur Springs | -50 PP; every neighbour +10 opinion | the Greenbrier, dossier event 11 [WVA 45] |
| Davis Comes Home | Davis arrives as an advisor; Britain +10 opinion | John W. Davis, ambassador to Britain [WVA 40] |
| The Pittsburgh District | Pennsylvania +15 opinion; infrastructure +1 in the Northern Panhandle | Weirton and Wheeling in the Pittsburgh district [WVA 9][WVA 31] |
| Envoys Down the River | Ohio, Indiana and Kentucky +10 opinion | the Ohio Valley neighbours (WVA section 8) |
| Delegates to Columbus | Ohio has proclaimed the Restoration and we do not recognise Washington; recognises Columbus | tools/columbus.py |

## 3. Spirits

New in data/ideas/WVA.toml: The Statehouse State, The Mountain State Constitution, The Legion's State, The State
Authority, The Organised Fields, The Sheriffs' Own, The Operators' State (way out: Abolish the Guard System),
Entrenchment (way out: Open the Schools), The Open Schools, Mountaineers, An Outlet to the Sea.

Starting spirits (data/ideas/start_WVA.toml): **The Tax Limitation Amendment** also goes by State Roads and State
Schools; **The Unsettled Coalfields** by the three coalfield choices (it was the shared Mining Boom and The Guard
Answers to the State); **Absentee-Owned** by Industrial Expansion or Burn the Scrip; the new **The Virginia Debt**
(-5% political power gain, -2% stability) by Pay Richmond in Full, Repudiate the Debt, the settlement offer or event
4. Four spirits, the standards' maximum.

## 4. Events

In data/events/WVA.toml (namespace `dsa_wva`). The five history-library events move here and the library file goes.

1. **The Ohio at Wheeling** (19 March 1936; formerly history 1) [WVA 71].
2. **Refugees at Huntington** (22 January 1937; formerly history 2) [WVA 7].
3. **Strike in the Southern Field** (May 1939; formerly history 3); not if the southern fields are open [WVA 4].
4. **The Last Instalment** (July 1939; formerly history 4), only while The Virginia Debt is held; either answer ends it
   [WVA 6].
5. **Lewis Calls Them Out** (May 1943, at war; formerly history 5) [WVA 42].
6. **The Gauley Bridge Inquiry** (15 February 1936): a full inquiry and compensation, a quiet settlement, or
   suppression. Dossier event 1 [WVA 16][WVA 24].
7. **The November Election** (3 November 1936, democratic, Kump leading): Holt, Neely or the Republican Revercomb.
   Holt and Neely are given leader roles by `add_country_leader_role`. Dossier event 2 [WVA 4][WVA 14][WVA 46].
8. **Weirton Walks Out** (from Weirton): arbitration, the state police, or leave it to Weir. Dossier event 4 [WVA 31].
9. **The March on Logan** (from the focus): the miners gather at Lens Creek; what happens depends on the coalfield
   choice. Dossier event 5 [WVA 22][WVA 23].
10. Offers and replies: the debt settlement and the coal piers, to Virginia, which decides.

Dated: 1 to 7, one above the standards' six, as for Kentucky: five were already in the library and two are the
dossier's own.

## 5. Characters

New entries only: Chapman Revercomb (democratic, conservatism, arrives by event 7) [WVA 14][WVA 46]; the State
Authority (fascist collective); John W. Davis (political advisor, arrives by Davis Comes Home) [WVA 40]. Louis A.
Johnson and Frank Keeney exist with `recruit = false` and are brought in before promotion. Homer Holt and Matthew
Neely keep their advisor entries and are given leader roles by event 7.

## 6. Budget

Factories: 7 from the kept shared economy and two military from the ordnance plant: 9, within tier 3's 8 to 10.
Research bonuses: industry, artillery, armour, land doctrine, the Open Schools spirit: 5. Steel +10 for the panhandle
mills, as the dossier suggests (8 to 12). Claims and war goals: none.

## 7. Layout

Montani Semper Liberi 0 to 14, the Memory of Blair Mountain 17 to 21, Equal Before the Law 23 to 27, the kept economy
moved right by 13 (31 to 43) with Chemical Valley 45 to 53, the kept military moved right by 19 (55 to 65) with the
Mountaineers 67 to 73, the kept foreign policy moved right by 28 (77 to 90) with A Road to the Sea 93 to 99, the
agendas moved right by 37 (102 to 120).

## 8. Shared mechanics

- **Disputes.** Virginia's Debt and the Partition is Virginia's to press. A Debt Settlement closes it for three years
  (`dsa_dsp_virginia_debt_settled`), as Michigan's and Illinois's offers do.
- **Columbus.** Ohio's envoys and river commission still reach West Virginia; Delegates to Columbus is its own way in.
- **Movements and strikes** through the shared effects; the coalfield choices move Industrial Unions.
- **Machine politics** is not used: the dossier gives the Statehouse a faction, not a boss.
- **Federal installations** are not used: West Virginia has no `federal_installation` trait, and the ordnance plant
  is built by focus, as the dossier suggests (WVA section 3).
- **Kentucky.** The Tug Fork Locals answers Kentucky's Across the Tug Fork, and the Cyclone Division mirrors the 38th
  Division the two states share with Indiana.

## 9. Not built, and open

- The dossier's unique mechanic, The Coalfields district map, and its lighter Outlet mechanic: The Coal Piers stands
  in for the second.
- Deatherage's printer in St. Albans (residence unverified); the Senator Comes Home event for Rush Holt; Richmond
  presenting the bill in gold.
- The Republican candidate of 1936, Summers H. Sharp, has no dates in the dossier, so Revercomb, who sought the
  nomination, stands in. Holt and Neely as leaders by effect is a tidy-up for after tonight's append-only rule.
- The 1936 adjutant general is unknown; Pierce remains army chief as in 0.9.
- Portraits for everyone but Kump.
