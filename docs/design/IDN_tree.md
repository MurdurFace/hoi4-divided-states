# The Indiana focus tree

Status: **first version built (0.10), untested in game.** In data/focus/IDN.toml, with spirits in data/ideas/IDN.toml,
events in data/events/IDN.toml and characters in data/characters/IDN.toml. Sources: the Indiana dossier
[docs/research/us/IDN.md](../research/us/IDN.md), cited below as [IDN n] for its numbered sources and "IDN section n"
for its sections. Rules: [standards.md](../standards.md), [lore.md](../lore.md), [blocs.md](blocs.md),
[machines.md](machines.md). Models: [ILL_tree.md](ILL_tree.md) and [GRG_tree.md](GRG_tree.md).

Indiana is tier 2 (IDN section 3), home bloc the Ohio Valley League, alternative the Great Lakes Council, agenda
`build_bloc`, traits `machine` and `emergency_rule` (data/blocs.toml). It starts democratic under Governor Paul V.
McNutt (democratic 62, non-aligned 26, fascist 7, communist 5) with three state spirits, The Reorganised Executive,
Martial Law in Vigo County and Crossroads of America (data/ideas/start_IDN.toml), and on the first step of the
emergency-rule ladder, because Terre Haute is under martial law on 1 January 1936 (data/politics.toml,
`start_martial_law.IDN`). Its election falls on 3 November 1936; its one dispute is the Ohio River Line with Kentucky
(data/disputes.toml); it shares the 38th Division with Kentucky and West Virginia (data/shared_divisions.toml). The map
splits it into Central Indiana (396, the capital), the Calumet (1160), Northern Indiana (1161) and Southern Indiana and
the Ohio Shore (1107).

**The idea of the tree.** No state starts closer to one-man rule by a reformer. McNutt's Reorganisation Act put every
board and every state job under the governor; his Two Percent Club takes a cut of every state salary; Time called him
the Indiana Dictator, a Republican senator called him Paul the Fifth and the labour movement called him the Hoosier
Hitler after he sent the Guard to the coalfields (IDN section 5) [IDN 4][IDN 5][IDN 6]. Terre Haute has been under the
Guard since its general strike of July 1935 [IDN 58][IDN 59]. And the constitution bars him from a second term, with
the election ten months away [IDN 4]. The tree asks whether Indiana keeps the machine, breaks it, or makes it
permanent; and what the state does with the Klan's memory, the Calumet's steel and the Cyclone Division it shares
with two neighbours.

## 1. What Indiana keeps and what it replaces

| Shared area | For Indiana | Why |
| --- | --- | --- |
| Politics (26 focuses) | **Replaced** by The One-Term Rule: four Indiana paths, the democratic one forking | The dossier names real people for every path and a constitutional deadline in November 1936 (IDN sections 2 and 5) |
| Economy (20) | **Kept**, less Feed the Organisation, with Steel, Engines and Wheels beside it | The machine is the Two Percent Club, on the non-aligned path and the Convention Fight; the steel and motor industries are Indiana's own (IDN section 3) |
| Military (17) | **Kept**, less the three air focuses, with Stout Field and the Cyclone Division beside it | The 113th Observation Squadron at Stout Field gives Indiana its own air claim (IDN section 4) |
| Foreign policy (13) | **Kept**, with the Ohio Valley beside it | Old Claims stays: it presses the Ohio River Line |
| Agendas (15) | **Kept** | Driven by tools/agendas.py |

Hidden shared focuses: Feed the Organisation (`dsa_machine_patronage`) and A State Air Service (with Pursuit and Attack
Squadrons). Farm Relief, the ports, Coal and Steel, mining, oil and the navy stay hidden by their own trait
conditions.

