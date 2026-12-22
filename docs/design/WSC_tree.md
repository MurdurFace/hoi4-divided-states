# The Wisconsin focus tree

Status: **first version built (0.10), untested in game.** In data/focus/WSC.toml, with spirits in data/ideas/WSC.toml,
events in data/events/WSC.toml and characters in data/characters/WSC.toml. Sources: the Wisconsin dossier
[docs/research/us/WSC.md](../research/us/WSC.md), cited below as [WSC n] for its numbered sources and "WSC section n"
for its sections. Rules: [standards.md](../standards.md), [lore.md](../lore.md), [blocs.md](blocs.md). Models:
[ILL_tree.md](ILL_tree.md), [GRG_tree.md](GRG_tree.md), and Indiana's tree built beside it ([IDN_tree.md](IDN_tree.md)).

Wisconsin is tier 2 (WSC section 3), home bloc the Cooperative Commonwealth (led by Minnesota), alternative the Great
Lakes Council, agenda `build_bloc`, trait `farm_unrest` (data/blocs.toml). It starts democratic under Governor Philip
F. La Follette of the Wisconsin Progressive Party (democratic 76, communist 10, non-aligned 8, fascist 6) with three
state spirits, The Wisconsin Idea, Four Parties, No Majority and Dairyland in Revolt (data/ideas/start_WSC.toml). Its
elections fall in November 1936, 1938 and 1940; its dispute is the Green Bay Islands with Michigan
(data/disputes.toml); it shares the 32nd Division with Michigan (data/shared_divisions.toml) and sides with the lake
states against the Chicago diversion (data/foreign.toml). The map splits it into South and West (394, the capital),
Milwaukee and the Lakeshore (1186), Green Bay and the Door (1187) and The North (1188, with the Gogebic ore).

**The idea of the tree.** Wisconsin is the one state governed by a real third party: the La Follettes' Progressives,
founded at Fond du Lac in May 1934, with a governor who has no majority in either house of a four-party legislature
(WSC sections 1 and 5) [WSC 2][WSC 3][WSC 4]. Milwaukee has had a Socialist mayor for twenty years [WSC 11]; the
dairy country fought the Guard with milk on the roads in 1933 [WSC 9]; Kohler's deputies killed two strikers in 1934
and no labour board ever settled it [WSC 12]. And Philip La Follette really did, in 1938, launch a national party at a
staged rally under an emblem his critics compared to a swastika [WSC 3]. The tree asks whether the Progressive
laboratory stays a democracy, becomes one man's movement, or is captured from the left or the right; and what the
state does with its cooperatives, its farm revolt and its engineering shops.

## 1. What Wisconsin keeps and what it replaces

| Shared area | For Wisconsin | Why |
| --- | --- | --- |
| Politics (26 focuses) | **Replaced** by One Party or Four: four Wisconsin paths, each forking once | The dossier names real people and real parties for every path (WSC section 2) |
| Economy (20) | **Kept**, with The Works Authority beside it | Farm Relief stays (Wisconsin has `farm_unrest`) and still removes Dairyland in Revolt |
| Military (17) | **Kept**, less the three air focuses, with Mitchell's Air Service and the Red Arrow beside it | Billy Mitchell is a Milwaukee man (WSC section 2) |
| Foreign policy (13) | **Kept**, with The Lakes and the Range beside it | Old Claims stays: it presses the Green Bay Islands |
| Agendas (15) | **Kept** | Driven by tools/agendas.py |

Hidden shared focuses: A State Air Service (with Pursuit and Attack Squadrons). Feed the Organisation, the ports,
mining, oil, Coal and Steel and the navy stay hidden by their own trait conditions.

Size: 80 new focuses and about 37 shared ones visible, about 117 in all. The four exclusive political paths, the fork
inside each, the three-way milk choice, the three-way Kohler choice, the choice over Green Bay and the choice over
Chicago keep one game to about half.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. Movement strengths are the variables `dsa_mv_<id>`. The
AI's default path follows the history as the lore bends it: the Progressives govern in coalition with the Socialists
and the Federation, a state milk board settles the dairy country, Kohler goes to state arbitration, the Works
Authority is renewed, and Wisconsin looks to Minnesota's Cooperative Commonwealth.

