# The Washington state focus tree

Status: **first version built (0.10), untested in game.** A state tree on the roadmap's "After 1.0" list, built in
data/focus/WSH.toml, with spirits in data/ideas/WSH.toml, events in data/events/WSH.toml and characters in
data/characters/WSH.toml. This is the State of Washington (WSH); the federal capital is FED, with its own tree
([FED_tree.md](FED_tree.md)). Sources: the Washington dossier [docs/research/us/WSH.md](../research/us/WSH.md), cited
below as [WSH n] for its numbered sources and "WSH section n" for its sections. Rules: [standards.md](../standards.md),
[lore.md](../lore.md), [blocs.md](blocs.md), [movements.md](movements.md), [installations.md](installations.md).

Washington is tier 2, leader of the Columbia Federation (the Pacific Union as its alternative), with the `expand`
agenda and the trait `federal_installation` (data/blocs.toml). It starts democratic under Governor Clarence D.
Martin (democratic 68, non-aligned 12, fascist 8, communist 12) with three state spirits: A Majority at War with
Itself, The Yard at Bremerton and Timber on Strike (data/ideas/start_WSH.toml), and the tree adds a fourth, The Hole
at Grand Coulee. Its elections fall on 3 November 1936 and 1940 (data/politics.toml); its coup faction is the Silver
Legion. Its disputes are the Columbia (a prize, with Oregon), the State of Lincoln (its claim on Idaho's panhandle,
stake 1112) and Clark County (Oregon's claim on the Lower Columbia) (data/disputes.toml); its foreign quarrels are
the Trail Smelter and the Fraser Sockeye with Canada (data/foreign.toml). Seattle can strike (data/strikes.toml);
Production for Use stands at 45, its strongest anywhere, with Howard Costigan as the movement's leader
(data/movements.toml); Japan courts the state as a patron channel (data/patrons.toml). Its installation is the Puget
Sound Navy Yard (data/installations.toml). The map splits it into Puget Sound (386, the capital), the Columbia Basin
(1129), the Inland Empire (1130) and the Lower Columbia (1114).

**The idea of the tree.** The Democrats took Olympia from 132 Republican seats to 11 in six years, and then could
agree on nothing (WSH section 5) [WSH 7][WSH 8]. A miller from Cheney governs from the right of a party whose left
wants the state to take over idle farms and factories and produce for use [WSH 8][WSH 14]. Seattle's waterfront was
shut for three months in 1934 and the timber camps for three in 1935 [WSH 23][WSH 24]. The state broke ground at Grand
Coulee with its own money and has no federal government to finish the dam [WSH 52]. And it holds what few states
hold: a navy yard that builds cruisers, three regular army posts, Boeing, and the largest untapped power site on the
continent (WSH section 3). The tree asks who speaks for the Democratic landslide, who speaks for labour, what the
Columbia is worth and who pays for it, and whether the Sound's yard and Seattle's bombers make the state the power of
the Northwest.

## 1. What Washington keeps and what it replaces

| Shared area | For Washington | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by The Landslide: four Washington paths | The dossier names real people for every ideology and a governing party at war with itself (WSH sections 2 and 5) |
| Economy (20) | **Kept**, with Harness the Columbia beside it | The Great Collapse answer is shared; the dam, the pumpers and ditchers and public power are Washington's own (WSH section 5) |
| Military (17) | **Kept**, less the three air focuses, with The Fleet in the Sound and The Three Posts beside it | Bremerton, the regulars at three posts, Felts Field and Boeing give Washington its own claims on all three services (WSH section 4) |
| Foreign policy (13) | **Kept**, less Old Claims, with Across the Water beside it | Lincoln replaces the generic claim; bloc and Washington-the-capital mechanics stay identical |
| Agendas (15) | **Kept** | Driven by tools/agendas.py; the `expand` agenda opens Our Rightful Borders |

Kept from the shared tree: the recovery chain, money and the state bank, the factories, ports and research, the Guard,
Seize the Federal Installations (the trait; Puget Sound), the navy branch (coastal), the regional conference that
creates the Columbia Federation, its joint command and common market, Look to Another League (the Pacific Union),
Answer Washington and the agendas. Hidden: A State Air Service (with Pursuit and Attack Squadrons; replaced by Felts
Field and Boeing) and Old Claims (replaced by The State of Lincoln).

Size: 75 new focuses and about 42 shared ones visible to Washington, about 117 in all, within the standards' 80 to
120. Four exclusive political paths, the pumpers against the ditchers, the low dam against the high dam, public power
against the private utility, the three-way waterfront choice, the timber choice, the stockade, the land law and the
Columbia keep one game to about half.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. Movement strengths are the variables `dsa_mv_<id>`
(movements.md). The AI's default path follows the history as the lore bends it: Martin renominated in September 1936
and re-elected in November, the pumpers and a low dam the state can afford, the hiring halls kept, the woodworkers
recognised, the yard paid and the Federation convened by consent with a Columbia compact offered to Oregon.

### 2.1 The Landslide (politics, 26)

The root replaces The Union Is Gone. Four mutually exclusive paths follow, each of six or more focuses, ending in a
change of government (or, for Martin, its confirmation) and a spirit. Every path's turning point removes **A Majority
at War with Itself**: the quarrel is settled.

| Focus | Effect | Source |
| --- | --- | --- |
| **The Landslide** (root, 5) | 50 PP, +5% stability | 41 to 1 Republican in 1929, 41 to 5 Democratic in 1935 [WSH 7] |

**The Evergreen State (democratic): Martin, Bone and the right of the party.** The AI's default.

| Focus | Effect | Source |
| --- | --- | --- |
| The Miller from Cheney | +10% democratic, movement boost | Martin, wheat miller and mayor of Cheney, governing from the right of his party [WSH 3][WSH 4][WSH 8] |
| The Revenue Act | Spirit The Revenue Act (+5% stability, -5% PP gain, -3% consumer goods) | the 1935 act that built the tax system on sales and business taxes after the income tax failed [WSH 8] |
| The Blanket Primary | 50 PP; the September primary (event 7) is likelier to go to Martin | Martin 166,313, Stevenson 129,388, Case 86,752 [WSH 6] |
| Hold the Right of the Party | Removes A Majority at War; -50 PP, +5% stability | the governor governing from the right of his own party [WSH 8] |
| The Evergreen State | Not before the November 1936 election, unless Martin was renominated; democratic government with elections; Martin leads; spirit The Evergreen State (+10% stability, +5% PP gain) | his re-election with 69.4 percent [WSH 6] |
| Bone's Public Power | 50 PP; Production for Use +5 | Bone, the public utility district law's author [WSH 11] |
| The Cincinnatus Men | +3% stability; The Far Right -3 | the New Order of Cincinnatus that gave Langlie his start, not fascist [WSH 21][WSH 29] |

**Beck's Commonwealth (non-aligned): the Teamsters and City Hall.** Business unionism as a government: stability for
recognition, enforced by stopping the deliveries (WSH section 10, branch 2).

| Focus | Effect | Source |
| --- | --- | --- |
| The Teamsters' Peace | +10% non-aligned, movement boost | Beck's offer to employers of stability in exchange for recognition [WSH 26] |
| The Deliveries Stop | 50 PP; Industrial Unions -5, Business Federation +5 | Beck enforced his will by cutting off deliveries [WSH 26] |
| Dore's City Hall | +3% stability, 25 PP | Mayor Dore, back from 1 June 1936, kept the police off the picket lines and sided with Beck [WSH 27] |
| Beck against Bridges | Communist Left -5; -3% stability | the 1934 strike that strengthened the longshoremen at the Teamsters' expense [WSH 23][WSH 26] |
| The Commonwealth of Washington | Needs non-aligned above 35 percent or in government; non-aligned government, no elections; Beck arrives and leads, Martin goes home to Cheney; removes A Majority at War; spirit The Teamsters' Commonwealth (+5% stability, +5% factory output, democratic drift -0.02) | the dossier's non-aligned country name and Beck's regime (WSH section 10) [WSH 14][WSH 26]; invented |
| The Northwest Territory | Oregon, Idaho, Montana and Canada +10 opinion | Beck's Teamster territory: the whole Northwest and British Columbia [WSH 26] |

**The Christian Commonwealth (fascist): the Silver Legion, written critically.** No fascist figure of real standing
existed; the path starts from 0.29 percent of the vote and is hard to reach (WSH section 2) [WSH 6]. Its costs fall on
its targets: Jews, Japanese Americans, Filipino workers and the unions.

| Focus | Effect | Source |
| --- | --- | --- |
| The Lodge at Redmond | +5% fascist, movement boost, -3% stability | the Legion's Spokane office of about 200 and its Redmond lodge, 1936 [WSH 18] |
| The Christian Party Ticket | 25 PP; The Far Right +5 | Malcolm Moore's 1,947 votes and Pelley's ballot line [WSH 6][WSH 69] |
| The Growers' Posse | +10% fascist, -5% stability; Civil Rights -5 | the 250 Yakima farmers who beat the pickers and built the stockade in 1933 [WSH 59] |
| Zachary's Field Marshals | Not before 1937; +10% fascist, -5% stability | Roy Zachary, Pelley's national field marshal, a Seattle man [WSH 18][WSH 19] |
| The Christian Commonwealth | Needs fascism above 30 percent or in government; fascist government, no elections; Zachary arrives and leads, Martin leaves the state; removes A Majority at War; spirit The Christian Commonwealth (+10% war support, -10% stability) | the dossier's fascist country name (WSH section 10) [WSH 6][WSH 19]; invented |
| Guns, Not Ballots | Army experience 10, 2,000 manpower; spirit The Flight from the Sound (monthly population -5%, research speed -5%), which no focus removes | Zachary's 1938 Spokane speech, that Jews and communism would be removed with guns and not ballots [WSH 18]; the cost falls on its targets |

**The Cooperative Commonwealth (communist): the popular front takes the Democratic left.** A communist Washington is
a takeover of the Federation, not a party seizure (WSH section 2). Not before 1938.

| Focus | Effect | Source |
| --- | --- | --- |
| The Unemployed Citizens League | +5% communist, movement boost | the League of August 1931, its exchanges and its march on Olympia [WSH 22] |
| Production for Use | +5% communist; Production for Use +10 | the Commonwealth Builders' programme, on Sinclair's model [WSH 8][WSH 14] |
| The Convention Opens Its Doors | Not before the April 1936 convention; +5% communist; Communist Left +5 | the Federation's April 1936 convention admits Communists [WSH 14] |
| Costigan on the Air | +10% communist | Costigan, radio commentator and the Federation's secretary, a secret party member from 1936 [WSH 15][WSH 16] |
| The Cooperative Commonwealth | Not before 1938; needs communism above 30 percent or in government; communist government, no elections; Morris Raport arrives and leads, Martin leaves the state; removes A Majority at War | the dossier's country name (WSH section 10); Raport, District 12's organiser [WSH 16]; invented |
| The Soviet of Washington | Shared Workers' Commonwealth spirit; -5% stability | the 1919 general strike [WSH 65]; the phrase is the one the state's opponents used (its attribution is unverified, WSH section 5, and the game text does not repeat it) |

### 2.2 Harness the Columbia (the dam, 9)

The dossier's first branch and its one proposed mechanic, written as focuses (WSH section 10). The dam carries its
real cost: the flooding of Colville and Spokane land and the fishery at Kettle Falls (event 9).

| Focus | Effect | Source |
| --- | --- | --- |
| Harness the Columbia (root) | 25 PP | the Columbia Basin Commission and the state's 377,000 dollars, 1933 [WSH 52] |
| **Pumpers or ditchers** (choice of two) | | |
| The Pumpers | 25 PP; opens the dam | Wenatchee and the Big Bend, for a dam at Grand Coulee [WSH 52] |
| The Ditchers | Removes The Hole at Grand Coulee; infrastructure +1 in the Columbia Basin and the Inland Empire; one building slot in the Basin; Business Federation +3 | Spokane and Washington Water Power, for a gravity canal [WSH 52] |
| **The dam** (choice of two) | | |
| The Low Dam | Removes The Hole at Grand Coulee; one civilian factory in the Columbia Basin; Kettle Falls (event 9) | the low dam begun in July 1933 [WSH 52] |
| The High Dam | 15 weeks; -100 PP; removes The Hole at Grand Coulee; timed spirit The High Dam Works (consumer goods +5%, construction speed +5%, two years); Kettle Falls (event 9) | the high dam, approved in 1935, first concrete 6 December 1935 [WSH 52][WSH 53] |
| First Power at Coulee | Needs the High Dam; not before 1940; one civilian factory and aluminium +12 in the Columbia Basin | first generator January 1941; the aluminium industry that came with Columbia power (WSH section 3, unverified) [WSH 52] |
| **Public or private** (choice of two) | | |
| The Public Utility Districts | -25 PP; Production for Use +5; +3% stability | Bone's district law and the municipal systems [WSH 11][WSH 22] |
| A Deal with Washington Water Power | 50 PP; Business Federation +5 | the private utility and its Kettle Falls claim of 1921 [WSH 52] |
| City Light on the Skagit | Needs the Public Utility Districts; one building slot in Puget Sound | J. D. Ross's Skagit dams for Seattle City Light [WSH 22] |

### 2.3 Who Speaks for Labor (labour, 7)

Beck, Bridges, the Federation and the employers (WSH section 10, branch 2). No option rewards violence against
strikers: the employers' options pay in output and take their cost in stability and the communist drift.

| Focus | Effect | Source |
| --- | --- | --- |
| Who Speaks for Labor (root) | 25 PP | the waterfront of 1934 and the camps of 1935 [WSH 23][WSH 24] |
| **The waterfront** (choice of three) | | |
| Keep the Hiring Halls | -25 PP; Industrial Unions +5; +3% stability | the union-run hiring halls won in 1934 [WSH 23] |
| Beck's Bargain | 50 PP; spirit Beck's Peace (+5% factory output, Industrial Unions drift lower: -3) | Beck's business unionism [WSH 26] |
| Open the Port | Spirit The Open Port (+10% dockyard output, -5% stability, communist drift +0.02) | Mayor Smith's attempt to open the piers by force, 20 June 1934 [WSH 23] |
| **The timber camps** (choice of two; each removes Timber on Strike) | | |
| Recognise the Woodworkers | -50 PP; Industrial Unions +5; +3% stability | the demands of 1935 and the woodworkers' union of 1937 [WSH 24] |
| The Guard at Tacoma | 25 PP; spirit The Camps Under Guard (+5% factory output, -5% stability, communist drift +0.02) | the Guard sent to Tacoma on 23 June 1935, bayonets on 12 July [WSH 24][WSH 25] |
| Free the Centralia Men | -25 PP; Industrial Unions +3, Veterans' Legions -3; +2% stability; the 1939 event does not fire | the Centralia prisoners, three freed by Martin in 1933, the last in 1939 [WSH 63] |

### 2.4 East of the Mountains (flavour, 7)

The Cascades divide the state (WSH section 5). Sensitive history (WSH section 9) is written as costs, never rewards.

| Focus | Effect | Source |
| --- | --- | --- |
| East of the Mountains (root) | 25 PP | the wet, unionised west and the dry, conservative east [WSH 8] |
| Spokane's Hinterland | Infrastructure +1 in the Inland Empire; +2% stability | Spokane, which looked to Idaho and Montana [WSH 38] |
| **The stockade at Yakima** (choice of two) | | |
| Tear Down the Stockade | -50 PP; Civil Rights +5, The Far Right -3; -2% stability | the stockade on the courthouse grounds, 1933 to 1943 [WSH 59] |
| Leave the Stockade Standing | 25 PP; Civil Rights -5, The Far Right +3; spirit The Stockade (-3% stability, -3% recruitable population), which no focus removes | the same; written as a cost |
| **The alien land law** (choice of two) | | |
| Repeal the Land Law | -50 PP, -2% stability; Civil Rights +5; Japan +15 opinion | the 1889 clause, the 1921 and 1923 acts and State v. Hirabayashi [WSH 60]; the Citizens League and the Courier [WSH 61][WSH 70] |
| Enforce the Land Law | 25 PP; Civil Rights -5; Japan -15 opinion; spirit The Land Law (monthly population -3%, -3% stability), which no focus removes | the same; no net benefit for enforcement (WSH section 10) |
| The Hooverville on the Flats | After Spokane's Hinterland; -25 PP; +3% stability | Seattle's waterfront shanty town from 1931 [WSH 22] |

### 2.5 The Fleet in the Sound (navy, 6)

Beside the kept navy branch, off The State Navy.

| Focus | Effect | Source |
| --- | --- | --- |
| Pay the Yard | Reopens the Puget Sound Navy Yard (installations.md); removes The Yard at Bremerton | Bremerton's three dry docks and its payroll [WSH 43][WSH 44] |
| The Hulls on the Ways | Navy experience 15; destroyer research bonus | Cushing and Perkins completing, Patterson and Jarvis on the ways [WSH 44] |
| Dry Dock Four | Not before 1937; one dockyard in Puget Sound | the fourth dock funded in late 1936 [WSH 43] |
| Reopen the Todd Yards | Not before 1938; one dockyard in Puget Sound | Todd's Tacoma yard, idle for new construction since 1924, reopened in 1939 [WSH 51] |
| The Triangle of Fire | Anti-air +2 in Puget Sound; navy experience 10 | Forts Worden, Casey and Flagler, whose guns were taken in 1917 and 1918 [WSH 41] |
| Sand Point | Air base +1 in Puget Sound; naval air research bonus | Naval Air Station Seattle at Sand Point [WSH 42]; Craven, who ordered the first carrier [WSH 75] |

### 2.6 The Three Posts and the Bombers (army and air, 10)

Beside the kept Guard branch; replaces the shared air service.

| Focus | Effect | Source |
| --- | --- | --- |
| The Three Posts | Army experience 10 | the regulars at Fort Lewis, Vancouver Barracks and Fort George Wright [WSH 37][WSH 38][WSH 39] |
| Fort Lewis | -50 PP; 2,000 manpower, army experience 10 | headquarters and special troops of the 3rd Division and most of its artillery brigade [WSH 37] |
| Vancouver Barracks | 1,000 manpower; Oregon +10 opinion | the 7th Infantry opposite Portland, one battalion in Alaska [WSH 39][WSH 40] |
| Fort George Wright | 1,000 manpower; Montana +10 opinion | the 4th Infantry at Spokane, battalions in Montana and North Dakota [WSH 38] |
| Wainwright of Walla Walla | After Fort Lewis; army experience 10, +3% war support | Wainwright, born at Fort Walla Walla [WSH 55] |
| Felts Field | Air experience 25; air base +2 in the Inland Empire | the 116th Observation Squadron at Spokane [WSH 32] |
| The Bomber That Crashed | Strategic bomber research bonus | the Model 299 crash of 30 October 1935 and the order lost (WSH section 10, event 8) [WSH 48][WSH 49] |
| Plant Two | Not before 1937; one military factory in Puget Sound | Boeing Plant 2, begun in 1936 [WSH 48] |
| Pacific Car at Renton | After Plant Two; armour research bonus | Pacific Car and Foundry, car steel at Renton, later builder of Shermans [WSH 50] |
| Kenworth Trucks | After Vancouver Barracks; 150 trucks | Kenworth of Seattle, trucks since 1923 [WSH 50] |

### 2.7 Across the Water (foreign, 10)

Beside the kept foreign branch.

| Focus | Effect | Source |
| --- | --- | --- |
| The Shared Division | Needs the Federation convened and led by Washington; every member +10 army experience and +10 opinion | the 41st Division, shared with Oregon, Idaho, Montana and Wyoming [WSH 31] |
| Envoys to Salem | Oregon +15 opinion | Oregon the natural partner [WSH 31][WSH 40] |
| **The Columbia** (choice of two) | | |
| A Columbia River Compact | Offer to Oregon: if accepted, the Columbia dispute is settled as by compact (three years), and both gain +25 opinion; Oregon's player decides | `columbia` in data/disputes.toml; invented |
| Hold the Columbia | +5% war support; Oregon -15 opinion | Grand Coulee and the river's power kept for Washington [WSH 52]; Vancouver Barracks [WSH 39] |
| The State of Lincoln | Not before 1937; +3% war support; Idaho -15 opinion; the dispute is pressed by decision | Spokane's hinterland and the Lincoln proposals [WSH 38][WSH 73]; `lincoln` in data/disputes.toml |
| Alaska's Lifeline | Alaska +15 opinion; 25 PP | Seattle carried nearly all Alaska's shipping [WSH 23] |
| A Sockeye Convention | Offer to Canada: if accepted, the Fraser Sockeye is settled as by treaty (three years) and both gain +15 opinion | `fraser_sockeye` in data/foreign.toml; invented |
| The Consul at Seattle | Japan +10 opinion; 25 PP | the Japanese consulate and Seattle's Japanese community [WSH 61] |
| Alki | Needs Recognise Washington; Washington's legitimacy +3; 50 PP | the state motto, "by and by" [WSH 57] |
| Our Own Way | Needs Reject Washington; +5% war support, 50 PP | the 1919 general strike, public power and the landslide (WSH section 7) [WSH 65][WSH 11][WSH 7] |

## 3. Spirits

New spirits in data/ideas/WSH.toml: The Revenue Act, The Evergreen State, The Teamsters' Commonwealth, The Christian
Commonwealth, The Flight from the Sound (a lasting cost of the fascist path), The High Dam Works (timed, two years),
Beck's Peace, The Open Port, The Camps Under Guard, The Stockade and The Land Law (lasting costs).

Changes to the starting spirits (data/ideas/start_WSH.toml): **A Majority at War with Itself** is removed by the four
paths' turning points instead of the shared politics focuses Washington no longer sees; **Timber on Strike** is also
removed by the two timber choices; **The Yard at Bremerton** is also removed by Pay the Yard. A fourth spirit, **The
Hole at Grand Coulee** (consumer goods +3%, construction speed -5%), is the dossier's proposal 3 (WSH section 10)
[WSH 52], removed by the Ditchers, the Low Dam or the High Dam.

## 4. Events

Fifteen events in data/events/WSH.toml (namespace `dsa_wsh`): eight dated from game start, one fired by a focus, and
two cross-nation offers with their replies.

1. **The Federation Opens Its Doors** (April 1936). Moved from the history library [WSH 14].
2. **The Post-Intelligencer Goes Dark** (August 1936). Moved from the history library [WSH 28].
3. **Boeing Breaks Ground** (November 1936). Moved from the history library [WSH 48].
4. **The Woodworkers Break Away** (July 1937). Moved from the history library [WSH 24].
5. **The Silver Shirts in Spokane** (18 July 1938). Moved from the history library [WSH 18].
6. **The Last Man from Centralia** (1939, unless Free the Centralia Men is done). Moved from the history library
   [WSH 63].
7. **The Blanket Primary** (8 September 1936, democratic with Martin leading). Martin carries the primary over
   Stevenson and Case (+3% stability; flag that opens The Evergreen State early), or Stevenson takes the nomination
   (+5% non-aligned, -25 PP) [WSH 6]. The Blanket Primary focus weights the AI towards the first.
8. **A New Commander at Vancouver Barracks** (October 1936). George Marshall, promoted brigadier general, is offered
   the post [WSH 40][WSH 68]. Only if Illinois has let him go or Illinois does not exist (Illinois's event sets
   `dsa_ill_marshall_released`). Take him (Marshall arrives as a general, -25 PP) or decline (+25 PP).
9. **Kettle Falls** (from the Low Dam or the High Dam). The reservoir will flood about 21,100 acres of the Colville
   and Spokane reservations, Inchelium and the fishery at Kettle Falls [WSH 52]. Negotiate and compensate (-75 PP,
   Civil Rights +3) or take the land (spirit Kettle Falls, -3% stability and -3% recruitable population, which no
   focus removes; no reward). Under the portrayal rules the dam's benefit is the same either way.
10. Offer: **Washington Proposes a Columbia River Compact** (to Oregon). Accepting settles the Columbia as by
    compact (`dsa_dsp_columbia_settle`, three years) with +25 opinion both ways; the replies are 11 (signed) and 12
    (refused).
13. Offer: **Washington Proposes a Sockeye Convention** (to Canada). Accepting settles the Fraser Sockeye as by
    treaty (`dsa_fx_fraser_sockeye_settle`, three years) with +15 opinion both ways; the replies are 14 and 15.

The history library file (data/history/WSH.toml) is gone: its six events moved here with their numbers. With the
primary and Marshall's arrival Washington has eight dated events, above the standards' six; the exception is written
down here, because the two new ones are the dossier's own proposals (WSH section 10, events 1 and 7) and the six moved
ones would otherwise be lost. The dossier's other proposals (the Congressman's Fall, Zachary's rally as a path event,
the bomber offer) are folded into focuses or left for later.

