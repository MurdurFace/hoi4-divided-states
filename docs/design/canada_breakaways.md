# The Canadian breakaways and free cities

Status: **built on 23 December 2026 on `claude/ca-breakaways-f3ae29`, checked by the tools, not yet run in the game.** The plan is
[canada.md](canada.md), sections 3, 4 and 7. Sources are the dossiers in [docs/research/ca/](../research/ca/); each tree names its own at the top of its
file. Section 5 says what sets each of them off.

Four breakaways, one union by treaty and six free cities: Cape Breton, Vancouver Island, Northern Ontario, Acadia; Columbia; Winnipeg, Montreal,
Halifax, Windsor, Vancouver and Toronto. The Prairie Union belongs to the prairie provinces' own note, and Red River is not a country (decision K4).

## 1. How a province loses a region

`tools/breakaways.py` reads `data/breakaways.toml`. It is a small system beside the American one, not an extension of it. American movements run only in
state nations, use the states' agendas and blocs, and end in a rising. None of that fits a province.

- Each region or city has a **wish to go** from 0 to 100 on the province that holds it. While its trigger holds, its causes move it every month. While it
  does not, the figure falls by 2.
- From 20 the province sees it in a decision category, *Parts of the Province*. *Roads and a Hearing* takes off 15 for 40 political power.
- From 50, and not before 1937, the region may ask to go: 15 per cent a month, by an event. **The province always decides:**

| Answer | What it does |
| --- | --- |
| Home rule | 50 political power, 30 off the figure, a year without another demand, and two years of lower output there. A second decision (100) then settles the question for good |
| Let go | The region becomes a country, by consent, with a non-aggression pact. It costs 5 stability |
| Refuse | 5 stability and only 10 off. From 70 the region also stops work for a year |

- There is no choice that sends police or soldiers, and refusing never means war. Refusing is allowed, and is the dearest answer.
- A region can leave once in a game. If the province's capital goes with it, the province governs from another region it still holds.
- A player who lets the event time out gets home rule.

**Columbia** has no wish to go. From June 1938 a British Columbia outside Confederation, which has chosen *One Shore* and signed a treaty with Washington, on the sockeye or the smelter, may call a convention by decision (`data/world/CSD.toml`).
Washington and Oregon each decide whether to send delegates. British Columbia then becomes Columbia, player and all, or keeps its treaty and nothing
else. The states stay independent as treaty partners. A late focus lets Columbia ask them to join; yes ends their country and the text says so in red.

## 2. Belonging again

No breakaway is ever annexed by its old province. A focus opens the talks, a decision sends the letter, and the other side answers by event
(`data/world/breakaways.toml`, `data/events/breakaways.toml`):

| Ending | What the country becomes | Who answers |
| --- | --- | --- |
| Home | *Chartered*, a subject of its old province. If that province is still under Ottawa, a province of Canada beside it, since a subject may not hold subjects | The province |
| Canada | A province of Canada | Ottawa |
| London | A *Crown colony* | Britain. Only Vancouver Island and Halifax may ask |
| Alone | Stays as it is | Nobody |

It keeps its government, army, focuses and player, and may give notice after two years. Section 5a says what happens when the old province itself moves. The old province may also invite it home once a year, and it may
say no.

## 3. The stores

The rule of the six cities. **Stores** run from 0 to 100 and start at 50. A month eats 3. An agreement with the old province brings 3, one with a second
supplier 3, belonging to somebody 3, and some focuses 1 each for good. At nothing the spirit *Empty Shelves* costs stability, output and political power
until 25. From 75 *Full Shelves* pays a little back. A city may buy food or ration.

The old province may close the road for six months. It costs that province 8 stability, 50 political power and its own farmers' trade, which is more than it gains. Only a
fascist AI does it. Second suppliers: Saskatchewan (Winnipeg), Ontario (Montreal), Prince Edward Island (Halifax), Michigan (Windsor), Alberta
(Vancouver), New York (Toronto).

## 4. The countries

**The tag.** Northern Ontario is `NTO`. The plan's `NOT` is a word of the game's script and would break every trigger that named the country. The other tags are the
plan's. All eleven were checked against `data/vanilla_tags.txt`, and the generator checks them again.

