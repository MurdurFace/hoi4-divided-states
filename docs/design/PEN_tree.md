# The Pennsylvania focus tree

Status: **design written 21 December 2026; first version built (0.10), untested in game.** The fifth state tree
after Texas ([TEX_tree.md](TEX_tree.md)), Louisiana ([LOU_tree.md](LOU_tree.md)), Georgia ([GRG_tree.md](GRG_tree.md))
and Ohio ([OHI_tree.md](OHI_tree.md)), in data/focus/PEN.toml, with spirits in data/ideas/PEN.toml, events in
data/events/PEN.toml and characters in data/characters/PEN.toml. Sources: the Pennsylvania dossier
[docs/research/us/PEN.md](../research/us/PEN.md), cited below as [PEN n] for its numbered sources and "PEN section n"
for its sections. Rules: [standards.md](../standards.md), [lore.md](../lore.md). The shared mechanic it leans on,
inherited federal installations: [installations.md](installations.md), built by tools/installations.py from
data/installations.toml.

Pennsylvania is tier 1, leader of the Delaware Valley League (New Jersey and Delaware), with Ohio Valley as its
alternative bloc, the `expand` agenda and the traits `mining` and `federal_installation`; steel and coal are read from
the game files. It starts democratic under Governor George H. Earle III (democratic 72, non-aligned 14, communist 8,
fascist 6) with a Republican Senate that has voted down every relief tax for a year [PEN 5][PEN 8][PEN 72]. Its one
dispute is the Lower Delaware with Delaware (data/disputes.toml); its governor's election falls on 8 November 1938
(data/politics.toml); Washington's property register lists the Philadelphia Mint and Navy Yard (data/washington.toml).

**The idea of the tree.** Pennsylvania never wanted independence; it is simply large and rich enough to stand alone
(PEN section 7). Its 1930s story is the idle arsenal: the greatest steel and coal works on the continent half shut, a
navy yard full of hulls nobody pays for, and a government that cannot pass a budget (PEN sections 3 and 10). The tree
asks who will run the mills, the company or the union, and who will run Harrisburg, the governor or the Senate's
paymasters. Its one unique figure is Smedley Butler, the general who said no.

## 1. What Pennsylvania keeps and what it replaces

| Shared area | For Pennsylvania | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by Harrisburg: four Pennsylvania paths | The dossier names real people for every ideology and a defining deadlock (PEN sections 2 and 5) |
| Economy (20) | **Kept**, with the Arsenal of the Commonwealth beside it | The Great Collapse answer is shared; Coal and Steel, Reopen the Mines and Ports and Yards are Pennsylvania's by its resources and traits |
| Military (17) | **Kept**, with the Keystone Division and League Island beside it | The 28th Division, the Navy Yard and the Naval Aircraft Factory give real claims to all three services (PEN section 4) |
| Foreign policy (13) | **Kept**, less Old Claims | The Delaware and the Ohio replaces the generic claim; bloc and Washington mechanics stay identical |
| Agendas (15) | **Kept** | The `expand` agenda opens Our Rightful Borders |

Kept from the shared tree: the recovery chain, money and the state bank, the factories and research, Coal and Steel,
Reopen the Mines, Ports and Yards, the Guard, the air service, the state navy, Seize the Federal Installations (the
trait; it now reopens the installations the state holds, section 2.9), the regional conference that creates the
Delaware Valley League, Answer Washington, and the agendas. Hidden shared focus: Old Claims.

Size: 73 new focuses and about 47 shared ones visible to Pennsylvania, about 120 in all, the top of the standards'
80 to 120. Four exclusive political paths, the three-way labour choice, the bootleg coal choice, the Equal Rights
choice, the choice between Lawrence and Pinchot and the choice over the Lower Delaware keep one game to about half.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. Movement strengths are the variables of movements.md
(`dsa_mv_industrial_unions`, `dsa_mv_business_federation`, `dsa_mv_far_right`, `dsa_mv_civil_rights`,
`dsa_mv_veterans_legions`, `dsa_mv_communist_left`). The AI's default path follows the history as the lore bends it:
Earle's programme, the Senate won in November 1936, the Labour Relations Board and the end of the company police, the
Navy Yard reopened, the Turnpike built, and the Delaware Valley League convened.

