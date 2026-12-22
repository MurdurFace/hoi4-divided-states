# The California focus tree

Status: **first version built (1.0), untested in game.** One of the last two unique trees, in data/focus/CAL.toml,
with spirits in data/ideas/CAL.toml, events in data/events/CAL.toml and characters in data/characters/CAL.toml.
Sources: the California dossier [docs/research/us/CAL.md](../research/us/CAL.md), cited below as [CAL n] for its
numbered sources and "CAL section n" for its sections. Rules: [standards.md](../standards.md), [lore.md](../lore.md).
Shared mechanics it leans on: inherited federal installations ([installations.md](installations.md)), the disputes
ladder (Parker Dam with Arizona; the Colorado with Mexico, [foreign.md](foreign.md)), movements
([movements.md](movements.md)) and the Pacific Union bloc ([blocs.md](blocs.md)).

California is tier 1 (CAL section 3: industry alone would make it tier 2; the Battle Force puts it in the top tier),
leader of the Pacific Union, with the `expand` agenda and the trait `federal_installation`; oil, dockyards and the
coast are read from the game files. Governor Frank F. Merriam, a conservative Republican, holds Sacramento after
winning 48.87% in a three-way race against Upton Sinclair's EPIC Democrats and Raymond Haight's Commonwealth and
Progressive ticket [CAL 3][CAL 5].

**The idea of the tree.** California enters 1936 with a governor most voters rejected, a Democratic Party half
captured by EPIC, a waterfront union that has just won, growers with a private army and the largest fleet in North
America at anchor off Los Angeles (CAL section 10). It has oil, aircraft makers and the studios, and no money for any
of them: the Central Valley Project it voted for in 1933 sits unfunded because Washington never took it over
[CAL 61]. The tree asks who governs a republic that inherited a battle fleet: Merriam's Republicans and the
reformers who followed them, Hiram Johnson's California First, the growers and the police with the Bund behind
them, or the waterfront. Around that sit the fleet, the aircraft, the oil and the water, the migrants coming over
the passes, and the state's record on who counts as a Californian.

## 1. What California keeps and what it replaces

| Shared area | For California | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by Sacramento: four Californian paths, the democratic one ending in the 1938 choice between Olson and Warren | The dossier names real people for every ideology (CAL section 2) |
| Economy (20) | **Kept**, less Black Gold and State Refineries | Production for Use and Black Gold of the Coast hang off it |
| Military (17) | **Kept**, less the three air focuses and the four navy focuses | The Battle Force and March Field give California its own navy and air arm (CAL section 4) |
| Foreign policy (13) | **Kept**, less Old Claims | Bloc and Washington mechanics stay identical; the Pacific replaces the generic claim |
| Agendas (15) | **Kept** | Driven by tools/agendas.py; California's `expand` agenda opens Our Rightful Borders |

Hidden shared focuses: Black Gold and State Refineries (replaced by Black Gold of the Coast), A State Air Service with
Pursuit and Attack Squadrons (replaced by Wings over the Coast), A State Navy with Coastal Defence, Light Forces and
the Submarine Flotilla (replaced by the Pacific Fleet), and Old Claims. Seize the Federal Installations stays.

Size: 81 new focuses, 34 kept shared ones (14 in the economy, 10 in the military and 10 in foreign policy, once the
branches California's traits do not open are left out) and the three of the `expand` agenda: 118 in all, within the
standards' 80 to 120. The four exclusive paths and six further choices (the waterfront, the state lines, Production
for Use, the battle line, Parker Dam, Japan) keep one game to about half.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. The AI's default path follows the history as the lore
bends it: Merriam's Republicans govern and Olson takes Sacramento in 1938, the union keeps its hiring halls, the state
lines stay open after the police are called home, the Bank of America programme beats Production for Use, the battle
line is kept, Parker Dam is talked out with Phoenix, and California watches Japan.

### 2.1 Sacramento (politics, 26)