Size: 80 new focuses and about 36 shared ones visible, about 116 in all, inside the standards' 80 to 120. The four
exclusive political paths, the fork between Townsend and the Republicans, the fork between McNutt and Tyndall, the
three-way choice at Terre Haute and the choice between Columbus and Chicago keep one game to about half.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. Movement strengths are the variables `dsa_mv_<id>`. The
AI's default path is the history as the lore bends it: McNutt obeys the one-term rule and forces Townsend on the
convention, Townsend governs, martial law at Terre Haute is lifted and a state Division of Labor mediates, and Indiana
looks to the Ohio Valley.

### 2.1 The One-Term Rule (politics, 32)

The root replaces The Union Is Gone. Four mutually exclusive heads; every path's turning point removes **The
Reorganised Executive** except Townsend's, which keeps the act as Townsend really did until 1941 [IDN 12].

| Focus | Effect | Source |
| --- | --- | --- |
| **The One-Term Rule** (root, 5) | 50 PP, +5% stability | the constitution barred a consecutive term; election 3 November 1936 [IDN 4][IDN 10] |

**The Governor's Record (democratic).** The AI's default.

| Focus | Effect | Source |
| --- | --- | --- |
| The Governor's Record | +10% democratic, movement boost | the gross income tax, utility regulation, pensions and a 17 million dollar surplus [IDN 4][IDN 5] |
| The Gross Income Tax | Spirit The Gross Income Tax (+3% stability, +5% construction speed) | the tax that replaced reliance on the property tax [IDN 4][IDN 5]; with no federal matching money it carries more weight (IDN section 5, lore adjustments) |
| Old-Age Pensions | +3% stability; Townsend Clubs -5 | the state pensions [IDN 5]; the federal pension act does not exist in the lore |
| **The fork** (choice of two) | | |
| The Convention Fight | Begins and feeds the machine; 25 PP | McNutt forced Townsend's nomination through a bitter convention in 1936 [IDN 10] |
| Repeal the Act | Removes The Reorganised Executive; reforms the machine; -50 PP; +5% democratic | the Republican legislature repealed the act in 1941 [IDN 12]; brought forward |
| Governor Townsend | Not before the November 1936 election; Townsend leads (a leader role added to the advisor); McNutt retires; spirit The Hoosier Democracy (+5% stability, +5% PP gain) | Townsend's election over Springer by more than 180,000 [IDN 10] |
| The Utility Commission | 50 PP; +5% factory output for a year | the commission that claimed five million dollars saved in two years [IDN 4][IDN 5] |
| The Republican Ticket | Not before the November 1936 election; McNutt retires; breaks the machine; +5% stability | fourteen counties returned to the Republicans in 1936 [IDN 9]; the 1941 repeal [IDN 12] |
| The Cornfield Conference | Capehart leads (a leader role added to the advisor); spirit The Cornfield Republicans (+5% stability, +5% factory output, -5% PP gain) | Capehart's 1938 conference that revived the party [IDN 51]. **Invented:** Capehart as governor; the real nominee, Springer, has no dates in the dossier |

**Paul the Fifth (non-aligned).** McNutt sets aside the one-term rule, on Morton's precedent.

| Focus | Effect | Source |
| --- | --- | --- |
| The Indiana Dictator | +10% non-aligned, movement boost | Time's headline of February 1933 [IDN 6] |
| The Two Percent Club | Begins and feeds the machine; 25 PP | the levy on state salaries, exempted from the corrupt practices law [IDN 4][IDN 5][IDN 76] |
| The Beer Permits | 75 PP; feeds the machine; -3% stability | beer distributorships for contributors after repeal on 25 February 1933 [IDN 4][IDN 5] |
| The Legion Posts | +5% war support; Veterans' Leagues +5 | McNutt was national commander of the American Legion in 1928 to 1929 [IDN 4] |
| Morton's Precedent | +10% non-aligned; 50 PP | Morton governed alone from 1863 to 1865 through his own bureau of finance [IDN 68] |
| **The fork** (choice of two) | | |
| Paul the Fifth | Non-aligned government, no elections; McNutt leads as a despot; removes The Reorganised Executive; spirit Governor Without Term (+15% PP gain, -5% stability, democratic drift -0.02); the machine rules | Jenner's "Paul the Fifth" [IDN 5]; the dossier's strongman path (IDN section 2) |
| The Soldier-Caretaker | Non-aligned government, no elections; Tyndall arrives and leads; McNutt retires; removes The Reorganised Executive; spirit The Caretaker Government (+5% stability, +10% war support, -10% PP gain) | Tyndall, banker and Legion treasurer, commanding the 38th Division [IDN 15]; the dossier's caretaker option. Invented |
| The Hoosier State | Army experience 15; 3,000 manpower; -3% stability | the dossier's non-aligned country name (IDN section 10). Invented |

