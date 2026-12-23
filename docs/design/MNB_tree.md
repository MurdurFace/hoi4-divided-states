# The Manitoba focus tree, and the Prairie Union

Status: **first version built, untested in game.** Files: [focuses](../../data/focus/MNB.toml), [spirits](../../data/ideas/MNB.toml),
[people](../../data/characters/MNB.toml), [events](../../data/events/MNB.toml) and [the rule](../../data/world/MNB.toml). The Prairie Union:
[decisions](../../data/world/prairies.toml), [events](../../data/events/prairies.toml), [spirits](../../data/ideas/prairies.toml). Source:
the Manitoba dossier, [docs/research/ca/manitoba.md](../research/ca/manitoba.md), cited as "section n" or [n]. Rules:
[standards.md](../standards.md), [canada_shared.md](canada_shared.md).

Manitoba is tier 4. It keeps the three shared Canadian branches (32 focuses) and adds 59 of its own, 91 in all.

## 1. The rule: the broker

Section 10: strong at agreements, weak at force, always one vote short. All of it is in one decision category.

**Agreements.** Six partners: Saskatchewan, Alberta, Ontario, North Dakota, Minnesota and Britain. Each offer costs 25 political power and may be
refused. A signed one pays both sides, and lasts until a war or the partner's end. The rewards come at 1, 3 and 5. *A Letter to Everyone*,
*Manitoba's Case* and a generous first ship make every partner readier to sign.

**Force is dear.** The starting spirit *The Broker* makes war goals half as long again to justify and an offensive war hard on stability. A government that
is not Bracken's loses it, with its good side.

**The House.** 55 seats, 28 needed. The premier has 38 until the election of 27 July 1936 and 23 after it [1][3]. A partner fills the gap, and asks
a price eleven months later: refuse, and the votes go.

| Partner | Votes | Price |
| --- | ---: | --- |
| Social Credit (what happened) | 5 | A bureau for the money question |
| Conservatives (in life they refused) | 16 | Less relief, or cadets in the schools |
| Independent Labour (invented) | 7 | The city vote for every adult |

Below 28 the spirit *One Vote Short* costs political power, and *Manitoba's Case* cannot be sent. An all-party cabinet or a Labour government ends
the counting. A government that is not democratic does not need the House.

**Churchill** is open for about 80 days from 10 August [37], or 110 with *A Longer Season*, and closed while Britain is at war, as it was from 1940
to 1942. Rewards, prices, chances and the exact days are design figures.

## 2. Starting spirits

The two shared ones, **The Broker** and **Citizens and Socialists** (section 5: Winnipeg since 1919), which four different focuses remove.

## 3. The branches

### Politics: Fifty-Five Seats (41)

| Path | Focuses | Sources |
| --- | --- | --- |
| **Bracken** (democratic, the start) | Government Without Party, Garson at the Treasury, Manitoba's Case, An All-Party Cabinet, The Winnipeg Hearings, Equal Services, Face Down Hepburn, then *Fair Terms for Nine* **or** *Capital of the West* | Section 10 branches A and B; [1][77][79][99] |
| **Labour** (democratic) | Farmer and Woodsworth, A Labor Government, Every Adult a Vote, End the Wage Tax, Hyman's Law, *Buy the Grain Exchange* **or** *Settle Flin Flon*, Public Power for the Farms, Amnesty for 1919 | Branch C; [12][13][25][34][36] |
| **The Citizens** (non-aligned) | The Citizens' Committee, The Emergency Administration (Webb), *Take Over City Hall* **or** *A Truce With the Mayor*, The Grain Men, A Parade on Portage Avenue, The Emergency Is Over | Alternate history from section 2 [24]. Webb is not known to have wanted an end to elections, so the path gives them back |
| **The Communists** | Whither Manitoba?, The Labor Temples, A United Front, A Workers' Government (Litterick), Flin Flon Under the Miners, The Farms Divide, *Orders From Elsewhere* **or** *No Second Page*, The Price | Branch D; [12][26][27][30] |
| **The shirts** (fascist) | Shirts in the Square, The Printer's Bill, Abolish the Provinces (Whittaker), Arcand's Terms, Repeal Hyman's Law, No Heir | Branch E; [12][31][34] |

Whittaker dies on 26 October 1938 if in office, and an unnamed front office follows. The path opens only when stability has collapsed, costs something at every
step and ends in a return to elections.

### The Bay (5), the two cities (5), what was promised (2)

Churchill, a longer season, Canadian Airways [76], one wheat desk [41][43] and the railway shops. *Meet the Mayor* **or** *Hold the Purse* [11], the medical
school's quota [33][97] and the French schools [44]. The promise of 1870 [57] and land along the river (invented). Treaty and Title (data/world/treaty_and_title.toml) owns the claim of 1870 as a demand and the closing of the boarding
schools. *Land Along the River* sets its flag `dsa_title_metis_settled`, and is bypassed if the claim was granted there first.

### Militia (3), agreements (3)