### 2.1 One Party or Four (politics, 31)

The root replaces The Union Is Gone. Every path's turning point removes **Four Parties, No Majority**.

| Focus | Effect | Source |
| --- | --- | --- |
| **One Party or Four** (root, 5) | 50 PP, +5% stability | the 1935 legislature: 45 Progressives, 35 Democrats, 17 Republicans and 3 Socialists in the Assembly, a Democratic plurality in the Senate [WSC 2] |

**Forward (democratic).** The AI's default.

| Focus | Effect | Source |
| --- | --- | --- |
| Forward | +10% democratic, movement boost | the state motto (WSC section 7); the Progressive Party of 19 May 1934 [WSC 4] |
| The Capital Times | 50 PP; +3% stability | Evjue's paper and radio station, chairman of the founding convention [WSC 23] |
| A Seat for Robert | +5% stability; 25 PP | Robert La Follette Jr., re-elected in 1934, with no Senate left to sit in (WSC Verification) [WSC 24] |
| **The fork** (choice of two) | | |
| Forward Together | Not before the November 1936 election; Four Parties removed; spirit Forward Together (+5% stability, +10% PP gain); Socialists and Federation +Farmer-Labor 5 | the Progressive-Socialist-Federation coalition of the dossier (WSC section 10) [WSC 11][WSC 21]; La Follette's 46.4 percent in 1936 [WSC 3] |
| The Stalwart Restoration | Not before the November 1936 election; Four Parties removed; Heil leads (a leader role added to his advisor entry); La Follette retires; spirit The Stalwart Restoration (+5% stability, +5% factory output, -5% PP gain) | Heil, Wiley and Kohler; Heil's real victory of 1938 [WSC 25][WSC 27][WSC 28] |
| Hoan's Milwaukee | Needs Forward Together; +3% stability; infrastructure +1 in Milwaukee | twenty years of clean, debt-averse municipal government; Garden Homes [WSC 11] |
| The Special Session | Needs Forward Together; 100 PP; -5% stability; Evjue's paper objects | La Follette forced his programme through the 1937 special session, alienating Evjue [WSC 3][WSC 23] |
| Kohler's Village | Needs the Stalwart Restoration; 50 PP; Business Federation +5 | Kohler Sr.'s model company village [WSC 27] |
| Heil's Shops | Needs the Stalwart Restoration; one civilian factory in Milwaukee | the Heil Company, steel fabrication [WSC 25] |

**The National Progressives (non-aligned).** The elected reformer sliding into personal rule, with Evjue and the
Federation as the opposition he really had [WSC 3][WSC 21]. Not fascist.

| Focus | Effect | Source |
| --- | --- | --- |
| The Steamroller | +10% non-aligned, movement boost | bills driven through without debate, 1935 and 1937 [WSC 3][WSC 4] |
| The Finance Authority's Board | 75 PP; -3% stability | the governor-appointed Wisconsin Finance Authority of the Works Bill [WSC 3] |
| Immell's Men | +5% war support; army experience 10 | Immell, adjutant general from 1923, later the NPA's national director [WSC 8] |
| The Ushers in Football Sweaters | +10% non-aligned; -3% stability | the staged Madison rally, 3,500 present [WSC 3] |
| **The fork** (choice of two) | | |
| The Cross in the Circle | Not before 1938; non-aligned government, no elections; La Follette leads as a despot; Four Parties removed; spirit The National Progressives (+15% PP gain, -5% stability, democratic drift -0.02); event 5 does not fire | the National Progressives of America, launched spring 1938 [WSC 3]. Invented as a government |
| The Adjutant General's Authority | Non-aligned government, no elections; Immell arrives and leads; La Follette retires; Four Parties removed; spirit The Wisconsin Authority (+5% stability, +10% war support, -10% PP gain) | Immell, soldier-administrator and the governor's man [WSC 8]; the dossier's "Wisconsin Authority" (WSC section 10). Invented |
| Forward, March | Army experience 15; 3,000 manpower; -3% stability | invented |

**The Free State (fascist), written critically.** No fascist party of any size existed; the Bund had perhaps 500
members and the German-American societies threw it out (WSC section 2) [WSC 17]. A fringe forced on a hostile
German-American majority, the weakest path.

