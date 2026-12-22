# The Tennessee focus tree

Status: **design written 22 December 2026; first version built, untested in game.** Built in data/focus/TEN.toml, with
spirits in data/ideas/TEN.toml, events in data/events/TEN.toml, two characters appended to data/characters/TEN.toml and
new ways out of the starting spirits in data/ideas/start_TEN.toml. Sources: the Tennessee dossier
[docs/research/us/TEN.md](../research/us/TEN.md), cited below as [TEN n] for its numbered sources and "TEN section n" for
its sections. Rules: [standards.md](../standards.md), [lore.md](../lore.md), [dynamics.md](dynamics.md),
[machines.md](machines.md), [blocs.md](blocs.md). Models: Georgia ([GRG_tree.md](GRG_tree.md)), Illinois
([ILL_tree.md](ILL_tree.md)) and Alabama ([ALA_tree.md](ALA_tree.md)).

Tennessee is tier 3, a member of the Southeastern Conference with the Ohio Valley as its alternative bloc, with the
`expand` agenda and the traits `machine` and `jim_crow` (data/blocs.toml). It starts democratic under Governor Hill
McAlister (democratic 58, non-aligned 32, fascist 6, communist 4), a lame duck with a year left who has broken with the
boss of Memphis [TEN 1][TEN 2], with three state spirits: The Shelby Vote, Three Grand Divisions and The River
Unharnessed. Its machine is Ed Crump's Shelby County organisation (data/machines.toml, strength 60, dormant at the
start). Its disputes are Muscle Shoals with Alabama (a prize) and the 35th Parallel, Georgia's claim on Chattanooga and
the Line (data/disputes.toml). Its elections fall on 6 August 1936, 8 November 1938 and 5 November 1940
(data/politics.toml), and its coup faction is the White Shirts. The map splits it into Middle Tennessee (368, the
capital), West Tennessee (1164, Memphis), East Tennessee (1165) and Chattanooga and the Line (1102).

**The idea of the tree.** With no Roosevelt there is no TVA: the Cove Creek site on the Clinch River is still unbuilt,
the Tennessee Electric Power Company holds the river, and Wilson Dam stands idle a few miles over the Alabama line
[TEN 32][TEN 33][TEN 34]. One county decides who governs: Crump's machine buys poll-tax receipts in blocks and its
Shelby vote carried statewide primaries from 1932 [TEN 10][TEN 13]. The Republican East has twice tried to leave the
state [TEN 49]. Cordell Hull has come home from a Washington that no longer meets [TEN 15]. The tree asks who owns the
river, whether the governor or the boss rules Nashville, and whether the poll tax that holds the machine together is
repealed or made permanent.

## 1. What Tennessee keeps and what it replaces

| Shared area | For Tennessee | Why |
| --- | --- | --- |
| Politics (26 focuses, four paths) | **Replaced** by The Boss and the Governor: four Tennessee paths | The dossier gives a real quarrel inside the one party, a real fusion of 1934 and a named cast for every outcome but the communist one (TEN sections 2 and 5) |
| Economy (20) | **Kept**, with Who Owns the River? beside it | The recovery answer is shared; the river, Alcoa, Kingsport and Muscle Shoals are Tennessee's own (TEN section 3) |
| Military (17) | **Kept**, with Volunteers beside it | Camp Peay, the Nashville squadron and the lost division headquarters are Tennessee's (TEN section 4) |
| Foreign policy (13) | **Kept**, less Old Claims, with Hull's Open Door beside it | Claim the Shoals replaces the generic claim; bloc and Washington mechanics stay identical |
| Agendas (15) | **Kept** | Driven by tools/agendas.py; Tennessee's `expand` agenda opens Our Rightful Borders |

