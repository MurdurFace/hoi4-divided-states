# The Montana focus tree

Status: **first version built (0.10), untested in game.** Built after Minnesota's ([MIN_tree.md](MIN_tree.md)), in
data/focus/MTA.toml, with spirits in data/ideas/MTA.toml, events in data/events/MTA.toml and characters in
data/characters/MTA.toml. Sources: the Montana dossier [docs/research/us/MTA.md](../research/us/MTA.md), cited below as
[MTA n] for its numbered sources and "MTA section n" for its sections. Rules: [standards.md](../standards.md),
[lore.md](../lore.md), [blocs.md](blocs.md), [movements.md](movements.md).

Montana is tier 4, with the `join_bloc` agenda, the Columbia Federation as its home bloc and the Cooperative
Commonwealth as its alternative, and the traits `mining` and `farm_unrest` (data/blocs.toml). It starts democratic under
Governor W. Elmer Holt (democratic 70, non-aligned 15, communist 10, fascist 5) with no factories at all and two state
spirits, The Copper Collar and Twenty Years of Drought (data/ideas/start_MTA.toml); this tree adds a third. Industrial
Unions stand at 30 and Farmer-Labor at 22 (data/movements.toml). Its elections fall on 3 November 1936 and 1940
(data/politics.toml); Butte is a general strike city (data/strikes.toml); Absaroka claims part of its south-east
(data/secessions.toml). The map splits the state into Butte and the Copper Country (388, the capital), the Timber West
(1204), Great Falls and the Hi-Line (1205) and Billings and the South-East (1206).

**The idea of the tree.** One company towers over Montana as over no other state: Anaconda mines at Butte, smelts at
Anaconda, refines at Great Falls, owns most of the daily papers and, with Montana Power, the dams (MTA section 3)
[MTA 36][MTA 37][MTA 39]. Its money is made in Chile and its head office is in New York [MTA 36]. The state's depression
began in 1917, and the federal money that really poured into Montana, Fort Peck above all, never comes (MTA sections 3
and 10) [MTA 12][MTA 41]. On 1 January 1936 the governor has held office for seventeen days and never won a statewide
election [MTA 1][MTA 4]. The tree asks who governs a state that one company owns, what the state does about the
Company, and whether Montana can build its own dam, feed its own dry land and hold its own mountains.

## 1. What Montana keeps and what it replaces

| Shared area | For Montana | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by The Succession of Accidents: four Montana paths | A real figure for every ideology (Holt, Ayers, Wheeler, Ford, Thorkelson, Dunne) (MTA section 2) |
| Economy (20) | **Kept**, with The Company and Water and the Dry Land beside it | The recovery chain is shared; the Company and the dry land are Montana's own (MTA sections 3 and 5) |
| Military (17) | **Kept**, less the three air focuses, with the Mountain Army and Great Falls Field beside it | The 163rd Infantry, Fort Missoula and Fort Harrison (MTA section 4) |
| Foreign policy (13) | **Kept**, less Old Claims, with the Northern Route beside it | Bloc and Washington mechanics stay identical; Montana has no state dispute |
| Agendas (15) | **Kept** | The `join_bloc` agenda opens Look to Our Neighbours |

Kept from the shared tree: the recovery chain, scrip or gold and the state bank, Farm Relief and Mining Boom (the
traits), the factories and research, the Guard, Send Delegates and Look to Another League, Seek a Protector if Montana
counts as a small state, Answer Washington, and Look to Our Neighbours. Hidden: A State Air Service with Pursuit and
Attack Squadrons (replaced by Great Falls Field) and Old Claims. Coal and Steel, the ports, oil, the machine, the navy
and the federal installations stay hidden by their own conditions.

