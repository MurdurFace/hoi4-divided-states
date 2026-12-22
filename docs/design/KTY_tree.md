# The Kentucky focus tree

Status: **first version built (0.10), untested in game.** Built after Texas, Louisiana, Georgia, Ohio, Pennsylvania,
New York, Illinois and Michigan, in data/focus/KTY.toml, with spirits in data/ideas/KTY.toml, events in
data/events/KTY.toml and characters in data/characters/KTY.toml. Sources: the Kentucky dossier
[docs/research/us/KTY.md](../research/us/KTY.md), cited below as [KTY n] for its numbered sources and "KTY section n" for
its sections. Rules: [standards.md](../standards.md), [lore.md](../lore.md), [blocs.md](blocs.md),
[machines.md](machines.md), [installations.md](installations.md).

Kentucky is tier 3, a member of the Ohio Valley League (the Southeastern Conference as its alternative), with the
`survive` agenda and the traits `mining`, `federal_installation` and `jim_crow` (data/blocs.toml); this tree adds
`machine` for the Laffoon and Rhea organisation (section 8). It starts democratic under Governor A. B. "Happy" Chandler
with three state spirits: Three Weeks In, Bloody Harlan and The Mechanized Cavalry (data/ideas/start_KTY.toml). Its
election falls on 7 November 1939 (data/politics.toml); its dispute is the Ohio River Line with Indiana
(data/disputes.toml); Fort Knox is in Washington's property register and in the installations list
(data/washington.toml, data/installations.toml); the 1st Cavalry (Mechanized) is its own division (data/forces.toml).
The map splits the state into the Bluegrass and Northern Kentucky (369, the capital), Louisville and the Falls (1158,
with Fort Knox), the Eastern Coalfield (1159) and Western Kentucky (1106).

**The idea of the tree.** Chandler took the oath on 10 December 1935 with a fresh mandate and a government of 133 boards
still run by his enemies' appointees [KTY 2][KTY 4]. In Harlan County the operators' deputies have had an unbroken run
since 1931 (KTY sections 5 and 10). At Fort Knox sits the only mechanised regiment on the continent, whose officers are
not Kentuckians [KTY 28][KTY 29]. And the state's own history offers the best precedent in the mod for standing apart
from everyone: the armed neutrality of May 1861 [KTY 49]. The motto on the seal, "United we stand, divided we fall", is
the irony the tree is built around (KTY section 7).

## 1. What Kentucky keeps and what it replaces

| Shared area | For Kentucky | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by United We Stand: four Kentucky paths | The dossier names a real governor, a real machine, and the real coalfield material on both sides (KTY sections 2, 5 and 10) |
| Economy (20) | **Kept**, less Feed the Organisation, with Bourbon, Burley and the River beside it | The Great Collapse answer is shared; distilling, tobacco, Armco and the L&N are Kentucky's own (KTY section 3) |
| Military (17) | **Kept**, with Iron Horses at Fort Knox beside it | Fort Knox and the mechanised regiment are Kentucky's standout asset (KTY section 4) |
| Foreign policy (13) | **Kept**, less Armed Neutrality and Old Claims, with the Neutral Commonwealth beside it | The 1861 neutrality replaces the generic one; the Ohio River Line replaces the generic claim |
| Agendas (15) | **Kept** | Driven by tools/agendas.py; Kentucky's `survive` agenda opens Weather the Storm |

Kept from the shared tree: the recovery chain, scrip or gold and the state bank, the factories and research, the mining
boom (the trait), the Guard and the air service, Seize the Federal Installations (the trait; Fort Knox), the bloc
focuses, Answer Washington. Hidden: Feed the Organisation (the Organisation has its own path), Armed Neutrality and Old
Claims. Farm Relief, the ports, Coal and Steel, oil and the navy stay hidden by their own trait conditions.

Size: 72 new focuses and about 39 shared ones visible to Kentucky, about 111 in all, within the standards' 80 to 120.
The four exclusive political paths, the three-way coalfield choice, the colour line, the choice of alignment and the
choice over the river keep one game to about half.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. Movement strengths are the variables `dsa_mv_<id>`
(movements.md). The AI's default path follows the history as the lore bends it: Chandler's reorganisation, the Guard
in Harlan on the miners' side as in September 1935, the end of public hanging, Fort Knox paid and kept, and an Ohio
Valley alignment by consent.