The root replaces The Union Is Gone. Four mutually exclusive paths follow, each ending in a change of government (or,
for the democratic path, its consolidation) and a spirit.

| Focus | Effect | Source |
| --- | --- | --- |
| **The California Republic** (root, 5) | 50 PP, +5% stability | the words on the Bear Flag of 1911 [CAL 85]; Ide's republic at Sonoma, 14 June to 9 July 1846 [CAL 87] |

**The Republic's Government (democratic): Merriam, Warren and Olson.** The AI's default.

| Focus | Effect | Source |
| --- | --- | --- |
| Merriam's Republicans | +10% democratic, movement boost | Merriam, governor from June 1934, elected that November with under 49% [CAL 3][CAL 5] |
| The Revenue Act | 75 PP, -2% stability, Business Federation -3 | the 1935 tax rise of nearly 107 million dollars, the state income tax and the 3% sales tax, which his party's right disliked [CAL 3][CAL 4] |
| The Tidelands Veto | +3% stability, Business Federation -5 | his veto of the tidelands oil bill that favoured Standard Oil [CAL 3][CAL 4] |
| The District Attorney | 50 PP, +3% stability | Warren, Alameda County DA 1925 to 1939 [CAL 14]; Mayor Shaw's Los Angeles, among the city's most corrupt [CAL 72] |
| The Constitution of the Republic | Democratic government with elections; removes A Minority Governor; spirit The California Republic (+10% stability, +5% PP gain) | the dossier's country name (CAL section 10); invented end state |
| **The Election of 1938** (choice of two, not before 8 November 1938) | | |
| Olson Takes Sacramento | Olson becomes leader (liberalism), Merriam steps aside; spirit The First Democrat since 1894 (+5% stability, +5% PP gain); Production for Use +10 | Olson's victory, 1,391,734 to 1,171,019, the first Democrat since 1894 [CAL 10][CAL 84]; the historical choice |
| A Warren Republican | Warren becomes leader (conservatism), Merriam steps aside; spirit Law and Order (+5% stability, +10% PP gain); Business Federation +5 | Warren, the dossier's later-game democratic leader [CAL 14]; his taking the office in 1938 is invented |

**California First (non-aligned): Hiram Johnson and the Commonwealth.** Johnson is the dossier's head of an
above-party government, "a senator without a Senate" (CAL section 2).

| Focus | Effect | Source |
| --- | --- | --- |
| California First | +10% non-aligned, movement boost | Johnson, Progressive governor and isolationist senator, who broke with Hoover in 1932 [CAL 12] |
| The Initiative and the Recall | 25 PP, +3% stability | his initiative, referendum and recall [CAL 12] |
| Haight's Commonwealth | +5% non-aligned; Haight arrives as an advisor | Haight's 302,519 votes in 1934, strongest in the San Joaquin Valley [CAL 5][CAL 11] |
| The Senator Comes Home | Johnson arrives; +3% stability | Johnson, re-elected in 1934 with about 94.7% [CAL 12][CAL 123] |
| The Commonwealth of California | Not before 1937; non-aligned government, no elections; Johnson leads, Merriam steps aside; removes A Minority Governor; spirit The Commonwealth (+5% stability, +10% PP gain, -5% war support) | the dossier's country name, from Haight's Commonwealth Party and Sinclair's cooperative commonwealth [CAL 8][CAL 11]; invented |
| No Entangling Leagues | Spirit Fortress California (+10% defence on our own soil, slower war goals) | Johnson, "a committed isolationist" [CAL 12] |

**The Golden State (fascist): the growers, the Red Squad and the Bund, written critically.** No fascist of real
standing existed in California (CAL section 2). The path follows the dossier's proposal: the Associated Farmers, the
open-shop press and Chief Davis's police open the way, and the small fascist groups they used as auxiliaries take
the state. Hermann Schwinn of the Bund's western district, the only one with a standing organisation, leads it; the
mainstream men who would have backed a strongman (Davis, Chandler, Hearst, Garrison) are named in the text and not
presented as fascists.

