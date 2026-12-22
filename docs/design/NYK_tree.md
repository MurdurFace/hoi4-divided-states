# The New York focus tree

Status: **first version built (0.10), untested in game.** The sixth state tree after Texas, Louisiana, Washington,
Georgia and Ohio, in data/focus/NYK.toml, with spirits in data/ideas/NYK.toml, events in data/events/NYK.toml and
characters in data/characters/NYK.toml. Sources: the New York dossier [docs/research/us/NYK.md](../research/us/NYK.md),
cited below as [NYK n] for its numbered sources and "NYK section n" for its sections. Rules:
[standards.md](../standards.md), [lore.md](../lore.md). The shared mechanic it leans on, machine politics:
[machines.md](machines.md).

New York is tier 1, leader of the Port Compact (New Jersey; Connecticut, Rhode Island and Massachusetts look to it as
their alternative), with the `build_bloc` agenda and the traits `machine` and `federal_installation`; steel, a naval
base and dockyards are read from the game files. It starts with three state spirits: Two Capitals, Relief from Albany
and Clearing House Scrip. Governor Herbert H. Lehman, a Democrat and a banker, holds Albany with a Democratic Senate
and a Republican Assembly elected upstate, while Fiorello La Guardia's Fusion government holds City Hall [NYK 4][NYK 20].

**The idea of the tree.** New York is the richest of the new nations and the most divided inside itself: half its
people live in one city that votes against the rest of the state, and the state already did for itself much of what
the lore's Washington never did: its own relief administration in 1931, its own bank holiday two days before the
Union's in 1933 [NYK 23][NYK 59]. The tree asks who governs the Empire State now that nobody above it does: Albany's
reformers, the city's Fusion mayor, Tammany Hall back from the dead, or the street. Around that question sit the
money (Wall Street and the vaults of the New York Fed), the port and the yards, and the city's own claim to stand
apart.

## 1. What New York keeps and what it replaces

| Shared area | For New York | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by The Capitol: four New York paths, the democratic one ending in a choice between Lehman and La Guardia | The dossier names real people for every ideology (NYK section 2) |
| Economy (20) | **Kept** | The Great Collapse answer is shared; Feed the Organisation now begins the machine mechanic. The Bank of the Continent, the Authorities and the Arsenal on the Hudson hang off it |
| Military (17) | **Kept**, less the three air focuses | Mitchel Field gives New York its own air arm (NYK section 4) |
| Foreign policy (13) | **Kept**, less Old Claims | Bloc and Washington mechanics stay identical; the Port of New York replaces the generic claim |
| Agendas (15) | **Kept** | Driven by tools/agendas.py; New York's `build_bloc` agenda opens Lead the Region |

Hidden shared focuses: A State Air Service (with Pursuit and Attack Squadrons) and Old Claims. Seize the Federal
Installations stays: Pennsylvania's 0.10 session is building the shared installations mechanic behind it.

Size: 65 new focuses, 46 shared ones in the economy, military and foreign policy, and the three of whichever agenda
New York follows: 114 in all, within the standards' 80 to 120.
The four exclusive paths, the Lehman or La Guardia choice, the Harlem report, the city question and the harbour keep
one game to about half.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. The AI's default path follows the history as the lore
bends it: Lehman's Democrats govern, Dewey goes after the rackets, labour gets its own line, Tammany stays broken, the
Harlem report is shelved (what really happened), the state and the city settle, and New York convenes the Port
Compact.

### 2.1 The Capitol (politics, 27)

The root replaces The Union Is Gone. Four mutually exclusive paths follow, each ending in a change of government (or,
for the democratic path, its consolidation) and a spirit.

| Focus | Effect | Source |
| --- | --- | --- |
| **The Legislature Convenes** (root, 5) | 50 PP, +5% stability | the 159th Legislature opened on 1 January 1936: Senate Democratic 29 to 22, Assembly Republican 81 to 69 [NYK 4] |

**Albany and the City (democratic): Lehman, Dewey and the Labor line.** The AI's default.