| Tag | Regions | Leaders: democratic, non-aligned, communist | Own focuses | What the tree asks |
| --- | --- | --- | ---: | --- |
| `CBR` | 1230 | D. W. Morrison; Council of the Towns; Miners' Executive | 31 | The company or a public board; Canada, home, or alone |
| `VIS` | 740 | Harold Twigg; Bruce McKelvie; Nanaimo Miners' Council | 31 | The casino or the gardens; province or Crown colony |
| `NTO` | 682, 866 | Peter Heenan; Mine Managers' Committee; Council of the Bush and the Mines | 30 | Toronto's taxes, then the owners' hours; nobody to ask |
| `WIN` | 1234 | John Queen; Frederick Warriner; Jacob Penner | 32 | The Grain Exchange open or shut; the bargain with the province |
| `MTL` | 1226 | Commission of the Port and City; Camillien Houde; Labour Council | 36 | Bonds; the guarantees; return with a charter |
| `HFX` | 464 | City Council; Harbour Commission; Port Workers' Committee | 32 | Whose harbour; houses, and water for Africville |
| `WND` | 1224 | George Bennett or David Croll; Windsor Finance Commission; Shop Stewards' Council | 33 | One industry; which neighbour |
| `VCV` | 473 | Gerald McGeer or Lyle Telford; Shipping Federation Board; Longshoremen's Strike Committee | 37 | Baby bonds or the mayor's currency; the hiring hall; the vote |
| `ACA` | 1229 | Joseph-Enoil Michaud; Dr Albert-Marie Sormany; Committee of the Shore and the Woods | 30 | Schools and credit; home as an equal |
| `CSD` | 473, then all of British Columbia | Columbia Commission; Board of the River; Woodworkers' and Longshoremen's Council | 28 | Salmon, smoke, lumber; King or president |
| `TOR` | 276 | William Robbins or James Simpson; George McCullagh; J. B. Salsberg | 35 | The lodge; the switch; buying the way back |

Regions keep the provinces' shared economy and militia branches. Cities keep only the militia branch and have an economy of their own.
On paper every tree gives 7 to 9 factories. They run out of focuses two to four years before 1945 if played from January 1936, and a country born in 1937 or later has less time to fill.

**No fascist path in any of them.** The dossiers found nobody, and say so. A breakaway can still become fascist by event and then has the generated leader.

**Flags** are drawn. Acadia's is the real one of 1884. Montreal's is the red cross of its arms with the four emblems as discs, because without them it is the
flag of England. Vancouver Island and Toronto fly blue ensigns. The rest are invented, and `flag_source` in the data file says which is which.

## 5. What sets each of them off

Merged with `dev/1.2` and wired on 23 December 2026. Every flag, spirit and focus below was checked to be set by a province's own tree, event or monthly rule.

| Tag | Needed | What moves it faster or slower | What home rule changes |
| --- | --- | --- | --- |
| `CBR` | `dsa_nvs_cape_breton_wants_canada`: Nova Scotia has left Canada and refused the court house meeting | War or low stability | *Sydney Does Not Follow* goes |
| `HFX` | Nova Scotia has left Canada, `dsa_nvs_harbor_closed` (*The Closed Port*), and Britain exists | A government that is not democratic; Britain at war | The port opens and *The Closed Port* goes |
| `ACA` | `dsa_nbr_north_has_had_enough`: one language, no relief and no patience | A fascist government; low stability | The one-language rule ends and *What Was Lost* stays |
| `NTO` | From September 1936 | Up: `dsa_ont_north_refused`, taxes sent south, no terms with Ottawa, out of Canada. Down: taxes kept in the north, *The Bush Camps*, terms signed | The mining taxes stay in the north |
| `WND` | The spirit *An Accountant in Every Town Hall* | The two spirits that idle its plants | The accountants go and *Home Rule* comes |
| `TOR` | A democratic or communist Ontario that has taken *Hydro Takes the Mines* and *Cancel the Town Debts* | Out of Canada; low stability | Nothing else |
| `WIN` | `dsa_mnb_charter_suspended` | A fascist government; low stability | The city gets its charter back |
| `MTL` | `dsa_que_montreal_aggrieved`, and one of: out of Canada, not democratic, *Montreal in Default* | Up: fascism, the default. Down: *A Country Everyone Signed* | *Montreal in Default* goes |
| `VIS` | From 11 June 1936, the day its association was announced | Up: `dsa_bcl_island_refused`, a CCF government, out of Canada, a government that is not democratic. Down: a democratic British Columbia in Canada after 1938 | The refusal is forgotten |
| `VCV` | Fascism, communism, the council of twelve, or two of the four customers with bad blood at once | A fascist government; low stability | Nothing else |
| `CSD` | *One Shore*, either treaty with Washington, June 1938, and out of Canada | A decision, not a movement | |

