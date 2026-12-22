# The Alabama focus tree

Status: **design written 22 December 2026; first version built, untested in game.** Built in data/focus/ALA.toml, with
spirits in data/ideas/ALA.toml, events in data/events/ALA.toml and a fourth starting spirit in
data/ideas/start_ALA.toml. Sources: the Alabama dossier [docs/research/us/ALA.md](../research/us/ALA.md), cited below as
[ALA n] for its numbered sources and "ALA section n" for its sections. Rules: [standards.md](../standards.md),
[lore.md](../lore.md), [dynamics.md](dynamics.md), [blocs.md](blocs.md). Models: Georgia ([GRG_tree.md](GRG_tree.md))
and Illinois ([ILL_tree.md](ILL_tree.md)).

Alabama is tier 3, a member of the Southeastern Conference with Share Our Wealth as its alternative bloc, with the
`join_bloc` agenda and the traits `mining` and `jim_crow` (data/blocs.toml). It starts democratic under Governor Bibb
Graves (democratic 54, non-aligned 36, fascist 6, communist 4) with three state spirits: The Constitution of 1901, The
Furnaces Are Cold and Cradle of Airpower. Its disputes are Muscle Shoals with Tennessee (a prize) and its own old claim
on West Florida (data/disputes.toml); its strike is the Huntsville mill hands (data/strikes.toml); its Guard regiments
belong to the 31st "Dixie" Division with Florida, Louisiana and Mississippi (data/shared_divisions.toml); its one
election falls on 8 November 1938 (data/politics.toml). The map splits it into the Black Belt and Montgomery (367, the
capital), the Birmingham District (1136), the Tennessee Valley (1137) and Mobile and the Gulf (1138).

**The idea of the tree.** Alabama has the only large integrated steel district in the South, and half of it is cold
[ALA 40][ALA 41]. It has a governor who sided with the unions and refused to send the Guard against strikers, inside a
constitution written, in its own convention president's words, to take the vote from Black Alabamians [ALA 1][ALA 10].
It holds Wilson Dam and the idle nitrate plants that Hoover would not let the Union run [ALA 44], and the Air Corps
Tactical School at Maxwell Field, where the Army's air doctrine was written [ALA 37]. The Scottsboro defendants are still
in jail and no Supreme Court now stands above Alabama's judges [ALA 52]. The tree asks who governs Alabama, Graves's
coalition of hill farmers and labour or the Big Mules of the Black Belt and Birmingham, and whether the 1901
constitution is torn up or made worse.

## 1. What Alabama keeps and what it replaces

| Shared area | For Alabama | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by Here We Rest: four Alabama paths | The dossier names real people for every ideology and a standing quarrel inside the one party (ALA sections 2 and 5) |
| Economy (20) | **Kept**, with Steel, Power and Powder and The Miners and the Mills beside it | The Great Collapse answer is shared; Birmingham's steel, Muscle Shoals and Mobile are Alabama's own (ALA section 3) |
| Military (17) | **Kept**, with The Maxwell School beside it | The Tactical School and Fort McClellan are Alabama's standout military assets (ALA section 4) |
| Foreign policy (13) | **Kept**, less Old Claims, with The Heart of Dixie beside it | West Florida replaces the generic claim; bloc and Washington mechanics stay identical |
| Agendas (15) | **Kept** | Driven by tools/agendas.py; Alabama's `join_bloc` agenda opens Look to Our Neighbours |

Kept from the shared tree: the recovery chain, scrip or gold and the state bank, the factories, research and the
mining boom (the trait), the Guard and its air service, the regional conference branch as far as a member sees it,
Answer Washington and the agendas. Hidden: Old Claims. Farm Relief, Feed the Organisation, the ports, Coal and Steel,
oil, the navy and Seize the Federal Installations stay hidden by their own trait conditions: Alabama has none of
those traits. Restore the Franchise goes with the politics branch; the starting spirits get new ways out (section 3).

