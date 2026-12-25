# Foreign disputes: Mexico and Canada

Status: **settled and built in 0.8.0, observed in two runs; choices in section 8, what was built in section 9.**
Written for 0.7 and built in 0.8 on the regional map, in `tools/foreign.py` and `data/foreign.toml`, beside the
state-to-state disputes of `tools/disputes.py`. The dossiers were independently checked for 0.8 and corrected where
they were wrong (each dossier's "Verification" section). Facts come from the two new dossiers, [docs/research/foreign/MEX.md](../research/foreign/MEX.md)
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
- **Adjacency** (computed from `provinces.bmp`, with the 0.7 regional map's splits; checked again for 0.8):

  | Foreign state | Touches |
  | --- | --- |
  | 484 Baja California (Tijuana, Mexicali) | 377 Salt River Valley (ARZ), 1171 Southern California, 1173 the Colorado Desert (CAL) |
  | 483 Sonora | 377 Salt River Valley, 1207 Tucson and the Copper Border (ARZ), 1118 Lower Rio Grande (NMX) |
  | 482 Chihuahua (Juárez) | 1117 West Texas (TEX, capital El Paso), 1118 Lower Rio Grande (NMX) |
  | 480 Coahuila (Monterrey, Nuevo Laredo, Piedras Negras) | 1116 San Antonio and the South, 1117 West Texas (TEX) |
  | 479 Tamaulipas (San Luis Potosí, Matamoros) | 1116 San Antonio and the South (TEX) |
  | 473 British Columbia (Vancouver) | 386 Puget Sound, 1129 Columbia Basin, 1130 Inland Empire (WSH), 1112 Lincoln (IDA), 1204 the Timber West (MTA) |
  | 470 Alberta | 1204, 1205 Great Falls and the Hi-Line (MTA) |
  | 469 Saskatchewan | 1205 (MTA), 1211 the North and the Drift Prairie (NDK) |
  | 467 Manitoba (Winnipeg) | 1211 (NDK), 1191 Central and Red River (MIN) |
  | 682 Northern Ontario (Thunder Bay) | 1189 Iron Range and Arrowhead, 1191 (MIN), 1090 Upper Peninsula, 1181 (MCH), 1188 the North (WSC) |
  | 276 Southern Ontario (Ottawa, Toronto) | 1152, 1153 Western New York (NYK), 1180 Detroit, 1181 (MCH), 1183 Cleveland and Akron (OHI) across Lake Erie |
  | 468 "Saint Lawrence" (Montreal, Quebec City; the file is misnamed Nunavut) | 1152 (NYK), 1082, 1177 Penobscot and Aroostook (MNE), 1083 (NHA), 1084 (VMT) |
  | 465 New Brunswick | 1177 Penobscot and Aroostook (MNE) |
  | 471 Prince Rupert, 864 Yukon | 463 Alaska |

  Illinois has no border with Canada.

## 3. Rules for foreign disputes

These extend the ladder of [dynamics.md](dynamics.md) section 3.3 without changing it for disputes between states.

1. **Data.** Foreign disputes go in their own `data/foreign.toml` (built: a separate generator, so the state-to-state
   code is untouched), with these differences from `data/disputes.toml`: `sources` may name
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
7. **No conquest by terms.** The annexation of an overrun state (dynamics.md section 12.2, B2) applies only between
   states: Mexico and Canada never annex that way, nor are annexed. A foreign power gains American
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
  Southwest (1.4 million counted in 1930 under the "Mexican" race category, about 641,000 of them Mexican-born; repatriations continuing in 1936 [MEX][88][91][93]) belong to the Mexican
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
| C3 | The Fraser and the Halibut | WSH, CAN | Water (fisheries) | B | Fishing rights | The sockeye convention stalled in the Senate from 1930 to 1936; the halibut convention under revision [CAN][71][72][73][74][87] |
| C4 | The St Lawrence and Niagara | NYK, CAN | Water and prize | B | Power (a civilian factory) | The 1932 treaty rejected 46 to 42 in 1934, talks reopened, Ontario's Hepburn hostile [CAN][13][14][15][16][86][87][106][107] |
| C5 | The Distillers' Claims | MCH, CAN | Prize | B | A civilian factory from 276 | Canada's protest of 11 January 1936 against the embargo bill; claims of up to $30 million; settlements with four distillers still being negotiated in May 1936 [CAN][88][89]; the *I'm Alone* [CAN][29] |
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
- **C8 has its map state** since 1.5: the Panhandle, 1247, touching 471 (Prince Rupert) and 864 (Yukon). The
  dispute itself is not built. Only a Canada with a changed government, or a British Columbia that has left Confederation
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
- **The lore.** The Mexican civil war is built in 0.8 (section 8, choice 5); the suspension of Confederation is not.
  Rule 2 lets the disputes follow either.

## 7. Build order

1. Generator support: foreign `sources`, `foreign_states`, `war = false`, the grade C rule for foreign claimants,
   tiers, and AI flags (rules 1, 2, 8, 9).
2. Mexico M1 to M4, with the oil event chain and the resource-rights clean-up.
3. "A Dominion Threatened" for Britain, then Canada C1, C2, C4 and C6.
4. Grade C: M7 on the regional stakes; M8 and C8 only with their new map states.
5. Observer runs. Targets: Mexico presses at least one dispute by the end of 1936 and settles or fights at least one
   by 1940; Canada presses at least one and signs at least one treaty by 1940; no foreign dispute brings the Allies
   into a war in North America before 1939 except by a state's choice under rule 4.

## 8. Choices made

Settled with the user on 21 December 2026, when the item was built for 0.8:

1. **Two Mexican water disputes on the Rio Grande** (the Lower Rio Grande with Texas, the Juárez water with New
   Mexico), since the lever runs opposite ways, and **the Colorado is California's alone**: Arizona already has Parker
   Dam and the Gadsden claim.
2. **Not a three-way Colorado quarrel**; see 1.
3. **A human Canada may refuse London's terms.** "Settle it from London" sends Canada the terms as an event: submit
   (the state wins, Canada resents Britain) or refuse, and the dispute goes to a joint commission. This keeps the
   standard that an event affecting a nation gives its player a choice. No separate request decision.
4. **The full oil chain.** The strike of 28 May 1936 lets Mexico back the union, and half a year later decree the
   expropriation with no Washington to object; or send it to the labour board, which brings the same decree in
   December 1937 as history did. The decree completes the base game's "Nationalize the Oil Fields", so its reward and
   Britain's answer follow, and Texas, New York and New Jersey answer: protest, demand compensation (Mexico pays or
   refuses) or accept.
5. **The struggle between Cárdenas and Calles as the lore has it, in full.** On 10 April 1936, the day Calles was really flown
   into exile, or when Mexico finishes "Exile Calles" if sooner, Calles refuses to go: Sonora, Sinaloa, Baja
   California and Chihuahua rise for him (a breakaway Mexico with Calles as leader, in the fascist slot, as the base
   game's own Calles leader is), and three days later Cedillo raises San Luis Potosí and Tamaulipas (`dsa_mexico.15`). The game
   refuses a second civil war in a country that has one, so he gets a country of his own, Cedillista Mexico, with six
   divisions, at war with the government and not with Calles. Until 1.4 the base game's revolt, `mexico.1`, was used, and gave
   his divisions to Calles. Coahuila stays with the government: with its factories Cedillo outlasted it or won. The centre keeps the capital and the south. If Mexico took "Jefe Máximo", Calles is in the government
   and only Cedillo rises, by the base game's event. **Invented:** the rising, Chihuahua's side and Cedillo's timing (he backed Cárdenas in 1936
   and rose only in May 1938 [MEX] section 5).

Also decided in building, within the design: M8 and C8 wait for their new map states; C3 and C7 are built after all,
as they cost only data.

## 9. Built in 0.8 (untested in game)

- **Generator** (`tools/foreign.py`, from `data/foreign.toml`; `tools/disputes.py` is unchanged and only lends its
  spirits and a helper). The ladder, costs, dates and truce rules are those of `data/disputes.toml`. The foreign party
  is found as the owner of the dispute's `seat` state with one of the power's `holders` original tags (rule 2), so the
  Callista and Cedillista Mexicos inherit the border quarrels and a released Quebec Lake Memphremagog. Claims count
  against the shared `dsa_claims_pressed` budget; Mexico and Canada each press at most two at once.
- **Fifteen disputes**: M1 to M5 and M7 (as two, the Gadsden Strip against Arizona's Tucson region and the Mesilla
  against New Mexico's Lower Rio Grande), C1 to C7 and C9. A foreign war goal covers the state's `front` regions (or
  the stake rung); a state's war goal covers the seat state alone. Grade C opens for a foreign claimant only under a
  fascist or communist government, for a state with the expand agenda or a government that is not democratic.
- **The Colorado lever** (`lever_until`): before 1940 a Mexican standoff gives California "Dry Ditches" for 180
  days; after it, a Californian standoff does the same to Mexico.
- **The Chicago diversion** stops at the standoff (`war = false`), and whenever it is pressed the six lake states
  that sued Illinois lose opinion of it (`sides_with`).
- **Britain** (rule 4): a state escalating against Canada sends "A Dominion Threatened" to Britain while Canada is its
  subject; otherwise the war goes ahead directly. The AI settles or refers before September 1939 and stands by Canada
  after, when at war already, or against a state that is not democratic or is in a bloc. Not asked again for 180 days.
- **Compact members** (rule 6): a member at war with a foreign power leaves the Compact for the war and is readmitted
  at the settlement; Washington is sent "A Member at War with Mexico/Canada" and may bring the Compact in (100 political
  power; legitimacy as for defending a member), more readily against a foreign attacker.
- **No conquest by terms** (rule 7): foreign wars add nothing to `dsa_defeats`, and a capitulation ends the war as a
  lost dispute.
- **Treaties** confirming the Union's (the 1906 water convention, the Trail convention, the Memphremagog levels) give
  Washington the arbitration gain when the state recognises it (rule 5).
- **Starting opinion** as section 6, and the dead US resource rights on 479 and 480 removed on the first day.
- **Not built:** M8 and C8 (new map states), the spirits of section 6, the Mexican patron and repatriation events,
  and Mexico's AI reading of repatriation trains. Section 7's observer targets stand.