Size: 75 new focuses and about 36 shared ones, about 111 in all, within the standards' 80 to 120. Four exclusive
political paths, the choice of governor inside the democratic path, the three-way Company question, the choice over the
reservations and the answer to Absaroka keep one game to about half.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. Movement strengths are the variables `dsa_mv_<id>`. The
AI's default path follows the history: Ayers beats Holt in the July primary and governs from 1937, the state breaks
the copper collar slowly (Break the Collar is the AI's first choice only under Wheeler; otherwise it takes the
Company's Business), builds Fort Peck itself, signs a Montana Compact with the tribes and sends delegates to the
Columbia Federation.

### 2.1 The Succession of Accidents (politics, 27)

The root replaces The Union Is Gone. Every path's turning point needs the July 1936 primary to have been held (event 2)
and removes nothing else: The Copper Collar is the Company branch's business, not a party's.

| Focus | Effect | Source |
| --- | --- | --- |
| **The Succession of Accidents** (root, 5) | 50 PP, +3% stability | Walsh's death, Erickson's self-appointment, Cooney's death and Holt's inheritance [MTA 1][MTA 3][MTA 16][MTA 17] |

**The Progressive Walkout (democratic): Ayers or Wheeler.** The AI's default.

| Focus | Effect | Source |
| --- | --- | --- |
| The Progressive Walkout (5) | +10% democratic, movement boost | Wheeler, La Follette's 1924 running mate, among the 1932 walkout (MTA section 10) [MTA 13] |
| Wheeler's Democrats (5) | +5% democratic, 25 PP; Industrial Unions +5 | Wheeler's career against Anaconda; Murray, a rich friend of labour [MTA 13][MTA 14] |
| **The Governor** (choice of two) | | |
| The November Election | After the November 1936 election; Ayers governs, or Holt stays if he held on in the primary | Ayers's 50.94 percent over Hazelbaker [MTA 4][MTA 15] |
| Wheeler Comes Home | After the November 1936 election; Wheeler governs, Holt retires | Wheeler as "the obvious strong leader for a reformist, anti-Company, neutralist Montana" (MTA section 2) [MTA 13] |
| Balance the Books | Needs The November Election; spirit The Balanced Budget (+5% stability, +5% PP gain) | Ayers balanced the budget and enlarged the administration [MTA 15] |
| Murray's Friends of Labour | Needs Wheeler Comes Home; Industrial Unions +5, Farmer-Labor +5, +3% stability | Murray's labour sympathies [MTA 14]; the Council for Progressive Political Action [MTA 39] |
| Oro y Plata | Needs either; democratic government with elections; spirit The State of Montana (+10% stability, +5% PP gain) | the state motto [MTA 43] |

**The Treasure State (non-aligned): the Helena lawyers and the Company.** The conservative, stockgrower and Company
establishment under Sam Ford.

| Focus | Effect | Source |
| --- | --- | --- |
| The Helena Lawyers (5) | +10% non-aligned, movement boost | Ford and Wellington Rankin, Helena lawyers in 1936 [MTA 27][MTA 28] |
| The Stockgrowers | 50 PP; Business Federation +5 | the ranching establishment (MTA section 2) |
| The Company Papers | +5% stability, -5% democratic | Anaconda's daily newspapers [MTA 36] |
| Ford's Budget | 50 PP | Ford cut the bureaucracy and balanced the budget [MTA 28] |
| The Treasure State | After the July primary; non-aligned above 30 percent or in government; non-aligned government, no elections; Ford leads, Holt retires; spirit The Treasure State (+10% PP gain, +5% stability, democratic drift -0.02) | the non-aligned country name (MTA section 10); invented |
| A Council of Defense | Spirit The Council of Defense (+10% war support, -5% stability, -5% research speed); Industrial Unions -10, Farmer-Labor -5 | the 1917 to 1918 Council of Defense, a costly emergency option on this path only (MTA sections 9 and 10) [MTA 40][MTA 59] |

**The Vigilance State (fascist): Thorkelson, written critically.** No fascist party was found (MTA section 2). The path
draws on the vigilante tradition and the Company's guards, at a cost to its targets.

| Focus | Effect | Source |
| --- | --- | --- |
| The Doctor from Butte (5) | +5% fascist, movement boost | Thorkelson, a Butte physician [MTA 18] |
| 3-7-77 | The Far Right +5, -3% stability | the vigilantes' warning pinned to Frank Little [MTA 45][MTA 42] |
| The Doctor's Pamphlets | +10% fascist; The Far Right +5, Civil Rights -5 | Thorkelson's anti-Jewish material and the Viereck pamphlet [MTA 18]; scripted event 4 of MTA section 10 |
| The Company's Guards | Army experience 10, -5% stability; Industrial Unions -10 | the guards who shot seventeen pickets on the Anaconda Road in 1920 [MTA 7] |
| The Montana Vigilance State | After the July primary; fascism above 30 percent or in government; fascist government, no elections; Thorkelson leads, Holt leaves the state; spirit The Vigilance State (+10% war support, +10% PP gain, -10% stability) | the fascist country name (MTA section 10); invented |
| The Sedition Law Revived | Spirit The Sedition Law (-5% research speed, -5% monthly population), which no focus removes; Communist Left -10, The Far Right +5 | the 1918 Sedition Act, some 200 arrests and over 40 imprisoned [MTA 40][MTA 59]; no reward from sedition (MTA section 10) |

**The Commonwealth of Toil (communist): Plentywood and Butte.** Firmly alt-history: the party took 0.17 percent in 1936
[MTA 4]. The takeover is not available before 1938.

| Focus | Effect | Source |
| --- | --- | --- |
| The Producers News (5) | +5% communist, movement boost | Taylor's paper at Plentywood [MTA 20][MTA 57] |
| The United Farmers League | Communist Left +5, Farmer-Labor +3 | the party's farm organisation from 1929 [MTA 20] |
| The Butte Bulletin | +5% communist; Industrial Unions +5 | Dunne's strike sheet of 1917 [MTA 19] |
| Dunne Comes West | Not before 1937; +10% communist | Dunne, organiser of the Montana district from 1937 [MTA 19] |
| The Miners' Councils | 1,000 manpower, -3% stability | Mine Mill and the eleven unions of 1934 [MTA 12][MTA 39] |
| The Commonwealth of Toil | Not before 1938; communism above 30 percent or in government; communist government, no elections; Dunne leads, Holt leaves the state; shared spirit The Workers' Commonwealth | the communist country name (MTA section 10); invented |
| Sheridan County Everywhere | +5% stability; Farmer-Labor +5 | Taylor's county machine, the only place communists governed [MTA 20][MTA 21] |

### 2.2 The Company (economy, 10)

The Copper Collar is the state's central fact (MTA section 5). Each of the three choices removes it; the shared Mining
Boom no longer does.

| Focus | Effect | Source |
| --- | --- | --- |
| The Copper Collar (root) | 25 PP | MTA section 5 [MTA 36][MTA 39] |
| **The Company Question** (choice of three) | | |
| Break the Collar | Not on the fascist or non-aligned paths; -75 PP; spirit The Collar Broken (+10% PP gain, -5% factory output); Business Federation -10 | Wheeler, Murray and the 1934 strikers; mine tax, state power, a free press (MTA section 10, branch 1) [MTA 13][MTA 12] |
| The Company's Business | Not on the communist path; 50 PP; spirit The Company State (+10% factory output, +5% stability, -10% PP gain, communist drift +0.02); Kelley comes in as an advisor | Kelley's Anaconda, governed from New York [MTA 36][MTA 58] |
| Butte Runs Itself | Not on the fascist or non-aligned paths; -50 PP; spirit The Miners' Hill (+5% factory output, +5% stability, -5% PP gain); Industrial Unions +10 | the 1934 strike that ended twenty years of open shop (MTA section 10, branch 1) [MTA 12][MTA 39] |
| A Free Press | Needs Break the Collar or Butte Runs Itself; +5% democratic, +2% stability | the Company's papers [MTA 36]; Howard's later indictment [MTA 39] |
| The Mine Tax | Needs Break the Collar; 75 PP, -2% stability | Dixon's 1924 mine tax, which cost him re-election [MTA 36][MTA 39] |
| Montana Power | One building slot in Great Falls and the Hi-Line | Ryan's Montana Power Company and the Morony Dam [MTA 37][MTA 8] |
| The Smelters Relit | One civilian factory in the copper country | the plants at Butte, Anaconda, East Helena and Great Falls that shut (MTA sections 3 and 10) [MTA 12] |
| Stillwater Chromium | Needs Montana Power; chromium +10 in the south-east | the Stillwater complex and the Mouat mine [MTA 52] |
| The Northern Oil Fields | Needs The Smelters Relit; oil +2 on the Hi-Line | Kevin-Sunburst, Cut Bank and Cat Creek (MTA section 3, unverified); the dossier's suggested 1 or 2 |

### 2.3 Water and the Dry Land (economy, 12)

| Focus | Effect | Source |
| --- | --- | --- |
| Water and the Dry Land (root) | 25 PP | MTA section 3 [MTA 12] |
| The Grasshopper Campaign | +3% stability | the grasshoppers and Mormon crickets of 1930 [MTA 12] |
| Build Fort Peck Ourselves | 15 weeks, not before July 1936; -100 PP; a dam in Great Falls and the Hi-Line, infrastructure +1 there, +5% stability | the dam that employed 10,546 in July 1936, never begun here [MTA 41]; MTA section 10, branch 2 |
| The Stockmen's Winter | -50 PP, +3% stability; Farmer-Labor +3 | cattle and sheep in drought (MTA section 3) [MTA 12] |
| A Debt Moratorium | Spirit The Farm Moratorium (+5% stability, -5% construction speed) | the lore's moratorium and scrip (MTA section 10, branch 3) |
| Bigger Farms | Removes Twenty Years of Drought; 25 PP, -2% stability | 11,000 farms abandoned, bigger farms the answer [MTA 12][MTA 8] |
| The Farmers Union | Farmer-Labor +5, +2% stability | the Farmers Union [MTA 39] |
| Rural Power | Needs Fort Peck; one building slot in Great Falls and the Hi-Line and one in the south-east | Ford's Missouri River development for cheap farm power [MTA 28] |
| The Missouri Downstream | Needs Fort Peck; North and South Dakota +10 opinion | leverage over the Dakotas downstream (MTA section 10, branch 2) [MTA 41] |
| The Colonies on the Plains | +2% stability, 25 PP | the German-speaking Hutterite and Mennonite colonies [MTA 40] |
| The Milwaukee's Wires | Infrastructure +1 in the Timber West and the south-east | the Milwaukee Road's electrified Pacific Extension [MTA 38] |
| Hungry Horse | Not before 1939; needs Rural Power; a dam in the Timber West | the Hungry Horse Dam the base game leaves commented out [G1] |

### 2.4 Montana Remembers (flavour, 9)

| Focus | Effect | Source |
| --- | --- | --- |
| Montana Remembers (root) | 25 PP | MTA section 9 |
| Remember Frank Little | Not on the fascist path; Industrial Unions +5, Business Federation -5 | Little's lynching in 1917 and the Speculator dead [MTA 45][MTA 7] |
| The Sedition Prisoners | Not on the fascist path; -25 PP; +5% democratic, +2% stability | the 1918 convictions and Wheeler's refusal to prosecute [MTA 13][MTA 59] |
| The Lady from Missoula | Not before 1937; Jeannette Rankin comes home as an advisor; -3% war support | Rankin, the first woman in Congress, lobbying for peace until 1937 [MTA 26] |
| **The Reservations** (choice of two) | | |
| A Montana Compact | -50 PP; 1,000 manpower, +3% stability, Civil Rights +5 | Wheeler's Indian Affairs chairmanship; allotment ended by state law (MTA section 10, branch 5) [MTA 13][MTA 30] |
| Open the Reservations | 25 PP; spirit The Opened Reservations (-5% stability, -3% recruitable population), which no focus removes | MTA section 10, branch 5: no factories or manpower, only costs [MTA 12] |
| A Home for the Little Shell | Needs A Montana Compact; Civil Rights +5, +2% stability | the "landless" Little Shell Chippewa [MTA 47] |
| Repeal the Marriage Law | Not on the fascist path; Civil Rights +5, -2% stability | the 1909 law against marriage across the colour line [MTA 46] |
| The Hamilton Laboratory | Support research bonus | the Rocky Mountain Laboratory, spotted fever and later vaccines [MTA 50] |

### 2.5 The Mountain Army (military, 8)

| Focus | Effect | Source |
| --- | --- | --- |
| The 163rd Infantry | Needs The Guard Answers to the State; army experience 15 | the 163rd, headquartered at Helena [MTA 30][MTA 31] |
| Fort Missoula's Battalion | Needs Recruit the Regulars; 1,500 manpower, army experience 10 | the 1st Battalion, 4th Infantry [MTA 32][MTA 33] |
| Fort Harrison | Army experience 10 | the Guard's training ground at Helena [MTA 34] |
| The Poplar Company | 500 manpower; Civil Rights +3 | Company B, raised from the Fort Peck Reservation [MTA 30] |
| Ski Troops at Harrison | Mountaineer research bonus | the First Special Service Force precedent [MTA 49] |
| The Highway Patrol | +3% stability, 25 PP | the patrol of 1935 under the governor [MTA 42] |
| Land of the Shining Mountains | Needs Fort Harrison and Fort Missoula's Battalion; spirit Land of the Shining Mountains (+10% defence) | the state's nickname [MTA 40]; tier 4 defensive bonus |
| The Mountain Division | Not before 1939; 3,000 manpower, army experience 20 | the 163rd's induction in 1940 [MTA 31] |

### 2.6 Great Falls Field (air, 2)

| Focus | Effect | Source |
| --- | --- | --- |
| Great Falls Field | Needs The Guard Answers to the State; air experience 25; air base +2 in Great Falls | the municipal field, later East Base [MTA 8] |
| Zemke Stays | Zemke stays as air chief; air experience 10 | Zemke left for flight training in February 1936; "in the lore he never leaves" [MTA 51] |

### 2.7 The Northern Route (foreign, 7)

| Focus | Effect | Source |
| --- | --- | --- |
| The 41st Division | Washington, Oregon, Idaho and Wyoming +10 opinion | the division shared with them [MTA 31] |
| The Northern Pacific Runs West | Washington +15 opinion | the railways west to Spokane and Seattle; the 4th Infantry's Spokane headquarters [MTA 32][MTA 38] |
| The Hi-Line Runs East | Minnesota +15, North Dakota +10 opinion | the Great Northern to Minneapolis and the Nonpartisan League's plains [MTA 20][MTA 38] |
| Social Credit Across the Line | Canada +10 opinion | Alberta's Social Credit north of the Hi-Line (MTA section 8) |
| The Butte Irish | Ireland +15 opinion; +2% stability | Butte's Irish and Murray's nationalist politics [MTA 7][MTA 14] |
| **Absaroka** (choice of two) | | |
| Roads for the South-East | -50 PP; +3% stability; infrastructure +1 in the south-east | Absaroka grew from ranchers who believed their capitals ignored them [MTA 44] |
| Guard the Wyoming Line | +3% war support; Wyoming -10 opinion | the 1939 claim on four Montana counties [MTA 44][MTA 62] |

## 3. Spirits

New spirits in data/ideas/MTA.toml: The Balanced Budget, The State of Montana, The Treasure State, The Council of Defense, The
Vigilance State, The Sedition Law (a lasting cost), The Collar Broken, The Company State, The Miners' Hill, The Farm
Moratorium, The Opened Reservations (a lasting cost) and Land of the Shining Mountains.

Changes to the starting spirits (data/ideas/start_MTA.toml): **The Copper Collar** is removed by the three Company
choices, not by Mining Boom or Collectivise the Factories (which Montana no longer sees); **Twenty Years of Drought** by
Farm Relief, Bigger Farms or the rain of 1937 (event 4). New: **A Governor of Seventeen Days** (-10% PP gain), the
dossier's third starting spirit, removed when the July primary is held (event 2) or by the second focus of any
political path, whichever comes first [MTA 1][MTA 4].

## 4. Events

Four historical events in data/events/MTA.toml (namespace `dsa_mta`), dated from game start:

1. **The Ground Is Still at Helena** (30 April 1936) [MTA 35]. Moved from the history library.
2. **The July Primary** (21 July 1936): with Holt governing, Ayers takes the nomination (the history) or Holt forces
   a recount and keeps it (invented); The November Election then makes the nominee governor. Murray survives Monaghan,
   and A Governor of Seventeen Days ends [MTA 4][MTA 25].
3. **The Last Issue at Plentywood** (March 1937) [MTA 20]. Moved from the history library.
4. **Rain on the Dry Land** (June 1937): now also ends Twenty Years of Drought, as the dossier proposes [MTA 12]. Moved
   from the history library.

The history library (data/history/MTA.toml) keeps three episodes the tree does not write: Miners and Farmers Together
(1938), The State of Absaroka (1939) and Explosion at Bearcreek (1943). Its events 1, 2 and 3 are gone; their numbers
stay unused. Montana has seven dated events, one above the standards' six; the exception is written down here.

## 5. Characters

In data/characters/MTA.toml (existing entries kept; Ayers, Kelley, Jeannette Rankin and Zemke appended).

- **Country leaders:** W. Elmer Holt (democratic, start) [MTA 1]; Roy E. Ayers (democratic, The November Election)
  [MTA 15]; Burton K. Wheeler (democratic, Wheeler Comes Home; an advisor at the start, given a leader role by the
  focus) [MTA 13]; Sam C. Ford (non-aligned, by The Treasure State) [MTA 28]; Jacob Thorkelson (fascist, by The
  Montana Vigilance State) [MTA 18]; William F. Dunne (communist, by The Commonwealth of Toil) [MTA 19].
- **Political advisors:** Wheeler, Murray, Wellington Rankin, O'Connell, Monaghan, Romney, Hazelbaker; Cornelius F.
  Kelley (by The Company's Business) [MTA 36][MTA 58]; Jeannette Rankin (by The Lady from Missoula) [MTA 26]; Charles
  E. Taylor as the Communist Left's movement leader (data/movements.toml).
- **Chiefs:** John W. Mahan (army chief); Hubert Zemke (air chief, by Zemke Stays) [MTA 51].
- **Generals:** Everett M. Birely, Archie P. Poore and Carl E. Hammerness (three, the standards' minimum; the dossier
  found no more).

## 6. Budget

Factories gained: 7 from the kept shared economy (Reopen the Mills 2, Industrial Expansion 1, A State Arsenal 2, Arsenal
of the State 2) and The Smelters Relit 1: 8, inside the tier 4 budget of 8 to 10, from a start of none. Building slots:
Montana Power 1, Rural Power 2, and the two dams' own slot and construction bonuses. Research bonuses: engineering
(shared), mountaineers and support, three of the seven allowed; Montana's research is thin, as the dossier says.
Resources: chromium +10, oil +2. Free war goals or claims: none (Absaroka is answered with roads or the Guard).
Defensive bonuses: Land of the Shining Mountains and the kept border fortifications, high. Diplomatic tools: the kept
delegates, league and protector focuses and five opinion focuses, high.

## 7. Layout

Columns as Montana sees them: The Succession of Accidents 0 to 14, The Company 16 to 22, Water and the Dry Land 24 to
30, Montana Remembers 32 to 38, the kept economy moved right by 22 (40 to 52), the kept military moved right by 19 (55
to 65; the hidden air service and navy hold 59 and 65) with the Mountain Army (67 to 73) and Great Falls Field (75), the kept foreign policy moved right by 31 (80 to 93) with the Northern Route (95 to 103), and the agendas moved
right by 41 (106 to 124).

## 8. Where Montana meets the other trees

- **Minnesota** (built in this session) is the Cooperative Commonwealth's leader, Montana's alternative bloc. The Hi-Line
  Runs East adds opinion only; Minnesota's tree does not read Montana.
- **Washington** (no tree yet) leads the Columbia Federation, Montana's home bloc; The 41st Division and The Northern
  Pacific Runs West add opinion only.
- **Absaroka** (data/secessions.toml) is Wyoming's and South Dakota's movement with a grade C claim on the south-east;
  Montana's answer is opinion and infrastructure, and the history library's 1939 event stays as it was.
- **The shared bloc and patron mechanics** are unchanged: Britain's ladder already lists Montana (data/patrons.toml).

## 9. Decided

Decided by the building session on 22 December 2026 and open to the user's review:

1. **No Company favour bar.** The dossier's one mechanic becomes the three-way Company question and its follow-ups;
   the standards allow at most one mechanic and prefer the shared library.
2. **Ayers by flag, Wheeler by choice.** The July primary event decides whether Ayers or Holt is the nominee; The
   November Election then makes the nominee governor, and Wheeler Comes Home is the alternative. Wheeler is not on the 1936 ballot in the history, so his road is a
   choice, not the default.
3. **Fort Peck is a state project**, long and costly, with a real dam building; Hungry Horse follows in 1939.
4. **The Council of Defense and the sedition law stay on the non-aligned and fascist paths**, as costs, as the dossier
   proposes.
5. **Three events stay in the history library** (the Council of 1938, Absaroka and Bearcreek), which keeps Montana one
   above the standards' six dated events.

## 10. Open questions and later work

- The adjutant general of January 1936 is still not on record (MTA section 2); Mahan serves from the start.
- Montana-born Regular officers for more generals, and the 1936 commander at Fort Missoula.
- Portraits for everyone but Holt: the people pass.
- A Columbia Federation charter or water compact on the Missouri, if Washington's or the Dakotas' trees want one.