### 2.1 United We Stand (politics, 28)

The root replaces The Union Is Gone. Four mutually exclusive paths, each of six or more focuses. Every takeover removes
**Three Weeks In**; on the democratic path the Reorganization Act removes it.

| Focus | Effect | Source |
| --- | --- | --- |
| **United We Stand** (root, 5) | 50 PP, +5% stability | the seal's motto (KTY section 7) |

**Chandler's Commonwealth (democratic).** The AI's default.

| Focus | Effect | Source |
| --- | --- | --- |
| Chandler's Commonwealth | +10% democratic, movement boost | Chandler, inaugurated 10 December 1935 [KTY 2] |
| One Hundred and Thirty-Three Boards (5) | Removes Three Weeks In; event *One Hundred and Thirty-Three Boards* (the tax choice) | the 1936 Reorganization Act, 133 boards cut to 22 [KTY 2] |
| Pay Off the Warrants | 75 PP, +3% stability | warrants at 40 percent of receipts in 1932; Chandler paid down the debt [KTY 2][KTY 4] |
| The Highway Commission | Infrastructure +1 in the Eastern Coalfield; the machine's government turns reformer | the highway commission as the main prize of patronage, taken from Ben Johnson for Rhea [KTY 4] |
| The Senator Comes Home | +5% democratic, -25 PP | Barkley, with no Senate to sit in (KTY section 2) [KTY 14] |
| A Constitution for the Commonwealth | Democratic government with elections; spirit The Commonwealth Constitution (+10% stability, +5% PP gain) | the dossier's constitutional convention (KTY section 10); invented |
| A Second Term (choice) | 50 PP, -3% democratic; the term rule is lifted | the one-term limit [KTY 4] |
| One Term and Home (choice) | +5% stability; in 1939 the lieutenant governor or the Republicans take the office (event 10) | the real succession of 1939 [KTY 13] |

**The Organisation (non-aligned): Rhea, Laffoon and the courthouse rings.** The shared machine (section 8).

| Focus | Effect | Source |
| --- | --- | --- |
| The Organisation | +10% non-aligned, movement boost | the Laffoon and Rhea organisation [KTY 4][KTY 15] |
| The Courthouse Rings | Begins the machine; 25 PP | courthouse-ring, patronage government (KTY section 2) [KTY 15] |
| Rhea's Highway Commission | Feeds the machine; infrastructure +1 in Western Kentucky; 50 PP | Rhea as Laffoon's highway commissioner [KTY 15][KTY 4] |
| Two Thousand Colonels | 25 PP; every neighbour +10 opinion | Laffoon's 2,368 honorary colonels [KTY 4] |
| The Coalition of 1934 | +5% non-aligned, +3% stability, -5% democratic | the alliance with the Republicans that passed the sales tax [KTY 4] |
| Laffoon's Sales Tax | 75 PP, -3% stability, Share Our Wealth +3 | the 3 percent tax of July 1934 [KTY 4] |
| The Sage of Russellville | Non-aligned government, no elections; Rhea leads, Chandler goes home; the machine rules; spirit The Organisation's Commonwealth (+10% PP gain, +3% stability, democratic drift -0.02) | Rhea, "the Sage of Russellville" [KTY 15]; invented |