Size: 78 new focuses and about 37 shared ones visible to Alabama, about 115 in all, within the standards' 80 to 120.
The four exclusive political paths, the choice over the miners, the choice over TCI, the three-way choice at Muscle
Shoals, the choice between the Valley Compact and holding the Shoals and the choice over West Florida keep one game to
about half.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. Movement strengths are the variables `dsa_mv_<id>`
(movements.md). The AI's default path follows the history as the lore bends it: Graves keeps the Capitol and his
programme, the miners' union is recognised, TCI is bargained for rather than seized, Muscle Shoals becomes a state
authority, the Tactical School is kept, the Valley Compact is offered to Tennessee, and Alabama joins the
Southeastern Conference by consent.

### 2.1 Here We Rest (politics, 28)

The root replaces The Union Is Gone. Four mutually exclusive paths follow, each of six or more focuses, ending in a
change of government (or, for Graves, its confirmation) and a spirit. Each path's turning point removes the new fourth
starting spirit, **Big Mules and Branch Heads**: the quarrel inside the party is settled one way or the other.

| Focus | Effect | Source |
| --- | --- | --- |
| **Here We Rest** (root, 5) | 50 PP, +5% stability | the motto of the 1868 seal, still in use in 1936 [ALA 57] |

**The Graves Programme (democratic): the governor, his roads and his unions.** The AI's default.

| Focus | Effect | Source |
| --- | --- | --- |
| A Department of Labor | +10% democratic, movement boost | the state Department of Labor of Graves's second term [ALA 1] |
| No Guard Against the Strikers | +3% stability; Industrial Unions +5, Business Federation -3 | Graves's refusal to use the militia to break strikes [ALA 1] |
| The Sales Tax | 100 PP, -3% stability | the state's first sales tax, accepted when property-tax increases failed [ALA 1] |
| Roads and Schools | +1 infrastructure in the Birmingham District and the Tennessee Valley; -25 PP | hard-surfaced roads from about 5,000 to more than 20,000 miles in his first term [ALA 1] |
| The Commonwealth of Alabama | Democratic government with elections; removes Big Mules and Branch Heads; spirit The Graves Programme (+10% stability, +5% PP gain, consumer goods +3% for the borrowed money) | Graves's coalition [ALA 1]; the dossier's country name (ALA section 10); invented end state |
| The Highway Patrol | +5% stability, 25 PP | created by Graves on 5 December 1935 with twelve officers [ALA 62] |
| Women in the State's Offices | 50 PP, +2% stability | Graves put women into administrative posts [ALA 1] |
| Hugo Black for Governor | Not before 8 November 1938; Black leads, Graves retires; +5% democratic | Graves could not succeed himself, next election 1938 [ALA 1][ALA 14]; Black has no Supreme Court to go to [ALA 15]; invented |

**The Big Mule Restoration (non-aligned): Dixon, the planters and the companies.**

| Focus | Effect | Source |
| --- | --- | --- |
| The Big Mules | +10% non-aligned, movement boost | the Black Belt and Birmingham alliance Graves named [ALA 1]; Dixon's 1934 run [ALA 2][ALA 13] |
| The Black Belt Senators | 50 PP, -5% democratic | the legislature frozen in its 1901 districts [ALA 9] |
| Twenty-Seven Agencies | 100 PP, -3% stability | Dixon's 1939 reorganisation [ALA 13] |
| A Merit Service | +5% stability, -25 PP | Dixon's merit civil service [ALA 13] |
| Dixon Takes the Capitol | Non-aligned government, no elections; Dixon leads, Graves goes home; removes Big Mules and Branch Heads; spirit The Big Mule State (+10% PP gain, +3% stability, democratic drift -0.03, research speed -3% for the schools cut) | Dixon's real programme [ALA 13]; the dossier's country name; invented |
| The Black Belt's Half (choice) | Spirit: +5% stability, +5% PP gain | the planter half of the alliance [ALA 1][ALA 9] |
| Birmingham's Half (choice) | Spirit: +5% factory output, -3% stability | the industrial half [ALA 1][ALA 41] |
| States' Rights | +10% war support, -3% stability; Civil Rights +5 | the 1948 States' Rights convention at Birmingham, Dixon's keynote [ALA 60]; moved forward |

**The Alabama National State (fascist): the Klan revival, written critically.** No fascist party of any size existed
(ALA section 2); the path is the alt-history the dossier proposes, built on the 1934 klaverns, the Birmingham Red Squad
and employer vigilantes behind a demagogue of Heflin's type [ALA 21][ALA 24]. Its government costs the state the
workers who leave.

