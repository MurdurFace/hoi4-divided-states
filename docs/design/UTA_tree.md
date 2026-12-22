# The Utah focus tree

Status: **first version built (0.10), untested in game.** A state tree on the roadmap's "After 1.0" list, built in
data/focus/UTA.toml, with spirits in data/ideas/UTA.toml, events in data/events/UTA.toml and characters in
data/characters/UTA.toml. Sources: the Utah dossier [docs/research/us/UTA.md](../research/us/UTA.md), cited below as
[UTA n] for its numbered sources and "UTA section n" for its sections. Rules: [standards.md](../standards.md),
[lore.md](../lore.md), [blocs.md](blocs.md), [movements.md](movements.md).

Utah is tier 4, leader of the Deseret Compact (the Rocky Mountain Union as its alternative), with the `expand` agenda
and the trait `mining` (data/blocs.toml). It starts democratic under Governor Henry H. Blood (democratic 78,
non-aligned 12, fascist 5, communist 5) with three state spirits: Pay As You Go, The Bishop's Storehouse and Owned
from New York (data/ideas/start_UTA.toml). Its elections fall on 3 November 1936 and 1940 (data/politics.toml); its
one dispute is Deseret's Old Lines against Nevada (`deseret` in data/disputes.toml, stake 1109, eastern Nevada). The
map splits the state into Salt Lake and Utah Valley (380, the capital), Ogden and the North (1123), Carbon County and
the Uinta (1124) and Central and Southern Utah (1125).

**The idea of the tree.** No other state has so clear a second government inside its borders. In 1936 the voters are
Democrats and send Blood back with 51 percent, while the First Presidency tells them not to (UTA section 5) [UTA 13]
[UTA 57]. The state is a third out of work and has no federal relief at all; the Church's storehouses are the only
large relief system left standing (UTA lore note, consequence 4) [UTA 4]. The richest thing in the state, the
Bingham pit, belongs to New York [UTA 25][UTA 26], and the coalfield at Price and Helper was fought over with tear gas
in 1933 and is still unsettled [UTA 68][UTA 69]. The tree asks who governs Utah, the Capitol or the Church
Administration Building, who feeds it, and whether the old lines of Deseret [UTA 37] are a memory or a programme.

## 1. What Utah keeps and what it replaces

| Shared area | For Utah | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by Capitol and Temple: four Utah paths | The dossier names a church government, a secular one and the coalfield radicals (UTA sections 2, 5 and 10) |
| Economy (20) | **Kept**, with Bread for Zion before it and the Treasure House beside it | The Great Collapse answer is shared; the welfare plan, Bingham, Ironton, Browning and the junction at Ogden are Utah's own |
| Military (17) | **Kept**, less the three air focuses, with the Legion beside it | The artillery Guard, Fort Douglas and Russell Maughan give Utah its own army and air claims (UTA section 4) |
| Foreign policy (13) | **Kept**, less Old Claims, with the Old Borders beside it | Deseret's lines replace the generic claim; bloc and Washington mechanics stay identical |
| Agendas (15) | **Kept** | Driven by tools/agendas.py; Utah's `expand` agenda opens Our Rightful Borders |

Kept from the shared tree: the recovery chain, scrip or gold and the state bank, the factories and research, A Mining
Boom (the trait), the Guard, the regional conference that creates the Deseret Compact, its joint command and common
market, Look to Another League (the Rocky Mountain Union), Answer Washington, and the agendas. Hidden: A State Air
Service (with Pursuit and Attack Squadrons; replaced by Maughan's air arm) and Old Claims (replaced by Claim
Deseret). The navy, ports, oil, farm relief, steel and the machine stay hidden by their own trait conditions.

Size: 79 new focuses and about 37 shared ones visible to Utah, about 116 in all, within the standards' 80 to 120. Four
exclusive political paths, the three-way relief choice, the three-way coalfield choice, the choice over Kennecott,
the choice over the reservation sales, the choice over the river and the choice over Deseret's lines keep one game to
about half.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. Movement strengths are the variables `dsa_mv_<id>`
(movements.md). The AI's default path follows the history as the lore bends it: Blood's middle road and his
re-election in November 1936, the Church Security Plan beside a balanced budget, the United Mine Workers recognised
in Carbon County, a settlement with Kennecott, Browning home to Ogden, the Compact convened by consent, and an upper
basin compact on the Colorado.