**The Realm (fascist), written critically.** No fascist party of any size existed (IDN section 2). The path is the
Klan's ruin pulled back together, with its cost carried by its targets: the Catholic fifth of the state, Black and
Jewish Hoosiers and the Calumet's immigrant workers (IDN section 9). It is the weakest path.

| Focus | Effect | Source |
| --- | --- | --- |
| The Klan's Remnant | +5% fascist, movement boost | about 4,000 members by 1930, down from over 250,000 [IDN 21] |
| The Prisoner at Michigan City | Event 9: Stephenson's petition | Stephenson, in the state prison since November 1925, offering to name names [IDN 21][IDN 55] |
| The Realm Rebuilt | +10% fascist; The Far Right +5; -5% stability | the Klan's 1924 to 1925 hold on the legislature [IDN 21] |
| The Muncie Weekly | Not before 1937; 25 PP; The Far Right +5 | Court Asher's X-Ray of Muncie, from about 1937 [IDN 56] |
| Close the Parochial Schools | -5% stability; spirit The Flight from Indiana (monthly population -10%, factory output -5%), which no focus removes; Illinois, Ohio, Michigan and Kentucky -20 opinion | the Klan wanted the Catholic schools closed [IDN 21]; written as a cost |
| The Indiana National State | Needs fascism above 30 percent or in government; fascist government, no elections; the Klan Realm leads; McNutt leaves the state; removes The Reorganised Executive; spirit The National State (+10% war support, -10% stability) | the dossier's Realm of Indiana (IDN section 10). Invented |
| The Klavern Guard | Army experience 10; 2,000 manpower; -5% stability | invented |

**Debs's Town (communist slot, socialist in substance).** The real left was Socialist (IDN section 2); the takeover is
not available before 1938.

| Focus | Effect | Source |
| --- | --- | --- |
| Debs's Town | +5% communist, movement boost | Terre Haute, home of Eugene Debs [IDN 27] |
| The Labor Holiday | +5% communist; Industrial Unions +5; -3% stability | the 48 unions' general strike of 22 July 1935 [IDN 58][IDN 59] |
| The Unemployment Council | +5% communist; Civil Rights +5 | Luesse's Indianapolis council and its 1931 statehouse march [IDN 61] |
| Columbia Conserve | 50 PP; +5% communist | William Hapgood's workers' management at the Columbia Conserve Company [IDN 29] |
| Hapgood Comes Home | Not before 1937; +10% communist | Powers Hapgood, Socialist candidate in 1932, CIO organiser [IDN 29][IDN 8] |
| The Indiana Workers' Commonwealth | Not before 1938; communist government, no elections; Hapgood leads; McNutt leaves the state; removes The Reorganised Executive | the dossier's country name (IDN section 10). Invented |
| The Calumet Councils | Shared Workers' Commonwealth spirit; -5% stability | Jessie Reese and the party's foothold in the East Chicago mills [IDN 77]. Invented |

### 2.2 The Klan's Shadow (flavour, 9)

Open on every path but the Realm. Each reform costs political power or short-term stability (the rural backlash) and
gives Civil Rights or lasting stability (IDN section 10, branch 5).