The other session's flags for its two treaties lapse after three years, so `data/world/CSD.toml` remembers them. It cannot tell a treaty from another peaceful settlement of the same quarrel.

**People in two places.** Each `retire` list takes the province's copy away when the region goes. One rule is new: a person who governs the province stays there, and the region goes without. It matters for
J. B. Salsberg, who may lead Ontario when Toronto leaves, and for George McCullagh.

## 5a. Leaving and returning to Canada

`dsa_ca_leave` and `dsa_ca_come_back` move provinces, and a breakaway is not one of the nine. It never gets `dsa_ca_walked_out`, a standing with Ottawa or a signature that counts towards the new
Confederation. Its own notice does the same four things as `dsa_ca_leave`: it ends the tie, leaves the alliance, makes peace with whoever the overlord is
fighting and removes the spirit. It may be given in wartime. An AI breakaway that is a province of Canada follows Ottawa into its wars, as the nine do.

A subject may hold no subjects, so the old province's moves reach the regions it has chartered. Each region decides for itself, by letter:

| The old province | What its chartered region is asked |
| --- | --- |
| Goes back to Canada | It is free first. Then: a chair in Canada beside the province, or stand alone |
| Leaves Canada, with the region beside it there | Stay in Canada, or go with the province |
| Votes itself into the Prairie Union, or becomes Columbia | It is free, and may ask the new government for a charter |

These are one line each in `dsa_ca_leave`, `dsa_ca_come_back` and event `dsa_prairie.4`.

## 5b. The Prairie Union and Winnipeg

They cannot hold the same land. A vote for the Union takes in only what the joining province owns at that moment, and a Winnipeg that has left is not in it. A region's demand is put to Manitoba, so if Manitoba votes itself
out of existence first, the demand goes with it and the city enters the Union with the rest. If Manitoba leads the Union, the city may still ask to leave. Once Winnipeg is a country, Manitoba has no core there to pass on.

The government that holds Brandon through the Union answers for Manitoba afterwards: it may be asked for a charter or for food, and may invite the city home. Columbia does the same for Vancouver Island. If
Saskatchewan has joined somebody, Winnipeg buys from Alberta, and Vancouver the other way round.

## 6. What is real and what is invented

All eleven countries are invented as countries, and so is every act by a real person that puts them in one. What the dossiers support:

- **Real movements:** Vancouver Island (1936 to 1939) and, thinly, Northern Ontario (1907, 1908, a proposal and an editorial in 1936). Cape Breton has a real
  resolution of 1886 and no organisation in the 1930s.
- **Real grievances and no wish for a state:** Acadia. The text says so, and Sormany says so in the first focus. Also Winnipeg, Montreal and Windsor.
- **Nothing at all:** Halifax, Vancouver, Toronto and Columbia. Halifax is imposed from above. Columbia's text says that nobody had dreamed of it.
- **Windsor and Michigan.** Nobody is known to have wanted to join. *One River* is a customs union, loses stability and Ontario's goodwill, and does not move the border.
- **Collectives** stand where no person was found or where a person's politics are disputed. Harold Pritchett is not named for that reason.

