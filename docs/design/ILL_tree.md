# The Illinois focus tree

Status: **first version built (0.11), untested in game.** The fifth state tree after Texas ([TEX_tree.md](TEX_tree.md)),
Louisiana ([LOU_tree.md](LOU_tree.md)), Georgia ([GRG_tree.md](GRG_tree.md)) and Ohio ([OHI_tree.md](OHI_tree.md)), in
data/focus/ILL.toml, with spirits in data/ideas/ILL.toml, events in data/events/ILL.toml and characters in
data/characters/ILL.toml. Sources: the Illinois dossier [docs/research/us/ILL.md](../research/us/ILL.md), cited below as
[ILL n] for its numbered sources and "ILL section n" for its sections. Rules: [standards.md](../standards.md),
[lore.md](../lore.md), [blocs.md](blocs.md), [foreign.md](foreign.md).

Illinois is tier 1, leader of the Great Lakes Council (Michigan at home, Wisconsin as its alternative), with the
`build_bloc` agenda and the traits `machine` and `federal_installation` (data/blocs.toml). It starts democratic under
Governor Henry Horner (democratic 60, non-aligned 26, communist 8, fascist 6) with three state spirits: Springfield and
City Hall, The Mine War, and State Sovereignty, National Union (data/ideas/start_ILL.toml). Its election falls on 3
November 1936 (data/politics.toml); its one dispute is foreign, the Chicago Diversion with Canada (data/foreign.toml);
Washington's property register lists the Rock Island Arsenal (data/washington.toml). The map splits the state into the
Prairie and Coal Belt (395, the capital), Chicago and Cook (1162), Egypt (1163) and Metro East (1108).

**The idea of the tree.** No other state starts with its capital and its metropolis at war inside one party (ILL
section 5). On 1 January 1936 Horner, an honest probate judge who refused the Chicago organisation its payroll, is
three and a half months from the primary in which Mayor Kelly and Patrick Nash mean to throw him out [ILL 2][ILL 3][ILL
59]. Downstate, the Progressive Miners and John L. Lewis's union are in the fifth year of a war fought with dynamite
[ILL 24][ILL 25]. Chicago is the crossroads of the continent and was half unemployed in 1933 [ILL 21]. The tree asks
who governs Illinois, Springfield or City Hall, and what each answer costs the other half of the state; and it makes
Chicago the capital of a Great Lakes council built on the old Sixth Corps Area [ILL 13].

## 1. What Illinois keeps and what it replaces

| Shared area | For Illinois | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by Springfield and City Hall: four Illinois paths | The dossier names real people for every ideology and a political crisis already under way (ILL sections 2 and 5) |
| Economy (20) | **Kept**, less Feed the Organisation, with Hog Butcher for the World beside it | The Great Collapse answer is shared; Chicago's rails, yards, mills and plants are Illinois's own (ILL section 3). The machine has its own path (section 2.1) |
| Military (17) | **Kept**, less the three air focuses, with Chanute Field and the Arsenal on the Prairie beside it | The Air Corps Technical School gives Illinois its own air claim (ILL section 4) |
| Foreign policy (13) | **Kept**, less Old Claims, with the Great Lakes Council beside it | Bloc and Washington mechanics stay identical; Illinois has no state dispute to press, and its foreign quarrel is the diversion |
| Agendas (15) | **Kept** | Driven by tools/agendas.py; Illinois's `build_bloc` agenda opens Lead the Region |

Kept from the shared tree: the recovery chain, scrip or gold and the state bank, the factories and research, the
Guard, Seize the Federal Installations (the trait; Rock Island), the regional conference that creates the Great Lakes
Council, its joint command and common market, Answer Washington, and the Lead the Region agenda. Hidden shared
focuses: Feed the Organisation (the machine branch of the economy), A State Air Service (with Pursuit and Attack
Squadrons) and Old Claims. Farm Relief, the ports, Coal and Steel, mining, oil and the navy stay hidden by their own
trait conditions: Illinois has none of those traits. Illinois has no alternative bloc and is no small state, so Seek a
Protector and Look to Another League do not show either.

Size: 79 new focuses and about 36 shared ones visible to Illinois, about 115 in all, within the standards' 80 to 120.
Four exclusive political paths, the three-way choice over the mine war, the choice over the police line, the choice
over the covenants, the choice over the 8th Infantry, the choice over the diversion and the choice between the two
publishers keep one game to about half.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. Movement strengths are the variables `dsa_mv_<id>`
(movements.md). The AI's default path follows the history as the lore bends it: Horner beats the machine in April
1936, the Judge's Republic, state arbitration in the coalfield, the police line at Republic Steel, Marshall kept, the
Council convened from Chicago, and the Tribune's Midwest.

