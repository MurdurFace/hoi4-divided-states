# The Virginia focus tree

Status: **first version built (1.0), untested in game.** The last of the ten state trees before 1.0
([roadmap.md](../roadmap.md)), in data/focus/VIR.toml, with spirits in data/ideas/VIR.toml, events in
data/events/VIR.toml and characters in data/characters/VIR.toml. Sources: the Virginia dossier
[docs/research/us/VIR.md](../research/us/VIR.md), cited below as [VIR n] for its numbered sources and "VIR section n"
for its sections. Rules: [standards.md](../standards.md), [lore.md](../lore.md), [blocs.md](blocs.md),
[machines.md](machines.md), [installations.md](installations.md). Models: Georgia ([GRG_tree.md](GRG_tree.md)) for a
poll-tax state and Illinois ([ILL_tree.md](ILL_tree.md)) for a tree built on the shared machine.

Virginia is tier 2, leader of the Chesapeake League (Maryland at home; Delaware, West Virginia and North Carolina as an
alternative), with the `expand` agenda and the traits `machine`, `federal_installation` and `jim_crow`
(data/blocs.toml); `coastal` and `dockyard` come from the game files. It starts non-aligned under Governor George C.
Peery (non-aligned 55, democratic 35, fascist 7, communist 3), because a government chosen by a tenth of the adults is
closer to an oligarchy than a democracy (VIR section 10). Its election falls on 2 November 1937 after a primary
(data/politics.toml). Its disputes are the Oyster Wars with Maryland (grade A, the Potomac shore stakes) and Virginia's
Debt and the Partition with West Virginia (grade B, the Eastern Panhandle) (data/disputes.toml). Washington's property
register lists Norfolk (data/washington.toml). The map splits the state into Richmond, the Piedmont and Southside (362,
the capital), Hampton Roads and the Eastern Shore (1154), the Valley and the South-West (1155), and Northern Virginia
and the Potomac Shore (1101) (VIR section 12).

**The idea of the tree.** Virginia is the one state whose rulers agreed with Hoover's economics and still ended up
outside the Union (VIR section 10). Harry Byrd holds no office in 1936, because Swanson never left the Senate to make
room for him [VIR 4][VIR 68]; he is a Winchester publisher and apple grower who decides, with a nod, who will govern
[VIR 3]. His Organization runs on courthouse rings paid through the Compensation Board, on a poll tax that keeps nine
adults in ten from voting, and on a creed: pay as you go, no debt, no relief [VIR 3][VIR 38][VIR 1]. Meanwhile the
Commonwealth holds the best naval base and shipyard on the Atlantic coast, the headquarters of the Army's air force and
an Atlantic training squadron, with the main fleet in the Pacific and the carrier ways at Newport News empty [VIR 18]
[VIR 19][VIR 23][VIR 62][VIR 64]. The tree asks whether the Organization's tiny electorate can run a navy, who will
open the vote, and what the Old Dominion means to do with the Chesapeake and the coal of the state it lost in 1863.

## 1. What Virginia keeps and what it replaces

| Shared area | For Virginia | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by The Nod: four Virginia paths | The dossier names people for every path and a machine with a boss (VIR sections 2 and 5) |
| Economy (20) | **Kept**, less Feed the Organisation, with Pay As You Go, or Not beside it | The machine has its own path; tobacco, rayon, the railways and the coal piers are Virginia's own (VIR section 3) |
| Military (17) | **Kept**, less the three air focuses, with the Stonewall Brigade, Keys to the Atlantic and Langley beside it | The navy and the air headquarters are Virginia's tier 2 niche (VIR sections 3 and 4) |
| Foreign policy (13) | **Kept**, less Old Claims, with the Old Dominion's Borders beside it | Its two disputes and the Chesapeake League replace the generic claim |
| Agendas (15) | **Kept** | Driven by tools/agendas.py; Virginia's `expand` agenda opens Our Rightful Borders |