### 2.1 Harrisburg (politics, 29)

The root replaces The Union Is Gone. Four mutually exclusive paths follow, each of six or more focuses, ending in a
change of government (or, for Earle's own path, a settled government) and a spirit. Earle leads the democratic path;
on the other three the takeover removes him, and each focus says how. Every path's end removes Deadlock at
Harrisburg.

| Focus | Effect | Source |
| --- | --- | --- |
| **The Keystone Holds** (root, 5) | 50 PP, +5% stability | the 1776 constitution, the Pennsylvania Line and the Pennsylvania Navy of 1777 (PEN section 7) [PEN 63] |

**The Commonwealth Deal (democratic): Earle, Lawrence and Kennedy.** The AI's default. The dossier's "Little New Deal"
echoes a New Deal that never happened in the lore (its lore check, point a), so the path is named for the
Commonwealth instead.

| Focus | Effect | Source |
| --- | --- | --- |
| Earle's Programme | +10% democratic, movement boost | the 1934 victory by 66,000 votes, here an anti-Hoover landslide [PEN 4][PEN 6] |
| Lawrence's Organisation (choice) | 75 PP | Lawrence, state chairman and Secretary of the Commonwealth [PEN 21] |
| Fusion with Pinchot (choice) | Recruits Pinchot; +5% stability, -25 PP | the dossier's fusion sub-path; Pinchot's war on the Old Guard [PEN 20] |
| Break the Senate | Removes Deadlock at Harrisburg (with -50 PP and -3% stability unless the November election won the Senate; 50 PP if the election already removed it) | the 1936 Senate, 34 to 16 [PEN 72][PEN 5] |
| The Department of Public Assistance | +5% stability; recruits Cox | the 1937 public assistance department [PEN 4]; Father Cox's march of 1932 [PEN 27] |
| The Forty-Hour Week | +3% stability; Industrial Unions +10 | the 1937 session's forty-hour week [PEN 4][PEN 5] |
| The Commonwealth Deal | Democratic government with elections; Earle leads; spirit The Commonwealth Deal (+10% stability, +5% PP gain) | the 1937 session (PEN section 6) |
| Answer the Grand Jury | Not before 1938; -75 PP, +5% stability, +5% democratic | the corruption charges against senior Earle officials in 1938 [PEN 5] |

**The Old Guard (non-aligned): Pew, Grundy and the Senate.** Following the dossier's lore check (point f), the path's
rewards come from budgets and tariffs, never from policing.

| Focus | Effect | Source |
| --- | --- | --- |
| The Senate Majority | +10% non-aligned, movement boost | the Republican Senate, 31 to 19 [PEN 72] |
| Pew's Money | 100 PP, -3% stability; Business Federation +5 | Pew's takeover of the party and his spending [PEN 8][PEN 23] |
| The Manufacturers' Association | Recruits Grundy; Business Federation +10 | Grundy's Pennsylvania Manufacturers' Association [PEN 24] |
| Balanced Books | Spirit Balanced Books (+10% PP gain, -5% stability) | the Senate's refusal of every relief tax [PEN 5][PEN 8] |
| Tariffs at the State Line | Spirit Tariffs at the State Line (-3% consumer goods, -10% trade opinion); the neighbours -10 opinion | Grundy, the high-tariff lobby's chief [PEN 24] |
| The Keystone State | Not before June 1937; non-aligned government, no elections; Pew leads, Earle goes home to the Main Line; spirit The Old Guard Restored (+10% construction speed, -5% stability, democratic drift -0.02) | the real Republican restoration of 1938 [PEN 60]; the dossier's country name (PEN section 10) |
| The Open Shop | 50 PP, -5% stability, +3% communist; Business Federation +10, Industrial Unions -10 | the open shop and the steel towns as company towns [PEN 9][PEN 10] |

**The Shirts (fascist): a front for the Bund and the Khaki Shirts, written critically.** No fascist of real weight
existed (PEN section 2), so the path is deliberately weak and unpopular, led by the collective Khaki Shirts of America
(standards section 8), and its cost falls on its targets: Jews, Catholics, Black Pennsylvanians, immigrants and union
men. Philip Jenkins's *Hoods and Shirts* [PEN 47] is the reading for any extension.

| Focus | Effect | Source |
| --- | --- | --- |
| The Friends of New Germany | +5% fascist; The Far Right +5 | the Friends of New Germany in Philadelphia, before the Bund of March 1936 [PEN 49] |
| The Khaki Shirts Regroup | +5% fascist, -3% stability | the Philadelphia raid of October 1933 and Smith's flight [PEN 45][PEN 77] |
| Hoods and Shirts | +5% fascist, -3% stability; The Far Right +5, Civil Rights -5 | the 1920s Klan in the west, 1,500 members in Johnstown alone [PEN 53][PEN 54] |
| The Lesser Man | +10% fascist, -5% stability; with Butler's refusal behind it, 50 PP more | the dossier's third Butler outcome (PEN section 10, branch 3) |
| The Keystone National Commonwealth | Not before June 1937; fascist government, no elections; the Khaki Shirts lead, Earle leaves the state; spirit The Shirts' Commonwealth (+10% war support, -10% stability) | the dossier's country name; invented |
| The Shirts in the Mill Towns | -5% stability; spirit The Flight from Pennsylvania (monthly population -10%, military factory output -5%); New Jersey, New York, Ohio and Maryland -15 opinion | the targets of the 1920s Klan and the 1930s shirts [PEN 54][PEN 45]; written as a cost |

**The Cooperative Commonwealth (communist): Reading's Socialists, the miners and the junior Communists.** The dossier
holds the Reading Socialists to be better founded than any Communist (PEN section 2); Stump leads, and the Communists
are junior and troublesome partners. Not before 1938.

| Focus | Effect | Source |
| --- | --- | --- |
| Socialist Reading | +5% communist; Industrial Unions +5 | the Socialists' sweep of Reading in November 1935, Stump sworn in 6 January 1936 [PEN 28][PEN 78] |
| Hoopes and Wilson | 50 PP; recruits Hoopes | the two Socialist members of the House [PEN 29][PEN 73] |
| Maurer's Federation | +5% communist; Industrial Unions +5 | Maurer, long president of the state Federation of Labor (PEN section 2) |
| The Valleys Walk Out | Not before 1937; +10% communist, -5% stability | the steel towns and the miners (PEN section 5) |
| The Communists as Junior Partners | +5% communist, -3% stability; The Communist Left +5 | Districts Three and Five, Nelson and Darcy [PEN 50][PEN 51] |
| The Cooperative Commonwealth | Not before 1938; communist government, no elections; Stump leads, Earle goes into exile; removes Company Towns | the dossier's country name; invented |
| The Mills Under the Councils | The shared Workers' Commonwealth spirit; -5% stability | invented |

### 2.2 The General Who Said No (flavour, 6)

Smedley Butler, open whatever path is taken (PEN section 10, branch 3). The real approach of 1933 and 1934 was aimed at
Roosevelt, who never takes office in the lore, so the game never says it happened: the event is written as a first
approach, with his record and character as its basis [PEN 18][PEN 19].

| Focus | Effect | Source |
| --- | --- | --- |
| The General at Newtown Square | 25 PP; Veterans' Leagues -5 | Butler, retired 1931, living in Delaware County [PEN 18] |
| War Is a Racket | Spirit Defence of the Homeland (+5% division defence), -3% war support | the 1935 book and his speeches against war [PEN 18] |
| The Bonus Marchers' General | +3% stability, +3% war support; Veterans' Leagues -10 | his speech to the Bonus Army in July 1932; the lore's bloodier second march [PEN 18] |
| Director of Public Safety | -25 PP, +3% stability; The Far Right -5 | his Philadelphia directorship of 1924 to 1925 [PEN 18] |
| The Leathernecks | Marine research bonus | two Medals of Honor, Veracruz and Haiti [PEN 18] |
| **A Visitor at Newtown Square** | Not before 1937, not under a fascist or communist government; the event of section 4 | the dossier's event 3 and its three outcomes (PEN section 10) |

The event's three answers: **he exposes them** (+5% democratic, 50 PP, Business Federation -10); **he accepts as Lord
Protector** (non-aligned government, Butler leads, spirit The Provisional Commonwealth for two years, after which he
hands power back and elections return); **he refuses, and they find a lesser man** (+5% fascist, The Far Right +5;
The Lesser Man gains 50 PP). Butler dies on 21 June 1940 [PEN 18]: an event that day retires him, and if he is still
Lord Protector, the Commonwealth's elected government returns at once.

### 2.3 The Mill Gates (labour, 9)

Who runs the company towns was the central labour question of 1936 (PEN section 5). As in Ohio's tree the labour
question is a branch and a forced choice, not a mechanic: Pennsylvania's one shared mechanic here is the federal
installations, and its labour story is told in focuses and events. No choice rewards violence against strikers.

| Focus | Effect | Source |
| --- | --- | --- |
| The Company Towns (root) | 25 PP | Aliquippa, Duquesne, Homestead and Johnstown [PEN 9][PEN 10] |
| Musmanno's Bill | Removes Company Towns; -50 PP; Industrial Unions +5, Business Federation -5 | Musmanno's campaign after the Barcoski killing; Earle's 1937 law abolishing company police [PEN 44][PEN 5] |
| The Miners Organise Steel | Industrial Unions +10 | Murray of the miners' union, Kennedy in the lieutenant governor's chair [PEN 25][PEN 26] |
| The Motor Police | +3% stability; the Johnstown event gains a cheaper martial law | the merger of the State Police and the Highway Patrol, 29 June 1937 [PEN 42][PEN 43] |
| **Whom the Guard Protects** (choice of three) | | |
| Recognise the Steel Committee | Spirit The Steel Settlement (+5% stability, -5% PP gain); Industrial Unions +10 | US Steel's recognition in March 1937 [PEN 61] |
| The Labour Relations Board | -75 PP; spirit The Labour Board (+3% stability, +3% military factory output) | the state labour relations act of 1937 [PEN 4][PEN 5]; the historical choice |
| The Companies' Way | Spirit The Company Peace (+5% PP gain, -5% stability, communist drift +0.02); Business Federation +10 | Grace's refusal at Johnstown [PEN 61][PEN 80] |
| **Bootleg Holes** (choice of two) | | |
| The Miners' Cooperatives | Removes Bootleg Coal; -50 PP; spirit The Coal Cooperatives (+5% resources, +2% stability) | bootleg mining in Schuylkill County [PEN 9]; the dossier's legalisation option |
| Clear the Bootleg Holes | Removes Bootleg Coal; -5% stability, +3% communist; The Communist Left +5 | the dossier's suppression option, written from the miners' side; it buys nothing but the companies' coal back |

### 2.4 The Equal Rights Act (sensitive history, 5)

Pennsylvania had no Jim Crow statutes in 1936, but custom excluded Black residents from hotels, pools and jobs, and the
1935 Equal Rights law was the legislature's first civil-rights act (PEN section 9). Both directions are playable; the
lapse is never the efficient choice.

| Focus | Effect | Source |
| --- | --- | --- |
| Reynolds's Law (root) | 25 PP; Civil Rights +5 | the 1935 law drafted by Hobson R. Reynolds [PEN 55][PEN 4] |
| Give the Law Teeth (choice) | -50 PP; spirit Equal Rights Enforced (+3% recruitable population, +2% stability); Civil Rights +10, Business Federation -5 | the dossier's civil-rights chain (PEN section 10, event 8) |
| Let the Law Sleep (choice) | Spirit A Law Without Teeth for two years (-3% recruitable population, -2% stability); Civil Rights -5 | the weak enforcement of 1935 (PEN section 9); entrenchment costs |
| The Order at Johnstown Remembered | +3% stability; Civil Rights +5 | the Rosedale banishment of 1923, the NAACP and the state inquiry [PEN 52][PEN 53][PEN 76] |
| Vann's Courier | +3% democratic; Civil Rights +5 | Vann's appeal of 1932 to turn Lincoln's picture to the wall [PEN 8] |

### 2.5 The Arsenal of the Commonwealth (economy, 8)

Hangs off the kept economy.

| Focus | Effect | Source |
| --- | --- | --- |
| Flood Control on the Three Rivers | Infrastructure +1 in Pittsburgh and the West, +3% stability | the St. Patrick's Day flood [PEN 59] |
| The Turnpike Commission | Infrastructure +1 in the Keystone Heartland; three years later, The Turnpike Opens | the Turnpike Commission act of 21 May 1937 and the opening of 1 October 1940 [PEN 62] |
| Westinghouse Research | Electronics research bonus | Westinghouse at East Pittsburgh, the 1937 accelerator [PEN 68] |
| The Mon Valley Furnaces | Steel +6 in Pittsburgh and the West | US Steel's Mon Valley works, Braddock shut and reopened [PEN 9][PEN 66] |
| Bethlehem's Armour Plate | Naval armour research bonus; recruits Grace | Bethlehem's armour plate and heavy guns [PEN 66] |
| Frankford Arsenal | Reopens Frankford Arsenal at no cost; 500 infantry equipment | Frankford's ammunition and fire-control instruments [PEN 38] |
| Baldwin Out of Bankruptcy | Not before 1938; armour research bonus | Baldwin's bankruptcy of 1935, its return in 1938 and its tanks [PEN 65] |
| Sun Ship at Chester | 20 convoys | Sun Shipbuilding's tankers [PEN 58] |

### 2.6 The Keystone Division (military, 5)

Beside the kept Guard branch.

| Focus | Effect | Source |
| --- | --- | --- |
| Indiantown Gap | Army experience 15, 1,000 infantry equipment | the division's camp from 1935 [PEN 12] |
| The Iron Division | Army experience 10, +3% war support | the 28th's nicknames and its square organisation [PEN 12] |
| The 104th Cavalry | Army experience 10 | Tyrone, Carlisle and Harrisburg [PEN 16] |
| Devers Comes Home | Recruits Devers | Devers, born at York [PEN 34]; the lore's home-state rule |
| A Second Keystone Division | Not before 1939; 5,000 manpower, army experience 20 | Martin's division of 1939 [PEN 14] |

### 2.7 League Island (navy and air, 6)

Beside the kept navy and air service, and built on the federal installations (section 2.9).

| Focus | Effect | Source |
| --- | --- | --- |
| The Yard Is Ours | Requires A State Navy; reopens the Philadelphia Navy Yard at no cost; navy experience 15 | the Navy Yard and the Fourth Naval District [PEN 35][PEN 39] |
| Finish Shaw and Cassin | Destroyer research bonus; navy experience 10 | the two destroyers launched in October 1935 [PEN 36][PEN 75] |
| The Naval Aircraft Factory | Naval bomber research bonus; air experience 10 | the N3N trainer of 1936 [PEN 37] |
| Mustin Field | Air base +2 in Philadelphia and the South-East | the field at the Naval Aircraft Factory [PEN 35] |
| The Middletown Air Depot | Requires A State Air Service; reopens the depot at no cost; air experience 10 | the Air Corps depot [PEN 40] |
| Spaatz Comes Home | Recruits Spaatz as air chief | Spaatz, born at Boyertown [PEN 32] |

### 2.8 The Delaware and the Ohio (foreign, 5)

Replaces Old Claims, beside the kept foreign branch (PEN section 10, branch 6). One forced choice: press the Lower
Delaware, or settle it by compact.

| Focus | Effect | Source |
| --- | --- | --- |
| The Fourth Naval District | New Jersey and Delaware +10 opinion | the district that ran the valley from Philadelphia [PEN 39] |
| A Delaware River Compact (choice) | Offer to Delaware and New Jersey: a non-aggression pact and +25 opinion both ways; if Delaware accepts, the Lower Delaware is settled as by compact (closed for three years); each player decides | the river, port and bridge shared with both (PEN section 8) |
| The Lower Delaware (choice) | Not before 1937; the shared Old Claims Revived spirit; tooltip to the Disputes decisions | dispute `lower_delaware` (data/disputes.toml) |
| Coal Down the Ohio | Offer to Ohio and West Virginia: a non-aggression pact and +25 opinion both ways; each player decides | Pittsburgh's coal and steel move down the river [PEN 59] |
| Keystone of the League | Requires the Delaware Valley League led by Pennsylvania; army experience 15; members +10 opinion | the steel and coal ties of the valley (PEN section 8) |

### 2.9 Inherited federal installations

Pennsylvania holds three: the Philadelphia Navy Yard and Frankford Arsenal in Philadelphia and the South-East, and the
Middletown Air Depot in the Keystone Heartland (data/installations.toml). All three start on care and maintenance. The
shared decisions reopen, lay up or strip them; The Keys to League Island (section 4), The Yard Is Ours, Frankford
Arsenal and The Middletown Air Depot reopen them without the political power; the shared Seize the Federal
Installations reopens every idle one still held. Running all three costs about 0.18 political power a day and 5%
consumer goods, for +10% dockyard output, +5% military factory output, +10% naval and +5% air experience gain and 10%
fewer air accidents.

## 3. Spirits

New spirits in data/ideas/PEN.toml: The Commonwealth Deal, Balanced Books, Tariffs at the State Line, The Old Guard
Restored, The Shirts' Commonwealth, The Flight from Pennsylvania (a lasting cost of the Shirts' path, as Ohio's Flight
from Ohio is), Defence of the Homeland, The Provisional Commonwealth, The Steel Settlement, The Labour Board, The
Company Peace, The Coal Cooperatives, Equal Rights Enforced and A Law Without Teeth.