Hidden: Old Claims (replaced by Claim the Shoals) and Feed the Organisation (`dsa_machine_patronage`, replaced by the
Organization's own path, as in Illinois). Restore the Franchise and Honest Elections go with the politics branch; the
starting spirits get new ways out (section 3).

Size: 73 new focuses and about 37 shared ones visible to Tennessee, about 110 in all, within the standards' 80 to 120.
The four political paths, the choice between Browning and the fusion ticket, the three-way choice over the river, the
three-way choice at Muscle Shoals and the choice between passage and holding the line at Chattanooga keep one game to
about half.

## 2. The branches

Costs are in weeks (10 = 70 days). "PP" is political power. Movement strengths are the variables `dsa_mv_<id>`
(movements.md). The AI's default path follows the history as the lore bends it: Browning wins the 1936 primary and
breaks with Crump, the river goes to a state authority that builds Cove Creek, Muscle Shoals is bought rather than
claimed, Camp Peay is enlarged, and Hull's reciprocal trade is offered to the neighbours.

### 2.1 The Boss and the Governor (politics, 31)

**The Boss and the Governor** (root, 5 weeks): the governor and the boss are open enemies after the sales tax fight of
1935 [TEN 1][TEN 2]. Four exclusive openings follow.

*The Governor's Party (democratic, 11).* McAlister's Last Year: the budget-cutter's final session [TEN 2]. The Sales
Tax for Schools: the bill Crump's legislators killed in 1935, passed at last (+consumer goods relief, starves the
machine) [TEN 1]. Hull Comes Home: the senator without a Senate puts his name behind Nashville [TEN 15]. The August
Primary (not before 6 August 1936): Browning against Dossett, with Crump choosing late [TEN 8][TEN 68]. Then one of
two governments:
- **Browning for Governor**: the artillery captain and former congressman takes the Capitol (Browning's advisor role
  becomes a leader role, as Alabama's tree does for Hugo Black; McAlister retires) [TEN 9]. Then **The County Unit
  Plan**, Browning's real attempt to dilute the Shelby vote (the machine is reformed) [TEN 9], and **Purge the Shelby
  Rolls**, the real purge of more than 13,000 Memphis voters (the machine is exposed) [TEN 9].
- **The Fusion Ticket**: the 1934 coalition of insurgent Democrats and eastern Republicans that took 38 percent for
  Lewis Pope with Ben Hooper's support, revived with B. Carroll Reece at its head [TEN 7][TEN 17]. Then **The Mountain
  Republicans** (the East is brought into the government: Three Grand Divisions ends) and **An Honest Count** (the
  machine is exposed) [TEN 13][TEN 17].
- Both end in **The Republic of Tennessee**: the state's own name and a stable government. A machine left exposed is
  broken; one that is not is reformed (tools/machines.py).

*The Organization (non-aligned, 8).* Make Peace with Memphis: the governor goes to Crump, and the machine takes the
state's patronage (`dsa_machine_begin`). Receipts in Blocks: the poll-tax receipts bought and handed out [TEN 10][TEN
13]. McKellar's Patronage: the senator's Washington habits turned on Nashville [TEN 14]. Mr Crump Picks the Governor
(not before 6 August 1936): Shelby County's 60,302 votes to 872 [TEN 68]. **The Organization Governs**: Crump takes the
government (non-aligned, `dsa_machine_rule`, McAlister retires), and The Shelby Vote becomes The Organization's State.
Then The Memphis Police (the city's force as the state's instrument [TEN 10]), The Cotton Exchange (Memphis as the
world's largest spot cotton market [TEN 57]) and Who Owns America? (the Vanderbilt Agrarians' 1936 collection as the
government's creed [TEN 56]). The costs are the dossier's: parks money withheld from Black Memphis, reporters beaten,
Church driven out [TEN 11][TEN 53]; they appear as the franchise branch's pressure, not as rewards.

*The White Shirts (fascist, 5).* The Crusader White Shirts, Repudiate the Debt (Christians's programme: no gold, no
debt, no taxes [TEN 22]), Cut Chattanooga's Power (his 1938 plan [TEN 22]), **The Crusader State** (Christians takes
power; fascist, at least 35 percent) and Personal Leadership. The dossier calls him a crank with a letterhead whose
10,000 members no reporter could find [TEN 22][TEN 23]; the text says so, and the path rewards little but force.

