# The Oklahoma focus tree

Status: **first version built (0.10), untested in game.** In data/focus/OKL.toml, with spirits in data/ideas/OKL.toml,
events in data/events/OKL.toml and characters in data/characters/OKL.toml. Sources: the Oklahoma dossier
[docs/research/us/OKL.md](../research/us/OKL.md), cited below as [OKL n] for its numbered sources and "OKL section n"
for its sections. Rules: [standards.md](../standards.md), [lore.md](../lore.md), [blocs.md](blocs.md),
[movements.md](movements.md). Models: [ILL_tree.md](ILL_tree.md), [GRG_tree.md](GRG_tree.md) and
[TEX_tree.md](TEX_tree.md).

Oklahoma is tier 3, a member of the Oil Compact (Texas leads it) with the Southwest Defence Pact as its alternative, the
`build_bloc` agenda and the traits `jim_crow` and `emergency_rule` (data/blocs.toml). It starts democratic under
Governor E. W. Marland with three state spirits, The Guard on Every Corner, Oil Under the Statehouse and Black Blizzards
(data/ideas/start_OKL.toml); this tree adds the dossier's fourth, A Governor Without a Legislature. Its election falls on
8 November 1938 (data/politics.toml). Its dispute is the Red River with Texas (`red_river`, grade A, data/disputes.toml);
its secession movement is Sequoyah, whose region is Tulsa and Sequoyah (1120) and which claims Red River Country
(data/movements.toml, data/secessions.toml). The map splits the state into Central Oklahoma (374, the capital), the
Panhandle and Wheat Belt (1119), Tulsa and Sequoyah (1120) and Red River Country (1096).

**The idea of the tree.** On 1 January 1936 Oklahoma is a ruined oil baron's state: Marland lost his company to a
Morgan takeover, became the relief governor, and finds his programme blocked by Speaker Phillips's budget bloc in a
legislature of his own party [OKL 1][OKL 2][OKL 7][OKL 24]. Alfalfa Bill Murray, who ruled by martial law thirty times
over, is out of office and not out of politics [OKL 4]. The oil under the Capitol pays for everything and has been
settled with troops before [OKL 8]; the Panhandle is blowing away [OKL 7][OKL 47]; the Five Tribes still remember the
Sequoyah vote of 1905 [OKL 18]. The tree asks whether Oklahoma governs by law or by the Guard, and how it shares its oil
with Texas.

## 1. What Oklahoma keeps and what it replaces

| Shared area | For Oklahoma | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by Statehouse War: four Oklahoma paths | The dossier names a political quarrel under way and a real person for each road (OKL sections 2, 5, 10) |
| Economy (20) | **Kept**, less Black Gold and State Refineries, with The Oil Republic beside it | Proration, the Compact and the fields are Oklahoma's own (OKL sections 3, 5) |
| Military (17) | **Kept**, less the three air focuses, with Post Field and Thunderbirds and Fort Sill beside it | The artillery school and the 45th Division (OKL section 4) |
| Foreign policy (13) | **Kept**, with The Red River beside it | Old Claims stays: the Red River is a grade A dispute Oklahoma presses |
| Agendas (15) | **Kept** | Oklahoma's `build_bloc` agenda |

Size: 73 new focuses and about 37 shared ones visible to Oklahoma, about 110 in all, within the standards' 80 to 120.
Four exclusive political paths, the three-way choice over proration, the choice over the colour line, the choice over
the tribal governments, the choice over the Okies on Highway 66 and the choice at the Denison bridge keep one game to
about half.

## 2. The branches

