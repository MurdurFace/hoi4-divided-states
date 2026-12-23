# The Saskatchewan focus tree

Status: **first version built, untested in game.** Files: [focuses](../../data/focus/SKW.toml), [spirits](../../data/ideas/SKW.toml),
[people](../../data/characters/SKW.toml), [events](../../data/events/SKW.toml) and [the rule](../../data/world/SKW.toml). Source: the
Saskatchewan dossier, [docs/research/ca/saskatchewan.md](../research/ca/saskatchewan.md), cited as "section n" or [n]. Rules:
[standards.md](../standards.md), [canada_shared.md](canada_shared.md). The Prairie Union is in [MNB_tree.md](MNB_tree.md).

Saskatchewan is tier 4. It keeps the three shared Canadian branches (32 focuses) and adds 59 of its own, 91 in all.

## 1. The rule: the harvest and the members

**The harvest decides the year.** Each 1 September a hidden event counts the crop and sets one of five spirits for the next twelve
months, from Black Harvest to A Bumper Crop. An event then reports it and asks one question.

| What counts | How |
| --- | --- |
| The year | 1936 is poor and 1937 fails, whatever anybody does. 1938 is poor before anything else is added. From 1939 the middle is fair |
| Chance | From 1938, a quarter of years are better and a quarter worse. Rust takes a full step in about one year of seven, until *The Seed Laboratory* |
| Care of the land | 0 to 3, from Grass on the Blow Dirt, Dugouts and Strips, and The Seed Laboratory. Half a step each |
| Seed | The decision *Lend the Seed*, from October 1937. Half a step, once |
| Markets | With fewer than two buyers a big crop loses a step. The Pool or the Exchange, the Bay line, the cities, North Dakota |

A country that kept its land well meets 1937 with a better answer to give, and does well from 1939.

**Co-operative Membership** runs from 0 to 100 and starts at 20 (section 10). It grows by a quarter of a point a month, three times as fast after a good crop,
and by 8 for each act that brings people in. Foreclosures, police charges and orders from above take 10 each. Rewards come at 35, 55 and 75, and
the last is the best spirit in the tree. It pays off about 1940.

The five steps, the numbers and the odds are design figures. The record gives the poor year of 1936, the yield of about two and a half bushels
in 1937, and the rain of 1939. Rust is general knowledge and not in the dossier.

Scripts: `dsa_skw_harvest`, `_clear_the_harvest`, `_members_up`, `_members_down`, `_settle_members`, `_care_up`, `_market_up`.

## 2. Starting spirits

The two shared ones, **The Dust** (removed by *Grass on the Blow Dirt* or the first harvest) and **Jimmy's Machine**: Gardiner's
Liberal organisation, whose owner now sits in Ottawa (sections 5 and 10).

## 3. The branches

### Politics: The Seventh Bad Year (39)

| Path | Focuses | Sources |
| --- | --- | --- |
| **Hold On** (democratic, the start) | The Quiet Premier, A Letter From Jimmy, The Bank Goes Through the Books, Everybody Writes Something Off, A Penny for the Schools, *Nobody Fires Jimmy* **or** *A Party of Our Own*, The Fairer Bargain | Section 10 branch 1; [1][7][23][26][88] |
| **The Co-operative Commonwealth** (democratic) | Fourteen Points, The Member for Wadena (Williams), No More Foreclosures, The Refinery Belongs to Us, A Doctor in Every District, A Bank Like Bismarck's, Lights on the Farm, The Miners' Union, *Not Our War* **or** *A Farmer in Uniform* | Branch 2; [12][15][21][34][66] |
| **Above Party** (non-aligned) | Above Party, The Co-operative Government Again (Anderson), The Relief Commission Returns, Close the Patronage Office, *One School, One Language* **or** *Diefenbaker for the Defense*, Our Own Resources, The Emergency Ends | Branch 3; [9][25][82] |
| **The People's Front** (communist) | Unseated, Committees of the Dried-Out, Remember Estevan, A Hand to the CCF, The People's Front (McManus), The Pool Is Nationalized, A Friend Far Away | Branch 4; [21][48][49][50] |
| **The Western Committee** (fascist) | An Office on a Regina Street, A List of Those Absent, One Province, One Voice, The Corporate Farm, Who Is a Canadian?, The Halls Are Empty | Branch 4; [51][52]. The committee, its rule and its end are invented |

Williams leads the CCF, not Douglas, who arrives by event in 1942 and only if the CCF governs. The last path has no named leader, wrecks
Membership at every step and ends with its own collapse. *One School, One Language* costs stability and 20 Membership for 50 political power;
*Diefenbaker for the Defense* is better in every way that lasts.

### The land (5), wheat (6), the north (2)

Grass, dugouts and rust-proof seed, then *The Wagons Go North* **or** *Stay on the Section* [29][30][86]. *Sell Through the Pool* **or** *Sell on the
Exchange* [31][33], the Bay line, the hungry cities, and Claybank's fire brick [71]. *The Medicine Chest* [47] and *The Road to Goldfields* [69], which
is asked for and may be refused. The treaty and Métis demands, and the closing of the boarding schools, belong to Treaty and Title (data/world/treaty_and_title.toml).

### Militia (4), neighbors (2)

The South Saskatchewans [59], guns in the empty car plant [65], twenty airfields [64] and Mackenzie's engineers [85]. North Dakota, and *A Commonwealth
of Three*, which opens the Prairie Conference.

## 4. What a player gives up

1. One of five governments, and a second choice inside three of them.
2. The machine's votes or the members' trust.
3. People moved north, or kept where they are.
4. The Pool (slow, Membership) or the Exchange (a factory and cash now).
5. Every quick source of political power costs Membership.

## 5. Events

| When | Event | Source |
| --- | --- | --- |
| Jan 1936 | The Trials. Millar and Schaack are named | [16] to [19] |
| 7 Apr 1936 | Two Aldermen | [48][97] |
| 9 Sep 1936 | The Delegation From the South-West | [50] |
| 28 Oct 1936 | Ten Withdrawals: Diefenbaker | [82] |
| Spring 1937 | The Man in Ottawa | Invented (section 10, event 4) |
| Oct 1937 | Cheese and Codfish | [24] |
| 8 Jun 1938 | The Eighth of June | [5] |
| 21 Oct 1938 | The Committee on Secession | [93] |
| May 1939 | Rain | Section 6; the scene is invented |
| Jun 1940 | Veterans at the Door | [77]; the scene is invented |
| 1942 | The Preacher From Weyburn | [12][14] |

Fired by focuses: the traplines, the answer from the lake, and **the quarrel with Manitoba**. If Saskatchewan sells through its Pool, Manitoba
may offer it a desk, raise its railway rate or let it go, and Saskatchewan answers.

The game never says that the real Saskatchewan defaulted, because it did not [98]. The shared default focus is play.

## 6. The AI

Patterson holds on and later splits between keeping and breaking the machine. It sells through the Pool more often than not, keeps the land, and
ends with about 10 factories by 1945. By its weights the AI takes the CCF's path in about one game in seven.

## 7. Breakaways

None. The Riel government at Batoche belongs to Métis history and was not touched; the dossier asks for Métis advice first.

## 8. Not tested, and for a reader

Untested: everything in game. Watch the yearly event (does it fire each September, and does exactly one harvest spirit remain?), the
Membership steps, and event 13 when Manitoba is another player's.

A Canadian reader should check: the Medicine Chest and Goldfields texts, which should be read by Cree and Dene readers before release; the
traplines event; the Estevan and Regina texts; whether rust and the seed work are fair to the 1930s; and the officers' ratings, which are design figures.