Changes to the starting spirits in data/ideas/start_PEN.toml: Deadlock at Harrisburg is removed by Break the Senate,
The Keystone State, The Keystone National Commonwealth or The Cooperative Commonwealth (it was removed by the shared
politics paths, which Pennsylvania no longer sees), and by the November election's Democratic Senate. Arsenal Without
Orders and Bootleg Coal keep their shared ways out; Bootleg Coal gains the two Bootleg Holes focuses. A fourth
spirit, **Company Towns** (-3% stability, -3% recruitable population, communist drift +0.01), is the dossier's proposed
spirit for the Coal and Iron Police that outlived their commissions (PEN section 10) [PEN 44]; Musmanno's Bill or the
Cooperative Commonwealth removes it. Four is the standards' limit.

## 4. Events

Six historical events, dated from game start, in data/events/PEN.toml (namespace dsa_pen):

1. **The Keys to League Island** (10 January 1936): the yard's commandant asks who pays the workforce. Take over the
   yard (it reopens; -50 PP), keep a caretaker crew (+25 PP), or pay off the men and let them go to New York and
   Norfolk (+50 PP, -2% stability; New York and Virginia gain navy experience) [PEN 35][PEN 36].
2. **The Senate Says No** (3 February 1936): the relief tax fails again. Borrow against the scrip (-50 PP, +3%
   stability), cut the rolls (+25 PP, -5% stability, +2% communist), or go to the people (+3% democratic, -25 PP)
   [PEN 5][PEN 8]. The date is the session's, not a recorded vote.