### 2.1 Capitol and Temple (politics, 26)

The root replaces The Union Is Gone. Four mutually exclusive paths follow, each of six or more focuses, ending in a
change of government (or, for Blood, its confirmation) and a spirit.

| Focus | Effect | Source |
| --- | --- | --- |
| **Deseret or Utah** (root, 5) | 50 PP, +5% stability | the balance between the Capitol and the Church Administration Building (UTA section 10, branch 2 and unique mechanic) |

**The Middle Road (democratic): Blood, Dern and Maw.** The AI's default. Blood, himself a churchman and former mission
president, keeps the two governments apart [UTA 1].

| Focus | Effect | Source |
| --- | --- | --- |
| The Governor's Ledger | +10% democratic, movement boost | Blood's pay-as-you-go budgets [UTA 1] |
| The Road Commissioner | Infrastructure +1 in Salt Lake and in Ogden; 25 PP | Blood chaired the State Road Commission from 1925 [UTA 1] |
| Saint and Gentile Alike | +3% stability, 25 PP | Dern, a non-Mormon, twice elected governor [UTA 9]; Bracken Lee elected at Price with no church [UTA 55] |
| Dern's Counsel | Dern arrives as an advisor; +5% democratic | Dern at home in Salt Lake City, the lore's consequence 2 [UTA 9] |
| The November Ballot | Not before the 1936 election; democratic government with elections; Blood leads; spirit The Middle Road (+5% stability, +5% PP gain) | his re-election with 50.95 percent [UTA 2] |
| Maw's Liberals | 50 PP; Production for Use +5; +3% stability | Maw, Senate President and leader of the liberal wing, public power and labour [UTA 16] |
| The Mayor of Price | Bracken Lee arrives as Blood's successor-in-waiting; +3% war support | Lee, mayor of Price from 1935, a Republican with no church, later governor [UTA 55] |

**The Commonwealth of Deseret (non-aligned): Grant and Clark.** Church leaders hold office openly. The path carries
its costs: the non-Mormon mining districts and railway towns lose heart and workers leave, and neighbours with
memories of 1857 distrust it (UTA section 10, branch 2) [UTA 38].

| Focus | Effect | Source |
| --- | --- | --- |
| The First Presidency Speaks | +10% non-aligned, movement boost | Grant, Clark and McKay against the national Democratic programme [UTA 13][UTA 14][UTA 54] |
| The Ward Teachers | 50 PP; the Deseret News editorial (event 8) is likelier to carry the members | the gap between what the leaders advised and how members voted [UTA 13][UTA 57] |
| The Shadow Legislature | +10% non-aligned, -3% stability | the shadow Deseret legislature that met after each territorial session, 1862 to 1870 [UTA 37] |
| The Welfare Is the State | Townsend Clubs -5; +5% stability | the Security Plan as the only large relief system (UTA lore note, consequence 4) [UTA 4][UTA 78] |
| The Commonwealth of Deseret | Needs non-aligned above 35 percent or in government; non-aligned government, no elections; Grant arrives and leads, Blood goes home to Kaysville; spirit The Commonwealth of Deseret (+10% stability, +10% recruitable population, -10% factory output); Nevada, Idaho, Wyoming and Colorado -10 opinion | the dossier's non-aligned country name, State of Deseret (UTA section 10) [UTA 13][UTA 37]; invented |
| The First Counselor | 75 PP; Mexico +10 opinion | Clark, Under Secretary of State and ambassador to Mexico, the working head of government (UTA section 2) [UTA 14] |

**The Emergency Council (fascist): the Guard, the operators and the Price deputies, written critically.** No
fascist movement or leader of weight was found, and the dossier says not to invent one (UTA section 2). The path is
an emergency government of the mining companies and the deputies who armed against the 1933 strikers, leading to the
dossier's invented Utah Emergency Council. The game generates its leader. Its cost falls on the immigrant camps.