| Focus | Effect | Source |
| --- | --- | --- |
| The Associated Farmers | +10% fascist, movement boost | founded at Fresno on 28 March 1934 with Southern Pacific, PG&E and sugar money; files on over a thousand people [CAL 69] |
| The Red Squad | Far Right +10, Industrial Unions -5, -3% stability | Davis's Red Squad, and the police commissioner who said beating radicals was to be encouraged [CAL 70] |
| The Citizen Deputies | Exclusive with Disband the Growers' Deputies; +5% fascist, Far Right +5, Industrial Unions -5, army experience 10 | mass deputisation and the California Cavaliers [CAL 69]; the Highway Patrol escorting the Salinas convoys [CAL 115] |
| The Land Laws Enforced | Exclusive with Repeal the Alien Land Laws and End the Repatriation Trains; -5% stability; spirit Exclusion (monthly population -10%, consumer goods +5%, -5% stability); Japan and Mexico -25 opinion | the alien land laws [CAL 78] and the repatriation drives [CAL 77], entrenched; costs only, as the portrayal rules require (CAL section 10) |
| The California National State | Not before mid-1937; fascist government, no elections; Schwinn arrives and leads, Merriam goes into exile; removes A Minority Governor; spirit The National State (+10% war support, -10% stability) | Schwinn's Bund district at the Deutsches Haus [CAL 96][CAL 97][CAL 21]; the dossier's country name; invented |
| The Silver Legion | Army experience 15, 3,000 manpower, -5% stability | Kemp's Silver Shirts, accused in 1934 of planning to seize San Diego City Hall and of seeking stolen weapons [CAL 20]; invented as a militia |

**The Pacific Workers' Commonwealth (communist): the waterfront and the fields.** Firmly alt-history: the party had
perhaps a few hundred members in the district (CAL section 2). It comes through the waterfront and the fields, as the
dossier proposes, with Schneiderman's party trying to capture a movement that Bridges actually leads.

| Focus | Effect | Source |
| --- | --- | --- |
| The Waterfront Left | +5% communist, movement boost | Bridges's strike committee of 1934 [CAL 15][CAL 16] |
| The Secretary Returns | Schneiderman arrives; +5% communist | Schneiderman, state secretary from 1936 after a 1935 stay in the USSR; Whitney state chair [CAL 17][CAL 19] |
| The Cannery and Agricultural Workers | +5% communist, Industrial Unions +5 | the CAWIU's 24 strikes and 37,500 workers; Chambers and Decker [CAL 67][CAL 68] |
| The Second General Strike | Not before 1937; +10% communist, -5% stability | the general strike of 16 July 1934, about 150,000 workers [CAL 15] |
| The Pacific Workers' Commonwealth | Not before 1938; communist government, no elections; Schneiderman leads, Merriam goes into exile; removes A Minority Governor | the dossier's country name; invented |
| The Union Runs the Ports | Shared Workers' Commonwealth spirit; -5% stability | invented |

### 2.2 Bloody Thursday (the waterfront, 4)

Path-free, the way out of Aftermath of the General Strike.

| Focus | Effect | Source |
| --- | --- | --- |
| Bloody Thursday (root) | 25 PP | 5 July 1934: police kill Howard Sperry and Nick Bordoise; the Guard on the waterfront that night [CAL 15] |
| **The Waterfront** (choice of two) | | |
| Recognise the Longshoremen | -50 PP; swaps Aftermath for The Union Hiring Halls (+5% dockyard output, +3% stability); Industrial Unions +10, Business Federation -5 | the October 1934 arbitration that gave the union most of what it wanted [CAL 15] |
| The Industrial Association | +50 PP; swaps Aftermath for The Open Shop (+10% dockyard output, -5% stability, communism drift); Industrial Unions -5, Business Federation +5 | the employers' Industrial Association, whose agents rode with the police on 17 July [CAL 15] |
| A Coastwide Agreement | +3% stability; Oregon and Washington +15 opinion; removes The Open Shop | the 1934 strike shut every Pacific port at once [CAL 15] |