### 2.1 Springfield and City Hall (politics, 27)

The root replaces The Union Is Gone. Four mutually exclusive paths follow, each of six or more focuses, ending in a
change of government (or, for Horner, its confirmation) and a spirit. They call the shared movement effects as the
shared and Ohio paths do. Every path's turning point removes **Springfield and City Hall**: the contest is settled.

| Focus | Effect | Source |
| --- | --- | --- |
| **After the Stadium** (root, 5) | 50 PP, +5% stability | the deadlocked convention of July 1932 was held in Chicago (ILL section 10; lore.md) |

**The Judge's Republic (democratic): Horner, the sales tax and downstate.** The AI's default. Horner leads at the
start and keeps leading; the tree runs on his clock (section 4, The Governor Is Stricken).

| Focus | Effect | Source |
| --- | --- | --- |
| The Judge's Veto | +10% democratic, movement boost | Horner's veto of Kelly's bookmaking bill [ILL 2][ILL 59] |
| Downstate for Horner | +3% stability, 50 PP; Horner carries the April primary more easily (event 1) | the downstate landslide that beat Cook County in April 1936 [ILL 3] |
| The Sales Tax Fund | Spirit The Sales Tax Fund (+5% stability, -5% PP gain) | the 2 then 3 percent sales tax, with no federal relief the whole relief system [ILL 2]; ILL section 10 |
| An Honest Payroll | Removes Springfield and City Hall; -50 PP, +5% stability | Horner's hostility to payroll patronage [ILL 2] |
| The Judge's Republic | Not before the November 1936 election, unless Horner won the primary; democratic government with elections; Horner leads; spirit The Judge's Republic (+10% stability, +5% PP gain) | his re-election over Brooks, 53.1 to 43.2 percent [ILL 3]; the "Judge's Republic" of ILL section 10 |
| Stelle's Veterans | Stelle arrives as an advisor and as Horner's successor-in-waiting; +3% war support | John H. Stelle, state treasurer, Legion organiser [ILL 43] |
| A Union of Equals | 50 PP; Michigan, Wisconsin and Indiana +10 opinion | the seal's motto, State Sovereignty, National Union (ILL section 7) |

**The Organization (non-aligned): Kelly and Nash.** The machine takes the state. Its second focus gives the shared
machine spirit, **The Organisation** (`dsa_patronage_spirit`), so the shared mechanic New York's session is building can
hook in here (section 8).

| Focus | Effect | Source |
| --- | --- | --- |
| The Organization | +10% non-aligned, movement boost | the Cook County Democratic Organization [ILL 22][ILL 23] |
| The Precinct Captains | Shared spirit The Organisation; 25 PP | ward-level relief in exchange for votes (ILL section 10, branch 2) |
| The Sanitary District | Infrastructure +1 in Chicago and the Prairie; 25 PP | Kelly was the Sanitary District's chief engineer and Nash its sewer contractor [ILL 22][ILL 23] |
| License the Books | 100 PP; spirit The Syndicate's Price (-5% stability, -3% research speed), removed by The Crime Commission | the bookmaking bill Horner vetoed [ILL 59]; the syndicate that outlived Capone (ILL section 4) |
| Bring in the South Side | Civil Rights +10, +3% stability, +5% non-aligned | Mitchell's defeat of De Priest in 1934 and the Black vote moving to the machine [ILL 44] |
| The Mayor Takes Springfield | Not before the April 1936 primary; non-aligned government, no elections; Kelly leads, Horner retires to Winnetka; removes Springfield and City Hall; spirit The Commonwealth of the Wards (+10% PP gain, +5% construction speed, democratic drift -0.02) | the dossier's Commonwealth of Illinois (ILL section 10); invented |
| The Free City and State | Two extra building slots in Chicago; -3% stability | the dossier's "Free City and State of Chicago" (ILL section 10); invented |

**The Nationalists (fascist): Jenkins, written critically.** No fascist party of any size existed (ILL section 2).
The path is the third-party vote of 1935 and 1936 allowed to grow into Jenkins's later Hitlerism, at a cost carried by
its targets (Jewish, Black, Catholic and immigrant Chicagoans, and union members). It is the weakest path: its
government needs the far right strong and the old contest unsettled, and it costs population, workforce and the
Cardinal.