| Focus | Effect | Source |
| --- | --- | --- |
| The Silver Legion in Salt Lake | +5% fascist, movement boost, -3% stability | the Silver Legion's beating of a suspected communist in front of police, no one charged [UTA 70] |
| The Price Deputies | 50 PP; The Far Right +5, Industrial Unions -5 | Mayor Rolla West and Sheriff Bliss armed deputies against the strikers [UTA 68][UTA 69] |
| The Operators' Committee | +10% fascist, -5% stability | the anti-labour mine operators of Carbon County [UTA 40] |
| The Emergency Council | Not before 1937; needs fascism above 30 percent or in government; fascist government, no elections; Blood leaves the state; spirit The Emergency Government (+10% war support, -10% stability) | the dossier's invented party and country name (UTA section 2 and 10) |
| The Guard in the Coalfield | Army experience 15, 2,000 manpower, -5% stability; spirit The Camps Empty (monthly population -5%, local resources -5%), which no focus removes | the Guard against the coal strikers of 1903 and 1933 [UTA 40][UTA 68]; the cost falls on the Italian, Greek, South Slav, Japanese and Mexican miners [UTA 42][UTA 43] |
| The Intermountain State | +5% war support; Nevada -15 opinion | the dossier's fascist country name (UTA section 10); invented |

**The Helper Soviet (communist): the coal camps and the Salt Lake unemployed.** Tiny at the polls, real on the
streets and in the mines between 1931 and 1933 (UTA section 2). Hard to reach: the takeover is not before 1938.

| Focus | Effect | Source |
| --- | --- | --- |
| The Unemployed Councils | +5% communist, movement boost | the spring 1931 marches of more than a thousand to the Capitol [UTA 4] |
| The Crowd at the Sheriff's Sale | +5% communist; Communist Left +5 | the tax-sale riot of 23 February 1933 [UTA 4] |
| Helper's Own Parade | +5% communist; Industrial Unions +5 | Mayor Frank Porter of Helper gave the radical union its own Fourth of July parade [UTA 68] |
| The National Miners Union | Not before 1937; +10% communist, -5% stability | Crouch and Guynn's union, which won over the Helper miners in 1933 [UTA 49][UTA 68] |
| The Utah Workers' Commonwealth | Not before 1938; needs communism above 30 percent or in government; communist government, no elections; Lawrence Mower arrives and leads, Blood leaves the state | the dossier's country name (UTA section 10); Mower, chairman of the 1933 strike committee [UTA 69]; invented |
| The Councils Take Bingham | Shared Workers' Commonwealth spirit; removes Owned from New York; New York -25 opinion | Bingham owned from New York [UTA 25][UTA 26]; invented |

### 2.2 Bread for Zion (relief, 7)

The dossier's first branch: three exclusive roads out of the slump (UTA section 10, branch 1). Each removes **Pay As
You Go**. Open on every path.

| Focus | Effect | Source |
| --- | --- | --- |
| Bread for Zion (root) | 25 PP | 35.8 percent unemployed in 1933 and a third of the state on relief [UTA 4] |
| **The road out** (choice of three) | | |
| Hold the Line | Spirit Hold the Line (+5% stability, +5% PP gain, -5% construction speed) | Blood's balanced books [UTA 1] |
| The Ogden Plan | -50 PP; spirit The Ogden Plan (+10% construction speed, +5% factory output, -5% stability); Production for Use +5 | Eccles's five-point programme of 1933 [UTA 87][UTA 15]; Maw [UTA 16]; Utah Construction's public works [UTA 23] |
| The Security Plan | Spirit The Security Plan, replacing The Bishop's Storehouse (+10% stability, +5% recruitable population, non-aligned drift +0.04, -5% PP gain); +5% non-aligned | the Church Security Plan of April 1936 [UTA 77][UTA 78][UTA 13] |
| Lee's Storehouses | Needs the Security Plan; +3% stability, Townsend Clubs -3 | Harold B. Lee's storehouse in the Pioneer Stake, 1932 [UTA 77] |
| Utah Construction's Dams | Needs the Ogden Plan; infrastructure +1 and one building slot in Salt Lake | the Wattis firm that led Six Companies [UTA 23] |
| First Security Holds | Needs Hold the Line or the Ogden Plan; 50 PP, +3% stability | the Eccles banks that kept open through the runs of 1931 [UTA 87][UTA 24] |

### 2.3 Price and Helper (the coalfield, 6)

