# Foreign disputes: Mexico and Canada

Status: **design proposal, nothing built.** Written for 0.7, to be built once the consolidation branch (stake
ladders, defeats and terms, the Compact standing aside; [dynamics.md](dynamics.md) section 12 on that branch) and
the regional map ([regions.md](regions.md) on the regions branch) have landed, since both change the dispute code
and the stakes used here. Facts come from the two new dossiers, [docs/research/foreign/MEX.md](../research/foreign/MEX.md)
and [docs/research/foreign/CAN.md](../research/foreign/CAN.md), cited as elsewhere: [MEX][58] is reference 58 of the
Mexico dossier, and [MEX] 8.2 is its section 8.2. Everything about how the game should behave is **design**, and the
alternate history follows [docs/lore.md](../lore.md).

## 1. The problem

The observer runs show Mexico and Canada never act. The mod gives them no claims or war goals against the state
nations, and the base game's AI does not attack without one. The base game's own hooks are aimed at a tag that no
longer exists (section 2). Yet both neighbours had live quarrels with the American states on 1 January 1936, and
every one of them had been handled by a federal government that the lore has just dissolved: the Chamizal award that
Washington refused, the Colorado with no treaty, the Trail smelter in arbitration, the Chicago diversion under a
Supreme Court decree whose second step fell due on 31 December 1935 [CAN][18]. A collapse of the Union reopens all of
them at once, and each now has a single state on the other side of the table.

## 2. What the game allows (checked against the game files, 1.20)

- **Canada cannot declare war.** Britain makes Canada a dominion subject at the start (`autonomy_dominion`, freedom
  level 0.4), and the dominion autonomy level carries `can_not_declare_war = yes` and `can_decline_call_to_war = yes`
  (`common/autonomous_states/dominion.txt`). Canada is also in Britain's Allies from the first day. So no Canadian
  dispute can end in a war Canada starts, and a state that starts one against Canada is at war with a member of the
  Allies, whose leader is called in.
- **Mexico can.** Mexico starts non-aligned (`neutrality` 53, fascism 20, democratic 18, communism 9), outside any
  faction, with 20 percent stability, 10 percent war support and the spirits `MEX_callistas`, `MEX_church_power_2`,
  `MEX_oil_concessions`, `MEX_politicised_army` and `MEX_cedillo_tension_2`. The dispute ladder gives war goals by
  direct effect, which works for a non-aligned country below the tension limits as it does for the states.
- **The base-game hooks aim at a tag that is gone.** Mexico's "Rescind the Mexican Cession" (claims and a
  take-state war goal on 375 to 380 and 382, behind "Seize the Panama Canal" and threat above 0.5) and "Redeem
  Aztlán", and Canada's "Defence Scheme No. 1" and "North American Alliance", all target `USA`, which the mod
  empties. Mexico's war goal also tries `every_other_country` with `original_tag = USA`, which no state nation has.
  They do nothing in the mod. So do the US resource rights on Tamaulipas (479) and Coahuila (480) that "Nationalize
  the Oil Fields" removes.
- **The generator assumes state nations.** `tools/disputes.py` takes a war's target from `c.nations[tag]["states"]`,
  looks for source dossiers only in `docs/research/us/`, sizes claim budgets by the states' power tiers and reads
  the agenda flags (`dsa_agenda_*`), which are never set on a base-game tag. A grade C claim is open to a claimant
  that is "not democratic", which Mexico always is.