*The Farmer-Labor Union (communist, 6).* The School on the Mountain (Highlander in Grundy County, 1932 [TEN 24]; closed
to this path if the state padlocks it), Barney Graham's Union (the Wilder strike and the killing of 1933 [TEN 27]), The
Southern Worker (launched at Chattanooga in 1930 [TEN 25]), Alcoa, Harriman and Elizabethton (the aluminium, hosiery
and rayon strikes [TEN 5][TEN 28][TEN 29]), **The Farmer-Labor Republic** (not before 1938; communist, at least 30
percent) and The River to the Counties. The dossier finds no Communist of statewide standing and says the believable
form is a labour and farmer republic out of Highlander and the strikes (TEN section 2), so the leader is a collective
name, The Farmer-Labor Union (standards section 8, as Arizona's tree does). Myles Horton stays an advisor: Highlander's
staff denied any party line [TEN 24].

### 2.2 The Franchise (sensitive history, 8)

**The Laws of 1889** (root): the Myers registration law, the Dortch ballot law and the poll tax [TEN 13]. Then:
- **The Press Association's Campaign**: the Tennessee Press Association led the repeal campaign of the 1930s [TEN 13].
- **Repeal the Poll Tax**: costs PP and stability and starves the machine; ends The Shelby Vote and The Poll Tax
  Stands. The real repeal of 1943 was struck down by the court and the tax lasted to 1953 [TEN 13].
- **The Lincoln League's Rolls**: Robert Church's league registered Black Memphians and paid their poll taxes [TEN 53].
- **Protect the Brownsville Branch** (not before 12 June 1939): the state stands behind the NAACP branch whose founder
  Elbert Williams was murdered in June 1940 [TEN 52]. If it is protected, the killing does not happen (event 4).
- **A Free Franchise**: Black citizens vote freely (The Franchise Restored, the shared spirit).
- **Maury County**: the grand jury refused to indict Cordie Cheek and a mob hanged him near Columbia on 15 December
  1933; no one was indicted [TEN 51]. The focus reopens the case (event 9).
- **The Poll Tax Stands**: the tax, the fee-system sheriffs and segregation made permanent (Entrenchment: fewer
  recruits, lower stability, worse research). Not available after repeal; repeal still removes it later.

Per the lore, entrenchment's costs last until reform removes them, and no option rewards violence.

### 2.3 Who Owns the River? (economy, 16)

**Who Owns the River?** (root): the Cove Creek site marked since 1911, the 1920s applications refused, Coolidge's and
Hoover's vetoes [TEN 33][TEN 35]. Three exclusive answers, the dossier's own:
- **A State Power Authority**: the Norris plan without Norris [TEN 33].
- **A Charter for the Power Company**: Jo Conn Guild's Tennessee Electric Power Company, which held Hales Bar and the
  Ocoee dams [TEN 32][TEN 63].
- **Aluminium First**: a deal with Alcoa, whose smelter and dams on the Little Tennessee held output through the
  Depression [TEN 29].

Then **Build Cove Creek** (the authority or the company), **Hales Bar and the Ocoee** (the same), or **The Little
Tennessee Dams** (Alcoa; aluminium for East Tennessee). Each ends The River Unharnessed. **The Ford and Fisher Plants**
at Memphis stands beside them [TEN 31] (their 1936 status is unverified in the dossier). Then **Tennessee Eastman** at
Kingsport [TEN 30] and **Old Hickory Rayon** (DuPont) [TEN 31], and **The Muscle Shoals Question** [TEN 34][TEN 59]:
- **Joint Operation**: an offer to Alabama of a joint board for Wilson Dam (settles the dispute if accepted).
- **Buy the Works**: an offer to buy Wilson Dam and the nitrate plants outright (settles it if accepted). This is the
  purchase Alabama's design left to Tennessee.
- **Claim the Shoals**: a prepared claim, pressed through the Disputes decisions.

Late in the branch, invented and labelled so: **Powder at Holston** (not before 1939), modelled on the wartime works
Tennessee Eastman ran at Kingsport [TEN 30][TEN 31], and **The Clinch River Ground** (not before 1940, after Cove
Creek), the valley below the dam where Oak Ridge was later built [TEN 31], set aside as a state reserve for the chemical
works. Nothing atomic is implied.

### 2.4 Volunteers (military, 10)

**The Volunteer State** (root) [TEN 50]. The 105th Observation Squadron (the oldest Tennessee air unit, Nashville
[TEN 40]); Enlarge Camp Peay (the Guard's 1,040 acres near Tullahoma [TEN 42]); Staffs for the Regiments (the 30th
Division's headquarters and brigade staffs are in other states [TEN 37]). Then Berry Field (the squadron's later base
[TEN 40]), Manoeuvres in Middle Tennessee (the real 1941 manoeuvres as a state initiative, not before 1938 [TEN 31]) and
Old Hickory Again (a Tennessee division under the 30th's old name [TEN 37]). Then Cates's War Plans (Clifton Cates, at
Marine headquarters in war plans [TEN 46]), York's State Guard (Alvin York's real State Guard regiment, raised early;
ends Three Grand Divisions, since the East's hero leads it [TEN 18][TEN 43]) and The Chief of Engineers (Lytle Brown,
Chief of Engineers 1929 to 1933 [TEN 62]: forts at Chattanooga). Frank M. Andrews is Virginia's character
(data/characters/VIR.toml) and appears in text only.

### 2.5 Hull's Open Door (foreign, 8)

**Hull's Open Door** (root): the lifelong low-tariff man [TEN 15]. Reciprocal Trade (opinion with the eight
neighbours [TEN 50]); The Hinge State (Tennessee can face the Deep South, the Ohio Valley or the Appalachians, TEN
section 8). Then A Customs Union of the Upper South (an offer to Kentucky, which shares the L&N [TEN 36]), Memphis,
Capital of the Delta (Mississippi and Arkansas [TEN 57]), and one of **Passage Through Chattanooga** (an offer to
Georgia: free passage for its barges and trains in return for the 35th Parallel claim, which settles the dispute if
accepted) or **Hold the Line at Chattanooga** (forts and army experience). Between the Gulf and the Ohio closes the
branch.