| Focus | Effect | Source |
| --- | --- | --- |
| Lehman's Albany | +10% democratic, movement boost | Lehman, governor from 1933, who closed the banks before Washington did [NYK 58][NYK 59] |
| The Relief Administration | Swaps Relief from Albany for The Relief Administration (+8% stability, +5% consumer goods) | TERA, 1931, the first state relief agency [NYK 23] |
| The Special Prosecutor | Tammany exposure +20; the government turns reformer (machine strength -15); +3% stability | Dewey, appointed by Lehman in 1935 [NYK 46] |
| A Line for Labor | +5% democratic; Industrial Unions +10; Antonini arrives as an advisor | the American Labor Party of 1936, founded by the garment unions [NYK 22] |
| The Empire State | Democratic government with elections; spirit The Empire State (+10% stability, +5% PP gain); the government turns reformer again, which breaks a Tammany already weakened | the dossier's country name (NYK section 10) |
| **Who Governs** (choice of two) | | |
| The Governor Stays | Spirit The Banker Governor (+10% trade opinion, +5% PP gain); 50 PP | Lehman's re-elections of 1936 and 1938 [NYK 2][NYK 48]; the historical choice |
| A Fusion Governor | La Guardia becomes leader, Lehman steps aside; removes Two Capitals; spirit Fusion Government (+5% stability, +10% infrastructure construction); the machine starves | La Guardia's Fusion city [NYK 20][NYK 47]; his taking Albany is invented |

**The Tiger Comes Back (non-aligned): Tammany Hall and Al Smith.** Firmly alt-history: Tammany was broken by the
Seabury inquiry and Walker's resignation in 1932 and beaten again by La Guardia in 1933 [NYK 20][NYK 21]. The path
brings it back through the machine mechanic, with Alfred E. Smith, the Hall's own son and four-term governor, as the
face of a government of authorities (NYK section 2 names him as the second non-aligned candidate).

| Focus | Effect | Source |
| --- | --- | --- |
| The Tiger Comes Back | +10% non-aligned, movement boost; **the machine begins** | Tammany's 27 percent for O'Brien in 1933 [NYK 21] |
| The District Clubs | Machine strength +20; 50 PP | the Hall's district organisation (NYK section 5) |
| Close the Prosecutor's Office | Exclusive with The Special Prosecutor; Dewey retires; machine exposure -20; 50 PP, -3% stability | the dossier's Luciano event: blocked, it "boosts the machine" (NYK section 10) |
| The Happy Warrior Comes Home | Smith arrives; +5% non-aligned, +3% stability | Smith, governor 1919 to 1920 and 1923 to 1928 (NYK section 2, unverified) |
| The New York State Authority | Not before 1937; non-aligned government, no elections; Smith leads, Lehman steps aside; the machine rules; spirit The State Authority (+10% construction, democratic drift -0.02) | the dossier's country name (NYK section 10); invented |
| The Hall Governs | Machine strength +10; +5% stability | invented |

**The National State (fascist): Il Progresso, Yorkville and the Front, written critically.** No New York fascist of
real weight existed (NYK section 2). The path is the far right's talk made real at a cost carried by its targets,
above all the city's two million Jewish New Yorkers, as the dossier's portrayal rules require (NYK section 10).
Generoso Pope, the dossier's "best available head of a fascist-leaning New York", leads it. The real Bund leader,
Fritz Kuhn, belongs to Michigan under the one-state rule.

| Focus | Effect | Source |
| --- | --- | --- |
| Il Progresso's Line | +10% fascist, movement boost | Pope's paper, the most powerful pro-Mussolini voice among Italian Americans [NYK 29][NYK 30] |
| Yorkville | The Far Right +10; -3% stability | the Friends of New Germany on East 85th Street [NYK 16] |
| The Front in the Precincts | Not before November 1938; +10% fascist, -5% stability | the Christian Front, and the 400 policemen reported members [NYK 31] |
| Boycotts and Beatings | -5% stability; spirit The Flight from the City (monthly population -15%, factory output -5%, research -5%); New Jersey, Connecticut and Pennsylvania -15 opinion | the Front's boycotts and street beatings of Jews [NYK 31]; written as a cost |
| The New York National State | Fascist government, no elections; Pope leads, Lehman goes into exile; spirit The National State (+10% war support, -10% stability) | the dossier's country name (NYK section 10); invented |
| The Lictor Federation | Army experience 15, 3,000 manpower, -5% stability | the Fascist "Lictor Federation" of the early 1930s [NYK 68]; invented as a militia |