- **Adjacency** (computed from `provinces.bmp`, with the mod's splits):

  | Foreign state | Touches |
  | --- | --- |
  | 484 Baja California (Tijuana; province 13215 is Mexicali) | 377 Arizona, 378 California |
  | 483 Sonora | 376 New Mexico, 377 Arizona |
  | 482 Chihuahua (province 8097 is Juárez) | 375 Texas, 376 New Mexico |
  | 480 Coahuila (Monterrey, Nuevo Laredo, Piedras Negras) | 375 Texas |
  | 479 Tamaulipas (San Luis Potosí, Matamoros) | 375 Texas |
  | 473 British Columbia (Vancouver) | 386 Washington, 387 Idaho, 388 Montana |
  | 470 Alberta | 388 Montana |
  | 469 Saskatchewan | 388 Montana, 389 North Dakota |
  | 467 Manitoba (Winnipeg) | 389 North Dakota, 391 Minnesota |
  | 682 Northern Ontario (Thunder Bay) | 391 Minnesota, 1090 Upper Peninsula (and lake provinces of Michigan and Wisconsin) |
  | 276 Southern Ontario (Ottawa, Toronto) | 358 New York, 393 Michigan, 261 Ohio across Lake Erie |
  | 468 "Saint Lawrence" (Montreal, Quebec City; the file is misnamed Nunavut) | 358 New York, 1082 Maine, 1083 New Hampshire, 1084 Vermont |
  | 465 New Brunswick | 1082 Maine |
  | 471 Prince Rupert, 864 Yukon | 463 Alaska |

  Illinois has no border with Canada.

## 3. Rules for foreign disputes

These extend the ladder of [dynamics.md](dynamics.md) section 3.3 without changing it for disputes between states.

1. **Data.** Foreign disputes go in `data/disputes.toml` like the rest, with three additions: `sources` may name
   dossiers in `docs/research/foreign/` as well as `docs/research/us/`; a `foreign_states` list gives the foreign
   side's states (the target of a war over a dispute with no stake, and the place a prize is taken from); and
   `war = false` marks a dispute that stops at standoff.
2. **The foreign party is whoever holds the states.** If the lore's Mexican civil war or Quebec's release ever
   splits the base-game tags, the dispute passes to the owner of the `foreign_states`, so a Callista Sonora inherits
   the Colorado and a released Quebec inherits Lake Memphremagog ([MEX] section 10, [CAN] section 10). One Mexico
   and one Canada come first.
3. **Mexico climbs the full ladder.** It can press, stand off and, from the dispute rules' earliest war date
   (1 July 1937), escalate. A war with Mexico is limited as a dispute war is: truce after 60 days, a white peace on
   capitulation, and the stake, prize or water rights as the only spoils.
4. **Canada stops at the standoff, and Britain answers.** Canada presses and stands off. An American state that
   escalates against Canada does not get its war goal at once: Britain is sent "A Dominion Threatened":
   - **Stand by Canada.** The war goal is granted and the war is a war with the Allies, as the base game makes it.
     The AI picks this when Britain is already at war in Europe, when the state is fascist, communist or aligned with
     another patron, or when it has attacked a British client before.
   - **Settle it from London.** Britain imposes terms, as Lord Alverstone did over Alaska in 1903, siding with the
     Americans to keep the peace [CAN][34][35]: Canada loses the dispute without war, gains a grievance against
     Britain (opinion and a stability penalty, worse under a non-Liberal government), and the dispute closes. The AI
     picks this most often before 1939, because London would not fight an American state for a Canadian boundary
     claim ([CAN] 8.21).
   - **Refer it to a joint commission.** The dispute closes on a split, both sides gain, and the commission is
     revived (the old International Joint Commission or Boundary Commission, with an American state in Washington's
     chair) [CAN][22].
5. **Compacts are treaties.** The compact settlement is renamed for foreign disputes (a water treaty, a fisheries
   convention, a boundary convention) and works as now. Washington's arbitration is not offered, since neither
   neighbour recognises it; the joint commissions take its place. A state that recognises Washington and signs with
   a foreign power gives Washington a small legitimacy gain if the treaty confirms one the Union made (the 1906
   convention, the 1933 rectification, the Trail convention of 1935), since it upholds the Union's word
   [MEX][59][62], [CAN][33].
6. **Foreign wars and the Compact.** The consolidation branch's choice C1 (members stand aside unless Washington
   calls them) applies to a foreign attacker as to a state. "Defend the member" against Mexico or Britain is the
   Monroe Doctrine's last use: the AI Washington should take it more readily against a foreign attacker than
   against a state.