### 2.3 Route 66 (the migrants, 4)

Path-free, the way out of The Promised Land, and the answer to the Border Patrol event.

| Focus | Effect | Source |
| --- | --- | --- |
| Route 66 (root) | 25 PP | about 250,000 migrants in the 1930s; Route 66 and US 99 [CAL 60][CAL 73] |
| **The State Lines** (choice of two) | | |
| Close the State Lines | Swaps The Promised Land for The Border Patrol (+3% stability, monthly population -5%, -10% trade opinion); Arizona, Nevada, Oregon, Oklahoma, Texas and Arkansas -15 opinion; Far Right +5 | Davis's 136 police at 16 crossings, called illegal by Attorney General Webb [CAL 117][CAL 70] |
| Camps for the Migrants | -50 PP; swaps The Promised Land for The Migrant Camps (monthly population +10%, +3% consumer goods) | the 200,000 migratory labourers [CAL 60]; the State Relief Administration on state bonds alone [CAL 103]; the camps are invented |
| Repeal the Indigent Act | After either; -25 PP; removes The Border Patrol; the six neighbours +10 opinion | the law making it a misdemeanour to bring an indigent non-resident into the state [CAL 74] |

### 2.4 Who Is a Californian? (sensitive history, 5)

The dossier's three programmes that can be dismantled (CAL sections 9 and 10). Each costs political power and angers
a named constituency; together they return workforce and stability. Entrenching them is the fascist path's The Land
Laws Enforced, which is exclusive with them.

| Focus | Effect | Source |
| --- | --- | --- |
| Repeal the Alien Land Laws | -75 PP, -3% stability; Japan +15 opinion; removes Exclusion | the 1913 and 1920 laws, aimed at Japanese farmers [CAL 78][CAL 79] |
| End the Repatriation Trains | -50 PP; Mexico +15 opinion; removes Exclusion | the Los Angeles drive, Visel's committee, the train tickets; 40 to 60% of those sent were citizens [CAL 77] |
| Disband the Growers' Deputies | Exclusive with The Citizen Deputies; -50 PP; Industrial Unions +5, Business Federation -5 | the Associated Farmers' vigilantes and blacklist, and the criminal syndicalism law [CAL 69][CAL 19][CAL 67] |
| Equal before the Law | Needs all three; spirit Equal before the Law (+5% stability, monthly population +5%) | the Lemon Grove ruling of 1931 [CAL 121]; the separate schools at Florin [CAL 120] |
| The Claims of 1928 | -75 PP, +3% stability | the 23,542 California Indians enrolled for the land claim against a defendant that no longer exists [CAL 95] |

### 2.5 Water and Power (7)