General knowledge, used in the text without a dossier source, to be checked: Winnipeg's city power since 1911 and the statue with the sheaf; Montreal's gold-headed cane;
Vancouver's nine o'clock gun, the students' march for the university, and the chapter on Lincoln in McGeer's book; the sale of the insulin patent; Toronto's locked swings and
the police rule on foreign languages; the boiler works on Strachan Avenue; the dates of Windsor's bridge and tunnel; the Halifax Rifles in 1860; Africville's
petitions; ice in Sydney harbour; Acadia as four years older than Quebec.

**Left out on purpose:** the names of First Nations and Métis communities, because the dossier's table has not been checked; Winnipeg's aqueduct and whose land it
took; the explosion of 1917 and the riot of 1945; Father Coughlin; Herbert Holt; any crackdown as a choice; the word Cascadia.

## 7. Where this differs from the plan

- The plan said that the breakaways would use the American secession system. They have their own (section 1).
- Going home does not hand the region back. It makes a chartered country, so that nobody's game ends.
- The Miramichi stays out of Acadia by a focus and by the map, not by an event.
- Kenora's pull towards Manitoba is a focus and does not move the region.
- The breakaways have no dated events of their own yet, and no portraits.

**A limit:** quarrels with neighbours belong to the province by its original tag. A dispute over ground that passes to a breakaway pauses, and starts again
if the ground goes back.

## 8. What to test

1. Let each region go from the province's side as a player, and then play on as the province. Look for the capital, the leader, the militia and the flag.
2. Load as a breakaway after it is born: the leader for each government, the starting spirits, the tree.
3. Each ending once. **Above all, a chartered country whose old province then rejoins Canada, leaves it, or joins the Prairie Union.** Letters 18, 28 and 19 should arrive, and nobody should be a subject of a subject.
4. Columbia: that the player moves to the new country and keeps the army, and that British Columbia is gone. Then the union with a partner, played from the partner's side.
5. A city's stores for two years with no agreement, with one and with two; and the closed road.
6. How often each appears in observer runs. Aim: Northern Ontario in about one game in four, the others in one in ten or fewer, Columbia rarely.
7. Winnipeg leaving in the same months as a vote on the Prairie Union, in both orders.
8. Toronto leaving an Ontario led by Salsberg. He should stay at Queen's Park.

## 9. For a Canadian reader

- Whether Montreal reads as a French-speaking city throughout, and whether *The Mayor Crosses the Main* is fair to Houde and to the Jewish community. A Jewish reader from Montreal
  should see it, and one from Toronto *Jobs by Examination* and *Simpson's City*.
- Acadia, by an Acadian reader: above all the first focuses, *The Neighbors Have Seats* and *An Equal Province*.
- *Water for Africville*, by a Black Nova Scotian reader.
- *Powell Street and Pender Street*, by Japanese and Chinese Canadian readers.
- *Remember the Purchases*, *Across the Inlet*, *The Ballot Goes by Canoe* and *Power on the Columbia*, by First Nations readers.
- *The Eleventh of June* and the two unions, by a reader from Cape Breton.

## 10. Choices for the user

Settled on 23 December 2026: number 4 changed; the others stay as built until a run says otherwise.

1. **Going home** makes a chartered country and does not hand the region back. Keep it so?
2. **No fascist path** in any of the eleven trees, because the dossiers found nobody. Is that acceptable?
3. **Windsor and Michigan** stops at a customs union. Is that enough?
4. **Columbia** needed both treaties, and Washington may refuse either. Decided 23 December 2026: one is enough.
5. **Cape Breton, Acadia and Halifax are rare too**, since each follows a choice that the AI seldom makes. A player can always bring them about.
6. **Home rule now changes the province**: it ends the one-language rule, opens the closed port and restores Winnipeg's charter. Is one answer too cheap a way out of those?

## 11. Draft change note

> **Canada can come apart too.** A province that loses the trust of one of its own regions may be asked to let it go: Cape Breton, Vancouver Island, Northern Ontario
> or Acadia. Its cities may ask as well, when somebody has given them cause: Winnipeg, Montreal, Halifax, Windsor, Vancouver and Toronto. The answer is always yours: home
> rule, goodbye, or no. Each new country has its own leaders, flag and focus tree, and can later go home with a charter, join Canada or stay as it is. Cities have to
> be fed. And late in the game British Columbia may invite Washington and Oregon to talk about a river.