| Focus | Effect | Source |
| --- | --- | --- |
| Forty New Klaverns | +10% fascist, movement boost; The Far Right +5 | more than forty klaverns in north Alabama in 1934 [ALA 24] |
| The Alabama Black Shirt | +5% fascist, -3% stability | the local fascist paper of 1934 [ALA 24] |
| The Red Squad | -5% communist; The Communist Left -10, Industrial Unions -5; -5% stability | Chief Hollums's 1934 squad against Communists and organisers [ALA 24] |
| Cotton Tom Comes Back | Heflin arrives; +5% fascist, 50 PP | Heflin, out of office since 1931 [ALA 21] |
| The Alabama National State | Fascist government, no elections; Heflin leads; Graves is put out of the Capitol; removes Big Mules and Branch Heads; spirit The National State (+10% war support, -10% stability, monthly population -10% for the workers who go north) | the dossier's alt-history (ALA sections 2 and 10); invented |
| The Deputised Posses | Army experience 15, 2,000 manpower, -5% stability | the sheriffs' posses used against the Share Croppers' Union [ALA 24][ALA 26] |
| The Neighbours Close Their Doors | +5% war support; every democratic neighbour -10 opinion | the isolation the dossier names as the path's cost (ALA section 10) |

**The Workers' and Croppers' Republic (communist): the union in the cotton and the party in the mills.** Firmly
alt-history (ALA section 2): it needs communism above 3 percent to open and its takeover is not available before 1938.

| Focus | Effect | Source |
| --- | --- | --- |
| Camp Hill Remembered | +5% communist, movement boost | the posse's attack at Camp Hill, 15 July 1931 [ALA 24][ALA 26] |
| The Share Croppers' Union | +5% communist; Civil Rights +5 | about 6,000 members by the 1934 strike [ALA 26] |
| The Southern Worker | +5% communist, -3% stability | District 17's paper in Birmingham [ALA 24][ALA 25] |
| The Stockham Pipe Unit | Not before 1937; +10% communist, -5% stability; Industrial Unions +5; Hudson arrives | Hosea Hudson's unit [ALA 27] |
| The Workers' and Croppers' Republic | Not before 1938; communist government, no elections; Hudson leads; Graves leaves Montgomery; removes Big Mules and Branch Heads | the dossier's country name (ALA section 10); invented |
| Land to the Tillers | Shared Workers' Commonwealth spirit; removes The Constitution of 1901 (or Entrenchment); -5% stability | tenancy from 148,000 to 166,000 farms in the 1920s [ALA 40]; the union's demands [ALA 26]; invented |

### 2.2 The Franchise (sensitive history, 9)

The two directions the lore requires (ALA section 10, branch 1 sub-choice and the unique mechanic). Entrenchment is
penalty-only, written from the side of those it is done to, and never yields factories or manpower.

| Focus | Effect | Source |
| --- | --- | --- |
| The Constitution of 1901 | 25 PP; opens the branch | the convention and its tools [ALA 10] |
| Grover Hall's Editorials | +3% stability; The Far Right -5; not on a fascist government | the 1928 Pulitzer editorials against Klan floggings [ALA 22][ALA 23] |
| Against the Poll Tax | -25 PP, +3% democratic; Civil Rights +5; not on a fascist government | Gelders's campaign against the poll tax [ALA 28] |
| Patterson and Carver | Synthetic rubber research bonus; +2% stability | Tuskegee under Patterson [ALA 50][ALA 69]; Carver's crop chemistry [ALA 51] |
| The Macon County Study | Event *Bad Blood* | the Public Health Service study, under way since 1932 [ALA 54] |
| A New Constitution | Removes The Constitution of 1901 (or Entrenchment) and adds the shared Franchise Restored spirit; -50 PP; -5% stability (-10% if Entrenchment was taken); Civil Rights +10, The Far Right +5; not on a fascist government | the dossier's constitutional convention (ALA section 10); the poll tax and literacy test [ALA 10] |
| Free the Scottsboro Defendants | -50 PP, -3% stability; Civil Rights +5, The Far Right +3; the compromise of July 1937 no longer comes; not on a fascist government | what Graves refused to do [ALA 1][ALA 52] |
| The Poarch Schools | Requires A New Constitution; +2% stability, -25 PP | the Poarch Creek community's separate schools [ALA 11] |
| The Boswell Test | Swaps The Constitution of 1901 for Entrenchment (conscription -15%, factory output -10%, stability -5%, monthly population -10% for emigration); 50 PP; The Far Right +5, Civil Rights +5; closed once A New Constitution is taken | the Boswell Amendment of 1946 and its sponsor's stated purpose [ALA 61], moved forward |