Carbon County's quarrel of 1933, still open because the federal labour law that settled it in real history never
came (UTA section 5). No option rewards violence against strikers: the operators' option pays in output and takes its
cost in stability and the communist drift, and it leads to the March on Price.

| Focus | Effect | Source |
| --- | --- | --- |
| Price and Helper (root) | 25 PP | the county seat against the immigrant miners' town [UTA 68] |
| **The coalfield** (choice of three) | | |
| Recognise the Mine Workers | -25 PP; Industrial Unions +5; spirit The Union Contract (+3% stability, +5% local resources) | union recognition in 1933 after thirty years of failure [UTA 4] |
| Back the Operators | 50 PP; spirit The Guard at Price (+10% local resources, -5% stability, communist drift +0.01); the March on Price (event 9) follows | the Guard and the deputies at Price on 11 September 1933 [UTA 68][UTA 69]; the 1903 strike broken by the Guard [UTA 40] |
| Let Helper Have the Field | -25 PP; +5% communist; Industrial Unions +10 | the National Miners Union's hold on Helper [UTA 49][UTA 68] |
| Castle Gate Remembered | -50 PP; +3% stability; Industrial Unions +3 | the Castle Gate explosion of 8 March 1924, 171 dead [UTA 43] |
| The Coal Trains | Needs one of the three; infrastructure +1 in Carbon County | the Denver and Rio Grande Western's coal belt [UTA 99][UTA 41] |

### 2.4 Saint and Gentile (flavour, 8)

The state's own story, open on every path. Sensitive history (UTA section 9) is written as costs, never rewards.

| Focus | Effect | Source |
| --- | --- | --- |
| Saint and Gentile (root) | 25 PP | the non-Mormon mining districts, railway towns and Salt Lake business (UTA section 5) |
| The Tribune and the News | +3% stability | Fitzpatrick's Tribune, the voice of the non-Mormon business community, which worked to ease relations [UTA 79] |
| **The reservation sales** (choice of two) | | |
| Stop the Sales | -50 PP; Civil Rights +5; +2% stability | allotted Ute land still being sold, with no Indian Reorganization Act in this timeline [UTA 46]; the land restored in 1945 and 1948 |
| Let the Sales Go On | 25 PP; Civil Rights -5; spirit The Lost Allotments (-3% stability, -3% recruitable population), which no focus removes | the same; written as a cost |
| The Residence Rule | Needs Stop the Sales; -25 PP; Civil Rights +5; 500 manpower | the 1897 rule that kept reservation residents from voting, repealed only in 1957 [UTA 83] |
| The Short Creek Question | The Felony Law (event 10) | the 1935 cohabitation felony and the Short Creek prosecutions [UTA 81] |
| Open the Pools | -25 PP; Civil Rights +5; -1% stability | Black patrons kept from the Lagoon and Lorin Farr pools and sent to the balconies [UTA 82] |
| The Salt Flats | Motorised equipment research bonus | Ab Jenkins and the Mormon Meteor at Bonneville [UTA 58] |

### 2.5 The Treasure House (industry, 12)

Beside the kept economy, off Reopen the Mills, A State Arsenal and State University Research.

| Focus | Effect | Source |
| --- | --- | --- |
| **Bingham** (choice of two) | | |
| Settle with Kennecott | 50 PP; tungsten +8 in Salt Lake; New York +10 opinion | the Bingham pit and Kennecott's ownership [UTA 25][UTA 26] |
| Take Bingham for Utah | -50 PP, -3% stability; tungsten +16 in Salt Lake; removes Owned from New York; New York -25 opinion | the same; the base game's tungsten stands in for Utah's copper (UTA section 3) |
| Jackling's Method | Industry research bonus | Jackling made low-grade open-pit copper pay [UTA 59] |
| Iron County Ore | Steel +4 in Central and Southern Utah | Iron County ore for Ironton (UTA section 3, unverified) [UTA 28] |
| The Ironton Furnace | Steel +4 in Salt Lake | Columbia Steel's blast furnace south of Provo, 1924 [UTA 28] |
| The Utah Lake Works | Not before 1939; one civilian factory and steel +6 in Salt Lake | the Geneva works on Utah Lake, sited inland near ore, coal and limestone [UTA 27] |
| Crossroads of the West | Infrastructure +1 in Ogden and in Salt Lake | the Union Pacific and Southern Pacific junction at Ogden [UTA 29] |
| Trustees for the Rio Grande | Event 11: Utah control or a deal with Colorado | Wilson McCarthy, co-trustee of the bankrupt D&RGW [UTA 50][UTA 51] |
| Guns from Ogden | Val Browning arrives as a theorist; infantry weapons research bonus | Browning home from Liège in 1935 with the Hi-Power [UTA 73][UTA 21] |
| The Browning Works | One military factory in Ogden | a state arms works instead of licensing abroad (UTA section 10, branch 3) |
| Wake the Arsenal | 150 artillery and 1,000 infantry equipment | the Ogden depot full of surplus shells, which the Chamber of Commerce lobbied to revive in 1935 [UTA 74][UTA 75] |
| Farnsworth Comes Home | Not before 1937; Farnsworth arrives as an advisor; electronics research bonus | Philo Farnsworth of Beaver, in Philadelphia in 1936 [UTA 22] |