| Focus | Effect | Source |
| --- | --- | --- |
| The Friends of New Germany | +5% fascist, movement boost | the Milwaukee branch from 1933 [WSC 17] |
| Froboese's Midwest | +5% fascist; The Far Right +5; -3% stability | Froboese, the Bund's Midwest leader [WSC 17] |
| Camp Hindenburg | Not before 1937; army experience 5; The Far Right +5; event 3 does not fire | the uniformed youth camp near Grafton, summer 1937 [WSC 17] |
| Silence the Federation | -5% stability; spirit The Flight from Milwaukee (monthly population -10%, factory output -5%), which no focus removes; Illinois, Minnesota and Michigan -20 opinion | Hofmann's federation and the Jewish residents the Bund harassed [WSC 17]; written as a cost |
| The Free State of Wisconsin | Needs fascism above 30 percent or in government; fascist government, no elections; Froboese leads; La Follette leaves the state; Four Parties removed; spirit The Free State (+10% war support, -10% stability) | the dossier's Free State (WSC section 10). Invented |
| The Bund's Guard | Army experience 10; 2,000 manpower; -5% stability | invented |

**Production for Use (communist slot).** Two ends: the Federation's cooperative commonwealth, or the party's
workers' and farmers' republic through the factory unions (WSC section 10). Not before 1938.

| Focus | Effect | Source |
| --- | --- | --- |
| Production for Use | +5% communist, movement boost | the Farmer-Labor Progressive Federation of 30 November 1935 [WSC 21] |
| The Federation's Thirty-Five | +5% communist; Farmer-Labor +5 | 27 assemblymen and 8 senators affiliated [WSC 21][WSC 22] |
| The Sixth of March | +5% communist; The Communist Left +5; -3% stability | the 1930 unemployed demonstration in Milwaukee [WSC 18] |
| Dennis Comes to Milwaukee | +5% communist | Eugene Dennis, state secretary from 1935 [WSC 18][WSC 20] |
| The Shop Committees | Not before 1937; +10% communist; Industrial Unions +5 | Local 248 at Allis-Chalmers [WSC 18] |
| **The fork** (choice of two) | | |
| The Cooperative Commonwealth | Not before 1938; communist government, no elections; Amlie leads (a leader role added to his advisor entry); La Follette leaves; Four Parties removed; spirit The Cooperative Commonwealth (+5% stability, consumer goods -5%, -5% PP gain) | Amlie and the Federation's production for use [WSC 21][WSC 22]; the dossier's country name. Invented |
| The Workers' and Farmers' Republic | Not before 1938; communist government, no elections; Dennis arrives and leads; La Follette leaves; Four Parties removed; shared Workers' Commonwealth spirit | the dossier's harder variant under Dennis (WSC section 10). Invented |
| Meta Berger's School Board | 25 PP; Civil Rights +5 | Meta Berger, Milwaukee school board, who worked in coalitions with the party [WSC 18] |

### 2.2 The Other Wisconsin (flavour, 9)

Open on every path but the Free State, each item a cost in political power or stability (WSC section 9 and section
10, branch 5).

| Focus | Effect | Source |
| --- | --- | --- |
| The Other Wisconsin (root) | 25 PP | WSC section 9 |
| The Menominee Forest | Civil Rights +5; +2% stability | the reservation clear-cut by federal foresters until 1926 [WSC 51] |
| The 1934 Claim | Needs the Forest; -75 PP; Civil Rights +5; +3% stability | the Menominee suit against the United States, a federal liability the state takes on (WSC Verification) [WSC 51] |
| A Land Base for the Ho-Chunk | -50 PP; Civil Rights +10 | removed up to thirteen times, no reservation in 1936 [WSC 50] |
| Repeal the 1913 Law | -25 PP; Civil Rights +5; +2% stability | 1,823 sterilised, at its height in the mid-1930s [WSC 48] |
| Columbia Building and Loan | 25 PP; Civil Rights +5 | the Halyards' building and loan, mortgages for Black Milwaukee [WSC 49] |
| Open the Shops | Needs Columbia; -50 PP; Civil Rights +10; 1,000 manpower; -3% stability | last hired, first laid off, a ghetto of a few blocks [WSC 49] |
| The Federation's Stand | Not on the Free State; The Far Right -5; 25 PP | Hofmann's federation banned the swastika flag in 1935 [WSC 17] |
| The Archbishop's Relief | +3% stability; Social Justice -5 | Stritch put relief before his burnt cathedral, and opposed Coughlin [WSC 29] |

