# Treaty and Title

Status: **first version built, untested in game.** What First Nations, Métis and Inuit asked of the ten provinces, and what a province can
answer. Built from [data/world/treaty_and_title.toml](../../data/world/treaty_and_title.toml) (the system), with
[events](../../data/events/treaty_and_title.toml) and [spirits](../../data/ideas/treaty_and_title.toml) of the same name. Source: the
dossier [first_nations_metis_inuit.md](../research/ca/first_nations_metis_inuit.md), cited by its own numbers as [n].

## 1. The question

In the American part of the mod, the government that signed the treaties has gone. In Canada the Crown that signed them still stands. What
has broken is the arrangement that decided which of the King's governments must act. Ottawa had the duty, the provinces have the land, and
in 1910 the Privy Council said that a province need not share the cost [38]. So the argument is over **who must keep the promise**.

In British Columbia, Quebec and Labrador the question is different again. Mostly no promise was made, and the land was simply taken.

## 2. How it works

It follows the American rights system ([movements.md](movements.md)) but is a system of its own, for two reasons: the provinces stand
outside the American movements, and "that is Ottawa's debt" has no American equal.

- Each province has a number from 0 to 60: how strongly the claim is pressed. It rises by 0.5 a month until the claim is settled. From 25 there
  is a 10 per cent chance a month that the demand is brought. Alberta, Saskatchewan and Manitoba have a second number for the Métis.
- The starting numbers follow the dossier's weights for documented organisation, not for how many people lived there or how much they cared.

| Weight in the dossier | Provinces | Start |
| --- | --- | ---: |
| Strong | British Columbia, Alberta, Saskatchewan, Ontario | 35 |
| Present | Quebec, Nova Scotia | 25 |
| Slight | Manitoba | 20 |
| None recorded | New Brunswick, Prince Edward Island, Newfoundland | 15 |
| Métis | Alberta 35, Saskatchewan 25, Manitoba 20 | |

| Answer | Now | Later |
| --- | --- | --- |
| **Grant** | 80 political power, or 40 if the ban on raising money for claims is gone | A lasting spirit: stability, against less timber and game or slower building. Settled for good |
| **Pass it to Ottawa** (London, for Newfoundland), once | Nothing | If it pays, 5 million dollars leave the vault and the demand returns after two years. If not, the demand comes straight back, and standing falls |
| **Refuse** | 3% stability | A year of trouble, and the demand returns after 540 days, pressed harder |
| **Suppress** | 8% stability, 50 political power | Two years of worse trouble, and the claim is pressed harder still |

Nothing rewards a refusal, and suppression is worse than refusing on every line. The AI usually passes the bill or refuses. Communist
governments, and a CCF one in British Columbia, usually grant, and only fascist ones often send police.

**Without being asked,** nine provinces can end four federal rules: the ban on raising money for claims, the ban on ceremonies, the
boarding schools, and the loss of status for a vote [1] [4] [5] [7]. Each is done once and costs something now. Newfoundland had no Indian Act [50], so it
does not see them. The vote is not offered in Nova Scotia, which never barred status Indians from its own elections [59a], nor the closing
of schools in New Brunswick and Prince Edward Island, where the mod assumes that there was no such school (**check this**).

**Leaving Canada is a cost here.** Event 40 asks a province that walks out whether the promise came with it. To keep it costs 100
political power. To drop it loses a settlement already made.

## 3. The demands

| Event | Province | Demand | Source |
| ---: | --- | --- | --- |
| 1 | British Columbia | A court hearing on title; fishing and timber. Granting it also ends The Unsurrendered Land | Native Brotherhood [19], Allied Tribes [1] [20] |
| 2 | Alberta | Hunting in all seasons, as promised in 1930; no more surrenders | League of Indians [1], [40] |
| 3 | Saskatchewan | The same promise made twice; rations; a school on the reserve | League [1] [14], treaty protection association [17], [40] |
| 4 | Manitoba | Reserve land promised and never measured | [40] |
| 5 | Ontario | Delegates' expenses; treaty payments and hunting | Grand General Indian Council [1], [41] |
| 6 | Quebec | The unkept terms of 1912; hunting grounds leased to clubs | [39] [56] |
| 7 | Nova Scotia | The treaty of 1752 and the hunting | Grand Council [55] |
| 8 | New Brunswick | Treaties that ceded nothing | [55] |
| 9 | Prince Edward Island | The same treaties, and small needs | [55] |
| 10 | Newfoundland | Any recognition at all | [50] [51] [53] |
| 20, 21 | Alberta, Métis | Land and councils of their own. **The Ewing report comes on 15 February 1936, its real date** | [23] [25] to [29] |
| 22 | Saskatchewan, Métis | Land and secure homes, off the road allowance | [30] [65], saskatchewan.md |
| 23 | Manitoba, Métis | Leased muskrat marshes, title to homes, the bargain of 1870 | [24] [32] to [34] |
| 50, 51 | Quebec | Who pays for relief in Ungava, and the court's ruling of April 1939 | [44] |

The colonies that the Ewing Commission proposed are the middle answer in Alberta. They are cheap, they are a favour, and the association comes
back after two years to say so.

**What is invented:** the system and its numbers; the scenes in which demands are brought; the schoolteacher of event 8, the minister of event 9, the ranger's
report of event 10, the club of event 6 and the supply boat of event 50. Where the dossier found no organisation, the event says that
none came forward. It does not invent a movement.

## 4. Kept out, and waiting for the check

No text names a community. The events say "treaty nations", "the chiefs", "the Métis association", or a body that the dossier confirms. These wait for
readers from the nations concerned:

1. **Names of nations and communities** in the text of all ten demands. The dossier itself advises naming them. The rule for 1.2 is stricter.
2. **Six Nations of the Grand River**: which council Ontario deals with. Left out altogether, not simplified.
3. **The Grand Council** in Nova Scotia is named without its nation, which reads oddly. A reader may prefer its own name.
4. **The Longhouse at a Mohawk community in Quebec** and free crossing of the border. The dossier's source is thin.
5. **The Dene boycott of treaty day in 1937**, the Yukon and Inuit relocation. They are Ottawa's to answer, so they belong to Canada's own content.
6. **Clearing of a Métis settlement in Manitoba** for pasture, about 1939. The accounts differ on dates.
7. **Joseph Dion, Malcolm Norris and James Brady** are named in event 20 in the offices they held. John Callihoo is not, because he became president in
   1937. Loft and Deskaheh had died.
8. **Boarding schools**: the decision's text, and the spirit's line on children who did not return.

## 5. For a Canadian reader to check

The tone first. These events are drier than the rest of the mod, and any joke is on the government. Then the points in section 4, the hunting
promise as worded in events 2 and 3, and whether "settled for good" is a fair thing for a game to say.

## 6. Hooks for the provinces' trees

- `has_country_flag = dsa_title_treaty_settled` and `dsa_title_metis_settled`: the claim was granted.
- `dsa_title_demand_treaty = yes`, `dsa_title_demand_metis = yes`: bring the demand now, in the province's scope.
- `set_country_flag = dsa_title_claims_open`: halves the political cost of a grant.
- A tree must not grant a claim by itself. The event gives the player the choice.

## 7. Untested

Nothing here has been run in the game. Watch how often Ottawa pays, whether 0.5 a month brings the quiet provinces' demands (about late 1937) too soon,
and whether AI provinces are worn down by repeated refusals.