## 5. Characters

Through tools/characters.py, in data/characters/WSH.toml. Every person is real and cited. Existing entries are
unchanged; one entry is appended.

- **Country leaders:** Clarence D. Martin (democratic, start) [WSH 4]; Dave Beck (non-aligned, The Commonwealth of
  Washington) [WSH 26]; Roy Zachary (fascist, The Christian Commonwealth) [WSH 18][WSH 19]; Morris Raport
  (communist, The Cooperative Commonwealth) [WSH 16].
- **New arrival:** George C. Marshall (general, by event 8) [WSH 40][WSH 68].
- **Unchanged:** Bone, Meyers, Schwellenbach, Dore, Waldron, Sakamoto and Langlie (advisors), Thompson (army chief),
  Craven (navy chief), Egtvedt (theorist), Wainwright (general). Howard Costigan stays a movement leader
  (data/movements.toml), so the tree names him in text and does not make him a character.

## 6. Budget

Tier 2. Factories gained across the tree: 7 from the kept shared economy (Reopen the Mills 2, Industrial Expansion 1,
A State Arsenal 2, Arsenal of the State 2), Plant Two 1, and on the dam either the Low Dam 1 or the High Dam's First
Power 1 (not before 1940, with the aluminium): 9 on either dam route and 8 for the ditchers, inside the tier 2 budget of
7 to 9. Washington's niche is the navy, so it also gains two dockyards (Dry Dock Four and the Todd yards) beside the
shared ports focus. Research bonuses: 4 of the tree's own (destroyers, naval air, strategic bombers, armour), with the
kept shared military's bonuses bringing it to the tier 2 budget of 6. Free war goals or claims: none; Lincoln is
pressed through the shared dispute decisions. Diplomatic tools: the Federation, envoys, two offers and Alaska, the
medium that tier 2 asks.