| Focus | Effect | Source |
| --- | --- | --- |
| The Central Valley Project (15) | -50 PP; +1 infrastructure in the Central Valley, +5% stability | the 1933 act and referendum, 170 million dollars of bonds the state could not sell; the federal takeover of December 1935 removed by the lore [CAL 61] |
| The Bay Bridges | +1 infrastructure in the Bay Area; a better ending to the Golden Gate event | the Bay Bridge (RFC money of 1932) and the Golden Gate (Giannini's bonds) [CAL 62][CAL 63] |
| Roads for the Far North | +1 infrastructure in the Far North; Jefferson -10 | the Jefferson counties' grievances [CAL 88] |
| Parker Dam | 25 PP | the Metropolitan Water District's dam, and Moeur's Guardsmen [CAL 64] |
| **The Colorado** (choice of two) | | |
| Talk with Phoenix | Offer to Arizona: if accepted, Parker Dam is settled as by compact (closed three years), both sides +25 opinion | the dispute data/disputes.toml `parker_dam`; Arizona consented in reality for an irrigation project [CAL 64] |
| Guard the Dam | +3% war support, army experience 5; Arizona -15 opinion; the dispute is pressed through the Disputes decisions | Southern California's water depends on a dam site an independent Arizona has blocked with troops [CAL 64] |
| A Colorado Treaty | Offer to whoever holds Mexicali: if accepted, the Colorado dispute is closed by treaty | the dispute data/foreign.toml `colorado`; the Mexican consulates and California land in Baja [CAL 25] |

### 2.6 Production for Use (economy, 5)

Hangs off the kept Great Collapse. The dossier's branch 2: EPIC against the business programme.

| Focus | Effect | Source |
| --- | --- | --- |
| End Poverty in California (root) | 25 PP | Sinclair's plan and its nearly a million readers [CAL 8] |
| **The Plan** (choice of two) | | |
| Production for Use | -50 PP; spirit Production for Use (+10% civilian factory construction speed, +5% stability, -10% trade opinion); Production for Use +10, Business Federation -10 | EPIC's land, production and money authorities [CAL 8] |
| The Bank of America Programme | Spirit Bank of America (+10% trade opinion, +5% construction); Business Federation +5, Production for Use -5 | Giannini's 400 branches, the bridge bonds and his money for Merriam [CAL 27] |
| The Land Colonies | Needs Production for Use; +3% stability, 3,000 manpower | EPIC's state-run farm colonies on idle land [CAL 8] |
| Thirty Dollars Every Thursday | After either; spirit State Pension Warrants (+5% stability, +5% consumer goods); Townsend -10 | the Townsend Plan and Ham and Eggs [CAL 28][CAL 29] |

### 2.7 Black Gold of the Coast (oil, 4)

Replaces Black Gold and State Refineries, beside the kept economy.

| Focus | Effect | Source |
| --- | --- | --- |
| Black Gold of the Coast | +8 oil in Southern California | Long Beach, Huntington Beach, Santa Fe Springs, Dominguez; 207.8 million barrels in 1935 [CAL 59][CAL 100] |
| The Elk Hills Reserve | +6 oil in the Central Valley | the Navy's reserve at Elk Hills [CAL 59] |
| The Hundred-Octane Programme | A synthetic refinery in Southern California; air experience 10 | Doolittle at Shell's aviation department [CAL 49] |
| Tungsten at Pine Creek | +4 tungsten in Tahoe and the Sierra | US Vanadium's purchase of Pine Creek in 1936 [CAL 101] |

### 2.8 The Studios (Hollywood, 2)

| Focus | Effect | Source |
| --- | --- | --- |
| The Studios | +5% war support | Mayer's MGM and the studios' campaign against Sinclair in 1934 [CAL 26][CAL 8] |
| The Lewis Network | Not under fascism; Far Right -10, 25 PP | Leon Lewis's network against the Nazi groups, paid for with studio money [CAL 22] |

### 2.9 The Sunshine Division (army, 5)

Beside the kept Guard branch.

| Focus | Effect | Source |
| --- | --- | --- |
| Barrows's Division | Army experience 15, 1,000 infantry equipment | the 40th Division under Barrows since 1926 [CAL 31][CAL 99] |
| The Presidio | Reopens the Presidio of San Francisco; army experience 15 | the Ninth Corps Area and the 30th Infantry [CAL 33][CAL 51] |
| The Eleventh Cavalry | Patton arrives; army experience 10 | the 11th Cavalry at Monterey [CAL 50]; Patton, a native son [CAL 48] |
| The Harbour Defences | Two coastal fort levels at San Francisco and at Los Angeles | the 6th, 3rd and 63rd Coast Artillery [CAL 109][CAL 110] |
| Benicia Arsenal | Reopens Benicia Arsenal; 1,000 infantry equipment | the Army's main ordnance store for the West [CAL 114] |

### 2.10 The Pacific Fleet (navy, 8)

Replaces the shared navy branch. The dossier's fleet upkeep mechanic is a forced choice here, not a decision
category: California's one shared mechanic is its installations, and ships are not removed by script, whose ship types
differ between expansions.

| Focus | Effect | Source |
| --- | --- | --- |
| The Battle Force | Naval experience 25 | by 1934 the San Pedro anchorage held 16 battleships and carriers, 14 cruisers and 16 support ships [CAL 112][CAL 40] |
| **The Battle Line** (choice of two) | | |
| Keep the Battle Line | -75 PP; swaps The Fleet at San Pedro for The Battle Line at Sea (+10% fuel use, +5% consumer goods, +5% naval morale) | the battleship California as flagship [CAL 113] |
| Lay Up the Old Battleships | +100 PP; swaps The Fleet at San Pedro for The Reserve Fleet (-20% fuel use, -10% naval morale) | the laid-up destroyers at San Diego as precedent [CAL 41] |
| Mare Island | Reopens Mare Island Navy Yard; naval experience 10 | the yard that built Chicago, San Francisco and Nautilus [CAL 43] |
| The Destroyer Base | Reopens the San Diego Naval Base; naval experience 15 | the base of 1922 and its reserve of laid-up destroyers [CAL 41] |
| The Fleet Marine Force | Army and naval experience 10, 2,000 manpower | McDougal's headquarters at San Diego from August 1935, the 2nd Marine Brigade [CAL 42] |
| Reeves's Carriers | Carrier research bonus; naval doctrine cost -50% once | Reeves, pioneer of carrier aviation [CAL 38]; North Island, home of the four carriers [CAL 111] |
| The Admiral from Ukiah | Standley arrives as navy chief and admiral; naval experience 10 | Standley, born at Ukiah, Chief of Naval Operations to 1937 [CAL 39] |

### 2.11 Wings over the Coast (air, 6)

Replaces the shared air service.

| Focus | Effect | Source |
| --- | --- | --- |
| March Field | Reopens March Field; air experience 25 | the 1st Wing, the 17th Pursuit, 19th and 7th Bombardment Groups [CAL 45][CAL 46a] |
| Douglas at Santa Monica | Tactical bomber research bonus | the DC-2, DC-3 and B-18 [CAL 55] |
| Consolidated at San Diego | Naval bomber research bonus | the first production PBY, 1936 [CAL 57] |
| Northrop at El Segundo | Close air support research bonus | the A-17 attack aircraft [CAL 104] |
| The Arroyo Seco | After any one of the three makers; not before November 1936; rocketry research bonus | the first rocket motor test by three men from von Karman's laboratory, 31 October 1936 [CAL 52][CAL 53] |
| The Radiation Laboratory | Not before July 1936; nuclear research bonus; Lawrence arrives as a theorist | Lawrence's cyclotron and the laboratory of 1 July 1936 [CAL 54] |

### 2.12 The Pacific (foreign, 5)

Replaces Old Claims, beside the kept foreign branch.

| Focus | Effect | Source |
| --- | --- | --- |
| The Fortieth's Districts | Nevada and Utah +15 opinion | Nevada and Utah supplied units of the 40th Division [CAL 30] |
| Pearl Harbor | Hawaii +15 opinion; naval experience 10 | Hawaii, the fleet's forward base [CAL 40] |
| **Japan** (choice of two) | | |
| A Pacific Understanding | Japan +25 opinion; -3% war support | Japan's protest of the land law [CAL 78]; what Japan wants from the coast (data/patrons.toml) |
| Watch on the Pacific | Japan -15 opinion; naval experience 10, +3% war support | Miyazaki's recruitment of a former yeoman at San Pedro [CAL 118]; the text keeps the case off the Japanese community, as the dossier asks |
| A Pacific Navy | Needs Convene the Regional Conference; every member of our league +10 opinion; naval experience 15 | the coast-wide unions and the fleet (CAL section 8) |

## 3. Spirits

Starting spirits (data/ideas/start_CAL.toml): The Fleet at San Pedro is now removed by Keep the Battle Line and Lay
Up the Old Battleships; Aftermath of the General Strike by Recognise the Longshoremen and The Industrial Association
(and still Ports and Yards); The Promised Land by Close the State Lines and Camps for the Migrants (and still Open
the State Lines). A fourth, **A Minority Governor** (-10% PP gain), is new: the dossier's proposal (CAL section 10),
from Merriam's 48.87% [CAL 5]. The four paths' end focuses remove it.

New spirits in data/ideas/CAL.toml (values in section 2): The California Republic, The First Democrat since 1894,
Law and Order, The Commonwealth, Fortress California, Exclusion (a cost: removed only by repealing the land laws or
ending the repatriation trains), The National State, The Union Hiring Halls, The Open Shop, The Border Patrol, The
Migrant Camps, Equal before the Law, Production for Use, Bank of America, State Pension Warrants, The Battle Line at
Sea and The Reserve Fleet.

## 4. Events

All six of California's 0.9 historical events move from the shared library into the tree, and data/history/CAL.toml
is removed, as Georgia's and Ohio's were. In data/events/CAL.toml (namespace dsa_cal):

1. **The Border Patrol** (3 February 1936) [CAL 117]: as in 0.9. Its argument for the opponents does not cite the
   1941 ruling, whose court no longer sits.
2. **The Yeoman and the Language Student** (March 1936) [CAL 118]: as in 0.9.
3. **Lettuce Strike at Salinas** (4 September 1936) [CAL 115]: as in 0.9; backing the citizen deputies is not on
   offer once they have been disbanded.
4. **The Golden Gate Bridge Opens** (27 May 1937) [CAL 63][CAL 27]: as in 0.9, with a stability bonus if The Bay
   Bridges was taken.
5. **Free Tom Mooney** (1939) [CAL 76][CAL 10]: as in 0.9.
6. **The State of Jefferson** (27 November 1941) [CAL 88]: as in 0.9.
7. **The Admiral's Choice** (24 June 1936) [CAL 36][CAL 38]: Reeves's term ends. Commission the officers in
   California's service (-75 PP, naval experience 20) or let each go to his home state (+25 PP; Reeves, born in
   Illinois, retires). The dossier's "remnant federal authority" option is left out, as its verification asks.