**The Workers' Republic (communist): the party, the councils and the Labor Party's left.** Firmly alt-history: the
Communist candidate for governor took under one percent in 1936 [NYK 2]. It comes through the unemployed, Harlem and
the left wing of the Labor Party, which really captured the party in 1944 when Dubinsky's right walked out
[NYK 22]; here it happens earlier. The takeover is not available before 1938.

| Focus | Effect | Source |
| --- | --- | --- |
| The Daily Worker | +5% communist, movement boost | the party's national headquarters and paper in New York (NYK section 2) [NYK 19] |
| Amter's Councils | +5% communist; Industrial Unions +5 | Amter and the Unemployed Councils [NYK 18] |
| Harlem Reads the Report | Not if the report was published; +5% communist; Civil Rights +5 | the Daily Worker printed sections of the report the city shelved [NYK 27] |
| The Labor Party's Left | Not before 1937; +10% communist; Industrial Unions +5 | the ALP's split of 1944 [NYK 22] |
| The Garment District Walks Out | Not before 1937; +10% communist, -5% stability | the garment unions, the organised core of New York labour (NYK section 5) |
| The Workers' Republic of New York | Not before 1938; communist government, no elections; Browder leads, Lehman goes into exile | the dossier's country name (NYK section 10); invented |
| The Councils Run the Port | Shared Workers' Commonwealth spirit; -5% stability | invented |

### 2.2 Two Capitals (the city and the Harlem report, 9)

Path-free. The dossier's proposed City and State balance (NYK section 10) is a branch and a forced choice here, not
a mechanic: New York's one shared mechanic is the machine, and standards section 9 allows at most one unique one.

| Focus | Effect | Source |
| --- | --- | --- |
| Albany and City Hall (root) | 25 PP | the city against "the upstate area" [NYK 71]; the divided legislature [NYK 4] |
| The Harlem Commission | 25 PP | the riot of 19 March 1935 and the commission's report, delivered about March 1936 [NYK 26][NYK 27] |
| **The Report** (choice of two) | | |
| Publish the Report | -50 PP; Civil Rights +10; +2% stability; opens The Harlem Hellfighters | the report's findings on jobs, housing, schools, relief and police [NYK 26][NYK 27] |
| Shelve the Report | +50 PP; spirit The Shelved Report (-3% stability, -5% recruitable population); a second riot a year later (event 3) | what really happened: never issued by the city [NYK 27] |
| Jobs in Harlem | After either; removes The Shelved Report; -75 PP; spirit Fair Employment (+5% recruitable population, +3% stability) | the report's call for work as the root of the rest [NYK 26]; the 1945 fair-employment law (NYK section 6, unverified) |
| The City Question | 25 PP | City Hall and Albany, and Fernando Wood's free city of 1861 [NYK 33][NYK 34] |
| **Home Rule** (choice of two) | | |
| A Charter for the City | Removes Two Capitals; -75 PP; +5% stability | invented settlement |
| The Assembly's Terms | Removes Two Capitals; 50 PP; spirit The City Disarmed (-5% stability, +5% PP gain); the free city is talked of again (event 4) | the upstate Assembly [NYK 4]; Wood's Tri-Insula [NYK 34] |
| Fair Apportionment | Needs the Charter; +5% democratic, +3% stability | the apportionment of 1894 that kept the city from controlling the legislature [NYK 71] |

### 2.3 The Authorities (Robert Moses, 4)