| Focus | Effect | Source |
| --- | --- | --- |
| The Klan's Shadow (root) | 25 PP | IDN section 9 |
| Reopen the Marion Case | -50 PP; Civil Rights +10; The Far Right -5; -3% stability | the 1930 lynching, Bailey and Attorney General Ogden, nobody convicted [IDN 22] |
| Enforce the Anti-Lynching Law | +3% stability; Civil Rights +5 | the 1931 law [IDN 79] |
| Open the High Schools | -50 PP; Civil Rights +10; -3% stability; 1,000 manpower | Crispus Attucks, opened in 1927 under a Klan school board [IDN 23][IDN 26] |
| Repeal the 1927 Law | -25 PP; Civil Rights +5; +2% stability | the sterilisation law, in force in 1936, about 2,500 sterilised [IDN 24][IDN 57] |
| The Miami Nation | Civil Rights +4; +2% stability; event 6 no longer fires | the Miami who stayed in 1846, recognition withdrawn in 1897 [IDN 25] |
| The Indianapolis Times | 25 PP; The Far Right -5 | the 1928 Pulitzer for exposing the Klan [IDN 21] |
| South Bend, 1924 | +3% stability; The Far Right -3 | Notre Dame students fought Klan marchers [IDN 21] |
| Strike Down the Sundown Ordinances | Needs the two above; -50 PP; Civil Rights +10; -5% stability | Loewen's hundred-odd sundown towns [IDN 66] |

### 2.3 Martial Law at Terre Haute (the starting crisis, 9)

Indiana's first crisis. Each of the three choices removes **Martial Law in Vigo County**. No option rewards violence
against strikers: the employers' option pays in output and takes its cost in stability and the communist drift.

| Focus | Effect | Source |
| --- | --- | --- |
| Martial Law at Terre Haute (root, 5) | 25 PP | martial law from 22 July 1935, kept about six and a half months [IDN 58][IDN 59] |
| **The troops** (choice of three) | | |
| Recognise the Union and Lift | -50 PP; lifts the emergency step if it still holds; Industrial Unions +5, Business Federation -3 | the Columbian strike for a closed shop [IDN 28]; no labour board in the lore |
| Keep the Troops In | 50 PP; spirit The Guard's Peace (+5% factory output, -5% stability, communist drift +0.02) | the plant reopened non-union behind Guard lines [IDN 59]; the historical side |
| Let the Socialists Meet | -25 PP; event 10, the meeting | the Socialists who came to test the ban on meetings (IDN section 5, unverified) |
| The Eleven Coal Counties | Coal +3 in Central Indiana and +2 in the south | martial law in eleven coal counties from 1933; coal back above 20 million tons by 1940 [IDN 4][IDN 74] |
| A State Division of Labor | Needs Recognise or the meeting; -50 PP; Industrial Unions +5; events 3 and 4 gain a mediation option | Townsend's state Division of Labor of 1937 [IDN 10] |
| The Strikebreakers' Passes | Needs Keep the Troops In; timed spirit The Open Shop (+5% factory output, -3% stability, a year); The Communist Left +5 | passes signed by a company officer and the Guard commander [IDN 59] |
| Settle Anderson | Needs the Division of Labor or the coal counties; Industrial Unions +5, +3% stability; event 3 does not fire | the General Motors strike at Anderson, 1937 [IDN 10] |
| The Harbor Settlement | Needs the Division of Labor; Industrial Unions +5; event 4 does not fire | Townsend's Little Steel settlement at Indiana Harbor [IDN 39] |

### 2.4 Steel, Engines and Wheels (economy, 10)

Hangs off the kept economy's Reopen the Mills and State University Research. Indiana's map has no steel; the dossier
calls that the main error and proposes 14 to 18 (IDN section 3). The two mill focuses give 10.