| Focus | Effect | Source |
| --- | --- | --- |
| The Union Progressives | +5% fascist, movement boost | Jenkins's 8.3 percent for mayor in 1935, his Union Progressive line [ILL 28] |
| Big Bill's America First | 50 PP; The Far Right +5 | Thompson's 1927 "America First" and his German and Irish following [ILL 36] |
| Money from the Bund Hall | +10% fascist, -5% stability | the Teutonia, the Friends of New Germany and the Bund in Chicago [ILL 29][ILL 30] |
| The Red Network | Industrial Unions -10, communist -5%; spirit The Flight from Chicago (monthly population -10%, factory output -5%), which no focus removes | Dilling's 1934 blacklist [ILL 31]; the cost falls on its targets |
| The Illinois Nationalist State | Needs fascism above 30 percent or in government, and Springfield and City Hall still held; fascist government, no elections; Jenkins leads, Horner leaves the state; spirit The Nationalist State (+10% war support, -10% stability) | the dossier's country name (ILL section 10); invented |
| The Party Guard on the Lakefront | Army experience 15, 2,000 manpower, -5% stability; Cardinal Mundelein refuses the regime and leaves the government | Mundelein, Coughlin's opponent and Hitler's public critic [ILL 42]; invented |

**Black Diamonds, Red Flags (communist): the miners, the South Side and the yards.** Firmly alt-history: the party had
no ballot line in 1936 (ILL section 2). It comes through the Progressive Miners, the unemployed and the organising
drives; the takeover is not available before 1938.

| Focus | Effect | Source |
| --- | --- | --- |
| Gillespie, 1932 | +5% communist, movement boost | the Progressive Miners founded at Gillespie [ILL 24] |
| The South Side Councils | +5% communist; Civil Rights +5 | Haywood's Hands Off Ethiopia campaign, Lightfoot's 1932 vote [ILL 33][ILL 34] |
| The Yards and the Mills | Not before 1937; +10% communist, -5% stability; Industrial Unions +5 | the stockyard and steel organising drives (ILL section 2) |
| Childs's District | +10% communist | Morris Childs, the party's state secretary [ILL 32] |
| The Illinois Workers' Commonwealth | Not before 1938; communist government, no elections; Childs leads, Horner leaves the state; removes Springfield and City Hall | the dossier's country name (ILL section 10); invented |
| The Councils Run the Yards | Shared Workers' Commonwealth spirit; -5% stability | invented |

### 2.2 Upstate and Downstate (flavour, 8)

The state's own story, open on every path: the Black Belt, the crime commission and Egypt.

| Focus | Effect | Source |
| --- | --- | --- |
| Upstate and Downstate (root) | 25 PP | the WPA guide's upstate and downstate (ILL section 12) [ILL 63] |
| The Negro in Chicago | 25 PP; Civil Rights +5 | the Chicago Commission on Race Relations, 1919 to 1922 [ILL 46] |
| **The Covenants** (choice of two) | | |
| Strike Down the Covenants | Not on the Nationalist path; -50 PP; Civil Rights +15; -3% stability (the backlash); 2,000 manpower | covenants upheld by Illinois courts, Hansberry v. Lee [ILL 45]; the Real Estate Board's 1917 policy [ILL 46] |
| The Board's Map in Law | 50 PP; Civil Rights -15; spirit The Colour Line (monthly population -5%, recruitable population -5%, -3% stability), which no focus removes | ILL section 10, the civil rights sub-branch; written as a cost, never a reward |
| Open the Yards and the Railways | Needs Strike Down the Covenants; factory output +3% for a year; Mitchell's case against the railways | Mitchell's suit over segregated railway cars [ILL 44]; the interracial packinghouse union [ILL 21] |
| The Crime Commission | Removes The Syndicate's Price, or +3% stability; -50 PP; on the Organization path a further -5% stability | the syndicate that outlived Capone (ILL section 4) |
| Egypt Asks to Be Heard | Infrastructure +1 in Egypt; +2% stability | Egypt, the southern quarter, and its 1861 Marion meeting (ILL section 12) [ILL 63][ILL 64] |
| Bloody Williamson | The Far Right -5; -25 PP | Herrin, 1922, and the Klan in Williamson County [ILL 48] |