A New Constitution is the way out of Entrenchment as well, at a higher price, so no exception to standards section 6
is needed. The dossier proposed a franchise meter as Alabama's unique mechanic; it is deferred (section 8), and the
two spirits carry its costs.

### 2.3 The Miners and the Mills (economy and flavour, 6)

The founding labour crisis: the great textile strike of 1934 began at Huntsville [ALA 55], half the district's mines
and mills were shut in 1933 [ALA 40], and no federal labour law exists to settle anything (ALA section 10, lore note).

| Focus | Effect | Source |
| --- | --- | --- |
| Huntsville, July 1934 | 25 PP; opens the branch | the walkout of 18 July 1934 [ALA 55] |
| Recognise the Miners' Union (choice) | Spirit Union Recognition (+5% stability, +3% consumer goods for the wage awards); -50 PP; Industrial Unions +5; event *Gadsden* | Graves's labour record [ALA 1]; the biracial miners' union [ALA 42]; re-based off New Deal law |
| The Company Deputies (choice) | Spirit The Company Deputies (+5% PP gain, +3% factory output, -5% stability); Industrial Unions -5, The Communist Left +3; same event, its second option cheaper | company guards and deputies in the district [ALA 24][ALA 42] |
| Five-Cent Cotton | -50 PP to relief, +5% stability | cotton below 5 cents a pound by 1932 [ALA 40] |
| Peanuts in the Wiregrass | +3% stability, 50 PP | peanuts from 41 to 155 million pounds, 1910 to 1935 [ALA 74] |
| Redeem the Teachers' Warrants | -50 PP, +5% stability | Miller's teachers paid in warrants and IOUs [ALA 40] |

### 2.4 Steel, Power and Powder (economy, 16)

Beside the kept economy (ALA section 10, branch 3).

| Focus | Effect | Source |
| --- | --- | --- |
| The Magic City | 25 PP; opens the branch | Birmingham, "the Pittsburgh of the South", on relief [ALA 4][ALA 40] |
| TCI Under the State (choice) | Steel +8 in the Birmingham District; -50 PP, -3% stability; Business Federation -5; Pennsylvania -15 opinion | TCI, US Steel's subsidiary, held down by its parent [ALA 41] |
| A Bargain with Pittsburgh (choice) | Steel +4 and one civilian factory in the Birmingham District; Pennsylvania +15 opinion | the same [ALA 41] |
| Relight the Furnaces | Steel +12 in the Birmingham District; removes The Furnaces Are Cold | the dossier's "furnaces relit" decision (ALA section 3) [ALA 40][ALA 41] |
| Sloss and Woodward Pig Iron | One military factory in the Birmingham District | Sloss-Sheffield and Woodward Iron [ALA 41] |
| Shells from the Pipe Shops | 150 artillery; artillery research bonus | US Pipe and Foundry [ALA 41]; ACIPCO left out as unverified |
| Goodyear at Gadsden | Motorised research bonus | the Gadsden tyre plant of 1929 [ALA 43] |
| The Port of Mobile | Naval base +1 in Mobile and the Gulf, 10 convoys | the state's only deep-water port [ALA 5] |
| ADDSCO's Yard | One dockyard in Mobile and the Gulf | the Alabama Dry Dock yard on Pinto Island since 1917 [ALA 46] |
| Bates Field | Air base +1 in Mobile and the Gulf | Mobile's municipal airport, later Brookley Field [ALA 48] |
| The Muscle Shoals Question | 25 PP; tooltip to the Disputes decisions; needs the Tennessee Valley | Wilson Dam and the nitrate plants, idle since the 1931 veto [ALA 44] |
| A State Shoals Authority (choice of three) | -100 PP; spirit The Shoals Authority (+5% factory output) | public operation, the thing Hoover vetoed [ALA 44] |
| Lease to Alabama Power (choice of three) | 50 PP; spirit The Shoals Lease (+3% factory output); Business Federation +5 | Alabama Power's own dams [ALA 45] |
| The Ford Offer Renewed (choice of three) | One civilian factory in the Tennessee Valley; Michigan +15 opinion | Henry Ford's 1921 offer [ALA 44] |
| The Nitrate Plants | One military factory in the Tennessee Valley, +3% stability; not after the Ford sale | Nitrate Plants No. 1 and No. 2, built for explosives [ALA 44] |
| Finish Wilson Dam | +1 infrastructure in the Tennessee Valley and the Birmingham District; spirit Valley Power (+5% construction speed) | about 40 percent of the planned capacity installed [ALA 44] |