8. **Ham and Eggs** (8 November 1938) [CAL 29]: thirty dollars every Thursday on the ballot; not if Thirty Dollars
   Every Thursday was taken. Back it (State Pension Warrants, -50 PP) or fight it (Townsend +5, -2% stability).
9. to 11. Offer: **Talk with Phoenix** (to Arizona, with replies). Arizona's player decides.
12. to 14. Offer: **A Colorado Treaty** (to whoever holds Mexicali, with replies). Mexico's player decides.

## 5. Characters

Through tools/characters.py, in data/characters/CAL.toml, which keeps every person of the 0.9 pass.

- **Country leaders:** Frank F. Merriam (democratic, start) [CAL 3]; Culbert L. Olson (democratic, by Olson Takes
  Sacramento; an advisor until then) [CAL 10]; Earl Warren (democratic, by A Warren Republican; an advisor until
  then) [CAL 14]; Hiram W. Johnson (non-aligned, arrives with The Senator Comes Home) [CAL 12]; Hermann Schwinn
  (fascist) [CAL 96][CAL 97]; William Schneiderman (communist, arrives with The Secretary Returns) [CAL 17].
- **New advisors:** Raymond L. Haight (arrives with Haight's Commonwealth) [CAL 11] and Angelo Rossi, mayor of San
  Francisco [CAL 23].
- **New military figures:** Admiral William H. Standley (navy chief and admiral, arrives with The Admiral from Ukiah)
  [CAL 39]; Ernest O. Lawrence (theorist, arrives with The Radiation Laboratory) [CAL 54].
- **Changed:** George S. Patton Jr. now arrives with The Eleventh Cavalry instead of at the start: he is G-2 in Hawaii
  on game day [CAL 48][CAL 125].
- Upton Sinclair, Harry Bridges and Dr Francis Townsend stay movement leaders (data/movements.toml), hired as advisors
  while their movements are strong.

## 6. Budget

Factories gained across the tree: 9 from the kept shared economy (Reopen the Mills, Industrial Expansion, Ports and
Yards, the State Arsenal and Arsenal of the State), none from California's own branches, against the tier 1 budget of
6 to 8: the same exception as New York's and Ohio's. California's own industrial rewards are resources (oil,
tungsten), one refinery in place of the hidden State Refineries, and reopened installations. Research bonuses: 6 in its
own branches (carriers, tactical bomber, naval bomber, close air support, rocketry, nuclear), at the budget. Free war
goals or claims: none; Parker Dam and the Colorado are pressed through the Disputes decisions.