Winnipeg's regiments [68], Riley [71], the Red River valley at Emerson [CAN 4]; *A Letter to Everyone*, a Red River treaty and *The Three Premiers*.

## 4. What a player gives up

1. One of five governments, and a second choice inside each of the first four.
2. A new bargain with Ottawa, or the capital of the West.
3. The city, or the city's money.
4. A partner's price, or the partner.
5. Armies: the province that signs with everyone is slow to fight anyone.

## 5. Events

| When | Event | Source |
| --- | --- | --- |
| Feb 1936 | The Mayor's Casting Vote | [11]; the day is invented |
| Summer 1936 | Smoke at the Lake | [65][66][106] |
| 27 Jul 1936 | The Hung House | [1][3][5] |
| 10 Aug 1936 | First Ship at Churchill | [37] |
| Nov 1936 | The Shirts Come Back | Invented, after 1934 [12][32] |
| Summer 1938 | An Assembly at Red River | Invented, from sections 9 and 11 |
| 29 Nov 1937 | The Commission Sits in Winnipeg | [1] |
| 26 Oct 1938 | Whittaker's death, only if in office | [31] |
| 1939 | The Pasture | [58] to [61] |
| Jun 1940 | The Temples, only under Ottawa and in its war | [26][28] |
| 10 Dec 1942 | A Change of Name: Bracken goes to Ottawa | [1][77] |

**The quarrel with a neighbour** is *Face Down Hepburn*: Ontario may sign a smaller deal, refuse it with jokes or offer a wheat price, and Manitoba may
answer with the freight bill. Manitoba also answers Saskatchewan's Pool. The older dispute with Minnesota over the boundary waters is in
[data/foreign.toml](../../data/foreign.toml) and is not repeated.

**No text names a First Nation or a Métis community**, because the dossier's table has not been checked. The lake and the pasture are real wrongs
told without the names of those they were done to. When a reader has confirmed the names and the communities have been asked, they
should go in. No choice pays for silence.

## 6. Red River, and Winnipeg

**Red River is not a country** (decision K4). It appears as two demands: the claim of 1870 in Treaty and Title, and here an assembly of
Métis and their neighbours who ask for land, language and a seat at the table. The flag
`dsa_mnb_failed_the_metis` records a refusal, and nothing uses it yet.

**The Free City of Winnipeg is for a later session. This is its trigger.** The country flag `dsa_mnb_charter_suspended` on Manitoba means that the province has taken over
the city. Three things set it: suspending the charter in *The Mayor's Casting Vote*, *Take Over City Hall* (Webb) and *Repeal Hyman's Law* (the
shirts). *The Emergency Is Over* and *No Heir* clear it. Section 12 describes what should follow: the unions call a general strike with the mayor on the inside,
and the province gives way or loses state 1234. The city should start under Queen as a democratic government. "Commune" is only what its enemies call it.

## 7. The Prairie Union

Decision K6: a union by consent, open to whichever of the three agree. Bracken proposed one prairie province in early 1932, to save money. The public showed little more than
"academic interest" [99], and the Rowell-Sirois commission later doubted the savings but saw a case in pooled risk [100].

1. **Ready.** One focus sets `dsa_prairie_ready`: *One Prairie Government* (Alberta), *A Commonwealth of Three* (Saskatchewan), *The Three Premiers* or
   *Capital of the West* (Manitoba). Saskatchewan can also get it from the farmers' convention of October 1938.
2. **The Conference.** A decision invites the others, and each may refuse. Members share a small spirit and give up nothing.
3. **One legislature.** After a year at the table, at peace and with stability above one half, any member may propose it. Each other member is asked
   separately. **Yes ends that country**, and the text says so in red. No costs nothing.
4. **The name.** Prairie Union, or Prairie Commonwealth when Saskatchewan leads.
5. **Ottawa** blesses it or objects, which moves its standing and stops nothing.
6. **Force breaks it.** If two members go to war, the Conference ends for everyone, every member takes a penalty, and none can be called for three years.

The Conference, its spirits and everything after 1932 are invented.

## 8. The AI

Bracken governs, takes Social Credit's five votes, signs with whoever will sign, and usually ends the tree with a new bargain or the western capital, about
even. Labour is the AI's path in about one game in seven. About 10 factories by 1945.

## 9. Not tested, and for a reader

Untested: everything in game. Watch the House (do votes and spirits agree after a partner leaves?), Churchill's yearly event, the agreement
events sent to other countries, the union's annexation while both are Ottawa's subjects, and its flag, which is a placeholder until
`assets/flags/DSA_PRAIRIE_UNION.tga` and `DSA_PRAIRIE_COMMONWEALTH.tga` exist.

A Canadian reader should check: the lake, the pasture and the promise of 1870, with Métis and First Nations readers before release; the
Assembly's three demands; the medical school's quota, whose best source is a student essay [33]; the tone of the Queen and Webb jokes; and the officers'
ratings, which are design figures.