### 2.3 Coal Dust and Steel (the labour question, 8)

Illinois's two labour wars: the coalfield, still running on game day, and the steel strike of 1937. No option rewards
violence against strikers: the employers' option pays in output and takes its cost in stability and the communist
drift. Each of the three coalfield choices removes **The Mine War**.

| Focus | Effect | Source |
| --- | --- | --- |
| Coal Dust and Steel (root) | 25 PP | ILL section 5 |
| **The Mine War** (choice of three) | | |
| Back the Progressives | -25 PP; Industrial Unions +5, +3% communist | the 18,000 who broke with Lewis [ILL 24] |
| A State Coal Board | -75 PP; spirit The Coal Board (+5% local resources, +3% stability) | state arbitration (ILL section 10, branch 4); invented |
| Lewis and Peabody | 50 PP; spirit Peabody's Peace (+10% local resources, -3% stability, communist drift +0.01) | Peabody Coal and Lewis's union, the Guard at Taylorville and Pana [ILL 25]; the historical side |
| The Packinghouse Union | Needs the Progressives or the Coal Board; Civil Rights +5, Industrial Unions +5, +3% stability | the interracial packinghouse union of the late 1930s [ILL 21] |
| **The Police Line** (choice of two) | | |
| Let the Strikers March | -25 PP; Memorial Day can end with a peaceful picket (event 3) | the La Follette finding that the clash would not have happened but for the refusal to let them march [ILL 61] |
| The Police Line | Spirit The Employers' Peace (+10% factory output, -5% stability, communist drift +0.02); Memorial Day plays out as it did | the 300 police at Republic Steel [ILL 27]; the historical choice |
| A Steel Settlement | Needs Let the Strikers March; Industrial Unions +10; spirit The Steel Settlement (+5% stability, +5% recruitable population, -5% PP gain) | invented, the recognised union the strikers marched for |

### 2.4 Hog Butcher for the World (economy, 11)

Hangs off the kept economy's Reopen the Mills and State University Research.

| Focus | Effect | Source |
| --- | --- | --- |
| Crossroads of the Continent | Infrastructure +1 in Chicago, the Prairie and Metro East | the greatest rail junction in the world (ILL section 3, unverified rank); the dossier's spirit Crossroads of the Continent |
| The Union Stock Yards | Spirit Hog Butcher for the World (consumer goods -5%) | the Stock Yards, Armour, Swift and Wilson (ILL section 3, unverified) |
| Insull's Wreckage | -25 PP; one extra building slot in Chicago and in the Prairie | the Insull collapse and the hatred of utility finance [ILL 39] |
| Harvester's Trucks | 150 trucks | International Harvester's wartime trucks [ILL 51] |
| Caterpillar at Peoria | Armour research bonus | Caterpillar's tracked tractors [ILL 52]; Rock Island's Mark VIII tanks [ILL 18] |
| Electro-Motive at La Grange | Not before 1937; industry research bonus | the La Grange plant, locomotives from 1937 [ILL 50] |
| The South Works | Steel +4 in Chicago | South Chicago steel (ILL section 3, unverified) |
| Rock Island Arsenal | Artillery research bonus | the arsenal [ILL 18] |
| Western Cartridge at East Alton | Infantry weapons research bonus | the Olin firm and Winchester [ILL 49] |
| The East Alton Works | Not before 1940; one military factory in Metro East | about 17,000 workers on ammunition in the war [ILL 49] |
| Compton's Laboratory | Not before 1938; needs State University Research; nuclear research bonus | Compton at the University of Chicago [ILL 41] |

### 2.5 Chanute Field (air, 4)

Replaces the shared air service.

| Focus | Effect | Source |
| --- | --- | --- |
| Chanute Field | Needs The Guard Answers to the State; air experience 25 | the Air Corps Technical School, 1922 to 1938 [ILL 19] |
| The Technical School | Air research bonus (air equipment) | its wooden buildings and fires, rebuilt from 1938 [ILL 19] |
| Scott Field | Air base +2 in Metro East | the Army's airship station, given up in 1937 [ILL 20] |
| The Municipal Airport | Air base +2 in Chicago | Chicago's airport (ILL section 4, unverified) |

### 2.6 The Arsenal on the Prairie (military, 9)

Beside the kept Guard branch.