| Focus | Effect | Source |
| --- | --- | --- |
| Gary Works | Steel +6 in the Calumet | United States Steel's Gary Works [IDN 38] |
| Indiana Harbor | Steel +4 in the Calumet | Inland's 76-inch strip mill and tin mill [IDN 39] |
| The Lakeshore Mills | Not before 1938; one military factory in the Calumet | eighth in wartime armaments, 4.5 percent of the nation's [IDN 49] |
| The Whiting Refinery | Fuel silo in the Calumet; 25 PP | Standard Oil of Indiana at Whiting since 1889 [IDN 40] |
| The Crossroads Lines | Infrastructure +1 in Central and Northern Indiana and the Calumet | Crossroads of America; every trunk line to Chicago [IDN 49] |
| Studebaker's Recovery | 150 trucks | Hoffman and Vance out of receivership by March 1935 [IDN 35] |
| Buy the Auburn Works | One civilian factory in Northern Indiana; event 5 does not fire | Auburn, Cord and Duesenberg stop in 1937 [IDN 41]; the dossier's rescue (IDN section 10) |
| The Allison Twelve | Air research bonus (air equipment); event 1 then costs less | the V-1710, first flown 14 December 1936 [IDN 36] |
| Marmon-Herrington | Armour research bonus | half-tracks and light tanks from 1936 [IDN 37] |
| Father Nieuwland's Rubber | Synthetic refinery in Northern Indiana; before 11 June 1936 Nieuwland arrives as a theorist and an industry research bonus is added | Nieuwland's acetylene research behind neoprene; his death on 11 June 1936 [IDN 34] |

### 2.5 Stout Field (air, 4)

Replaces the shared air service.

| Focus | Effect | Source |
| --- | --- | --- |
| Stout Field | Needs The Guard Answers to the State; air experience 25 | the state bought the field in 1931 [IDN 14][IDN 16] |
| The 113th Observation Squadron | Air base +2 in Central Indiana | the squadron at Stout Field since 1926 [IDN 14] |
| The Purdue Airport | Air doctrine research bonus | the first university airport, given in 1930 [IDN 42] |
| Pursuit Squadrons | Needs The Allison Twelve; air experience 25 | Allison's engine (IDN section 3) |

### 2.6 The Cyclone Division (military, 8)

| Focus | Effect | Source |
| --- | --- | --- |
| The Cyclone Division | Needs The Guard Answers to the State; army experience 15; 1,000 infantry equipment | the 38th Division's headquarters and 76th Brigade [IDN 13] |
| Trucks for the Artillery | Artillery research bonus; 100 trucks | the field artillery converting from horses to trucks, 1935 to 1940 [IDN 14] |
| The Adjutant General's Staff | Army experience 10; 25 PP | Straub, adjutant general from 1933 [IDN 54] |
| Bring Home the Hoosier Officers | Army experience 20 | Walter Bedell Smith and Hershey, Indiana Guardsmen from 1911 [IDN 31][IDN 32] |
| Hershey's Draft Boards | 4,000 manpower; -2% war support | Hershey, later director of Selective Service [IDN 32] |
| Fort Benjamin Harrison | 2,000 manpower; army experience 10 | the 11th Infantry's post until 1939 [IDN 17][IDN 18] |
| The Naval Militia | Navy experience 15 | units at Indianapolis and Michigan City [IDN 20]; Spruance [IDN 33] |
| The Cyclone Field Army | Not before 1939; 5,000 manpower, army experience 25 | the division's induction in 1941 [IDN 13] |

### 2.7 The Ohio Valley (foreign, 8)