Hangs off the kept Public Works, open whatever path is taken. Lore caution (NYK verification, lore check (c)): the
Triborough Bridge and much of Moses's park building were really paid with federal public-works money, which the lore
removes. Here the authorities sell their own bonds on the tolls, as the Triborough Authority was set up to do.

| Focus | Effect | Source |
| --- | --- | --- |
| The Parks Commissioner | Moses arrives as an advisor; 50 PP | Moses's four simultaneous posts in January 1936 [NYK 45] |
| The Triborough Authority | +1 infrastructure in New York City and Long Island | the Triborough Bridge Authority (1934), bridge opened 1936 [NYK 45] |
| The Parkways | +1 infrastructure in the Hudson Valley | the Long Island State Park Commission and the State Council of Parks [NYK 45] |
| The State Parks | +3% stability | the same [NYK 45] |

### 2.4 The Bank of the Continent (economy, 5)

Hangs off the kept Charter a State Bank. The lore puts the gold with whoever holds the vaults (lore.md, "Gold and the
Treasury").

| Focus | Effect | Source |
| --- | --- | --- |
| The Vaults on Liberty Street | 150 PP; spirit Gold in the Vaults (+10% trade opinion, +3% stability); Washington -15 opinion | the New York Fed's gold, below its legal minimum in March 1933 [NYK 24][NYK 59] |
| The Clearing House Settlement | Removes Clearing House Scrip; +3% stability | Lehman's scrip law of 7 March 1933 [NYK 59] |
| Pay the Depositors | -100 PP; +5% stability | the Bank of United States, failed December 1930 (NYK section 3, unverified figures) |
| Reopen the Exchange | 100 PP; New Jersey, Connecticut, Pennsylvania, Massachusetts and Vermont +10 opinion | Wall Street (NYK section 3) |
| Lend to the States | Needs Reopen the Exchange; every member of our faction +10 opinion; 50 PP | the bank of the continent (NYK section 10, branch 2) |

### 2.5 The Arsenal on the Hudson (industry, 9)

Hangs off the kept Reopen the Mills and The State University.

| Focus | Effect | Source |
| --- | --- | --- |
| The Navy Yard | +1 dockyard in the city; navy experience 10 | the New York Navy Yard, about 4,000 workers in 1935 [NYK 15] |
| The Hull on the Ways | Naval equipment research bonus; navy experience 25 | the light cruiser laid down at the yard on 12 March 1935 [NYK 62] (lore caution below) |
| Grumman at Bethpage | Naval air research bonus | Grumman's carrier fighters [NYK 42] |
| Seversky at Farmingdale | Light fighter research bonus | the P-35 [NYK 43] |
| Curtiss and Bell | Air experience 15; +2 air base in Western New York | Curtiss-Wright and Bell at Buffalo [NYK 40][NYK 41] |
| The Schenectady Works | Electronics research bonus | General Electric [NYK 54][NYK 71] |
| The Watervliet Arsenal | Artillery research bonus | the Army's cannon arsenal [NYK 71] |
| Remington at Ilion | Infantry weapons research bonus | Remington Arms [NYK 71] |
| The Lackawanna Mills | +4 steel in Western New York | Bethlehem Steel at Lackawanna [NYK 71] |

### 2.6 The Empire Guard (military, 7)

Beside the kept Guard branch; Mitchel Field replaces the shared air service.

| Focus | Effect | Source |
| --- | --- | --- |
| Haskell's Division | Army experience 15, 1,000 infantry equipment | the 27th Division under Haskell [NYK 8][NYK 53] |
| The Harbour Forts | Two coastal fort levels at New York City | Fort Jay, Fort Hamilton and the harbour forts [NYK 10] |
| The Harlem Hellfighters | Needs Haskell's Division and Publish the Report; 2,000 manpower; Civil Rights +5 | the 369th Infantry and its new armory [NYK 49] |
| West Point | Army experience 25 | the Military Academy, which the lore's rule gives New York (NYK section 4) |
| Governors Island | Needs Recruit the Regulars; army experience 15 | First Army headquarters at Fort Jay [NYK 10] |
| Mitchel Field | Air experience 25; +2 air base in the city | the 9th Bombardment Group [NYK 50] |
| Air Defence of the Coast | Two anti-air levels in the city; air experience 10 | the group's charge of the east coast's air defence [NYK 50] |

### 2.7 The Port of New York (foreign, 4)

Replaces Old Claims, beside the kept foreign branch.

| Focus | Effect | Source |
| --- | --- | --- |
| A Harbour Compact (choice) | Offer to New Jersey: if accepted, the dispute `hudson_waterfront` is settled as by compact (closed for three years) and both sides gain +25 opinion | the Port of New York Authority, a bi-state compact of 1921 (NYK section 8, unverified) |
| The Whole Harbour (choice) | +3% war support; New Jersey -15 opinion; the claim is pressed through the Disputes decisions | half the port on the Jersey shore (NYK section 8) |
| Niagara Power | Canada +15 opinion; +1 infrastructure in Western New York | Niagara power with Ontario (NYK section 8) |
| A Customs Union with Connecticut | Needs Convene the Regional Conference; Connecticut +15 opinion | Connecticut, economically a suburb of the city (NYK section 8) |

## 3. Spirits

New spirits in data/ideas/NYK.toml (values in section 2): The Relief Administration, The Empire State, The Banker
Governor, Fusion Government, The State Authority, The Flight from the City (a lasting cost of the National State: no
focus removes it), The National State, The Shelved Report, Fair Employment, The City Disarmed and Gold in the Vaults.

Changes to the starting spirits (data/ideas/start_NYK.toml), because New York no longer sees the shared politics
branch: Two Capitals is now removed by A Charter for the City, The Assembly's Terms, A Fusion Governor and the three
other paths' takeovers; Relief from Albany by The Relief Administration (and still The Slump Ends); Clearing House
Scrip also by The Clearing House Settlement.

## 4. Events

Two historical events move from the shared library into the tree, where the tree's own choices now carry them; the
library keeps the Bund at the Statler, the Garden rally and the Brooklyn plot (data/history/NYK.toml events 1, 5
and 6). In data/events/NYK.toml:

1. **The People against Luciano** (18 June 1936, from the library's event 3): give Dewey what he asks (-50 PP, +3%
   stability, Tammany exposure +20) or wind the office down (+25 PP, -2% stability, Tammany strength +10). Not after
   Close the Prosecutor's Office [NYK 46].
2. **A Party for Labor** (summer 1936, from the library's event 4; democratic New York only): partners (Industrial
   Unions +5, +3% democratic, -25 PP) or rivals (Industrial Unions +2, Communist Left +3, +25 PP) [NYK 22].
3. **Harlem Again** (a year after Shelve the Report, while it holds): send in the police (-5% stability, Communist
   Left +3) or promise the report's measures at last (-50 PP, removes The Shelved Report). Invented, after the 1943
   riot the dossier lists as unverified.
4. **The Free City** (a month after The Assembly's Terms): City Hall's friends revive Fernando Wood's Tri-Insula. Hold
   the city (+2% war support, -3% stability) or give back the charter (-75 PP, removes The City Disarmed) [NYK 34].
5. Offer: **A Harbour Compact** (to New Jersey, with replies). New Jersey's player decides.

The library's Harlem commission event (event 2) is gone: the Two Capitals branch writes the same choice as focuses.

## 5. Characters

Through tools/characters.py, in data/characters/NYK.toml, which keeps every person of the 0.9 pass.

- **Country leaders:** Herbert H. Lehman (democratic, start) [NYK 58]; Fiorello H. La Guardia (democratic, by A
  Fusion Governor; an advisor until then) [NYK 47]; Alfred E. Smith (non-aligned, arrives with The Happy Warrior Comes
  Home) (NYK section 2); Generoso Pope (fascist) [NYK 29]; Earl Browder (communist) [NYK 19].
- **Changed roles:** Robert Moses is now an advisor, arriving with The Parks Commissioner, instead of the non-aligned
  leader: the tree's non-aligned path is Tammany's, and Moses its builder whatever path is taken. The collective
  leader "The Friends of New Germany" gives way to Pope, whom the dossier names for that role.
- **Political advisors:** La Guardia, Dewey, Seabury, Dubinsky, Ives, Vladeck, Amter (from 0.9), Moses and Luigi
  Antonini (new, arriving) [NYK 22].
- **Chiefs, theorists and generals:** unchanged from 0.9 (Haskell, Stirling, Seversky, Grumman, Nolan, Robinson,
  Phelan, Schohl).

## 6. Budget

Factories gained across the tree: 8 from the kept shared economy plus one dockyard from The Navy Yard: 9, against the
tier 1 budget of 6 to 8, the same exception as Ohio's. New York starts with the most industry of any state but under
Two Capitals and the Great Collapse, and no oil: its weakness is fuel (NYK section 3). Research bonuses: 6 in its own
branches (naval equipment, naval air, light fighter, electronics, artillery, infantry weapons), at the budget. Free
war goals or claims: none; the harbour claim is pressed through the Disputes decisions.

## 7. Layout

Columns as New York sees them, left to right, with every pair on a row at least two columns apart: the Capitol 0 to
14, Two Capitals 17 to 23, the Authorities 25 to 27, the kept economy moved right by 13 (31 to 43) with the Bank of
the Continent (45 to 49) and the Arsenal on the Hudson (51 to 61), the kept military moved right by 28 (64 to 74) with
the Empire Guard (76 to 82), the kept foreign policy moved right by 36 (85 to 98) with the Port of New York (100 to
104), and the agendas moved right by 42 (107 to 125).

## 8. Changes elsewhere

- **The machine mechanic** (tools/machines.py, data/machines.toml, docs/design/machines.md): built with this tree.
- **data/history/NYK.toml:** events 2, 3 and 4 removed (numbers left unused).
- **data/ideas/start_NYK.toml:** new ways out of the starting spirits (section 3).
- **tools/content.py:** `slot` added to the script words, for `remove_advisor_role` in A Fusion Governor.

## 9. Decided

Decided by the building session on 21 December 2026, open to the user's review:

1. **Lehman and La Guardia share the democratic path** and the player chooses between them at its end; the dossier's
   "Lehman's Albany" and "La Guardia's fusion city" are both democratic, and the standards ask for one path per ideology.
2. **Tammany is the non-aligned path**, led by Al Smith, with Moses moved to a path-free branch. The dossier offered
   Moses as the non-aligned face; Smith fits a machine government better, and Moses was his protégé in the 1920s
   (general knowledge, unverified in the dossier).
3. **Pope leads the fascist path**, as the dossier suggests; the collective leader goes.
4. **No City and State mechanic.** The machine is New York's mechanic; the city question is a forced choice.
5. **The cruiser on the ways is kept** as a research bonus, not a ship: the dossier's caution is that its 1933
   contract postdates the divergence. In the lore the Union still governed in 1933 and 1935, so a hull laid down in
   March 1935 can stand as the Union's unpaid order. No ship is created.

## 10. Open questions

- **Franklin Roosevelt.** Alive at Hyde Park in the lore, the best-known politician in the state (NYK section 10).
  Not used: the dossier asks for the lore owner's sign-off first. He would fit as an event-driven democratic leader.
- **Al Smith's facts** rest on general knowledge; the dossier marks him unverified. A people pass should confirm his
  dates and his 1936 standing before release.
- **The Haudenosaunee** (NYK section 13) are planned as a diplomatic movement (regions.md section 8); the secession
  and movement work running in parallel should decide how New York's tree answers the Six Nations Question.
- **Tri-Insula as a movement.** The Assembly's Terms and the Free City event talk of the city leaving; if the
  secession work adds a free-city movement for New York City and Long Island, those two should strengthen it.
- **The 1936 Tammany leader** is not in the dossier, so the Hall's sachems stand for him in the machine events.
- **Harry Hopkins** at the Relief Administration is a judgement call the dossier leaves to the lore owner; not used.