Kept from the shared tree: the recovery chain, scrip or gold and the state bank, the factories and research, Ports and
Yards (the dockyard trait), the Guard and its army focuses, A State Navy and its three focuses (Virginia is coastal),
Seize the Federal Installations (the trait), the regional conference that creates the Chesapeake League, its joint
command and common market, Send Delegates and Look to Another League where they apply, Answer Washington, and the
Our Rightful Borders agenda. Hidden: Feed the Organisation (replaced by the Organization's own path), A State Air
Service with Pursuit and Attack Squadrons (replaced by Langley Field) and Old Claims (replaced by the Old Dominion's
Borders). Restore the Franchise and the shared political paths go with the politics branch; the starting spirits get
new ways out (section 3).

Size: 80 new focuses and 41 shared ones visible to Virginia (14 economy, 14 military, 10 foreign, 3 agenda), 121 in
all, one over the standards' 80 to 120; the exception is written down here, the price of a navy and an air branch
beside a full army. Four exclusive political paths, the poll tax or entrenchment, the debt or the roads, the mill choice, courting or
taking American Viscose, the Newport News order book, the 29th Division, the oyster beds and West Virginia's coal keep
one game to about half.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. Movement strengths are the variables `dsa_mv_<id>`
(movements.md): Virginia starts with Business Federation 20, the Far Right 15 and Civil Rights 15 (data/movements.toml).
The machine effects are machines.md's. The AI's default path follows the history as the lore bends it: the
Organization keeps the state and Byrd takes the chair in 1938, the debt is held, the mills are mediated, Courtaulds is
courted, a carrier goes on the ways, the 29th stays a joint division, and the bay is settled by compact.

### 2.1 The Nod (politics, 26)

The root replaces The Union Is Gone. Four mutually exclusive paths follow, each of six or more focuses, ending in a
change of government (or, for the Organization, its boss in the chair) and a spirit. Every turning point settles the
starting spirit **The Organization**: folded into the live machine, or removed.

| Focus | Effect | Source |
| --- | --- | --- |
| **The Nod** (root, 5) | 50 PP, +5% stability | Byrd's nod chose Peery over Carson in 1933 [VIR 1][VIR 3] |

**The Organization (non-aligned): Byrd, Combs and the courthouse rings.** The AI's default. The path runs the shared
machine: it begins it, feeds it, and makes it the government.

| Focus | Effect | Source |
| --- | --- | --- |
| Pay As You Go | +10% non-aligned, movement boost; Byrd arrives as advisor (and leader-in-waiting) | Byrd's creed, the defeated road bonds [VIR 3][VIR 4]; Byrd holds no office in the lore [VIR 4][VIR 68] |
| The Compensation Board | `dsa_machine_begin`, `dsa_machine_feed`; removes The Organization (folded into the live machine); 25 PP | Combs's board fixed the pay of the local officials and kept the rings loyal [VIR 3] |
| The Courthouse Rings | `dsa_machine_feed`; +3% stability; 25 PP | clerks, sheriffs, judges and election officials; officeholders cast a third of the votes [VIR 3][VIR 44] |
| A Surplus in the Treasury | 75 PP; -3% stability | Peery's 5 percent cuts and a surplus of over $5 million [VIR 1] |
| Byrd Takes the Chair | Not before the November 1937 election; non-aligned government, elections kept (the closed primary); Byrd leads, Peery retires to Tazewell; `dsa_machine_rule`; spirit The Byrd Commonwealth (+10% PP gain, +5% stability, democratic drift -0.02) | the dossier's proposal that Byrd returns as chief executive (VIR section 10); invented |
| Smith's Committee | 50 PP; Industrial Unions -5; -2% stability | Howard Smith, the Organization's congressman and scourge of the labour board [VIR 56] |
| Darden's Bridge | Darden arrives as advisor; opens Repeal the Poll Tax to a non-aligned government | Darden, the Organization loyalist who later backed poll-tax repeal [VIR 54][VIR 3] |

**The Antis (democratic): Price, the Ninth and the comptroller's books.**

| Focus | Effect | Source |
| --- | --- | --- |
| Price Will Not Wait | +10% democratic, movement boost | Price stood aside in 1933 and waited for 1937 [VIR 3][VIR 5] |
| The Lieutenant Governor's Programme | 50 PP; +5% democratic; the 1937 nomination (event 6) leans to Price | Price won the nomination over Byrd's objection [VIR 5] |
| Open the Comptroller's Books | `dsa_machine_expose` twice; -25 PP | Combs as comptroller, the Compensation Board [VIR 3] |
| The Fighting Ninth | Slemp arrives as advisor; +3% democratic, +2% stability | the mountain Republicans under the Slemp family, the lesser partner of the antis [VIR 55][VIR 1] |
| Governor Price | Not before the November 1937 election, or with democracy above 50 percent; democratic government with elections; Price leads, Peery retires; removes The Organization; `dsa_machine_reform`; spirit The Antis' Mandate (+5% stability, +5% PP gain) | Price elected with 82.78 percent [VIR 58]; his reform government [VIR 5] |
| Combs Is Dismissed | Combs leaves; `dsa_machine_starve`; -50 PP, +3% stability; timed spirit The Assembly Says No (-10% PP gain, two years) | Price removed Combs and the Assembly blocked his programme [VIR 5][VIR 3] |

**The Anglo-Saxon Commonwealth (fascist): Cox and the Clubs, written critically.** No fascist party of any weight
existed (VIR section 2); the path rests on the 1920s lobby that wrote the Racial Integrity Act, and its costs fall on
the people it targets. It is the weakest path.

| Focus | Effect | Source |
| --- | --- | --- |
| The Anglo-Saxon Clubs | +5% fascist, movement boost | the Clubs, founded in Richmond in 1922 by Cox and Powell [VIR 40][VIR 41] |
| White America | Far Right +5; 25 PP | Cox's book of 1923 [VIR 40] |
| Grant's Money | +10% fascist, -5% stability | Madison Grant's 1936 pledge to fund Cox's lobbying [VIR 40] |
| The Registrars Purged | Far Right +5, Civil Rights -10; swaps The Poll Tax and the Registrar for Entrenchment if held | Plecker's records and the 1930 "one drop" act [VIR 37]; written as a cost |
| The Anglo-Saxon Commonwealth | Needs fascism above 30 percent or in government; fascist government, no elections; Cox leads, Peery leaves Richmond; removes The Organization; `dsa_machine_break`; spirit The Anglo-Saxon Commonwealth (+10% war support, -10% stability, -5% monthly population) | the dossier's country name (VIR section 10); invented |
| The Clubs' Guard | Army experience 10, 1,000 manpower, -5% stability; P. B. Young leaves the government | invented; Young the regime's natural opponent [VIR 57] |

**The Workers' Commonwealth (communist): the hunger marchers and the stemmers.** Firmly alt-history: no Virginia
communist leader of 1936 is confirmed (VIR section 2). The path opens through the 1937 organising and its takeover is
not available before 1938.

| Focus | Effect | Source |
| --- | --- | --- |
| The Hunger Marchers | +5% communist, movement boost | the Richmond hunger marches [VIR 11] |
| The Youth Congress | Not before February 1937; +5% communist; Civil Rights +5 | the Southern Negro Youth Congress, Richmond, 13 and 14 February 1937 [VIR 42] |
| The Stemmers' Union | +10% communist, -5% stability; Industrial Unions +5 | Alston and the stemmers, spring 1937 [VIR 42] |
| Burke's Ticket | +10% communist | Donald Burke, the party's 1937 candidate [VIR 75] |
| The Virginia Workers' Commonwealth | Not before 1938; communism above 30 percent or in government; communist government, no elections; Burke leads, Peery leaves; removes The Organization and The Poll Tax and the Registrar; `dsa_machine_break` | the dossier's country name (VIR section 10); invented |
| The Councils Run the Yards | Shared Workers' Commonwealth spirit; -5% stability | invented |

### 2.2 The Colour Line (the reform road for the disfranchised, 8)

The dossier's branch in both directions (VIR section 10, branch 5). The poll tax and the registrar are a real cost
that only reform removes (standards section 6; lore portrayal rules): Repeal the Poll Tax is the only way out of the
starting spirit and of Entrenchment, apart from the communist takeover. Entrenchment carries only penalties.

| Focus | Effect | Source |
| --- | --- | --- |
| Ten in a Hundred (root) | 25 PP | 10 to 12 percent of adults voting, the lowest share in the South [VIR 3][VIR 38] |
| The Journal and Guide | Not fascist; 25 PP; Civil Rights +5 | P. B. Young's paper, the largest Black newspaper in the South [VIR 57] |
| Schools, Housing and Jobs | -25 PP; Civil Rights +5; +2% stability | Young's programme against the segregation ordinances [VIR 57]; Norfolk's dismissed teachers [VIR 11] |
| The Registrar's Letter | Event 7: back Plecker, overrule him, or remove him | Plecker's demands on the county clerks; Trinkle's failed appeal [VIR 37] |
| The Tribes' Records | Needs Plecker removed (event 7); Civil Rights +5, +2% stability | the Pamunkey and Mattaponi and the altered records; 779 Indians in 1930, 198 in 1940 [VIR 37] |
| Repeal the Poll Tax | Democratic government, or Darden's Bridge; not fascist; removes The Poll Tax and the Registrar or Entrenchment and adds the shared Franchise Restored; `dsa_machine_starve`; -5% stability (-10% after Entrenchment); Civil Rights +10 | the $1.50 tax and the registrar's test [VIR 38]; Price and Darden on repeal [VIR 3][VIR 5] |
| Repeal the 1924 Acts | Needs Repeal the Poll Tax; -50 PP; Civil Rights +10; +3% stability | the Racial Integrity and Sterilization Acts of 1924 and the 1926 Assemblages Act [VIR 37] |
| Entrenchment | Not after Repeal the Poll Tax; swaps The Poll Tax and the Registrar for Entrenchment (conscription -15%, research -5%, stability -5%, monthly population -10%); 50 PP; no focus but Repeal the Poll Tax removes it | Cox and Powell's programme given state backing (VIR section 10, branch 5); penalty only |

### 2.3 Hard Times in the Old Dominion (flavour and labour, 7)

| Focus | Effect | Source |
| --- | --- | --- |
| Hard Times (root) | 25 PP | unemployment peaking at 145,000; Red Cross flour in Buchanan County [VIR 11] |
| The Mountain Families | -25 PP; +3% stability; infrastructure +1 in the Valley | the Shenandoah evictions of more than 5,000 parcels [VIR 43] |
| **Danville** (choice of two) | | |
| Peery's Roadblocks | Spirit The Closed Gates (+5% factory output, -5% stability, communist drift +0.02) | the 1934 road checks against organisers [VIR 1]; the Danville strike broken by eviction [VIR 13][VIR 15] |
| A State Mediation Board | -50 PP; spirit The Mediation Board (+3% stability, -5% PP gain); Industrial Unions +5 | Danville's collapse of "industrial democracy" [VIR 14]; invented remedy |
| The ABC Board | Spirit The ABC Board (+5% PP gain, -2% stability) | the state liquor monopoly of 1934 [VIR 1]; the lore does not settle national repeal, so the board is the Commonwealth's own |
| After the Hurricane | Infrastructure +1 in Hampton Roads; +2% stability; -25 PP | the 1933 storm: a 9.8-foot tide, five feet of water in Norfolk [VIR 61] |
| The State Troopers | +3% stability; Far Right -3 | the state police of 1932 out of the motor vehicle division [VIR 33] |

### 2.4 Pay As You Go, or Not (economy, 10)

Hangs off the kept economy's Charter a State Bank and Reopen the Mills. The first choice answers the fourth starting
spirit, **Pay As You Go**.

| Focus | Effect | Source |
| --- | --- | --- |
| **The Debt** (choice of two) | | |
| Hold the Line | 100 PP, +3% stability; `dsa_machine_feed`; Pay As You Go stays | Byrd's debt-free finance [VIR 3][VIR 4] |
| Bonds for the Roads | Removes Pay As You Go; -50 PP; infrastructure +1 in Richmond and the Valley; under the Organization -5% stability | the road bond issue Byrd defeated in the 1920s [VIR 3]; Peery's relief bill [VIR 1] |
| Tobacco Row | Spirit Tobacco Row (consumer goods -5%) | cigarettes at Richmond and Petersburg [VIR 44] |
| The Dan River Looms | 1,500 infantry equipment, 300 support equipment | Riverside and Dan River Mills, 14,000 workers by 1942 [VIR 13][VIR 65] |
| **American Viscose** (choice of two) | | |
| Court Courtaulds | United Kingdom +15 opinion; industry research bonus | Courtaulds' subsidiary, more than half of American rayon [VIR 36] |
| Take American Viscose | One civilian factory in the Valley; United Kingdom -25 opinion | the forced sale of 1941, moved forward and made a seizure [VIR 36]; invented |
| The Norfolk and Western | Infrastructure +1 in the Valley and in Hampton Roads | the profitable N&W and its Roanoke shops [VIR 34] |
| The Southwest Coalfield | Coal +4 in the Valley | the south-west coal field [VIR 3] |
| Covington Rayon | Not before 1937; one civilian factory slot in the Valley; -2% stability | Industrial Rayon at Covington [VIR 1] |
| The Radford Works | Not before 1940; one military factory in the Valley | the wartime explosives works, 22,000 workers [VIR 44] |

### 2.5 The Stonewall Brigade (army, 7)

Beside the kept Guard branch.

| Focus | Effect | Source |
| --- | --- | --- |
| The 91st Brigade | Needs The Guard Answers to the State; army experience 15, 1,000 infantry equipment | the 116th and 1st Infantry (Virginia) [VIR 15][VIR 72] |
| Ever Forward | Army experience 10, +2% war support | the 116th's motto, heir of the Stonewall Brigade [VIR 15] |
| **Whose Division?** (choice of two) | | |
| A Chesapeake Division | Maryland +15 opinion; army experience 10 | the 29th shared with Maryland and the District under Reckord [VIR 16] |
| Virginia's Own Division | Army experience 20, 1,000 manpower; Maryland -10 opinion | invented, the 29th divided |
| The Institute at Lexington | Lejeune arrives as theorist; army experience 10 | Lejeune, VMI superintendent 1929 to 1937 [VIR 47] |
| Fort Myer and the Third Cavalry | Reopens Fort Myer; army experience 10 | the 3rd Cavalry at Fort Myer [VIR 29] |
| Camp Lee | Not before 1940; 3,000 manpower, army experience 15 | Camp Lee, inactive until 1941 [VIR 44] |

### 2.6 Keys to the Atlantic (navy, 9)

Hangs off the kept A State Navy. The lore leaves Virginia's ships in their home port; the main fleet is in the Pacific
and the carriers paid for by the Public Works Administration were never ordered (VIR sections 4 and 10).

| Focus | Effect | Source |
| --- | --- | --- |
| The Fleet That Is Not There | Navy experience 25 | the fleet on the West Coast, *Ranger* at San Diego [VIR 19][VIR 20] |
| Reopen the Navy Yard | Reopens the Norfolk Navy Yard (no political power); +3% stability | the yard at Portsmouth and its three dry docks [VIR 21] |
| Brumby's Training Squadron | Navy experience 15; 20 convoys | *Arkansas* and *Wyoming* working from Norfolk [VIR 62][VIR 63][VIR 76] |
| Ferguson's Yard | One dockyard in Hampton Roads | Newport News under Ferguson [VIR 18][VIR 70] |
| **The Empty Ways** (choice of three, the Newport News order book) | | |
| A Carrier on the Ways | Carrier research bonus; navy experience 10 | *Ranger* built at Newport News; *Yorktown*'s ways empty [VIR 18][VIR 64] |
| Cruisers for the Capes | Cruiser research bonus; navy experience 10 | *Houston* and *Augusta* [VIR 18] |
| Liners for Any Flag | 40 convoys; +5% stability | *President Hoover* and *President Coolidge* [VIR 18] |
| Quantico | Reopens Quantico; marine research bonus; Vandegrift arrives as general | the Marine Corps Schools and landing doctrine from 1934 [VIR 32][VIR 49] |
| Fort Monroe | Needs Quantico; reopens Fort Monroe; anti-aircraft +2 in Hampton Roads | the Coast Artillery School [VIR 31] |

### 2.7 Langley Field (air, 5)

Replaces the shared air service.

| Focus | Effect | Source |
| --- | --- | --- |
| Langley Field | Needs The Guard Answers to the State; reopens Langley Field; air experience 25 | GHQ Air Force headquarters and the 2nd Wing [VIR 23][VIR 24] |
| The Second Bombardment Group | Tactical bomber research bonus; air base +2 in Hampton Roads | the group's Martin B-10s [VIR 25][VIR 26] |
| The Eighth Pursuit Group | Fighter research bonus | the 33rd, 35th and 36th squadrons [VIR 25] |
| The NACA Laboratory | Air equipment research bonus | the Langley laboratory, Collier Trophy 1929, the full-scale tunnel [VIR 28] |
| Olds's Fortresses | Not before March 1937; strategic bomber research bonus | the first B-17s to the 2nd Bombardment Group [VIR 26][VIR 71] |

### 2.8 The Old Dominion's Borders (foreign, 8)

Beside the kept foreign branch. No focus takes territory; the claims go to the Disputes decisions.

| Focus | Effect | Source |
| --- | --- | --- |
| The Chesapeake League | Needs the League convened and led by Virginia; members +10 opinion; navy experience 10 | Maryland, the bay and the 29th [VIR 16]; data/blocs.toml |
| **The Oyster Beds** (choice of two) | | |
| A New Compact for the Bay | Offer to Maryland: if accepted, the Oyster Wars are settled as by compact and both sides gain +25 opinion; Maryland's player decides | the compact of 1785 that no one enforces (data/disputes.toml); invented |
| Patrol the Beds | Not before 1937; Old Claims Revived spirit (or 50 PP if held); tooltip to the Disputes decisions | the governor's armed raids of 1882 and 1883 [VIR 46] |
| **West Virginia's Coal** (choice of three) | | |
| The Coal Tariff | Spirit The Coal Tariff (+10% PP gain); West Virginia -25 opinion | the coal piers at Lamberts Point, Sewells Point and Newport News [VIR 34][VIR 35] |
| A Coal Compact | Offer to West Virginia: if accepted, the debt dispute is settled as by compact and both gain +25 opinion; West Virginia's player decides | invented, a customs union for the coal roads |
| Remember 1863 | Not before 1937; Old Claims Revived spirit (or 50 PP); tooltip to the Disputes decisions | the 1863 partition; Byrd and Price both born in West Virginia [VIR 4][VIR 5] |
| The Upper South | North Carolina, Tennessee and Kentucky +10 opinion | the natural bloc and the shared tobacco belt (VIR section 8) |
| Hampton Roads for Britain | Needs Court Courtaulds or Recognise the Provisional Government; United Kingdom +15 opinion, navy experience 10 | the obvious point of contact for any European navy; Courtaulds (VIR section 8) [VIR 36] |

## 3. Spirits

New spirits in data/ideas/VIR.toml: The Byrd Commonwealth, The Antis' Mandate, The Assembly Says No (timed), The
Anglo-Saxon Commonwealth, Entrenchment, The Closed Gates, The Mediation Board, The ABC Board, Tobacco Row, The Coal
Tariff, and a timed spirit from event 2, The Fleet Laid Up.

Starting spirits (data/ideas/start_VIR.toml):
- **The Organization** was removed by four shared political focuses Virginia no longer sees. It is now folded into the
  live machine by The Compensation Board and removed by Governor Price, The Anglo-Saxon Commonwealth and The Virginia
  Workers' Commonwealth.
- **The Poll Tax and the Registrar** was removed by the shared Restore the Franchise and The Councils Take the Capitol.
  It is now removed by Repeal the Poll Tax and The Virginia Workers' Commonwealth, and turned into Entrenchment by
  Entrenchment or The Registrars Purged. Only reform removes it, as the standards require.
- **Hampton Roads** is positive and unchanged.
- **Pay As You Go** is new, the fourth (the standards allow four): construction speed -10% and consumer goods -3% (the
  dossier's "cheaper upkeep, slower construction", VIR section 10). Removed by Bonds for the Roads.

## 4. Events

Data/events/VIR.toml (namespace `dsa_vir`). The six 0.9 history events (data/history/VIR.toml, now removed) are part of
the tree, three of them joined to its choices, and two new dated events are added. Every option costs something.

1. **Relief for the Unemployable** (8 January 1936): pass the two million (-40 PP, +3% stability) or pay as you go
   (+30 PP, -2% stability; `dsa_machine_feed`) [VIR 1][VIR 6]. From the history library.
2. **The Fleet That Is Not There** (22 January 1936): *Arkansas* is back from Culebra and the fleet is in the Pacific.
   Keep the crews on state pay (-50 PP, navy experience 15), lay the old ships up (+50 PP; timed spirit The Fleet Laid
   Up, -10% naval experience for a year), or send to San Diego for crews (-25 PP, navy experience 5; California +10
   opinion if it exists)
   [VIR 19][VIR 62]. New, from the dossier's proposal 1.
3. **The Park on the Blue Ridge** (3 July 1936) [VIR 43]. From the history library; the relief option is cheaper after
   The Mountain Families.
4. **A Youth Congress in Richmond** (13 February 1937) [VIR 42]. From the history library.
5. **Sit-Down at Covington** (29 March 1937) [VIR 1]. From the history library; after Peery's Roadblocks the troopers
   clear the mill, after the Mediation Board the board takes the case (-15 PP, +2% stability).
6. **The Stemmers Walk Out** (April 1937) [VIR 42]. From the history library.
7. **The Nomination of 1937** (1 June 1937, while non-aligned and Peery leads): Byrd gives Price the nod (+5%
   democratic, +3% stability), or the Organization fights him (`dsa_machine_feed`, -5% democratic, -3% stability).
   Weighted to Price after The Lieutenant Governor's Programme [VIR 3][VIR 5][VIR 58]. New. Dated by design: the
   dossier gives the year of the nomination, not the day.
8. **Drafting the Power Men** (1946) [VIR 53]. From the history library.
9. **The Registrar's Letter** (from the focus): back Plecker (Civil Rights -5, +25 PP), overrule him as Trinkle could
   not (-25 PP, Civil Rights +3), or remove him (-50 PP, Civil Rights +5, -2% stability; opens The Tribes' Records)
   [VIR 37].
10. Offers: **A New Compact for the Bay** (to Maryland) and **A Coal Compact** (to West Virginia), with replies.

Eight dated events is two above the standards' six. The exception is written down here: the six from the 0.9 library
would otherwise be lost, and the two new ones are the dossier's starting crisis (the absent fleet) and its central
political contest (Byrd against Price).

## 5. Characters

Through tools/characters.py, in data/characters/VIR.toml. Every person is real and cited.

- **Country leaders:** George C. Peery (non-aligned, start) [VIR 1]; Harry F. Byrd (non-aligned, Byrd Takes the Chair;
  he now arrives with Pay As You Go as advisor and leader, where in 0.9 he was an advisor from the start) [VIR 3]
  [VIR 4]; James H. Price (democratic) [VIR 5]; Earnest Sevier Cox (fascist) [VIR 40]; Donald Burke (communist)
  [VIR 75].
- **New political advisors:** Colgate W. Darden Jr. (Darden's Bridge) [VIR 54] and C. Bascom Slemp (The Fighting
  Ninth) [VIR 55], beside the 0.9 advisors (Combs, Glass, Smith, Young, Ferguson, Tuck).
- **New chiefs and generals:** John A. Lejeune, theorist (The Institute at Lexington) [VIR 47]; Alexander A.
  Vandegrift, general (Quantico) [VIR 49], under the lore's rule that officers follow their home state.

## 6. Budget

Factories gained across the tree: 7 from the kept shared economy (Reopen the Mills 2, Industrial Expansion 1, A State
Arsenal 2, Arsenal of the State 2), Take American Viscose 1 (one choice) and the Radford Works 1, not before 1940: 9,
the top of the tier 2 budget. Dockyards: Ports and Yards 2 and Ferguson's Yard 1. Research bonuses: one of carrier or
cruiser, marines, tactical bomber, fighter, air equipment and strategic bomber: 6, the tier 2 budget, or 7 if
Courtaulds is courted; the exception is the price of not taking the factory. Free war goals or claims: none; two
routes to the shared prepared-claims spirit (the oyster beds, 1863), within the budget of 2.

## 7. Layout

Columns as Virginia sees them, left to right, with every pair on a row at least two columns apart: The Nod 0 to 13,
the Colour Line 17 to 23, Hard Times 25 to 31, the kept economy moved right by 15 (33 to 45; its hidden mining and oil
focuses still hold column 45) with Pay As You Go, or Not beside it (47 to 53), the kept military moved right by 20 (56
to 66) with Langley Field in the hidden air service's column (60), Keys to the Atlantic beside the kept navy (68 to 72)
and the Stonewall Brigade (74 to 78), the kept foreign policy moved right by 33 (82 to 95) with the Old Dominion's
Borders (97 to 105), and the agendas moved right by 43 (108 to 126).

## 8. Shared mechanics

**Machine politics.** `[machines.VIR]` in data/machines.toml names the Byrd Organization (boss Harry F. Byrd, seat
Richmond, start 65: one nod settled every nomination and 5 to 7 percent of adults could carry a primary [VIR 3][VIR
38]). Dormant at the start, with The Organization standing for it. Hooks: begin (The Compensation Board), feed (The
Compensation Board, The Courthouse Rings, Hold the Line, event 1's pay-as-you-go option, event 7's fight), rule (Byrd
Takes the Chair), expose (Open the Comptroller's Books, twice), reform (Governor Price), starve (Combs Is Dismissed,
Repeal the Poll Tax: a wider electorate is what the rings cannot buy), break (the fascist and communist takeovers).

**Inherited federal installations.** Norfolk Navy Yard and Langley Field were already listed. This tree adds three,
named by the dossier and listed in installations.md as waiting for Virginia's tree: Fort Monroe (army post, Hampton
Roads) [VIR 31], Quantico (army post with naval experience, Northern Virginia) [VIR 32] and Fort Myer (army post,
Northern Virginia) [VIR 29]. Each has a focus that reopens it without political power; the shared Seize the Federal
Installations still reopens them all.

**Disputes.** A New Compact for the Bay calls `dsa_dsp_oyster_wars_settle`; A Coal Compact calls
`dsa_dsp_virginia_debt_settle`; each sets the matching `_settled` global flag for three years, as Illinois's and
Michigan's offers do. Patrol the Beds and Remember 1863 send the player to the Disputes decisions.

## 9. Decided

Decided by the building session on 22 December 2026 and open to the user's review:

1. **Byrd leads the Organization's end state** (the dossier's proposal), and arrives with the path's first focus
   rather than sitting in the advisor list from the start, as Illinois's Stelle does.
2. **Price is the democratic leader**, Slemp's Republicans his lesser partner; Darden is the Organization's bridge to
   reform, not a fifth path.
3. **Cox, not Powell, leads the fascist path**: Cox is the dossier's nearer figure; Powell's source records no fascist
   affiliation [VIR 41].
4. **No deportation focus.** Cox's deportation programme [VIR 40] stays in the descriptions of the fascist path and of
   Entrenchment; it is not given a button.
5. **Hoover at Rapidan** (the dossier's event 2) is not built: whether Hoover still uses the camp is a lore
   assumption the dossier itself flags.

## 10. Open questions and later work

- An electorate track (VIR section 10, unique mechanic): the machine and the poll-tax spirits stand in for it.
- A Newport News order book that lays down real hulls, once the installations can finish ships (installations.md).
- Maryland's side of the 29th Division and the bay compact, when Maryland has a tree; West Virginia's answer to the
  coal tariff.
- Portraits for everyone but Peery: the people pass.