### 2.5 The Maxwell School (military, 11)

Beside the kept Guard branch (ALA section 10, branch 4).

| Focus | Effect | Source |
| --- | --- | --- |
| Cradle of Airpower | Requires The Guard Answers to the State; air experience 10; event *The Faculty at Maxwell* | the Tactical School and Air Corps Board at Maxwell [ALA 36][ALA 37] |
| Daylight Precision Bombing | Strategic bomber research bonus | the school's bombardment doctrine, Harold George [ALA 37][ALA 66] |
| The Industrial Web | Air doctrine research bonus | Donald Wilson's industrial web theory [ALA 37] |
| The Air Corps Board | Air experience 25 | the Board at Maxwell from 1933 [ALA 36] |
| The Birmingham Escadrille | Air base +1 in the Birmingham District, air experience 10 | the 106th Observation Squadron [ALA 34] |
| The Alabama Division | Requires The Guard Answers to the State; army experience 15, 1,000 infantry equipment | the 62nd Brigade under Persons; the 31st Division's break-up [ALA 29][ALA 30] |
| Signa Inferemus | Army experience 10, +3% war support | the 167th Infantry, the old 4th Alabama [ALA 32] |
| Fort McClellan | Army experience 20, 1,500 manpower | the post built for a regiment and 6,400 summer trainees [ALA 35] |
| Bullard's Counsel | Land doctrine research bonus | Bullard, retired lieutenant general, author of a 1936 book [ALA 39] |
| An Arsenal at Huntsville | Not before 1939; event *An Arsenal at Huntsville* | the 1941 arsenal and its 550 displaced families [ALA 49], moved forward |
| Holland Smith's Marines | Requires Fort McClellan and The Port of Mobile; marine research bonus, army experience 10 | Smith, Hatchechubbee-born Marine colonel [ALA 38] |

### 2.6 The Heart of Dixie (foreign, 8)

Beside the kept foreign branch. Two forced choices: settle the West Florida claim by a harbour compact or press it,
and offer Tennessee a Valley Compact over Muscle Shoals or hold the Shoals.

| Focus | Effect | Source |
| --- | --- | --- |
| The Heart of Dixie | Every state of the Southeastern Conference's home list +10 opinion | the nickname [ALA 64]; the Deep South bloc (ALA section 8) |
| The Dixie Division | Offer event to Florida, Louisiana and Mississippi: a non-aggression pact and +25 opinion both ways; each player decides | the 31st Division's four states [ALA 30] |
| The Kingfish's Rival | Share Our Wealth -5 in Alabama, +3% democratic | Long's populism competing for Graves's voters (ALA section 8; a design judgement, so marked) |
| The River Between Us | 25 PP; tooltip to the Disputes decisions; opens the Shoals choice | the Tennessee River entering and leaving the state (ALA section 8) [ALA 44] |
| The Pensacola Compact (choice) | Offer event to Florida: harbour access, a non-aggression pact and +25 opinion; dispute `west_florida` stays open | Mobile taken from West Florida in 1813 [ALA 59] |
| The West Florida Claim (choice) | Shared Prepared Claims spirit; not before 1937; tooltip to the Disputes decisions | dispute `west_florida` [ALA 59] |
| The Valley Compact (choice) | Offer event to Tennessee: joint operation of Wilson Dam; if accepted, dispute `muscle_shoals` is settled, a non-aggression pact and +25 opinion both ways | the shared river (ALA section 8) [ALA 44] |
| Hold the Shoals (choice) | Forts +2 in the Tennessee Valley, army experience 10, +3% war support; tooltip to the Disputes decisions | the same; expect friction with Tennessee (ALA section 8) |