### 2.6 The Legion (military, 10)

Beside the kept Guard branch; replaces the shared air service. No navy: Utah is landlocked.

| Focus | Effect | Source |
| --- | --- | --- |
| The Artillery State | Army experience 10; artillery research bonus | the Utah Guard was an artillery force: the 145th and 222nd Field Artillery and the 65th Brigade [UTA 6][UTA 7][UTA 72] |
| Camp W. G. Williams | Army experience 15 | the training ground at the Jordan Narrows, permanent from 1928 [UTA 34] |
| The 38th at Fort Douglas | -50 PP; 1,500 manpower, army experience 10 | the 38th Infantry on the bench above Salt Lake City, 1922 to 1940 [UTA 8] |
| The Native Sons | Army experience 10, +3% war support | Wells and Hines, the most senior Utah-born soldiers, home under the lore's rule [UTA 19][UTA 20] |
| The Nauvoo Legion | Needs the Commonwealth of Deseret; 3,000 manpower, army experience 10; Nevada and Idaho -10 opinion | the territorial militia of the Utah War; its text names Mountain Meadows [UTA 38] |
| The Intermountain Army | Not before 1939; 4,000 manpower, army experience 20 | the 1941 call-up of more than 4,000 [UTA 5] |
| Maughan's Air Arm | Air experience 25; air base +2 in Salt Lake | Russell Maughan, the clear choice for air chief [UTA 18] |
| Dawn to Dusk | Air research bonus (fighters) | the first dawn-to-dusk crossing, 1924 [UTA 18] |
| The Salt Flats Range | Air experience 15, air doctrine research bonus | the Wendover range on the salt flats [UTA 32] |
| The Ogden Air Depot | Not before 1939; air base +2 in Ogden | the Air Corps' 1935 choice of the hill by the Ogden Arsenal [UTA 31][UTA 74] |

### 2.7 The Old Borders (foreign, 10)

Beside the kept foreign branch.

| Focus | Effect | Source |
| --- | --- | --- |
| Envoys to the Mountain States | Idaho, Nevada and Wyoming +10 opinion | First Security's banks and Utah-Idaho Sugar across the four states [UTA 24][UTA 53] |
| The Bank of the Compact | Needs the Compact convened and led by Utah; every member +10 opinion; 50 PP | First Security in Utah, Idaho, Wyoming and Nevada [UTA 24] |
| **The Colorado** (choice of two) | | |
| The River Is Ours | +3% war support; California and Arizona -10 opinion | Dern's fight against federal control of the river [UTA 9][UTA 52] |
| An Upper Basin Compact | Colorado, Wyoming and New Mexico +15 opinion; 25 PP | the 1922 compact's upper basin [UTA 52] |
| **Deseret's lines** (choice of two) | | |
| Claim Deseret | Not before 1937; +5% war support, army experience 5; Nevada -15 opinion; the dispute is pressed by decision | the State of Deseret of 1849 [UTA 37]; `deseret` in data/disputes.toml |
| Deseret Is a Memory | Offer to Nevada: if accepted, the dispute is settled as by compact (three years) and Nevada gains +25 opinion; Nevada's player decides | invented |
| Friends Across the Sea | Elbert Thomas arrives as an advisor; United Kingdom, Japan, Sweden, Norway and Denmark +10 opinion | the missions in Britain, Scandinavia and Japan; Thomas led the Japan mission [UTA 10][UTA 1][UTA 54] |
| Clark's Mexico | Mexico +15 opinion | Clark, ambassador to Mexico 1930 to 1933 [UTA 14] |
| Statehood Was Hard Won | Needs Recognise Washington; Washington's legitimacy +3; 50 PP | statehood withheld until 1896 [UTA 3][UTA 39] |
| The Canyons Held Once | Needs Reject Washington; +5% war support, army experience 10 | the Utah War, when the Legion held the canyons against a federal army [UTA 38] |