| Focus | Effect | Source |
| --- | --- | --- |
| The Fifth Corps States | Kentucky, West Virginia and Ohio +10 opinion | the Fifth Corps Area and the shared 38th Division [IDN 13][IDN 53] |
| **The two capitals** (choice of two) | | |
| Answer Columbus | Needs Ohio's Restoration proclaimed, and Washington not recognised; Indiana recognises Columbus | Ohio's Columbus Restoration (docs/design/OHI_tree.md) courts Indiana |
| Chicago's Market | Illinois +15 opinion; infrastructure +1 in the Calumet | Chicago's banks, railways and markets dominate the north of the state (IDN section 8) |
| The Cyclone States | From 1938, if Ohio leads no league and Indiana is in none: founds the Ohio Valley League and invites Kentucky and West Virginia | the shared division and Camp Knox [IDN 13] |
| The Ohio River Line | Offer to Kentucky: if accepted, the dispute is settled as by compact for three years and both gain +25 opinion; Kentucky decides | `ohio_river` in data/disputes.toml; invented |
| Levees on the Ohio | Infrastructure +1 on the Ohio shore; Kentucky +10 opinion; event 2 costs no manpower | the 1937 flood; the river towns cannot be defended without levees (IDN section 8) [IDN 43][IDN 44] |
| The Calumet Harbour Commission | Illinois +10 opinion; 25 PP | the Calumet is physically part of greater Chicago [IDN 39][IDN 81] |
| The Chicago Protest | Not on the Realm; Britain +10, Germany -10 opinion; 25 PP | McNutt's keynote against Nazi treatment of German Jews, 27 March 1933 [IDN 5] |

## 3. Spirits

New in data/ideas/IDN.toml: The Gross Income Tax, The Hoosier Democracy, The Cornfield Republicans, Governor Without
Term, The Caretaker Government, The Flight from Indiana (a lasting cost of the Realm), The National State, The Guard's
Peace, and the timed The Open Shop and The Utility Commission.

Changes to the starting spirits (data/ideas/start_IDN.toml), because Indiana no longer sees the shared politics
branch: **The Reorganised Executive** is removed by Repeal the Act, Paul the Fifth, The Soldier-Caretaker, The Indiana
National State and The Indiana Workers' Commonwealth; **Martial Law in Vigo County** by any of the three Terre Haute
choices. Crossroads of America is unchanged. The dossier's Two Percent Club spirit is the shared machine
(data/machines.toml, `[machines.IDN]`, dormant until The Convention Fight or The Two Percent Club begins it).

## 4. Events

All six 0.9 historical events move from the history library into data/events/IDN.toml (namespace `dsa_idn`), so
data/history/IDN.toml is removed; two more dated events and three focus or offer events are added. The other player
always decides.

1. **The Allison Engine Flies** (14 December 1936): pay for the test (cheaper after The Allison Twelve) or leave it to
   General Motors [IDN 36]. From the history library.
2. **The River Rises** (21 January 1937): evacuate with the whole division, or wait; after Levees on the Ohio the
   waiting option costs no manpower [IDN 43][IDN 44]. From the history library.
3. **Strike at Anderson** (February 1937, unless Settle Anderson is done): the Guard then the Division of Labor, or the
   Guard alone; a third option after A State Division of Labor [IDN 10]. From the history library.
4. **Indiana Harbor Shut Down** (26 May 1937, unless The Harbor Settlement is done) [IDN 39]. From the history library.
5. **The Last Cord** (August 1937, unless Buy the Auburn Works is done) [IDN 41]. From the history library.
6. **The Miami Nation of Indiana** (30 September 1937, unless The Miami Nation is done) [IDN 25]. From the history
   library.
7. **A Death at Notre Dame** (11 June 1936): Nieuwland dies; if he was in the rubber programme, his assistants carry
   it on (a research bonus) or the work stops [IDN 34].
8. **The Cornfield Conference** (August 1938, democratic, unless the Republicans already govern): a Republican
   businessman gathers thousands on his farm; the opposition grows unless the machine is broken or reformed [IDN 51].