Costs are in weeks. The AI's default path follows the history as the lore bends it: Marland's relief state, ending in
Josh Lee's Commonwealth after the 1938 election; proration by compact; the families let go west; the colour line
repealed only if the player chooses (the AI weights repeal low, as the state's real record did not); the tribal
governments recognised; free bridges offered to Texas.

### 2.1 Statehouse War (politics, 26)

The root replaces The Union Is Gone. Every path's turning point removes **A Governor Without a Legislature**.

| Focus | Effect | Source |
| --- | --- | --- |
| **Statehouse War** (root, 5) | 50 PP, +5% stability | Marland against Phillips's House, 1935 [OKL 2][OKL 7][OKL 21] |

**The Oilman's Relief State (democratic): Marland, then Lee.**

| Focus | Effect | Source |
| --- | --- | --- |
| Marland on the Radio | +10% democratic, movement boost | Marland's appeal to the voters by radio and speaking tour [OKL 2][OKL 7] |
| The Pension Again | -50 PP; Townsend -5; +3% stability | the 1935 pension initiative, voided in February 1936 [OKL 21] |
| A Welfare Department | Spirit A Welfare Department (+5% stability, -5% PP gain) | the July 1936 welfare questions and the department of August [OKL 21]; purely state-funded under the lore |
| Break the Budget Bloc | Removes A Governor Without a Legislature; -50 PP | Phillips's House rejected most of the programme [OKL 24][OKL 7] |
| A State Police | Removes The Guard on Every Corner; -25 PP; +3% stability | the Highway Patrol of 1937, first class of 125 [OKL 50] |
| The Homestead Exemption | +3% stability; Farmer-Labour -5 | Marland's programme (OKL section 10, branch 2) [OKL 2]; more than 60% of farmers tenants [OKL 7] |
| The Sooner Commonwealth | Not before the November 1938 election; democratic government with elections; Josh Lee arrives and leads, Marland's term ends; spirit The Sooner Commonwealth (+10% stability, +5% PP gain) | Lee beat Marland and Gore in the 1936 primary [OKL 22][OKL 23]; governors could not succeed themselves [OKL 4]; "Oklahoma Commonwealth" (OKL section 10) |

**Murray's Oklahoma (non-aligned): Alfalfa Bill rides again.**

| Focus | Effect | Source |
| --- | --- | --- |
| Alfalfa Bill | +10% non-aligned, movement boost | Murray, governor 1931 to 1935 [OKL 4] |
| The Constitution of 1907 | 50 PP | Murray presided over the constitutional convention [OKL 4][OKL 18] |
| Government by Proclamation | Spirit Government by Proclamation (+5% stability, +10% PP gain, democratic drift -0.02); Sequoyah +5 | 34 to 47 Guard call-outs, over 30 martial law declarations [OKL 4][OKL 15] |
| The Bread Lines and the Guard | +10% non-aligned; -3% stability | the 1931 Oklahoma City food riot and the shanty camps [OKL 7] |
| Murray's Oklahoma | Not before July 1936; non-aligned government, no elections; Murray arrives and leads, Marland retires; removes A Governor Without a Legislature; spirit Murray's Oklahoma (+10% PP gain, +5% war support, democratic drift -0.02) | the "Sovereign State of Oklahoma" (OKL section 10); his 25% in 1938 [OKL 31]; invented |
| The Guard at the Wells | Army experience 10; 50 PP | the Guard enforcing proration, 1931 to 1933 [OKL 4][OKL 8] |

**The Constitutional State (fascist): the Klan's memory and the Guard, written critically.** No organised fascist
movement was found (OKL section 2). The path is the Klan's 1920s strength and Murray's later record revived without him;
its leader is a collective, **the Constitutional League**, after the dossier's invented label (OKL section 2, party
names), since standards section 8 forbids an invented person. It is the weakest path and costs Greenwood, the Black
towns and Ameringer's paper.