## 7. Layout

Columns as California sees them, left to right, with every pair on a row at least two columns apart: Sacramento 0 to
14, Bloody Thursday 17 to 19, Route 66 23 to 25, Who Is a Californian? 28 to 32, Water and Power 35 to 40, the kept
economy moved right by 24 (42 to 54) with Production for Use (56 to 60), Black Gold of the Coast (62 to 66) and the
Studios (69), the kept military moved right by 38 (74 to 84) with the Sunshine Division (86 to 90), the Pacific Fleet
(93 to 97) and Wings over the Coast (100 to 104), the kept foreign policy moved right by 60 (109 to 122) with the
Pacific (124 to 130), and the agendas moved right by 68 (133 to 151).

## 8. Changes elsewhere

- **data/installations.toml:** four California sites added (Mare Island Navy Yard, the Presidio of San Francisco and
  Benicia Arsenal in the Bay Area, March Field in the Colorado Desert); installations.md lists Mare Island as built.
- **tools/foreign.py:** every foreign dispute now has a `dsa_fx_<id>_treaty` effect, as the Chamizal had, so that A
  Colorado Treaty can close the Colorado as Texas's tree closes the Chamizal.
- **data/history/CAL.toml:** removed (its six events are in the tree).
- **data/ideas/start_CAL.toml:** new ways out, and the fourth spirit.