## 3. Spirits

New spirits in data/ideas/TEN.toml: The Republic of Tennessee, The Fusion Government, The Organization's State, The
Crusader State, The Farmer-Labor Republic, The Poll Tax Stands (entrenchment), The State Power Authority, The Power
Company's Charter, Aluminium First, Power from the Shoals.

Changes to the starting spirits in data/ideas/start_TEN.toml:
- **The Shelby Vote** is removed by Repeal the Poll Tax, Purge the Shelby Rolls, An Honest Count, The Organization
  Governs (which replaces it with The Organization's State), The Crusader State and The Farmer-Labor Republic (it was
  Restore the Franchise and Honest Elections, which Tennessee no longer sees).
- **Three Grand Divisions** is removed by The Mountain Republicans, The Republic of Tennessee and York's State Guard,
  and still by the shared Public Works.
- **The River Unharnessed** is removed by Build Cove Creek, Hales Bar and the Ocoee or The Little Tennessee Dams.

The dossier's fourth spirit, Empty Treasury, is not added: The Sales Tax for Schools and the shared recovery chain
carry the debt.

## 4. Events

Six dated events from the 0.9 history library, five more from the dossier's list, and offers, in data/events/TEN.toml
(namespace `dsa_ten`). The history library's six Tennessee events moved here and their numbers there stay unused.

1. **The River at Memphis** (22 January 1937, dated; from the history library) [TEN 38].
2. **Trouble at Alcoa** (7 July 1937, dated; from the history library) [TEN 29][TEN 38].
3. **A Letter from Chattanooga** (15 December 1938, dated; from the history library) [TEN 22].
4. **The Body in the Hatchie River** (23 June 1940, dated; from the history library; not if the Brownsville branch was
   protected) [TEN 52].
5. **Columbia** (26 February 1946, dated; from the history library) [TEN 54][TEN 66].
6. **The Battle of Athens** (1 August 1946, dated; from the history library) [TEN 55].
7. **The Colonel in Raleigh** (10 February 1936, dated): North Carolina holds Luke Lea, paroled in April 1936 in real
   history. Ask for his parole, demand his release, or leave him [TEN 19].
8. **The August Primary** (6 August 1936, dated; under a democratic government that has not chosen a path): let Mr
   Crump pick the winner (the machine is fed) or fight him [TEN 8][TEN 68].
9. **The Grand Jury at Columbia** (from Maury County): reopen the Cheek case (civil rights up, the far right up in
   answer, PP spent) or let it lie [TEN 51].
10. **The School on the Mountain** (from the root, after two months): employers and the Organization want Highlander
    closed. Protect it or padlock it; padlocking closes the communist path's first focus [TEN 24].
11. **The East Votes** (conditional, from late 1938): with Three Grand Divisions still in force and stability under 40
    percent, a convention at Greeneville revives the State of Franklin. Grant the East its own commissioners or send
    the Guard [TEN 49].