### 2.3 Dairyland and the Lakeshore (the starting crisis, 10)

The farm revolt and the factory strikes. Each milk choice removes **Dairyland in Revolt** (as Farm Relief does). No
option rewards violence: Immell's Guard pays in order and costs stability and Farmer-Labor's anger.

| Focus | Effect | Source |
| --- | --- | --- |
| Milk on the Roads (root, 5) | 25 PP | the three milk strikes of 1933 [WSC 9] |
| **The milk** (choice of three) | | |
| Side with the Pool | -50 PP; Farmer-Labor +5; spirit The Pool's Price (+3% stability, -5% PP gain) | Singler's Cooperative Milk Pool [WSC 9] |
| A State Milk Board | -75 PP; spirit The Milk Board (+5% stability, +5% consumer goods) | the farmers against the dealers and the two-price system (WSC section 5) [WSC 9]; invented |
| Immell's Guard | 50 PP; -5% stability; Farmer-Labor -5, The Communist Left +3 | the Guard's bayonets and tear gas at Durham Hill [WSC 8][WSC 9]; the historical side |
| The Cooperative Creameries | Needs the Pool or the Board; +3% stability; infrastructure +1 in South and West | the cooperative milk pool and the Federation's cooperative ownership [WSC 9][WSC 21] |
| Chapter 20 | Spirit Unemployment Reserves (+5% stability, -3% factory output) | the first unemployment compensation law, January 1932, benefits from July 1934 [WSC 54][WSC 63] |
| **Kohler** (choice of three) | | |
| Back the Union | -50 PP; Industrial Unions +10; Business Federation -5 | the AFL federal union of 1933 [WSC 12] |
| Back the Company | 50 PP; spirit The Company Village (+5% factory output, -5% stability, communist drift +0.02) | Kohler's company union and its deputies [WSC 12][WSC 27] |
| State Arbitration | -75 PP; Industrial Unions +5; +3% stability | no federal board in the lore (WSC section 5); invented |
| Local 248 | Needs Back the Union or Arbitration; Industrial Unions +5; event 2 does not fire | Allis-Chalmers, 1937 [WSC 18] |

### 2.4 The Works Authority (economy, 10)

Hangs off the kept economy's Issue State Scrip and Reopen the Mills.

| Focus | Effect | Source |
| --- | --- | --- |
| The Works Authority | Needs Issue State Scrip; spirit The Works Authority (+10% construction speed, -3% stability) | the Works Bill's Finance Authority and its 100 million dollars of notes, passed in the lore (WSC section 10) [WSC 3] |
| The Senate Vote | Event 7: the Authority's renewal comes down to one vote | the real 16 to 17 defeat [WSC 3] |
| Allis-Chalmers | Industry research bonus | tractors, turbines and electrical plant [WSC 39][WSC 40] |
| Nash at Kenosha | 150 trucks | Nash Motors, Kenosha and Racine [WSC 41] |
| The Knucklehead | Motorised research bonus | Harley-Davidson's 1936 engine and its fall from 21,000 to 3,703 machines [WSC 42] |
| Four Wheel Drive | Armour research bonus | FWD's four-wheel-drive trucks at Clintonville [WSC 43] |
| The Manitowoc Yard | One military factory in Green Bay and the Door (the lakes are not sea, so no dockyard) | the yard that built the Potomac [WSC 44] |
| The Gogebic Ore | 25 PP; infrastructure +1 in the North | the Montreal mine, 802,536 tons in 1936 [WSC 45] |
| The Ore Harbour at Superior | 25 PP; infrastructure +1 in the North | Superior, a major ore-shipping harbour [WSC 55] |
| Steenbock's Foundation | Not before 1937; research bonus (industry, 50%, two uses) | the Wisconsin Alumni Research Foundation [WSC 30] |

### 2.5 Mitchell's Air Service (air, 4)

Replaces the shared air service. Mitchell is a theorist at start and dies on 19 February 1936 (event 1).