## 9. Decided

Decided by the building session on 22 December 2026, open to the user's review:

1. **Merriam, Warren and Olson share the democratic path**, with the 1938 election as its final choice; Olson's win
   is the historical choice and the AI's default.
2. **Sinclair stays a movement leader**, not a country leader. EPIC is the economic choice (Production for Use) and a
   strand of Olson's government, as it really was in 1938 [CAL 8][CAL 10]; the dossier leaves his placement open.
3. **Schwinn leads the fascist path**, as the dossier's best available fascist; the path is written as the growers'
   and the police's auxiliaries taking the state they opened.
4. **No fleet upkeep decisions.** The fleet's future is a forced choice and two spirits; the installations are the
   decisions. Ships are not sold or scuttled by script.
5. **North American Aviation is left out**, since its move west followed a Roosevelt-era law (CAL section 3).

## 10. Open questions

- **A ship-by-ship fleet list** for 1 January 1936 is still missing (CAL section 4); the base game's fleet stands.
- **The Truckee** with Nevada has no offer from this tree; Nevada's own content may want one.
- **Removal of Japanese Californians** modelled on 1942 (CAL section 10) is not built: the entrenching focus covers
  the land laws and repatriation only. A wartime panic event would need its own review.
- **Patton and Arnold.** Patton arrives by focus; Arnold, who left March Field for Washington around the new year
  [CAL 47][CAL 127], is not used.
- **Housing covenants** are not in the dossier, so no housing content is written (CAL section 9).