| Focus | Effect | Source |
| --- | --- | --- |
| The Prairie Division | Needs The Guard Answers to the State; army experience 15, 1,000 infantry equipment | the 33rd Division under Keehn [ILL 10][ILL 15] |
| Keep the Colonel | -50 PP, army experience 10; Marshall stays (event 2 does not fire) | Marshall in Chicago, November 1933 to August 1936 [ILL 14]; the home-state rule |
| Camp Grant | Army experience 15 | the division's summer camp near Rockford [ILL 10] |
| **The 8th Infantry** (choice of two) | | |
| The Fighting Eighth | 1,000 manpower, army experience 10, Civil Rights +5; closed on the Nationalist path | the all-Black officer corps since 1898, Warfield commanding [ILL 11] |
| Fold the Eighth into the Division | Army experience 5; Civil Rights -10, -2% stability | its real fate, conversion to artillery in 1940 [ILL 11]; written as a cost |
| Fort Sheridan | Army experience 15 | the Regular post on the lake [ILL 13][ILL 58] |
| The 106th Cavalry | Army experience 10; Michigan +10 opinion | the regiment shared with Michigan, the Black Horse Troop [ILL 12] |
| Great Lakes Reopened | Navy experience 25, 2,000 manpower | Naval Station Great Lakes, mothballed in 1933 [ILL 17] |
| The Prairie Field Army | Not before 1939; 5,000 manpower, army experience 25 | the division's induction in 1941 [ILL 10] |

### 2.7 The Great Lakes Council (foreign, 12)

Beside the kept foreign branch.

| Focus | Effect | Source |
| --- | --- | --- |
| The Sixth Corps Area | Needs the Council convened and led by Illinois; army experience 15; Michigan and Wisconsin +10 opinion | the Chicago headquarters for Illinois, Michigan and Wisconsin [ILL 13] |
| A Lakes Command | Every member +10 army experience | the 1936 manoeuvres against the Wisconsin and Michigan division [ILL 10] |
| Envoys to Lansing and Madison | Michigan and Wisconsin +10 opinion | the Sixth Corps Area's states [ILL 13] |
| Mediate the Green Bay Islands | Offer to Wisconsin, then Michigan: if both accept, the Green Bay dispute is settled as by compact (three years) and both gain +25 opinion of Illinois; each player decides | `green_bay` in data/disputes.toml; invented |
| The Calumet District | Indiana +10 opinion; infrastructure +1 in Chicago | the Calumet steel district running into Indiana (ILL section 8, unverified); an economic interest, not a claim |
| The St. Louis Gateway | Missouri +10 opinion; infrastructure +1 in Metro East | East St. Louis, the eastern gateway to St. Louis (ILL section 8) |
| **The Diversion** (choice of two) | | |
| Keep the Diversion | +3% war support; Canada -15 opinion | `chicago_diversion` in data/foreign.toml; Kelly and Nash's Sanitary District [ILL 22][ILL 23] |
| A Lakes Water Treaty | Offer to Canada: if accepted, the dispute is settled as by treaty (three years), and the lake states that sued Illinois gain +15 opinion | invented |
| **The Two Publishers** (choice of two) | | |
| The Tribune's Midwest | +5% war support; United Kingdom -10 opinion; council members +5 opinion | McCormick's isolation and "Midwest first" [ILL 37] |
| The Daily News's World | United Kingdom and Canada +15 opinion; navy experience 10 | Knox's alignment with Britain [ILL 38] |
| The Seal's Bargain | Needs Recognise Washington; Washington's legitimacy +3; 50 PP | State Sovereignty, National Union on the seal (ILL section 7) |
| The Lakes Answer for Themselves | Needs Reject Washington; council members +10 opinion; +3% war support | invented |

## 3. Spirits

New spirits in data/ideas/ILL.toml (values in the file and in section 2): The Sales Tax Fund, The Judge's Republic, The
Syndicate's Price, The Commonwealth of the Wards, The Flight from Chicago (a lasting cost of the Nationalist path), The
Nationalist State, The Colour Line (a lasting cost of The Board's Map in Law), The Coal Board, Peabody's Peace, The
Employers' Peace, The Steel Settlement, Hog Butcher for the World; and three timed spirits: The Bedside Cabinet (event
6, -10% PP gain, two years), Memorial Day (event 3, -5% stability and communist drift +0.02, a
year) and The Yards Open (Open the Yards and the Railways, +3% factory output, a year).