| Focus | Effect | Source |
| --- | --- | --- |
| Mitchell's Air Service | Needs The Guard Answers to the State; air experience 25 | Mitchell, prophet of the independent air arm [WSC 31] |
| The County Airport | Air base +2 in Milwaukee | Milwaukee's county airport (WSC section 4, unverified) |
| Vandenberg and Twining | Air experience 15; air doctrine research bonus | two Wisconsin-born Air Corps captains [WSC 32][WSC 33] |
| Pursuit Squadrons | Air experience 25 | invented |

### 2.6 The Red Arrow (military, 8)

| Focus | Effect | Source |
| --- | --- | --- |
| Half a Division | Needs The Guard Answers to the State; army experience 15; 1,000 infantry equipment | half the 32nd Division, its headquarters at Lansing since 1926 [WSC 15] |
| The 64th Brigade | Army experience 10 | Clemens's brigade, 127th and 128th Infantry [WSC 14][WSC 70] |
| Fish's Artillery | Artillery research bonus | Fish and the 57th Field Artillery Brigade [WSC 16] |
| The 105th Cavalry | Army experience 5; 500 manpower | the Milwaukee cavalry sent to Kohler [WSC 14] |
| Camp Williams | Army experience 10 | the Guard's permanent reservation in Juneau County [WSC 15][WSC 59] |
| Camp McCoy | 2,000 manpower; army experience 10 | the summer artillery range near Sparta [WSC 38] |
| Les Terribles | Michigan +10 opinion; army experience 10 | the division's French nickname; the 1936 assembly at Camp Custer [WSC 15] |
| The Red Arrow Field Army | Not before 1939; 5,000 manpower, army experience 25 | induction in 1940 [WSC 15] |

### 2.7 The Lakes and the Range (foreign, 8)

| Focus | Effect | Source |
| --- | --- | --- |
| The Sister State | Minnesota +15 opinion | Farmer-Labor Minnesota, the Federation's model [WSC 21] |
| **Green Bay** (choice of two) | | |
| A Commission for the Islands | Offer to Michigan: if accepted, the Green Bay dispute is settled as by compact for three years and both gain +25 opinion; Michigan decides | `green_bay` in data/disputes.toml; the ruling that never came (WSC section 8) [WSC 47]. Invented |
| The Peninsula Question | +3% war support; Michigan -15 opinion | the Upper Peninsula joined by land to Wisconsin (WSC section 8, geography only) |
| The Gogebic Range | Needs the Commission; Michigan +10 opinion; 25 PP | the shared iron range [WSC 45] |
| **Chicago** (choice of two) | | |
| The Lake States' Suit | Canada +10, Illinois -10 opinion; +3% war support | Wisconsin led the lake states against the Chicago diversion (WSC section 8, unverified); `chicago_diversion` in data/foreign.toml |
| Chicago's Milk Shed | Illinois +15 opinion; +3% stability | Chicago, the overbearing market for Wisconsin milk [WSC 9] |
| The Minister to Norway | Norway +15 opinion; 25 PP | Schmedeman's eight years as minister to Norway [WSC 26] |
| The Traitor State Remembers | Not on the Free State; Britain +10 opinion; Germany -10 opinion | the hostile wartime nickname, and the German majority that rejected the Bund [WSC 54][WSC 17] |

## 3. Spirits

New in data/ideas/WSC.toml: Forward Together, The Stalwart Restoration, The National Progressives, The Wisconsin
Authority, The Flight from Milwaukee (a lasting cost of the Free State), The Free State, The Cooperative Commonwealth,
The Pool's Price, The Milk Board, Unemployment Reserves, The Company Village and The Works Authority.

Changes to the starting spirits (data/ideas/start_WSC.toml): **Four Parties, No Majority** is removed by the seven
turning points; **Dairyland in Revolt** by Farm Relief and the three milk choices. The Wisconsin Idea is unchanged.

## 4. Events

All six 0.9 historical events move into data/events/WSC.toml (namespace `dsa_wsc`), so data/history/WSC.toml is
removed.

1. **Billy Mitchell Is Dead** (19 February 1936): Mitchell retires as a theorist; a state funeral and an air service
   in his name, or honour without the money [WSC 31]. From the history library.