9. **The Prisoner at Michigan City** (from The Prisoner at Michigan City): refuse him (no cost), or release him (The
   Far Right +10, +5% fascism, -5% stability and every neighbour's opinion) [IDN 21][IDN 55]. Never the efficient
   option.
10. **The Socialists' Meeting** (from Let the Socialists Meet): the meeting passes off peacefully (+3% stability), or
    the Guard breaks it up (-5% stability, The Communist Left +5) [IDN 59].
11. Offer: **Indiana Proposes an Ohio River Compact** (to Kentucky, with replies to Indiana).

With eight dated events Indiana is above the standards' six; the exception is written down here because all six of
the library's events now sit in the tree and the two new ones are the dossier's own proposals (IDN section 10).

## 5. Characters

Through tools/characters.py, in data/characters/IDN.toml. Every person is real and cited.

- **Country leaders:** Paul V. McNutt (democratic, start; a despot after Paul the Fifth) [IDN 4]; M. Clifford Townsend
  (democratic, Governor Townsend; his advisor entry gains a leader role by script) [IDN 10]; Homer E. Capehart
  (democratic, The Cornfield Conference; likewise) [IDN 51]; Robert H. Tyndall (non-aligned) [IDN 15]; the Klan Realm
  of Indiana (fascist, a collective name, since no party existed) [IDN 21]; Powers Hapgood (communist slot) [IDN 29].
- **New:** Julius A. Nieuwland, theorist, arriving by Father Nieuwland's Rubber before his death [IDN 34].
- Advisors, chiefs and generals are unchanged from 0.9.

## 6. Budget

Factories: 7 from the kept shared economy (Reopen the Mills 2, Industrial Expansion 1, A State Arsenal 2, Arsenal of
the State 2), plus Buy the Auburn Works 1 and The Lakeshore Mills 1, not before 1938: 9, the top of tier 2. Steel +10
(the map's missing district). Research bonuses: 6 (air equipment, armour, industry while Nieuwland lives, air
doctrine, artillery, and the Allison test's air experience is not counted). Free war goals or claims: none.

## 7. Layout

Columns as Indiana sees them, every pair on a row at least two apart: The One-Term Rule 0 to 15, The Klan's Shadow 17
to 21, Martial Law at Terre Haute 24 to 29, the kept economy moved right by 14 (32 to 44) with Steel, Engines and
Wheels 46 to 54, the kept military moved right by 20 (56 to 66) with Stout Field 68 to 71 and the Cyclone Division 73
to 79, the kept foreign policy moved right by 35 (84 to 97) with the Ohio Valley 100 to 106, and the agendas moved
right by 46 (111 to 129). The same frame as Illinois.

## 8. Where Indiana meets other trees and mechanics

- **Machine politics.** `[machines.IDN]`: the Democratic State Organisation under Frank McHale, start 50. The
  Convention Fight and The Two Percent Club begin it; The Beer Permits feeds it; Paul the Fifth makes it rule; Repeal
  the Act reforms it; The Republican Ticket, the Realm and the Commonwealth break it.
- **Emergency rule.** Indiana starts on the first step. Recognise the Union and Lift ends it as the shared decision does
  (when the step still holds); Paul the Fifth and the Soldier-Caretaker replace it with their own governments.
- **Ohio.** Ohio's Envoys to the Valley (`dsa_ohi.7`) already reach Indiana; Answer Columbus is the same recognition
  taken from Indiana's side (`dsa_col_recognise`). Indiana's tree does not touch Ohio's files.
- **Illinois.** A Union of Equals and The Calumet District already give Indiana opinion of Illinois; Chicago's Market and
  the Harbour Commission answer them. Indiana claims nothing in Illinois: the dossier's Calumet claim (IDN section 8) is
  left as an interest.
- **Kentucky.** The Ohio River offer uses the dispute's own settle effect and global flag, as Ohio's Lake Erie offer
  does; a Kentucky tree should check `dsa_dsp_ohio_river_settled`.

## 9. Open questions and later work

- Springer as the Republican leader, once his dates are found (IDN Gaps); Capehart stands in.
- Fort Benjamin Harrison and the Jeffersonville Quartermaster Depot are not in data/installations.toml; adding them
  would let the shared installations mechanic run them.
- The Bailey article on Terre Haute [IDN 60] should be read before the meeting event's text is final.
- Portraits for everyone but McNutt.