No focus takes territory or gives a war goal. The Valley Compact settles the Muscle Shoals dispute by agreement through
the disputes code's own settle effect, as Illinois's Green Bay mediation does.

## 3. Spirits

New spirits in data/ideas/ALA.toml: The Graves Programme, The Big Mule State, The Black Belt's Half, Birmingham's Half,
The National State, Entrenchment, Union Recognition, The Company Deputies, The Shoals Authority, The Shoals Lease,
Valley Power, The Tactical School.

Changes to the starting spirits in data/ideas/start_ALA.toml:
- **The Constitution of 1901** is removed by A New Constitution or Land to the Tillers, or swapped for Entrenchment by
  The Boswell Test (it was the shared Restore the Franchise, which Alabama no longer sees).
- **The Furnaces Are Cold** keeps Reopen the Mills and the mining boom and adds Relight the Furnaces.
- **Cradle of Airpower** is positive; the event *The Faculty at Maxwell* can keep it, turn it into The Tactical School
  or send the faculty home.
- **Big Mules and Branch Heads** (new, the dossier's spirit 3): -10% PP gain while the governor's coalition and the
  planter and industrial alliance are both strong [ALA 1]. Removed by each path's turning point.

## 4. Events

Six dated events from the 0.9 history library and the dossier's timeline, five from focuses, and three cross-nation
offers, in data/events/ALA.toml (namespace `dsa_ala`). The history library's six Alabama events moved here and their
numbers there stay unused.

1. **Scottsboro Again** (20 January 1936, dated; from the history library): press the case (+20 PP, -3% stability;
   Civil Rights +5, The Far Right +3) or look for a way to end it (-40 PP; The Far Right +5) [ALA 52].
2. **The Flogging of Joseph Gelders** (23 September 1936, dated; from the history library): indict the men, whoever they
   work for, or leave it to the Birmingham police [ALA 28].
3. **The Scottsboro Compromise** (20 July 1937, dated; from the history library; not if the defendants were freed):
   commute Norris's sentence or let it stand [ALA 52].
4. **Segregated Seats at the Conference** (20 November 1938, dated; from the history library): tell Connor to stand
   down or leave the city's ordinances alone [ALA 20][ALA 28].
5. **An Arsenal at Huntsville** (from the focus; from the history library): build it and move the families (an arms
   factory, -50 PP, -2% stability) or leave them on their land [ALA 49].
6. **Riot at the Mobile Yard** (25 May 1943, dated; from the history library): keep the welders on or accept segregated
   shipways [ALA 46].
7. **The Faculty at Maxwell** (from Cradle of Airpower): pay to keep them all (-75 PP; Cradle of Airpower becomes The
   Tactical School: air doctrine -15%, air experience +10%), keep the bomber men only (-25 PP), or let them go home
   (+50 PP, removes Cradle of Airpower) [ALA 37][ALA 66].
8. **A Vacancy in Montgomery** (17 May 1937, dated): Lieutenant Governor Knight dies and leaves the government. Let the
   succession run by the constitution (+3% stability) or, with Graves leading, let the governor succeed himself (+50 PP,
   -5% stability, -3% democratic) [ALA 12][ALA 1].
9. **Bad Blood** (from The Macon County Study): end the study and treat the men (-50 PP; Civil Rights +3), or let it
   go on (-5% stability; Civil Rights +5). Written from the men's side; ending it costs nothing but political will
   [ALA 54].
10. **Gadsden** (a week after either miners' choice): organisers beaten in a company town. Protect the unions (-40 PP,
    or -20 with Union Recognition; Industrial Unions +5) or look away (-3% stability; Industrial Unions -3, The
    Communist Left +3) [ALA 1][ALA 43]. The June 1936 Gadsden beatings are unverified in the dossier, so the event is
    not dated and names no one.
11. **Offers** (the Dixie Division to Florida, Louisiana and Mississippi; the Valley Compact to Tennessee; the
    Pensacola Compact to Florida), with shared accepted and refused replies: the other player decides.

## 5. Characters

From data/characters/ALA.toml, unchanged: Graves (democratic, start) [ALA 1]; Frank M. Dixon (non-aligned, arrives
with Dixon Takes the Capitol) [ALA 13]; J. Thomas Heflin (fascist, arrives with Cotton Tom Comes Back) [ALA 21]; Hosea
Hudson (communist, arrives with The Stockham Pipe Unit) [ALA 27]; the advisors Black, Bankhead, Hill, Hall, Knight,
Patterson and Gelders; Persons, Fisher, George, Bullard and Holland Smith. Hugo Black, an advisor at the start, is given
a leader's role by Hugo Black for Governor (as New York's tree does for La Guardia). Knight leaves with *A Vacancy in
Montgomery*. No character is added: the dossier's other names (Al Murphy, Clyde Johnson, Esdale, Sumpter Smith) have
no confirmed dates, and Carver appears in focus text only.