2. **The Union at Allis-Chalmers** (spring 1937, unless Local 248 is done) [WSC 18]. From the history library.
3. **Camp Hindenburg** (August 1937, not on the Free State) [WSC 17]. From the history library.
4. **Riot at the Bund Rally** (February 1938, not on the Free State) [WSC 17]. From the history library.
5. **The Cross in the Circle** (April 1938, democratic, unless the Cross in the Circle focus is done) [WSC 3]. From the
   history library.
6. **Allis-Chalmers Walks Out** (May 1945) [WSC 39]. From the history library.
7. **The Senate Vote** (from The Senate Vote): the Authority renewed by one vote, or lost [WSC 3].
8. **Milk on the Roads Again** (May 1936, while Dairyland in Revolt holds): Singler calls a new strike; send the
   Guard, or meet the pool [WSC 9][WSC 8].
9. Offer: **Wisconsin Proposes a Green Bay Commission** (to Michigan, with replies).

Seven dated events, one above the standards' six: the exception is written down because the six from the library are
kept and the milk strike is the dossier's own proposal, needed while the starting spirit stands.

## 5. Characters

- **Country leaders:** Philip F. La Follette (democratic, start; a despot after the Cross in the Circle) [WSC 3]; Julius
  P. Heil (democratic, the Stalwart Restoration; his advisor entry gains a leader role by script) [WSC 25]; Ralph M.
  Immell (non-aligned) [WSC 8]; George Froboese (fascist) [WSC 17]; Thomas R. Amlie (communist slot, the Cooperative
  Commonwealth; a leader role by script) [WSC 22]; Eugene Dennis (communist, the Workers' and Farmers' Republic)
  [WSC 20].
- **Not added:** Harry Steenbock [WSC 30]. No game advisor trait fits a biochemist (the theorist traits are all military), so his foundation is a research bonus instead of a character.
- Billy Mitchell leaves by event 1, as he died on 19 February 1936 [WSC 31].

## 6. Budget

Factories: 7 from the kept shared economy (Reopen the Mills 2, Industrial Expansion 1, A State Arsenal 2, Arsenal of
the State 2), plus the Manitowoc Yard's military factory 1 and Heil's Shops 1 on the Stalwart path: up to 9. No dockyard or naval base, since the Great Lakes provinces are not coastal in the game. No steel:
the map's 53 already looks generous beside the ore tonnage (WSC section 3). Research bonuses: 6 (industry twice,
armour, artillery, air doctrine, and motorised from the Knucklehead). Free war goals or claims: none.

## 7. Layout

The same frame as Indiana and Illinois: One Party or Four 0 to 15, The Other Wisconsin 17 to 21, Dairyland and the
Lakeshore 24 to 29, the kept economy moved right by 14 (32 to 44) with The Works Authority 46 to 54, the kept military
moved right by 20 (56 to 66) with Mitchell's Air Service 68 to 71 and the Red Arrow 73 to 79, the kept foreign policy
moved right by 35 (84 to 97) with The Lakes and the Range 100 to 106, and the agendas moved right by 46 (111 to 129).

## 8. Where Wisconsin meets other trees

- **Michigan.** A Commission for the Islands uses the dispute's own settle effect and global flag; it is not offered
  once `dsa_dsp_green_bay_settled` is set, so Michigan's Green Bay Commission (`dsa_mch.10`) and Illinois's mediation
  (`dsa_ill.7`, which reaches Wisconsin first) are not repeated. Les Terribles answers Michigan's Red Arrow focus.
- **Illinois.** The Lake States' Suit and Chicago's Milk Shed answer Illinois's envoys and Union of Equals; Wisconsin
  is Illinois's alternative member of the Great Lakes Council.
- **Minnesota.** The Sister State courts the Cooperative Commonwealth's leader; joining stays with the shared bloc
  focuses.

## 9. Open questions and later work

- MacArthur and Leahy (WSC section 2) are claimed by other dossiers; neither is used. A Letter from Manila (the
  dossier's event 8) waits for a decision on who gets MacArthur.
- The dossier's four-party legislature tracker is not built: Four Parties, No Majority and the path turning points
  carry it.
- The 1920s Klan is unresearched and has no content (WSC section 9).
- Portraits for everyone but La Follette.