## 3. Spirits

New spirits in data/ideas/UTA.toml: The Middle Road, The Commonwealth of Deseret, The Emergency Government, The Camps
Empty (a lasting cost of the Emergency Council), Hold the Line, The Ogden Plan, The Security Plan, The Union Contract,
The Guard at Price, The Lost Allotments (a lasting cost of Let the Sales Go On), and one timed spirit, The March on
Price (event 9, -5% stability and communist drift +0.02, a year).

Changes to the starting spirits (data/ideas/start_UTA.toml): **Pay As You Go** is also removed by the three relief
roads; **The Bishop's Storehouse** is replaced by The Security Plan; **Owned from New York** is also removed by Take
Bingham for Utah and The Councils Take Bingham. The dossier's fourth spirit, One in Three Without Work, is not added:
The Great Collapse already does that work.

## 4. Events

Eight dated events in data/events/UTA.toml (namespace `dsa_uta`) and four fired by focuses, with one cross-nation
offer and its replies. The other player always decides.

1. **The Church Security Plan** (6 April 1936). Moved from the history library [UTA 77][UTA 78].
2. **Kennecott Closes the Books** (1936). Moved from the history library [UTA 26].
3. **Vice and Graft in Salt Lake City** (February 1938). Moved from the history library [UTA 91].
4. **Shells at Sunset** (1938). Moved from the history library [UTA 74]. Its arsenal option is the tree's tenth
   factory, and costs less after Wake the Arsenal.
5. **Colleges and Houses** (1939). Moved from the history library [UTA 1].
6. **A March on the Capitol** (1939). Moved from the history library [UTA 82].
7. **Governor Dern Is Dead** (27 August 1936). Dern dies of influenza, as he really did [UTA 9]; if he has arrived,
   he leaves the government. A state funeral (+2% stability, -25 PP) or a quiet one (+25 PP).
8. **An Editorial in the Deseret News** (late October 1936, unless Utah is already non-aligned or communist). The
   First Presidency tells members how to vote. The members follow (+8% non-aligned, -3% stability among the
   Gentiles) or vote as they please, as they really did (+5% democratic) [UTA 13][UTA 57]. The Ward Teachers weights
   the AI towards the first.
9. **The March on Price** (after Back the Operators). Four hundred miners and their wives march on the courthouse to
   free their leaders. The riot squad and the tear gas, as on 11 September 1933 (timed spirit The March on Price), or
   release the leaders on bail (-50 PP, Industrial Unions +5) [UTA 68][UTA 69]. Never a source of reward.