| Focus | Effect | Source |
| --- | --- | --- |
| The Hooded Years | +5% fascist, movement boost; The Far Right +5; needs A Governor Without a Legislature | the Klan's rule in the early 1920s [OKL 14] |
| The Guard Draws the Line | +5% fascist; Civil Rights -10 | Murray's use of the Guard to enforce residential segregation [OKL 4] |
| Silence the Guardian | -5% stability; communist -5%; Ameringer leaves the government | Ameringer's American Guardian and his press against the Klan [OKL 16] |
| The Exodus | Spirit The Exodus (monthly population -10%, factory output -5%), lasting | Black Oklahomans driven out of sundown towns [OKL 55]; the cost falls on its targets |
| The Constitutional State | Needs fascism above 30 percent or in government, and A Governor Without a Legislature still held; fascist government, no elections; the Constitutional League leads, Marland retires; removes A Governor Without a Legislature; spirit The Constitutional State (+10% war support, -10% stability) | "Oklahoma Constitutional State" (OKL section 10); invented |
| The State Militia | Army experience 15, 2,000 manpower, -5% stability; Roscoe Dunjee leaves the government | Dunjee and the state NAACP [OKL 12]; invented |

**The Farmer-Labor Commonwealth (communist): the Green Corn memory and the tenants.** The party was tiny; the left
tradition was agrarian socialist (OKL section 2). Its leader is the collective already defined, the Communist Party of
Oklahoma [OKL 112]. Not available before 1938.

| Focus | Effect | Source |
| --- | --- | --- |
| The Green Corn Memory | +5% communist, movement boost; Farmer-Labour +5 | the Green Corn Rebellion of August 1917 [OKL 17] |
| The American Guardian | +5% communist | Ameringer's weekly, from 1931 [OKL 16]; a democratic socialist, not a communist |
| The Veterans of Industry | +10% communist, -5% stability | Ira Finley's organisation of the unemployed [OKL 7][OKL 31] |
| The Tenant Farmers' Union | Not before 1937; +10% communist; Civil Rights +5 | the Southern Tenant Farmers' Union in Oklahoma, with limited success [OKL 7] |
| The Farmer-Labor Commonwealth | Not before 1938; communist government, no elections; the Communist Party of Oklahoma leads, Marland retires; removes A Governor Without a Legislature | the dossier's country name and the red 1911 flag (OKL section 10) [OKL 6]; invented |
| Land to the Tenants | Shared Workers' Commonwealth spirit; -5% stability | more than 60% of farmers tenants [OKL 7]; invented |

### 2.2 Red Earth (flavour: the colour line and the Five Tribes, 10)

| Focus | Effect | Source |
| --- | --- | --- |
| Red Earth (root) | 25 PP | the name is Choctaw, Allen Wright's in 1866 [OKL 3] |
| The Black Dispatch | 25 PP; Civil Rights +5 | Dunjee's paper and the state NAACP, which won Hollins v. Oklahoma in 1935 [OKL 12] |
| **The Colour Line** (choice of two) | | |
| Repeal Senate Bill One | Not on the fascist path; -75 PP; Civil Rights +15; -3% stability; 2,000 manpower; Lane's Petition (event 8) is not needed | Senate Bill One (1907) and the 1916 registration law [OKL 55][OKL 53] |
| Keep the Old Laws | 50 PP; Civil Rights -15; spirit The Colour Line (monthly population -5%, recruitable population -5%, -3% stability), lasting | OKL section 10, branch 5: entrenchment gives no reward and adds emigration |
| Greenwood Rebuilt | Needs Repeal Senate Bill One; +3% stability; one building slot in Tulsa and Sequoyah | the 1921 massacre, the city's refusal to compensate, B. C. Franklin's case [OKL 57] |
| The Sequoyah Question | 25 PP | the Sequoyah convention and its 56,279 to 9,073 vote [OKL 18][OKL 71] |
| **The Tribal Governments** (choice of two) | | |
| Recognise the Tribal Governments | Sequoyah -20 and the movement's settlement done (`dsa_sec_sequoyah_settled`); -3% stability; 1,000 manpower | OKL section 10, branch 4; the settlement in data/secessions.toml |
| The Guardians Stay | Sequoyah +10; spirit The Guardians (-3% stability, recruitable population -3%), lasting | the guardianship and probate system [OKL 102][OKL 73] |
| The Coal and Asphalt Lands | Needs Recognise; 50 PP; Sequoyah -5 | the Choctaw and Chickasaw common lands kept out of allotment [OKL 76] |
| The Osage Headrights | -25 PP; Sequoyah -5; +2% stability | the Osage murders and the 1925 inheritance law [OKL 56] |