3. **The St. Patrick's Day Flood** (17 March 1936), moved from the history library [PEN 59][PEN 12][PEN 16].
4. **The Committee Comes to Steel** (17 June 1936), moved from the history library [PEN 10][PEN 25].
5. **The November Election** (3 November 1936, democratic Pennsylvania only): the Democrats take the Senate, 34 to 16
   (removes Deadlock at Harrisburg, +3% stability), or the Old Guard holds it (-3% stability, +5% non-aligned, and the
   Senate Majority becomes the AI's choice) [PEN 72][PEN 5].
6. **The Mill Gates at Johnstown** (19 June 1937), moved from the history library; its answers follow the labour
   choice: with The Steel Settlement in force the strike is settled (+3% stability); martial law costs 25 PP less
   after The Motor Police [PEN 61][PEN 80].

Triggered: **A Visitor at Newtown Square** (section 2.2), **The Protectorate Ends** (two years after Butler takes
power), **The General Is Dead** (21 June 1940), **The Turnpike Opens** (moved from the history library; three years
after The Turnpike Commission), and two offers, **A Delaware River Compact** and **Coal Down the Ohio**, with shared
accepted and refused replies. The other player always decides.

**The history library.** data/history/PEN.toml kept six events; the flood, the Committee, Johnstown and the Turnpike
are now the tree's (their numbers stay unused), and Camp Deutschhorst (1938) and the Philadelphia transit strike
(1944) stay in the library.

## 5. Characters

Through tools/characters.py, in data/characters/PEN.toml, keeping every person of the 0.9 file. Earle keeps the
existing photograph; the others use the game's generic portraits (standards section 8).

- **Country leaders:** George H. Earle III (democratic, start) [PEN 5]; Joseph N. Pew Jr. (non-aligned, The Keystone
  State) [PEN 23]; Smedley D. Butler (non-aligned, as Lord Protector, from the event) [PEN 18]; the Khaki Shirts of
  America (fascist, collective) [PEN 45]; J. Henry Stump (communist) [PEN 28].
- **Political advisors:** David L. Lawrence, Joseph F. Guffey and Thomas Kennedy from the start [PEN 21][PEN 22][PEN
  26]; Gifford Pinchot (Fusion with Pinchot) [PEN 20], Joseph R. Grundy (The Manufacturers' Association) [PEN 24],
  Eugene G. Grace (Bethlehem's Armour Plate) [PEN 66], James R. Cox (The Department of Public Assistance) [PEN 27] and
  Darlington Hoopes (Hoopes and Wilson) [PEN 29] by focus.
- **Chiefs and theorists:** Edward C. Shannon, chief of army [PEN 13]; Carl A. Spaatz, chief of air (Spaatz Comes Home)
  [PEN 32]; Butler, theorist [PEN 18].
- **Generals:** Shannon (field marshal), Butler, Edward Martin [PEN 14] and Jacob L. Devers (Devers Comes Home) [PEN 34].
- **Not used:** George C. Marshall is Illinois's (he was with the 33rd Division in Chicago in 1936) [PEN 31]; Arnold and
  Stark are Washington's (data/characters/FED.toml). Philip Murray is a movement leader in data/movements.toml and is
  only named in focus text.

## 6. Budget

Factories gained across the tree: 8 from the kept shared economy and none from Pennsylvania's own branches, within the
tier 1 budget of 6 to 8. The Navy Yard and Frankford give output modifiers through the installations, at a running
cost. Research bonuses: Westinghouse, Bethlehem, Baldwin, the destroyers, the Naval Aircraft Factory and the
Leathernecks: 6, the tier 1 budget. Free war goals or claims: none from a focus; one prepared-claims spirit.

## 7. Layout

Columns as Pennsylvania sees them, left to right, with every pair on a row at least two columns apart: Harrisburg 0 to
13, the General Who Said No 17 to 21, the Mill Gates 24 to 28, the Equal Rights Act 31 to 35, the kept economy moved
right by 21 (39 to 51) with the Arsenal of the Commonwealth (54 to 60), the kept military moved right by 32 (68 to 78)
with the Keystone Division (80 to 82) and League Island (86 to 92), the kept foreign policy moved right by 47 (96 to
109) with the Delaware and the Ohio (111 to 115), and the agendas moved right by 55 (120 to 138).

## 8. Decided

Decided by the building session on 21 December 2026, as the Ohio and Georgia sessions decided theirs, and open to the
user's review:

1. **Butler is a flavour branch, not a fifth path.** The four ideology paths stay the standards' four; Butler's three
   outcomes feed the democratic, non-aligned and fascist politics through one event.
2. **The Reading Socialists lead the left**, with the Communists as junior partners, as the dossier advises. Stump is
   the leader; no Communist is recruited, since Cush's and Nelson's biographies are unverified.
3. **No Idle Mills mechanic.** The dossier recommends one; Pennsylvania's shared mechanic is the federal installations
   (standards section 9 allows one unique mechanic at most, and the shared library first). The idle mills stay a
   starting spirit removed through the kept economy.
4. **Earle leaves power** on every takeover but Butler's: Pew's Keystone State sends him home to the Main Line, the
   Shirts drive him from the state, the councils into exile. Under Butler he stays the elected government in waiting.
   All invented. No event kills him.
5. **The 1936 legislative election is an event**, since data/politics.toml holds only governors' elections; the 1938
   governor's election stays there.

## 9. Open questions

- **Marshall.** The obvious Pennsylvanian for chief of staff is Illinois's in 1936. A "Marshall Comes Home" focus, with
  a check that Illinois has not recruited him, waits on the Illinois tree.
- **The Navy Yard's laid-up destroyers** (PEN section 4, unverified): if DANFS confirms them, The Yard Is Ours could
  return a reserve flotilla.
- **The installations and Washington.** A Compact member might hand an installation back to Washington for
  legitimacy; not built (installations.md).
- **Kunze and the Bund**: the Philadelphia leadership is unverified, so the Shirts stay a collective.
- **Portraits** for Pew, Butler, Stump and the rest.