10. **The Felony Law** (from The Short Creek Question). Prosecute the Short Creek families under the 1935 statute
    (+3% stability, 25 PP, Civil Rights -3) or leave the families alone (-25 PP; under a Deseret government the
    church leadership's displeasure, -3% stability) [UTA 81][UTA 66].
11. **Trustees for the Rio Grande** (from the Treasure House). Utah buys control of the bankrupt line (-75 PP,
    infrastructure +1 in Carbon County) or makes a deal with Denver (Colorado +15 opinion, 25 PP) [UTA 50][UTA 51].
12. Offer: **Utah Renounces Deseret's Lines** (to Nevada, with replies 13 and 14).

The history library file (data/history/UTA.toml) is gone: its six events moved here with their numbers. With Dern's
death and the editorial Utah has eight dated events, above the standards' six; the exception is written down here,
because the two new ones are the dossier's own proposals (UTA section 10, events 2 and 4) and the six moved ones
would otherwise be lost.

## 5. Characters

Through tools/characters.py, in data/characters/UTA.toml. Every person is real and cited. Existing entries are
unchanged; new entries are appended.

- **Country leaders:** Henry H. Blood (democratic, start) [UTA 1]; Heber J. Grant (non-aligned, The Commonwealth of
  Deseret) [UTA 13]; Lawrence Mower (communist, The Utah Workers' Commonwealth) [UTA 69]; J. Bracken Lee
  (democratic, by The Mayor of Price) [UTA 55]. No fascist leader: the game generates one (UTA section 2).
- **New arrivals:** George H. Dern (advisor, by Dern's Counsel; dies in August 1936) [UTA 9]; Val A. Browning
  (theorist) [UTA 73]; Philo T. Farnsworth (advisor, technocrat) [UTA 22]; Elbert D. Thomas (advisor) [UTA 10].
- **Unchanged:** Eccles, Clark, McKay, Harold B. Lee, McCarthy, Maw and Fitzpatrick (advisors), Williams (army chief),
  Maughan (air chief), Hines (high command), Wells (general).

## 6. Budget

Tier 4. Factories gained across the tree: 7 from the kept shared economy (Reopen the Mills 2, Industrial Expansion 1,
A State Arsenal 2, Arsenal of the State 2), the Utah Lake Works 1 (not before 1939) and the Browning Works 1: 9, with
the arsenal option of Shells at Sunset a possible tenth, inside the tier 4 budget of 8 to 10. Research bonuses: 7
(infantry weapons, electronics, motorised, industry, artillery, fighters, air doctrine), the tier 4 budget. Free war
goals or claims: none; Deseret's lines are pressed through the shared dispute decisions. Diplomatic tools are
plentiful (the Compact, envoys, two offers and the river), as tier 4 asks.

## 7. Layout

Columns as Utah sees them, left to right: Capitol and Temple 0 to 15, Bread for Zion 17 to 21, Price and Helper 24 to
28, Saint and Gentile 30 to 38, the kept economy moved right by 23 (41 to 53, with A Mining Boom at 53) with the
Treasure House beside it (55 to 63), the kept military moved right by 30 (66 to 76; the hidden navy holds 76) with the
Legion (78 to 86), the kept foreign policy moved right by 40 (89 to 102; The Bank of the Compact sits under the
conference at 90) with the Old Borders (104 to 110), and the agendas moved right by 48 (113 to 131).

## 8. Where Utah meets the other trees

- **Nevada** (the shared tree). Deseret Is a Memory sends Nevada an offer it answers through events 12 to 14; Nevada's
  player decides. If Nevada later gets its own tree, it should check `dsa_dsp_deseret_settled` rather than settle the
  dispute twice.
- **Idaho, Wyoming and Colorado** see only opinion changes and the Compact's shared bloc events.
- **Federal installations.** data/installations.toml lists none in Utah: the Ogden Arsenal and Fort Douglas are
  written as focuses (Wake the Arsenal, The 38th at Fort Douglas). Adding them as installations, with the trait
  `federal_installation`, is later work for the installations file (section 10).
- **Machine politics.** None: Utah has no boss behind the governor in the dossier.

## 9. Decided

Decided by the building session on 22 December 2026 and open to the user's review:

1. **No Capitol and Temple bar.** The dossier proposes a balance-of-power mechanic (UTA section 10); the four paths,
   the editorial event and the relief choice carry the same contest without a new interface.
2. **Dern dies on schedule.** The lore keeps real deaths from illness; Dern's Counsel is worth taking only in 1936.
3. **No Peery path.** Harman Peery's open-town populism is a real alternative non-aligned leader, but his dates are
   unverified (UTA section 2); he is left for the people pass.
4. **No fascist leader.** As the dossier advises; William G. Williams is not used.

## 10. Open questions and later work

- The Ogden Arsenal and Fort Douglas as federal installations in data/installations.toml.
- Peery as a non-aligned leader once his dates are confirmed; a Republican leader (Dillman) has no dates either.
- The dossier's other flavour events: Shirts on State Street, the Woman at Dry Valley, Mormon Meteor, Allen Canyon
  as an event, and Strangers at Delta (conditional on a Pacific neighbour's expulsions).
- Portraits for everyone but Blood: the people pass.