A separate Sequoyah stays the shared secession mechanic's business: if the movement demands to leave, Oklahoma's player
decides then (movements.md). The tree only answers the grievance.

### 2.3 Black Blizzards (flavour: the Dust Bowl, 5)

| Focus | Effect | Source |
| --- | --- | --- |
| Black Sunday (root) | 25 PP | Black Sunday, 14 April 1935, reported from Boise City [OKL 7][OKL 47] |
| Soil Conservation | Removes Black Blizzards; -50 PP | the dossier's soil-conservation cure (OKL section 10, spirit 3) |
| The Panhandle's Roads | Infrastructure +1 in the Panhandle and Wheat Belt; +2% stability | the Panhandle, No Man's Land, short-grass country [OKL 66][OKL 69] |
| **Highway 66** (choice of two) | | |
| Close the Road West | 2,000 manpower; -5% stability | the lore's California border event (OKL section 10, event 2) |
| Let Them Go West | +3% stability; -1,000 manpower | the Okies on Highway 66 [OKL 7][OKL 47] |

### 2.4 The Oil Republic (economy, 12)

Replaces Black Gold and State Refineries. The three proration choices each remove **Oil Under the Statehouse**.

| Focus | Effect | Source |
| --- | --- | --- |
| The Oil Republic | Needs The Great Collapse; 50 PP | 44 of 77 counties producing oil in 1935 [OKL 8] |
| **Proration** (choice of three) | | |
| Proration by Compact | Spirit The Compact at Oklahoma City (+5% stability, +10% trade opinion); Texas +10 opinion; if the Oil Compact's quota is held, it is replaced by this spirit | the Interstate Oil Compact at Oklahoma City, Marland its first president [OKL 1][OKL 8]; the Oil Compact's proration quota (data/charters.toml) |
| Proration by Decree | Spirit Proration by Decree (+5% PP gain, -3% stability, +5% oil output) | Murray's 1931 shutdown of about 3,000 wells [OKL 4][OKL 8] |
| Hot Oil | Spirit Hot Oil (+20% oil output, -5% stability); Texas -15 opinion; the Oil Compact's quota, if held, is dropped | the glut after East Texas, 1930 [OKL 7]; TEX section 8's hot oil |
| The Oklahoma City Field | Oil +4 in Central Oklahoma | the field under the capital, 4 December 1928 [OKL 46] |
| Glenn Pool and the Osage | Oil +4 in Tulsa and Sequoyah | Glenn Pool and Burbank [OKL 8][OKL 101] |
| Conoco at Ponca City | A synthetic refinery in the Panhandle and Wheat Belt | Marland Oil, folded into Continental Oil [OKL 1][OKL 8] |
| Phillips at Bartlesville | Fuel research bonus (synthetic resources) | Phillips Petroleum, 1917 [OKL 35][OKL 58] |
| Route 66 | Infrastructure +1 in Central Oklahoma, Tulsa and the Panhandle | Highway 66 and Cyrus Avery of Tulsa [OKL 11] |
| Halliburton's Cement | Infrastructure +1 in Red River Country; 25 PP | Halliburton at Duncan, 1919 [OKL 45] |
| The Picher Field | Aluminium +4 in Tulsa and Sequoyah (the game's stand-in for zinc) | the world's largest lead and zinc source in 1926 [OKL 9] |
| Enid's Elevators | Spirit Enid's Elevators (-3% consumer goods factor) | Enid's terminal elevators and wheat [OKL 28][OKL 69] |

### 2.5 Post Field (air, 4)

Replaces the shared air service.

| Focus | Effect | Source |
| --- | --- | --- |
| Post Field | Needs The Guard Answers to the State; air experience 25; air base +2 in Red River Country | Post Field at Fort Sill [OKL 48] |
| The Spartan School | Air research bonus (air equipment) | Spartan Aircraft and its school of aeronautics, Tulsa [OKL 34] |
| Tinker of the Osage | Air experience 15; an air doctrine at half cost | Clarence Tinker, Osage, career Air Corps officer [OKL 42] |
| A Tulsa Air Depot | Not before 1940; air base +2 in Tulsa and Sequoyah | the Midwest Air Depot and the Tulsa Douglas plant of 1941 to 1942 [OKL 54][OKL 11] |

### 2.6 Thunderbirds and Fort Sill (military, 8)

| Focus | Effect | Source |
| --- | --- | --- |
| The Forty-Fifth | Needs The Guard Answers to the State; army experience 15; 100 artillery pieces | the 45th Division, the 90th Brigade and three field artillery regiments [OKL 5] |
| Fort Sill | Army experience 20, 1,500 manpower | the Field Artillery School and the 1st Field Artillery [OKL 39][OKL 48] |
| Barrett's Guard | Army experience 10, 25 PP | Charles Barrett, father of the 45th [OKL 36] |
| The White Horse Battery | Army experience 10 | Key's battery of Wewoka, 1920 [OKL 15] |
| A New Patch for the Forty-Fifth | +2% stability, +2% war support | the swastika dropped and the Thunderbird of Woody Big Bow [OKL 5] |
| The Gunnery Department | A land doctrine at half cost | Brewer and Ward's fire direction centre [OKL 39] |
| Motorise the Guns | Army experience 10; 100 trucks | H. L. C. Jones's case for motorised artillery [OKL 39] |
| The Thunderbird Field Army | Not before 1939; 5,000 manpower, army experience 25 | the division's federal service in 1940 [OKL 5] |

### 2.7 The Red River (foreign, 8)

| Focus | Effect | Source |
| --- | --- | --- |
| The Bridge at Denison | Needs A Sovereign State; 25 PP | the 1931 bridge war [OKL 51] |
| **The Bridge** (choice of two) | | |
| Free Bridges | Offer to Texas: if accepted, the Red River dispute is settled as by compact (three years), both +25 opinion; Texas decides | `red_river` in data/disputes.toml; invented |
| Both Banks of the Red | +5% war support; a level 2 bunker in Red River Country | Murray at the bridge with his revolver [OKL 51] |
| The Tri-State Mines | Kansas and Missouri +10 opinion | the Tri-State district shared with Kansas and Missouri [OKL 9] |
| The Forty-Fifth's States | Colorado, Arizona and New Mexico +10 opinion | the 45th Division's four states [OKL 5] |
| Seat of the Compact | Needs Send Delegates, inside Texas's league; 50 PP; Texas +15 opinion | Oklahoma City as the Compact's seat [OKL 1][OKL 8] |
| Hurley Comes Home | Patrick Hurley arrives as an advisor | Hoover's Secretary of War, home when the lore's Hoover term ends [OKL 13] |
| Oil Buyers Abroad | Needs Hurley Comes Home; Mexico and the United Kingdom +10 opinion | oil buyers as the state's foreign interest; Hurley for Sinclair in Mexico [OKL 13] (OKL section 8) |

## 3. Spirits

New spirits in data/ideas/OKL.toml: A Welfare Department, The Sooner Commonwealth, Government by Proclamation, Murray's
Oklahoma, The Constitutional State, The Exodus (lasting), The Colour Line (lasting), The Guardians (lasting), The
Compact at Oklahoma City, Proration by Decree (+5% PP gain, -3% stability, +5% oil output), Hot Oil, Enid's Elevators,
and the timed The Closed Road from event 2.

Changes to the starting spirits (data/ideas/start_OKL.toml): a fourth, **A Governor Without a Legislature** (-5% PP
gain, -3% stability), from the dossier's spirit 4 [OKL 2][OKL 7][OKL 21][OKL 24], removed by each political path's
turning point; **The Guard on Every Corner** is removed by The Guard Answers to the State (kept) or A State Police;
**Oil Under the Statehouse** by the three proration choices; **Black Blizzards** by Public Works, Emergency Relief
(kept) or Soil Conservation.

## 4. Events

Eight historical events in data/events/OKL.toml (namespace `dsa_okl`), and one cross-nation offer with its replies. All
six of the 0.9 history library's Oklahoma events move here and data/history/OKL.toml is removed; the tree adds two the
dossier proposes. Eight is above the standards' six, as for Missouri; the exception is written down here.

1. **The Court Voids the Pension** (15 February 1936) [OKL 21]. From the library.
2. **Black Sunday's Anniversary** (14 April 1936): close the road west (timed spirit The Closed Road) or let the
   families go (OKL section 10, event 2) [OKL 7][OKL 47]. Skipped if a Highway 66 choice is done.
3. **Derricks on the Capitol Grounds** (15 April 1936) [OKL 8][OKL 15]. From the library.
4. **The Voters Approve Assistance** (7 July 1936) [OKL 21]. From the library.
5. **The Dry Year Again** (20 July 1936) [OKL 7][OKL 47]. From the library.
6. **A State Police at Last** (15 June 1937; not after A State Police) [OKL 50]. From the library.
7. **An Aircraft Plant for Tulsa** (15 June 1941): the factory now goes to Tulsa [OKL 54][OKL 11]. From the library.
8. **Lane's Petition** (22 May 1939; not after Repeal Senate Bill One): the state supreme court, with no federal court
   above it, strikes down or upholds the 1916 registration law (OKL section 10, event 6) [OKL 53].
9. Offer: **Free Bridges** (to Texas, with replies).

## 5. Characters

In data/characters/OKL.toml; the existing entries are kept, and new ones are appended.

- **Country leaders:** E. W. Marland (democratic, start) [OKL 1]; William H. Murray (non-aligned, Murray's Oklahoma)
  [OKL 4]; the Communist Party of Oklahoma (communist collective) [OKL 112]; **Joshua B. Lee** (democratic, new, The
  Sooner Commonwealth) [OKL 22]; **the Constitutional League** (fascist, new collective).
- **Political advisors:** the existing seven, and **Patrick J. Hurley** (new, Hurley Comes Home) [OKL 13].
- **Generals and chiefs:** unchanged (Barrett, Tinker, Key, McLain, Hoffman).

## 6. Budget

Factories: 7 from the kept shared economy, plus the Tulsa aircraft plant from event 7 (1941): 8, inside the tier 3
budget. Research bonuses of Oklahoma's own: 2 (fuel, air equipment), with the shared tree's four, inside the tier 3
budget. Claims: none by focus; Old Claims and the disputes decisions press the Red River.

## 7. Layout

Statehouse War 0 to 15, Red Earth 16 to 23, Black Blizzards 25 to 31, the kept economy moved right by 16 (34 to 46)
with The Oil Republic (48 to 56), the kept military moved right by 22 (58 to 68) with Post Field (70 to 74) and
Thunderbirds and Fort Sill (76 to 82), the kept foreign policy moved right by 37 (86 to 99) with The Red River (101 to
110), the agendas moved right by 48 (113 to 131).

## 8. Where Oklahoma meets other trees

- **Texas** offers Oklahoma a bridge commission (`dsa_tex.1`, a non-aggression pact). Oklahoma's Free Bridges settles the
  dispute itself, setting `dsa_dsp_red_river_settled`; both can happen.
- **The Oil Compact.** Proration by Compact replaces the shared quota spirit (`dsa_charter_quotas`) with Oklahoma's own;
  Hot Oil drops it and angers Texas. The shared quota event can still come later and stack as usual.
- **Missouri** (built in the same session): The Tri-State Mines gives Missouri opinion; no dispute is shared.

## 9. Open questions and later work

- Murray's antisemitic writing is later (OKL section 9); the fascist path does not give it to him, and he stays
  non-aligned. If the team wants Murray as the fascist leader instead of a collective, his character needs a second
  leader role.
- The Picher "Blue Card" strike is unverified in the dossier and is not used.
- Fort Sill is not in the federal installations register; if it is added, the Fort Sill focus should call its open
  effect.
- Portraits for everyone but Marland: the people pass.