7. **No conquest by terms.** The consolidation branch's terms after repeated defeat (subject at the second, annexation
   from the third) are not offered to Mexico or Canada as winners, nor against them. A foreign power gains American
   land only through a grade C stake (section 4, M7), one rung at a time, and loses its own only the same way (M8, C9).
8. **Grade C belongs to a changed government.** For a foreign claimant a grade C claim opens only under a fascist or
   communist government (Mexico's base game is non-aligned from the start, which would otherwise open it on day one),
   or after an event that names it. Under Cárdenas and Mackenzie King no grade C claim is pressed, as the dossiers
   find: no Mexican government after 1848 claimed the ceded lands [MEX] 8.9, and King thought conflict with the United
   States "eliminated from our mind" [CAN][38].
9. **Power and budget.** Mexico counts as tier 2 and Canada as tier 1 for `claim_budget`, and their AI reads its own
   flags (section 5) in place of the agendas.

## 4. Proposed disputes

Grades follow [dynamics.md](dynamics.md) section 3.3: A, an armed confrontation on record between the parties; B,
litigated or live in 1936; C, an old claim. No foreign dispute is graded A. The armed clashes on record (Veracruz
1914, Columbus and the Punitive Expedition 1916, Ambos Nogales 1918, the *I'm Alone* sunk in 1929) were fought by
federal forces, are not live in 1936, and are better used as starting opinion [MEX] 8.10, [CAN] 8.11. Stakes are the
regions of the regions branch, named here by region since their state IDs are not fixed yet.

### Mexico

| ID | Dispute | Parties | Kind | Grade | Stake, prize or water | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| M1 | The Chamizal | MEX, TEX | Territory, no stake | B | A civilian factory from 375; `foreign_states = [482]` | The 1911 award to Mexico that Washington rejected; unsettled until 1963 [MEX][58][60][70]; [TEX][56] |
| M2 | The Colorado and the Alamo Canal | MEX, CAL | Water | B | Water rights; standoff cuts the canal | No treaty; the 1930 talks failed; the Imperial Valley still drew its water through Mexico until the All-American Canal (1940 to 1942) [MEX][53][63][66][67][68] |
| M3 | The Lower Rio Grande | MEX, TEX | Water | B | Water rights; Mexico is upstream | Unapportioned; the commission reported in 1930 without agreement; Mexico building on the Salado [MEX][63][64][57] |
| M4 | The Juárez Water | MEX, NMX | Water | B | Water rights (the 60,000 acre-feet from Elephant Butte) | The 1906 convention, a federal obligation, now with the dam in New Mexico and the delivery point in Texas [MEX][62]; [NMX] |
| M5 | The Mexicali and Yaqui Lands | CAL, MEX | Prize | B | A civilian factory from 484 or 483 | Embassy protests in 1936; the Colorado River Land Company seized in January 1937 and the Yaqui decree of October 1937 [MEX][46][47][48][53][54][56]; [CAL] |
| M7 | The Gadsden Strip | MEX (by), ARZ then NMX | Territory, stake ladder | C | Tucson and the Copper Border (ARZ), then Lower Rio Grande (NMX) | The 1853 sale, which helped drive Santa Anna from power [MEX][71]; the lost territories offered in 1917 and declined [MEX][72][74] |
| M8 | Lower California | CAL (by), MEX | Territory, stake | C | Mexicali, a new state cut from 484 | Walker 1853, the Magonista and Ferris episode 1911, Ashurst's 1919 resolution [MEX][80][81][82][83]; Cárdenas's fear of invasion in 1936 [MEX][85] |

Notes:

- **M1, the Chamizal.** Mexico presses; Texas answers. The Texas tree on its own branch already has "Honour the 1911
  Award" (an offer event to Mexico) and "Hold the Chamizal" (docs/design/TEX_tree.md section 2): honouring should
  close M1 as by treaty, holding should leave it open and put it on the pressed step. The tract is a few hundred acres
  inside El Paso's province, so no stake can be cut [MEX] section 10.
- **M2, the Colorado.** The one foreign dispute where the lever moves during the game. Until 1940 Mexico holds the
  canal headworks, and a Mexican standoff should cut farm output in California as a dry ditch does; from 1940
  (`All-American Canal` event, or a California decision to finish it) the lever passes upstream to California and
  Arizona. It is a third party to Parker Dam (ARZ against CAL, grade A), and an event can offer Mexico a side in that
  quarrel. ARZ could be a second claimant later (Yuma, the lower river) [MEX] 8.5.
- **M3 and M4** can be one dispute with Texas if two water disputes on one river prove too many. M4 sits beside the
  existing "The Rio Grande" (NMX against TEX): Mexico's water is the first call on Elephant Butte, so the two quarrels
  feed each other.
- **M5** has the American side as claimant: California presses for its citizens' land, Mexico has the expropriation
  as its answer. Better driven by the "Asalto a las Tierras" event of January 1937 [MEX][53] than pressed on day one.
- **M7** replaces the base game's "Rescind the Mexican Cession" for the mod. The full Cession (seven states) is
  out of scale; the Gadsden sale is the narrow, specific grievance, and both its rungs exist as regions already
  (southern Arizona below the Gila, and New Mexico's Mesilla and bootheel). Only a fascist or military Mexico presses
  it (rule 8). Further rungs (West Texas, the Imperial Valley) are deliberately left out.
- **M8 needs a new map state.** Province 13215 (Mexicali) touches California (7986, 12374) and Arizona (10783), so a
  one-province Mexicali state cut from 484 meets the splits rule on the claimant's side; whether the rest of 484 stays
  in one piece needs `tools/splits.py` to check. Only an expansionist California presses it.
- **Not disputes.** The oil (Standard of New Jersey, Sinclair, El Águila) is a quarrel between Mexico and companies
  whose home states are far away [MEX] 8.7: make it an event chain in which Mexico can expropriate as early as 1936
  (no Washington, no Hull note), with Texas, New York and New Jersey answering through opinion and the British patron
  reacting. Remove or reassign the dead US resource rights on 479 and 480 at the start. The Mexicans in the
  Southwest (1.4 million counted in 1930; repatriations continuing in 1936 [MEX][88][91][93]) belong to the Mexican
  patron channel that [dynamics.md](dynamics.md) section 9 already gives TEX, ARZ and CAL, and to a recurring event in
  which a state that runs repatriation trains loses opinion and manpower and gains nothing, under the portrayal rules.
  The exiles of 1936 (Calles deported to California in April, the Gold Shirts put over the line into Texas in August)
  are dated events [MEX][2][18][20]. The Big Bend park commission of 1935 is a treaty option for M1 and M3, not a
  quarrel [MEX][96].

### Canada

| ID | Dispute | Parties | Kind | Grade | Stake, prize or water | Basis |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | The Chicago Diversion | CAN, ILL | Water, `war = false` | B | Water rights (lake levels, power) | Canada's protests since 1923; the decree's cut to 5,000 cfs due on 31 December 1935 [CAN][14][18][19][20] |
| C2 | The Trail Smelter | WSH, CAN | Water and prize | B | A civilian factory from 473 (the smelter) | In arbitration under the convention of 15 April 1935; the 1931 award paid only on 2 November 1935 [CAN][32][33] |
| C3 | The Fraser and the Halibut | WSH, CAN | Water (fisheries) | B | Fishing rights | The sockeye convention stalled in the Senate from 1930 to 1937; the halibut convention under revision [CAN][71][72][73][74][87] |
| C4 | The St Lawrence and Niagara | NYK, CAN | Water and prize | B | Power (a civilian factory) | The 1932 treaty rejected 46 to 42 in 1934, talks reopened, Ontario's Hepburn hostile [CAN][13][14][15][16][86][87][106][107] |
| C5 | The Distillers' Claims | MCH, CAN | Prize | B | A civilian factory from 276 | Canada's protest of 13 January 1936 against the embargo bill; claims of up to $30 million; settled with four distillers by May 1936 [CAN][88][89]; the *I'm Alone* [CAN][29] |
| C6 | The Western Boundary Waters | MIN, CAN | Water | B | Water rights | The Roseau and Red River before the IJC since 1928; Lake of the Woods levels [CAN][23][24][25][90] |
| C7 | Lake Memphremagog | VMT, CAN | Water | B | Water rights | Settled by notes on 6 November 1935, resting on a Quebec company's dam [CAN][8][91] |
| C8 | The Alaska Panhandle | CAN (by), ALK | Territory, stake | C | The panhandle, a new state cut from 463 | The 1903 award that Canada's members refused to sign; Pattullo's Yukon and highway ambitions [CAN][34][35][59][101]; [ALK] |
| C9 | The Aroostook | MNE (by), CAN | Territory | C | A civilian factory from 465 | Armed mobilisation in 1839, settled 1842; named in both countries' war plans [CAN][36][41][63] |

Notes:

- **C1 has no war.** Illinois and Canada share no border, and Canada cannot declare war. It is a pressure dispute:
  pressing and standing off cost Illinois opinion with every lake state (MCH, WSC, MIN, OHI, PEN and NYK were Canada's
  co-complainants in the Supreme Court [CAN][18]), and a "Great Lakes Water Treaty" is the compact. This turns the
  lakes into a bloc question as well as a Canadian one.
- **C2 and C3** are Washington state's two quarrels with British Columbia and could share one event chain. Trail is
  the single great prize on the line [CAN] 8.12. Grand Coulee without Roosevelt's money is Washington state's own
  project in the lore, and an upper Columbia storage deal is the natural treaty.
- **C4** turns on Ontario more than Ottawa: Hepburn opposed the seaway and wanted to sell power to New York on his own
  terms [CAN][12][16]. Under the lore's provincial suspension an Ontario that defies Ottawa makes a separate deal.
- **C5** works as a prize the American side presses: Michigan (or New York) demands the duties the Treasury claimed.
  Repeal can stand in the lore, but state liquor laws and state navies recreate the smuggling frontier [CAN] 8.11.
- **C6** folds the Roseau, the Red River and the Lake of the Woods levels into one water dispute. The Northwest Angle
  itself is too small to cut and was settled in 1842 and 1925 [CAN][23][26]; it is flavour for C6, not a stake.
- **C7** is the smallest and can wait.
- **C8 needs a new map state** cut from 463 (Alaska), touching 471 (Prince Rupert) and 864 (Yukon); not checked
  against the provinces. Only a Canada with a changed government, or a British Columbia that has left Confederation
  under the lore, presses it. Alaska's need for a road through Canada [CAN][101] is the compact.
- **C9** is the memory of the one boundary that brought militias to the line [CAN] 8.7, available to an expansionist
  Maine; its stake would be the Penobscot and Aroostook region on the Maine side if Canada answers with a counter-claim.
- **Not disputes.** Point Roberts and the San Juans are too small and too settled [CAN] 8.14, 8.15; the Kootenay and
  the St Mary and Milk rivers were latent or apportioned [CAN] 8.12, 8.17. The Maritimes' and Quebec's ties with New
  England, and the Prairies' with the Dakotas and Minnesota [CAN] 8.20, belong to the British patron channels and to
  movements, not to quarrels.

## 5. AI

Both are base-game tags without agendas, so the generator writes their AI from flags of its own.

**Mexico (non-aligned, outside any faction).**
- Under Cárdenas (the start): press M1 to M4, never M7. Prefer treaties: accept a compact on water readily (the
  Good Neighbour habit and the Big Bend commission [MEX][96]), hold a standoff over the Chamizal, escalate only against
  a state that refused a treaty twice or has run repatriation trains. Answer M5 by expropriating. Reinforce the
  northern zones (the 32 zone commands and the agrarian reserves [MEX] section 4) when a border state musters its
  militia.
- Under a fascist government (the Gold Shirts, or a Callista or military regime after a coup): press M7, escalate
  M1 and M2, and take the expansion weights.
- Under a communist government: press only water and land disputes, and favour states on the labour path (the CTM's
  ties [MEX][22]).
- If the lore's civil war is built, the side holding the border states inherits these disputes (rule 2), and a
  breakaway Sonora or San Luis Potosí is likelier to press than the centre.
- Strength checks as for a state (`strength_ratio` against the other party), so Mexico, with a large but poorly armed
  army and 20 percent stability, rarely attacks Texas and often presses New Mexico and California, which is close to
  where the leverage really lay.

**Canada (Britain's dominion, in the Allies).**
- Under Mackenzie King: press C1 to C4 and C6, never C8; never more than two at once; accept compacts and commission
  referrals readily; answer an American standoff with a standoff (the militia districts facing the border [CAN]
  section 4) and nothing more. "King's Caution" ([CAN] section 10) is the cost of pressing.
- Under a Conservative, Union Nationale or fascist government, or after the lore's provincial crisis: press harder,
  and C8 opens under a fascist one.
- Britain's AI for "A Dominion Threatened" (rule 4): settle or refer before September 1939, stand by Canada after,
  or at any date against a fascist, communist or Axis-aligned state.

**The American side.** A state's AI treats a foreign dispute as its others, with two weights: it escalates against
Canada far less (the Allies), and against Mexico about as often as against a state, more with the expand agenda.
States with a British or Mexican patron channel ([dynamics.md](dynamics.md) section 9) weight compacts with that
neighbour up.

## 6. Starting conditions

- **Starting opinion.** Mexico of TEX, NMX and ARZ slightly negative (the Punitive Expedition, Ambos Nogales, the
  Rangers in the 1910s [MEX] 8.10, 8.11, [TEX] section 9); of CAL negative while repatriation trains run. Canada of
  ILL and WSH slightly negative (the diversion, Trail); of the lake states and New England positive.
- **Spirits** from the dossiers, for later: Mexico's "No Treaty Partner" and "Consular Protection" ([MEX] section
  10); Canada's "Treaties Without a Partner" and "King's Caution" ([CAN] section 10).
- **The lore.** The Mexican civil war and the suspension of Confederation are not built. These disputes do not need
  them, and rule 2 lets them land later.

## 7. Build order

1. Generator support: foreign `sources`, `foreign_states`, `war = false`, the grade C rule for foreign claimants,
   tiers, and AI flags (rules 1, 2, 8, 9).
2. Mexico M1 to M4, with the oil event chain and the resource-rights clean-up.
3. "A Dominion Threatened" for Britain, then Canada C1, C2, C4 and C6.
4. Grade C: M7 on the regional stakes; M8 and C8 only with their new map states.
5. Observer runs. Targets: Mexico presses at least one dispute by the end of 1936 and settles or fights at least one
   by 1940; Canada presses at least one and signs at least one treaty by 1940; no foreign dispute brings the Allies
   into a war in North America before 1939 except by a state's choice under rule 4.

## 8. Open questions

1. Whether two Mexican water disputes on the Rio Grande (M3 with Texas, M4 with New Mexico) are clearer than one.
2. Whether California should share M2 with Arizona, as a three-way Colorado quarrel beside Parker Dam.
3. Whether "Settle it from London" should be open to a human Canada as a request, not only Britain's choice.
4. How far the oil event chain should go before the base game's own "Nationalize the Oil Fields" focus, which it
   duplicates.