Changes to the starting spirits (data/ideas/start_ILL.toml), because Illinois no longer sees the shared politics
branch: **Springfield and City Hall** is removed by An Honest Payroll, The Mayor Takes Springfield, The Illinois
Nationalist State and The Illinois Workers' Commonwealth; **The Mine War** by any of the three coalfield choices. State
Sovereignty, National Union is unchanged. The dossier's Hog Butcher Idle is not added: The Great Collapse already does
that work, and three spirits leave room inside the standards' four.

## 4. Events

Six historical events in data/events/ILL.toml (namespace `dsa_ill`), dated from game start, and two cross-nation
offers with their replies. The other player always decides.

1. **The April Primary** (14 April 1936, democratic Illinois with Horner leading): Horner carries downstate against
   Bundesen (+3% stability; flag `dsa_ill_horner_renominated`, which opens The Judge's Republic early), or the
   organisation's man wins the nomination (+8% non-aligned, Kelly's path opens wider, -25 PP). Downstate for Horner
   weights the AI towards the first [ILL 3][ILL 59].
2. **The Colonel's Orders** (August 1936, unless Keep the Colonel is done): keep Marshall (-50 PP, army experience
   10) or let him go home (+25 PP; Marshall leaves the state's service) [ILL 14]. Moved from the history library.
3. **Memorial Day at Republic Steel** (30 May 1937, not communist): after Let the Strikers March, the march reaches
   the gate and pickets peacefully (+3% stability); otherwise the shooting happens, and the choice is a state inquiry
   with the newsreel shown (-50 PP, Industrial Unions +5) or the coroner's verdict and the film locked away (timed
   spirit Memorial Day) [ILL 27][ILL 61]. Never a source of reward. Moved from the history library.
4. **A Rally in the Bund Hall** (August 1937): open Jenkins's books (-40 PP, The Far Right -5) or let the papers deal
   with him (The Far Right +4); on the Nationalist path the government closes the paper instead (+25 PP, +3%
   fascist, -3% stability) [ILL 28].
   Moved from the history library.
5. **The Trial at Springfield** (December 1937, while The Mine War is held or after Lewis and Peabody): let the
   sentences stand, widen the inquiry or pardon [ILL 25]. Moved from the history library, now conditional on the
   coalfield choice: Back the Progressives or the Coal Board means there is no trial.