**The State Guard Government (fascist), written critically.** No fascist organisation was found in Kentucky and none
is invented (KTY section 2). The path is the dossier's coalfield "law and order" regime: the operators' deputised
guards and a Guard that has already been used against the courts. Its leader is a collective, the Law and Order
League (the dossier's invented placeholder party), not an invented person.

| Focus | Effect | Source |
| --- | --- | --- |
| The Law and Order League | +5% fascist, movement boost | the dossier's placeholder (KTY section 2, party names) |
| The Operators' Deputies | +5% fascist, -3% stability; Industrial Unions -5 | the Harlan County Coal Operators' Association and its deputised guards [KTY 32] |
| The Guard Against the Courts | +10% war support, -5% stability | Denhardt's Guard sent into Harlan on primary day 1935 against a restraining order [KTY 4] |
| The State Guard Government | Fascist government, no elections; the League governs, Chandler leaves Frankfort; spirit The State Guard Government (+10% war support, -10% stability) | the dossier's country name (KTY section 10); invented |
| Close the General Assembly | 100 PP, -5% stability, -10% democratic | invented |
| The Oath at Fort Knox | Army experience 15, -3% stability | invented |

**The Miners' and Farmers' Commonwealth (communist).** Marginal in reality: 272 Communist votes in 1932 [KTY 41]. It
comes through the memory of the National Miners Union; the takeover is not available before 1938. Its leader is a
collective council, because the dossier could not confirm the dates or 1936 whereabouts of Jim Garland, Aunt Molly
Jackson or the Reeces (KTY section 2).

| Focus | Effect | Source |
| --- | --- | --- |
| The National Miners Union | +5% communist, movement boost | ten locals in Harlan, Bell and Knox, 1931 and 1932 [KTY 32] |
| The Soup Kitchens | +5% communist | the union's soup kitchens [KTY 32] |
| Harry Simms | +10% communist, -5% stability | the organiser shot by a deputy in February 1932 [KTY 34] |
| The Dreiser Hearings | Not before 1937; +5% communist, -3% stability | the writers' hearings and the syndicalism indictments [KTY 36] |
| The Miners' and Farmers' Commonwealth | Not before 1938; communist government, no elections; the council governs, Chandler leaves the state | the dossier's country name (KTY section 10); invented |
| The Councils Run the Mines | Shared Workers' Commonwealth spirit; removes Bloody Harlan; -5% stability | invented |

### 2.2 Which Side Are You On? (the coalfield, 8)

The dossier's branch of that name (KTY section 10). Each of the three choices removes **Bloody Harlan**. Under the
portrayal rules the operators' choice costs more than it yields: no production bonus of any kind comes from repression.

| Focus | Effect | Source |
| --- | --- | --- |
| Bloody Harlan (root) | 25 PP | KTY section 5 |
| The Guard for the Miners (choice) | -75 PP; spirit The Union in Harlan (+5% local resources, +5% stability); Industrial Unions +5 | the Guard sent in on the miners' side on 29 September 1935 [KTY 32] |
| A Coal Commission (choice) | -50 PP; spirit The Coal Commission (+10% local resources, -5% PP gain) | state arbitration; invented |
| The Operators' Peace (choice) | 50 PP; spirit The Garrisoned Coalfield (-10% local resources, -5% recruitable population, -5% stability, -5% monthly population) | the deputised mine guards and the evictions [KTY 32]; written as a cost |
| Disarm the Deputies | Needs the Guard or the Commission; -25 PP, +3% stability, Industrial Unions +5 | company-paid deputies (KTY section 4) [KTY 32] |
| Across the Tug Fork | West Virginia +15 opinion; Industrial Unions +5 | the same coalfield and the same union (KTY section 8) |
| A State Police | Event *A State Police for Kentucky*; removes The Garrisoned Coalfield | the 1948 State Police on the Pennsylvania model [KTY 52], moved earlier |
| The Western Field | Coal +6 in Western Kentucky | the Western coalfield [KTY 51] |

### 2.3 The Colour Line (sensitive history, 7)

Charles W. Anderson Jr.'s real legislative record is the reform side; repeal of the Day Law is invented, thirty years
early (KTY section 10). Entrenchment is penalty-only.

| Focus | Effect | Source |
| --- | --- | --- |
| The Day Law (root) | 25 PP | the 1904 law aimed at Berea [KTY 45][KTY 46] |
| End Public Hanging | -25 PP, +3% stability, Civil Rights +5 | Senate Bill 69, carried in the House by Anderson [KTY 44] |
| Out-of-State Tuition | -25 PP, +2% stability, Civil Rights +5 | the 5,000 dollars a year under Chandler [KTY 2][KTY 42] |
| Black Units in the Guard | 1,000 manpower, -2% stability, Civil Rights +5 | Anderson's campaign for them [KTY 42] |
| Equal Pay for Teachers | -50 PP, +3% stability, Civil Rights +5 | Anderson's record [KTY 42] |
| Open the State Universities | Not on a fascist government; Civil Rights +15, -5% stability (-10% if Entrenchment was held); removes Entrenchment; spirit The Open Universities (+3% research speed) | the Day Law stood until 1966 [KTY 53]; invented |
| Entrenchment | 50 PP; Civil Rights -15; spirit Entrenchment (-10% monthly population, -10% recruitable population, -5% stability); closed once the universities are opened | Corbin, 1919, and the Night Riders (KTY section 9) [KTY 48][KTY 73]; written as a cost |

### 2.4 Bourbon, Burley and the River (economy, 9)

Hangs off Charter a State Bank and Reopen the Mills.

| Focus | Effect | Source |
| --- | --- | --- |
| The Stills Fire Again | Spirit The Whiskey Excise (+5% PP gain, +2% stability) | distilling restarting after repeal; the whiskey excise [KTY 2][KTY 54] |
| The Seventh Street Road | One civilian factory in Louisville | the distillery cluster that became Shively [KTY 54] |
| The Burley Pool | -50 PP, +3% stability | burley at 4.61 dollars a hundredweight [KTY 39] |
| Brown and Williamson | Event *The Colonel from London* (British credit) | British American Tobacco's Louisville plant [KTY 56] |
| Armco at Ashland | Steel +4 in the Eastern Coalfield | the Ashland Works [KTY 11] |
| Ashland Oil | Oil +2 in the Eastern Coalfield | Ashland Oil and Refining; volumes not found [KTY 11] |
| The Louisville and Nashville | Infrastructure +1 in Louisville and in the Eastern Coalfield | the L&N and its coal branches [KTY 57] |
| The Ford Plant | Not before 1938; 150 trucks | Ford's Louisville plant [KTY 53] |
| Rubbertown | Not before 1941; synthetic refinery in Louisville | Rubbertown's synthetic rubber [KTY 53] |

### 2.5 Iron Horses at Fort Knox (military, 10)

Beside the kept Guard branch (KTY section 10, branch *Iron Horses at Fort Knox*).

| Focus | Effect | Source |
| --- | --- | --- |
| Fort Knox Is Kentucky's | Needs The Guard Answers to the State; reopens Fort Knox (installations), army experience 15; tooltip on Washington's claim | Fort Knox [KTY 28] |
| Pay the Regulars | -75 PP; swaps The Mechanized Cavalry for The Iron Horses (the consumer goods cost goes, +5% armour attack) | the regulars who stay where they can be paid (lore); the 1st Cavalry (Mechanized) [KTY 29][KTY 62] |
| Send for Van Voorhis | Recruits Van Voorhis as theorist; -50 PP | in Hawaii on 1 January 1936 [KTY 30] |
| An Armour School | Armour research bonus, land doctrine -25% once | the Armored Force School of 1940, years earlier [KTY 28] |
| The Harrodsburg Tankers | Army experience 10, 20 light tanks | the 38th Tank Company [KTY 24] |
| The 149th and the 138th | Army experience 10, 1,000 infantry equipment | the Guard's infantry and artillery regiments [KTY 22][KTY 23] |
| Godman and Bowman Fields | Needs A State Air Service; air base +1 in Louisville, air experience 15 | Godman Field and Bowman Field [KTY 31][KTY 58] |
| Kansas Wants Its Horses Back | Offer to Kansas over the 13th Cavalry; if accepted, army experience 15 and +25 opinion both ways | the regiment that came from Fort Riley [KTY 28][KTY 31]; dossier event 7 |
| The First Armored Division | Not before 1939; army experience 25, armour research bonus; event 6 does not fire | the 1st Armored Division of 15 July 1940 [KTY 71] |
| The Vault at Fort Knox | Not before 1937; spirit The Depository (+10% trade opinion, +5% PP gain); Washington -10 opinion | the real depository of 1936 [KTY 28]; the dossier's optional vault |

### 2.6 The Neutral Commonwealth (foreign, 10)

Beside the kept foreign branch: the three alignments the dossier offers (KTY section 10, *United We Stand*).

| Focus | Effect | Source |
| --- | --- | --- |
| Seven Neighbours (root) | 25 PP | the seven borders (KTY section 8) |
| The Neutrality of 1861 (choice) | Not in a faction; spirit Armed Neutrality of 1861 (+10% core defence, +5% stability, -5% war support, -10% trade opinion) | Magoffin's proclamation of 20 May 1861 [KTY 49] |
| The Upper South (choice) | Virginia and Tennessee +15 opinion | Chandler's mentor, Harry Byrd [KTY 2] |
| The Ohio Valley (choice) | Indiana and Ohio +15 opinion | the 38th Division and Cincinnati's Kentucky bank [KTY 25][KTY 8] |
| Guard the Bridges | Needs Neutrality; army experience 10, +5% war support | the bridges at Louisville, Covington, Newport and Paducah (KTY section 8) |
| Byrd's Counsel | Needs the Upper South; offer to Virginia: non-aggression pact, +25 opinion | [KTY 2] |
| Cincinnati's Kentucky Bank | Needs the Ohio Valley; Ohio +10 opinion, infrastructure +1 in the Bluegrass | Covington and Newport [KTY 8][KTY 12] |
| The River Is Kentucky's (choice) | Not before 1937; shared Prepared Claims spirit; tooltip to the Disputes decisions | the 1792 line on the far bank [KTY 51]; `ohio_river` |
| An Ohio River Commission (choice) | Offer to Indiana: if accepted, the Ohio River Line is settled as by compact for three years, a non-aggression pact, +25 opinion | invented |
| Delegates to Columbus | Ohio has proclaimed the Restoration, and we do not recognise Washington; recognises Columbus | Ohio's Columbus Restoration (tools/columbus.py) |

No focus takes territory or gives a war goal.

## 3. Spirits

New spirits in data/ideas/KTY.toml: The Commonwealth Constitution, The Organisation's Commonwealth, The State Guard
Government, The Union in Harlan, The Coal Commission, The Garrisoned Coalfield (way out: A State Police), Entrenchment
(way out: Open the State Universities), The Open Universities, The Whiskey Excise, British Credit (two years), The Iron
Horses, The Depository, Armed Neutrality of 1861.

Changes to the starting spirits (data/ideas/start_KTY.toml), because Kentucky no longer sees the shared politics branch:
**Three Weeks In** is removed by One Hundred and Thirty-Three Boards or by any of the three takeovers; **Bloody
Harlan** by any of the three coalfield choices or The Councils Run the Mines; **The Mechanized Cavalry** is swapped by
Pay the Regulars.

## 4. Events

In data/events/KTY.toml (namespace `dsa_kty`). The six history-library events (data/history/KTY.toml) move here and the
library file goes; the dossier's own event proposals add three more.

1. **One Hundred and Thirty-Three Boards** (from the focus; formerly history 1): push the whole bill through or cut the
   boards and keep the sales tax [KTY 2].
2. **The General and the Injunction** (20 January 1936): the officers who occupied Harlan against a court order.
   Prosecute (-50 PP, +3% democratic), let Laffoon's pardons stand (+25 PP, -2% stability), or recall Denhardt to the
   high command (Denhardt arrives; +3% fascist) [KTY 4][KTY 17]. Dossier event 1.
3. **The Denhardt Affair** (November 1936, only if Denhardt was recalled): he is charged with the murder of Verna Garr
   Taylor; both options remove him from the government [KTY 17]. Dossier event 3. The killing of September 1937 is not
   shown.
4. **The Warrant from Owensboro** (6 August 1936; formerly history 2): unchanged. No reward for letting the hanging
   proceed [KTY 44].
5. **The River Rises** (24 January 1937; formerly history 3), now with a third option: ask Indiana and Ohio for boats
   (an offer each player decides) [KTY 7][KTY 10][KTY 20].
6. **An Armored Force at Fort Knox** (10 July 1940; formerly history 4), only if The First Armored Division is not
   done [KTY 28][KTY 29].
7. **Louisville Goes to War** (1942, at war; formerly history 5) [KTY 53].
8. **A State Police for Kentucky** (from A State Police; formerly history 6, dated 1948) [KTY 52].
9. **The Colonel from London** (from Brown and Williamson): British credit against the leaf crop, or decline [KTY 56].
   Dossier event 6.
10. **The Term Runs Out** (1 October 1939, democratic, Chandler leading, the term rule not lifted): Keen Johnson takes
    the oath (given the leader role by `add_country_leader_role`), King Swope carries the state, or the convention is
    called to let Chandler stand again (-10% stability, -5% democratic) [KTY 13][KTY 66].
11. Offers and replies: Kansas over the 13th Cavalry, Virginia (Byrd's Counsel), Indiana (the river commission), the
    flood boats to Indiana and Ohio. The other player always decides.

Dated events: 2, 3, 4, 5, 6, 7 and 10, one above the standards' six; the exception is written down here, because events
2 and 3 are the dossier's own proposals and the other five were already in the history library.

## 5. Characters

New entries only (data/characters/KTY.toml is append-only tonight; section 9): King Swope (democratic, conservatism,
arrives by event 10) [KTY 3][KTY 66]; the Law and Order League (fascist collective, the dossier's placeholder); the
Miners' and Farmers' Council (communist collective); Henry H. Denhardt (high command, arrives by event 2) [KTY 17];
Daniel Van Voorhis (theorist, arrives by Send for Van Voorhis) [KTY 30]. Thomas S. Rhea already exists with
`recruit = false` and is brought in before promotion. Keen Johnson keeps his entry; event 10 gives him a leader role.

## 6. Budget

Factories: 7 from the kept shared economy (Reopen the Mills 2, Industrial Expansion 1, A State Arsenal 2, Arsenal of
the State 2), the Seventh Street Road 1 and Louisville Goes to War 1 (military, at war only): 9, within tier 3's 8 to
10. Research bonuses: armour twice (An Armour School, The First Armored Division), land doctrine (the school), the
Open Universities spirit: 4, under the budget of 7; Kentucky's niche is armour, not research. Free war goals or claims:
none; one prepared-claims spirit. Defence: medium (Armed Neutrality, Guard the Bridges).

## 7. Layout

Columns as Kentucky sees them, with every pair on a row at least two columns apart: United We Stand 0 to 14, Which Side
Are You On? 17 to 21, the Colour Line 23 to 27, the kept economy moved right by 13 (31 to 43; the hidden machine focus
holds 34) with Bourbon, Burley and the River 45 to 53, the kept military moved right by 19 (55 to 65; the hidden navy
holds 65) with Iron Horses at Fort Knox 67 to 75, the kept foreign policy moved right by 28 (77 to 90) with the Neutral
Commonwealth 92 to 100, and the agendas moved right by 37 (102 to 120).

## 8. Shared mechanics

- **Machine politics.** Kentucky gains the `machine` trait and a named machine in data/machines.toml: the Laffoon and
  Rhea organisation, boss Thomas S. Rhea, seat Russellville, strength 35 (beaten in the 1935 run-off, still holding the
  courthouses) [KTY 4][KTY 15]. The Courthouse Rings begins it, Rhea's Highway Commission feeds it, the Sage of
  Russellville makes it the government, the Highway Commission (democratic) turns the government reformer, and the
  fascist and communist takeovers break it.
- **Federal installations.** Fort Knox Is Kentucky's reopens Fort Knox without the political power. Washington's claim
  on Fort Knox and the bullion (from 11 January 1937) is unchanged; The Vault at Fort Knox only gives the state a reason
  to want the claim refused.
- **Movements, strikes and blocs** through the shared effects. The coalfield choices move Industrial Unions.
- **Disputes.** The Ohio River Line: pressed through the shared Disputes decisions, or closed for three years by the
  commission offer, which sets `dsa_dsp_ohio_river_settled` as Michigan's and Illinois's offers do.
- **Columbus.** Ohio's Envoys to the Valley and its river commission (dsa_ohi.7, dsa_ohi.14) reach Kentucky as before;
  Delegates to Columbus is Kentucky's own way to recognise the Restoration.
- **Foreign patrons.** Kentucky is a channel for Britain (data/patrons.toml); The Colonel from London is its flavour.

## 9. Decided, and open

1. **No invented leaders.** The fascist and communist governments are collectives, as the dossier asks (KTY section 2).
2. **Denhardt** appears only if the player recalls him, and the murder charge of November 1936 removes him. The shooting
   of September 1937 is left out.
3. **Keen Johnson** is made a leader by effect, because the character files were append-only during the night's
   parallel work; folding the role into his entry is a tidy-up for later.
4. **Not built:** the dossier's Coal Counties tracker (a unique mechanic), the repeatable Bomb at Harlan crisis chain,
   the Kentucky Bend, a river flotilla, Bruce Palmer (unverified) and Adna Chaffee (no dates in the dossier).
5. **Portraits** for everyone but Chandler: the people pass.