## 6. Budget

Factories gained across the tree: 7 from the kept shared economy, at most 3 from Steel, Power and Powder (one civilian
factory from either A Bargain with Pittsburgh or the Ford sale, Sloss and Woodward, and the Nitrate Plants, which the
Ford sale closes), and one from the Huntsville arsenal event: 11 at most against a tier 3 budget of 8 to 10. The
exception is written down here: the arsenal is not available before 1939 and costs 50 PP, stability and 550 families'
land, and the AI path that takes it usually skips one of the others. One dockyard (ADDSCO). Research bonuses: Daylight
Precision Bombing, The Industrial Web, Shells from the Pipe Shops, Goodyear at Gadsden, Bullard's Counsel, Holland
Smith's Marines and Patterson and Carver: 7 (tier 3 budget 7), plus the starting Cradle of Airpower. Free war goals or
claims: none; one prepared-claims spirit (West Florida).

## 7. Layout

Columns as Alabama sees them, left to right, with every pair on a row at least two columns apart: Here We Rest 0 to
15, The Franchise 17 to 23, The Miners and the Mills 25 to 31, the kept economy moved right by 15 (33 to 45) with
Steel, Power and Powder beside it (47 to 58), the kept military moved right by 27 (63 to 71) with The Maxwell School
(76 to 88), the kept foreign policy moved right by 42 (91 to 104) with The Heart of Dixie (106 to 112), and the
agendas moved right by 50 (115 to 133).

## 8. Decisions taken in this design

1. **The franchise meter is deferred**, as Georgia's county unit and Texas's Allowable were: the dossier asks for a
   shared Southern mechanic if one is built (ALA section 10), and Tennessee's and Georgia's dossiers ask for something
   close. This tree uses focuses, spirits and events.
2. **How Graves leaves power on the other paths: the takeover removes him.** On the Big Mule path he goes home; on the
   National State he is put out of the Capitol; on the Croppers' Republic he leaves Montgomery. No event kills him.
   On his own path he serves until the 1938 election and Hugo Black can succeed him.
3. **The Huntsville arsenal** stays as the history library wrote it, with its displacement shown as a cost and
   leaving the families on their land always available.
4. **The 31st Division's break-up** is left to the shared-division code (data/shared_divisions.toml); The Alabama
   Division is the state's answer to it, not a second event.
5. **Chennault** belongs to Louisiana's tree (`dsa_lou_claire_chennault_arrives`), so the Tactical School's fighter
   dissent appears in text only.
6. **Federal installations.** Alabama has no `federal_installation` trait and data/installations.toml lists no
   Alabama site; Maxwell, McClellan and Muscle Shoals are handled by this tree's own focuses (section 9).

## 9. Not in this tree, written down for later

- **The Franchise** as a shared Southern mechanic (ALA section 10), with Georgia's county unit and Tennessee's Shelby
  vote.
- **Maxwell Field and Fort McClellan in data/installations.toml** (an air station and an army post), with the trait,
  once the shared file is open for more sites.
- **Muscle Shoals by purchase**: Tennessee's own offer to buy the works is in Tennessee's tree.
- **Settling West Florida by compact**: the Pensacola Compact leaves the dispute open until tools/disputes.py has a
  harbour-access settlement.