6. **The Governor Is Stricken** (November 1938, Horner leading): a bedside cabinet (timed spirit The Bedside Cabinet)
   or Stelle as acting governor (Stelle arrives if he has not, and leads; Horner retires; -5% stability for the purge
   of Horner's circle) [ILL 2][ILL 43].
7. Offers: **Illinois Proposes to Mediate the Green Bay Islands** (to Wisconsin, then Michigan, with replies) and **A
   Lakes Water Treaty** (to Canada, with replies).

The history library (data/history/ILL.toml) keeps two episodes the tree does not write: Black Gold in Marion County
and The Cardinal Speaks. Its events 1, 3, 4 and 6 are gone; their numbers stay unused. With the library's two, Illinois
has eight dated events, above the standards' six; the exception is written down here, because the two left in the
library are not the tree's and would otherwise be lost.

## 5. Characters

Through tools/characters.py, in data/characters/ILL.toml, absorbing the 0.9 people pass. Every person is real and cited.

- **Country leaders:** Henry Horner (democratic, start) [ILL 2]; Edward J. Kelly (non-aligned, The Mayor Takes
  Springfield) [ILL 22]; Newton Jenkins (fascist) [ILL 28]; Morris Childs (communist) [ILL 32]; John H. Stelle
  (democratic, by Stelle's Veterans or event 6) [ILL 43]. Stelle was an advisor at start in 0.9; he now arrives with
  both roles.
- **Political advisors:** Patrick A. Nash, Robert R. McCormick, Frank Knox, Cardinal Mundelein, Arthur W. Mitchell,
  Elizabeth Dilling (fascist only), Harry Haywood (communist only), and Stelle when he arrives.
- **Chiefs and theorists:** Carlos E. Black (army chief), Charles G. Dawes (high command), Arthur H. Compton
  (theorist).
- **Generals (four):** Roy D. Keehn (field marshal), George C. Marshall (until event 2 lets him go), Frank R. McCoy and
  William J. Warfield.

## 6. Budget

Factories gained across the tree: 7 from the kept shared economy (Reopen the Mills 2, Industrial Expansion 1, A State
Arsenal 2, Arsenal of the State 2; Coal and Steel is hidden), plus the East Alton Works 1, not before 1940: 8, the top
of the tier 1 budget. Building slots: Insull's Wreckage 2 and The Free City and State 2 (non-aligned only). Research
bonuses: 6 (armour, industry, artillery, infantry weapons, nuclear, air equipment), the tier 1 budget. Free war goals
or claims: none.

## 7. Layout

Columns as Illinois sees them, left to right, with every pair on a row at least two columns apart: Springfield and City
Hall 0 to 15, Upstate and Downstate 16 to 21, Coal Dust and Steel 23 to 28, the kept economy moved right by 14 (32 to
44; its oil and mining focuses, hidden by their traits, still hold column 44) with Hog Butcher beside it (46 to 54),
the kept military moved right by 20 (56 to 66; the hidden navy holds 66) with Chanute Field (68 to 72) and the Arsenal
on the Prairie (74 to 82), the kept foreign policy moved right by 35 (84 to 97) with the Great
Lakes Council (100 to 108), and the agendas moved right by 46 (111 to 129).

## 8. Where Illinois meets the other 0.10 and 0.11 trees

**Michigan** (built in parallel; no Michigan file is touched here). Illinois uses only Michigan's existing state:
`country_exists = MCH`, opinion modifiers, the existing `green_bay` dispute and the Council's faction. What Illinois
offers Michigan: the Council's leadership and the Sixth Corps Area command (Michigan's home bloc is the Council), the
106th Cavalry's shared squadrons, and a mediation of Green Bay that only Wisconsin and Michigan together can accept.
What Illinois expects: that Michigan's tree answers Envoys to Lansing and Madison and the Council convention through
the shared bloc events, as now, and that if Michigan's tree adds its own Green Bay or Council focuses it checks
`dsa_dsp_green_bay_settled` rather than settling the dispute twice. If Michigan's tree makes the Black Legion or
Coughlin a Council-wide question, Illinois's Nationalist path and Bloody Williamson are the places to answer it.

**The shared machine-politics mechanic** (New York's session). Illinois builds none of its own. Where it should hook
in once merged:
- The Precinct Captains gives the shared spirit `dsa_patronage_spirit`; the mechanic's own effect (a boss's hold, a
  patronage meter or whatever it becomes) belongs in that focus's reward.
- Springfield and City Hall is the dossier's proposed balance between "Downstate" and "The Organization" (ILL section
  10, Unique mechanic). If the shared mechanic gives a state a boss behind the governor, Illinois's start should set
  Kelly and Nash as that boss and Horner as the governor fighting it, and the four focuses that remove the spirit
  should settle the mechanic's state as they settle the spirit.
- The April Primary (event 1) is the boss's first test; License the Books and The Crime Commission are the corruption
  levers the mechanic will want.
- Nash (`dsa_ill_patrick_nash`) is the natural boss character.

**Pennsylvania** (built in parallel). George Marshall is a Pennsylvanian. If Pennsylvania's tree brings him home, it
should check that Illinois has let him go (`has_country_flag = dsa_ill_marshall_released` on ILL) or not recruited
him; Illinois's event 2 sets that flag. A shared check is a follow-up for the merge.

## 9. Decided

Decided by the building session on 21 December 2026 and open to the user's review:

1. **Kelly, not Cermak.** The lore uses real 1936 office-holders; Kelly is mayor (ILL section 10, consequence 1).
2. **Marshall stays by default** if the player pays for it, and the AI keeps him six times in ten, as in the history
   library's version; letting him go is a real choice.
3. **No Springfield and City Hall bar.** The dossier's unique mechanic is a machine-politics mechanic, and the shared
   one is being built; Illinois's contest is a starting spirit that each path settles.
4. **The Republican "Colonel's Midwest"** (ILL section 10, branch 3) becomes the choice between the two publishers in
   the foreign branch, open to every path, not a fifth political path.
5. **Horner does not die by event.** The stroke is a choice between a bedside cabinet and Stelle; the 1940 election
   decides the rest.

## 10. Open questions and later work

- Whether Cermak should survive in the lore (ILL section 10): not taken up.
- A Republican leader (Brooks or Green) for a democratic government after an election: neither has full dates in the
  dossier, so the game generates one.
- A Lake Michigan flotilla under Great Lakes if the Lakes are ever made navigable.
- The Progressive Miners as a movement or a strike in data/strikes.toml, and Egypt as a secession region when the
  secession movements land.
- Portraits for everyone but Horner: the people pass.