## 7. Layout

Columns as Washington sees them, left to right: The Landslide 0 to 15, Harness the Columbia 17 to 23, Who Speaks for
Labor 25 to 29, East of the Mountains 32 to 36, the kept economy moved right by 22 (40 to 52), the kept military
moved right by 18 (54 to 64; the navy at 64) with The Fleet in the Sound beside the navy (66 to 68) and The Three
Posts and the Bombers (71 to 79), the kept foreign policy moved right by 34 (83 to 96, with The Shared Division under
the conference at 84,3 and Alki and Our Own Way under the two answers to Washington) with Across the Water (98 to
106), and the agendas moved right by 43 (108 to 126). Neighbours on a row stand at least two columns apart.
The Three Posts, Felts Field, Harness the Columbia, Who Speaks for Labor and East of the Mountains are roots of their
own; The Fleet in the Sound hangs from The State Navy and Across the Water from A Sovereign State.

## 8. Where Washington meets the other trees

- **Oregon** (on the shared tree). A Columbia River Compact
  sends Oregon an offer it answers through events 10 to 12. Oregon's tree, if it settles the Columbia itself, should
  check `dsa_dsp_columbia_settled`. Clark County (Oregon's claim) is left to the shared dispute decisions.
- **Idaho** sees only The State of Lincoln's opinion cost and the dispute decisions.
- **Canada** answers the sockeye offer as a foreign nation through events 13 to 15.
- **Illinois.** Marshall is defined twice, once in each file; Washington's arrives only after Illinois releases its
  own (`dsa_ill_marshall_released`), so both are never in service at once. A shared character is later work.
- **Federal installations.** Pay the Yard reopens the Puget Sound Navy Yard through `dsa_fi_open_puget_sound_navy_yard`;
  Fort Lewis is not in data/installations.toml and is written as a focus. Adding it is later work.
- **Strikes.** Seattle's strike stays the shared mechanic (data/strikes.toml); the labour choices move the movement
  strengths that decide whether it comes.
- **Japan** as patron: The Consul at Seattle and the land law move Japan's opinion; the patron mechanic itself is
  unchanged.

## 9. Decided

Decided by the building session on 22 December 2026 and open to the user's review:

1. **No Grand Coulee construction mechanic.** The dossier's one proposed mechanic is written as a chain of focuses
   with dates that follow the real stages (WSH section 10).
2. **The destroyers stay.** The dossier asks whether the four destroyers were federally funded (WSH verification);
   The Hulls on the Ways treats them as hulls the state may finish, giving experience and research rather than ships.
3. **"The Soviet of Washington"** names the communist path's last focus, because the brief and the state's reputation
   call for it, but the game text never attributes the phrase to anyone (WSH section 5, unverified).
4. **No Meyers or Stevenson path.** Meyers and Stevenson are real alternatives on the left and the populist middle,
   but Meyers is an advisor in the existing file and Stevenson has no character entry; the primary event carries
   Stevenson.

## 10. Open questions and later work

- Fort Lewis, Vancouver Barracks and the Sand Point station as federal installations.
- Langlie as a later democratic leader (he is an advisor in the existing file); Schwellenbach likewise.
- The Congressman's Fall (Zioncheck, August 1936) and the removal event the dossier proposes if war with Japan
  comes (WSH section 10), with Sakamoto and the Citizens League as the voices against.
- A Spokane secession crisis if the east is neglected (WSH section 10, branch 5).
- Portraits for everyone but Martin: the people pass.