12. **Offers**: Joint Operation and Buy the Works to Alabama, the customs union to Kentucky and passage to Georgia,
    with shared accepted and refused replies. The other player decides.

Alabama's Valley Compact (dsa_ala.12) and Georgia's Chattanooga Compact (dsa_grg.12) arrive here from their trees and
need nothing from this one; the Muscle Shoals focuses are bypassed once the dispute is settled.

## 5. Characters

From data/characters/TEN.toml, unchanged: McAlister (democratic, start) [TEN 2]; Crump (non-aligned, arrives with The
Organization Governs) [TEN 10]; Christians (fascist, arrives with The Crusader State) [TEN 22]; the advisors Hull,
McKellar, Browning, Church, Horton, York and Guild; Dickinson, Lytle Brown and Cates. Browning, an advisor at the start,
is given a leader's role by Browning for Governor.

Appended: **B. Carroll Reece** (1889 to 1961; First District congressman, battalion commander with the DSC, who voted
for the Dyer anti-lynching bill [TEN 17]), the fusion leader, arriving with The Fusion Ticket; and **The Farmer-Labor
Union**, a collective name for the communist leader (the dossier's own suggestion, TEN section 2). Luke Lea, Rogers
Caldwell and Donald Davidson appear in text only.

## 6. Budget

Factories gained across the tree: 7 from the kept shared economy, one civilian factory from Old Hickory Rayon, one
military factory from Powder at Holston (not before 1939), and one from The Ford and Fisher Plants: 10, within the tier
3 budget of 8 to 10. No dockyards. Research bonuses: Tennessee Eastman, The Ford and Fisher Plants, Berry Field,
Manoeuvres in Middle Tennessee, Cates's War Plans, The Chief of Engineers and The Clinch River Ground: 7 (tier 3 budget
7). Resources: aluminium from the Little Tennessee dams (Alcoa path only). Free war goals or claims: none; one
prepared-claims spirit (Muscle Shoals).

## 7. Layout

Columns as Tennessee sees them, left to right, with every pair on a row at least two columns apart: The Boss and the
Governor 0 to 15, The Franchise 17 to 23, the kept economy moved right by 15 (33 to 45) with Who Owns the River? beside
it (49 to 60), the kept military moved right by 27 (63 to 73) with Volunteers (76 to 83), the kept foreign policy moved
right by 42 (91 to 104) with Hull's Open Door (106 to 113), and the agendas moved right by 50 (115 to 133).

## 8. Decisions taken in this design

1. **The Shelby vote meter is deferred**, as Alabama's franchise and Georgia's county unit were: the shared machine
   (tools/machines.py) already gives Crump a strength and an exposure, and this tree drives them with
   `dsa_machine_begin`, `feed`, `starve`, `reform`, `expose`, `rule` and `break`.
2. **The governor is McAlister**, the real incumbent and the lore's starting leader, not McCord or Browning. Browning
   governs only if the player takes him; Prentice Cooper (Crump's 1938 winner) and Jim McCord are not characters, and
   the dossier gives no dates for McCord.
3. **No TVA, no Norris Dam.** Cove Creek is built, if at all, by the state or by the power company, and is called by its
   site's name. Oak Ridge does not exist; the Clinch River Ground is the land, not the project.
4. **Muscle Shoals from Tennessee's side**: Tennessee can offer to share, offer to buy or claim; Alabama can offer the
   Valley Compact. Whichever is accepted first settles the dispute and bypasses the rest.
5. **The 35th Parallel**: Georgia's compact offer (dsa_grg.12) does not close the dispute; Tennessee's Passage Through
   Chattanooga does, because it gives Georgia the river access its claim was for.
6. **Federal installations.** Tennessee has no `federal_installation` trait and no site in data/installations.toml;
   it had no Regular Army post in 1936 (TEN section 4).

## 9. Not in this tree, written down for later

- **The Franchise** as a shared Southern mechanic, with Alabama's 1901 constitution and Georgia's county unit.
- **Luke Lea as a character** if North Carolina's tree wants to hold him.
- **The State of Franklin** as a cosmetic name for an East Tennessee breakaway (TEN section 10), once tools/nations.py
  has a release for a state's own region.
- **Andrews** in Tennessee's service would need Virginia's tree to let him go.
