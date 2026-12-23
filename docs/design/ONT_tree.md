# The Ontario focus tree

Status: **first version built on 23 December 2026, untested in game.** The tree is in [data/focus/ONT.toml](../../data/focus/ONT.toml),
its rule in [data/world/ONT.toml](../../data/world/ONT.toml), and its spirits, people and events in `data/ideas`, `data/characters` and `data/events`
under the same name. Source: the dossier [ontario.md](../research/ca/ontario.md), cited as [n] for its numbered sources and "section n" for its sections. Rules:
[standards.md](../standards.md), [canada_shared.md](canada_shared.md).

Ontario is tier 1. The other provinces ask what Ottawa will give them. Ontario decides what it will give Ottawa.

## 1. What it keeps

| Shared branch | For Ontario |
| --- | --- |
| Politics | **Replaced** by four paths of its own |
| Economy | **Kept**, less The Primary Producer and A Marketing Board, The Branch Plants, A Provincial Arsenal and Tools of Our Own, and The Second Shift |
| Militia | **Kept**. Camp Borden stands beside it and opens after The Military District |
| The Ottawa question | **Kept** whole |

Size: 81 focuses of its own and 26 shared, 107 seen. That is a little over the 50 to 75 of its own asked for, and inside the 80 to 120 overall.

## 2. Its own rule: Carrying Confederation

At the end of each quarter (from 1 April 1936) event `dsa_ont.1` brings the cheque. The category **Carrying Confederation** shows the gold and the count.

| Answer | Ottawa | Ontario | The other provinces |
| --- | --- | --- | --- |
| **Remit** | The vault gains $2 million a month, as before; +1% stability | Consumer goods +3%, stability +3%; standing +10 if below 60 | +10 opinion |
| **Bargain** | Loses $3 million at once, and answers a letter: grant one thing for 25 political power, or thank them | Asks for power sales, the mining tax or relief. Ottawa's player decides | -10 opinion from the second quarter in a row |
| **Withhold** | The top-up stops and the vault loses $3 million a month; -2% stability | A building boom; standing -10. From the fifth quarter in a row the home market is lost: factory output -10% | One province each quarter loses 10 standing and thinks less of us |

- Withholding sets `dsa_ont_withholds`. The monthly effect on CAN in `data/world/canada.toml` now reads it. That is the only change to a shared file.
- A **standing instruction** repeats the last answer without asking, so that the event need not appear forty times. The AI never uses it.
- **Leaving** Confederation ends the cheque within a month, removes its spirits and adds *Outside the Tariff*, which *New Customers* or a return removes. It also
  asks whose streets Ottawa's are (events 38 and 39). Coming back reopens the question with a cheque.
- The cost of withholding is the dossier's inference (section 10): Ontario's factories sold to the whole country behind its tariff.
- The mechanic and its numbers are invented. Its ground is real: $45.1 million of $82.7 million in federal income tax, fiscal 1936 [15].

A second category, **The Power Question**, buys a winter's current from Quebec or sells the night load to New York. Each is an offer the other player answers.

## 3. The branches

*Invented* means that the act is ours, though its people and setting are in the dossier. Everything marked with a source is a fact the focus rests on, not proof that it happened this way.

### Politics (31)

The root is *The Premier Is in Florida* [1]: he had told the press in November 1935 that he meant to retire, and came back in late January.

| Path | Focuses | Ground |
| --- | --- | --- |
| **Liberal or Conservative** (democratic). The AI's usual path | The House Sits at Queen's Park; Equal Schools; Strike Regulation 17 From the Books; **The Liberals Hold Together or The Colonel's Turn**; Go to the People; Loyal She Remains | 70 of 90 seats [1]; the school tax bill of 9 April 1936 [1]; Regulation 17, unenforced from 1927 [27]; Hepburn and King [1]; Drew [1][3]; the election of 6 October 1937 [1]; the motto [4]. Repeal in the 1930s, Drew in 1937 and the offer to every province are *invented* |
| **Ontario First** (non-aligned) | Ontario First; Hepburn's Hussars; The Offer to the Conservatives; A Government Without Parties; The Two Premiers; **The Leadership League or Name a Day**; The Dominion of Ontario | The special constables of April 1937 [1]; the secret coalition offer of 1937 [1][36]; the charge of a plot with Quebec in 1938 [1]; McCullagh's League of 1939 [36]. The offer being accepted, McCullagh as leader and independence are *invented* |
| **Croll's Road** (left) | Croll's Road; Recognize the Union; **The Farmers Stay In or A United Front**; Thirty-Four Seats or Workers' and Farmers' Ontario; Hydro Takes the Mines; Across the River; A People's Hydro for Canada | Croll and Roebuck [1]; Oshawa [20][21]; the farmers' quarrel of 1934 [2]; the CCF's 34 seats of 1943 [1]; Salsberg [39]. The dates, the mines and the last two are *invented* |
| **The committee** (fascist) | The Shirts Come Out; Constables Without a Magistrate; The Corporate State Committee; Parties Are Abolished; Married Women Are Sent Home; The Committee Goes Home | Thirty members in Toronto and a schoolboy leader [38]; the party's real programme [38]. The seizure and all after it are *invented* |

The fascist path needs fascism above 10 per cent or stability below 45 per cent. Every step loses output, people or stability, and nothing in it gives a factory. The last focus ends it
and may be taken without *Married Women Are Sent Home*. Event 45 returns to Christie Pits; the riot of 16 August 1933 is real [35], the second meeting *invented*.

**The first ten.** The premier, the ledger, Hydro, the towns, the north, the provincial tax, the answer on the cheque, the answer on the contracts, the answer on the town debts and the shared books can all be done by mid-1937. Between them they answer who governs, who pays and who keeps the lights on.

### Carrying Confederation (10)

Half of Everything [8][10]; A Provincial Income Tax, April 1936 [1]; then one of three, for good:

| Choice | Gains | Gives up |
| --- | --- | --- |
| **Pay the Nation's Bills** | *The Paymaster's Chair* whenever we remit; a military factory | The right to withhold, ever |
| **The Price of Half** | Ottawa gives way more often, and each concession is worth more | The better spirit, and the factory |
| **Keep the Income Tax** | Withholds at once; a civilian factory | Goodwill, and the home market if it goes on |

Orders From Ottawa and Cranes on Bay Street are *invented*. A Seat for Slaght is real [1]. The Commission on Who Pays is the royal commission of 1937, which Hepburn attacked in 1938 [1]. A Ledger Anyone Can Read is *invented*.

### Hydro (9)

Hydro at Cost and The Plant at Queenston [12]. **Settle the Quebec Contracts or Void and Unenforceable** [1][17]. Lines to the Concession Roads (*invented*, from power at cost [12]). Water From the North.
**The Seaway After All or Power, but No Canal**, since Hepburn wanted the sales and distrusted the canal (section 8). Radios and Ranges, 78 per cent of Canada's electrical goods [10].

*Water From the North* carries its real cost. The Long Lac and Ogoki works of 1941 to 1943 flooded homes, graves and land [26]. In the game nothing is dug until the people of the lake have been asked, which is what did not happen. The text does not name them,
by the rule that no community is named until the dossier's table is checked.

### New Ontario (8)

The government's own name [31]. Gold [8][11][32], nickel at 81 per cent of the world's supply [9]. **What the North Pays, the North Keeps or The Evening Train**, from the Fort Frances editor's 3 per cent [31]. The Railway to James Bay [4].
The Bush Camps names Rosvall and Voutilainen, and says what the inquest said and that many did not believe it [37]; it does not say who killed them. Smelt It Here is *invented*.

### The Towns and the Motors (9)

Towns in Receivership, East York at 45.8 per cent on relief [19]. **The Refunding Plan or Cancel the Town Debts** [18]. **Home Rule for the Border Cities or An Accountant in Every Town Hall** [19][29][49]. The Branch Plants of Detroit, The Open Hearths at Hamilton and
Plows for the Prairies [10]. Arsenal on the Lakes, from the dossier's design (section 10).

### Toronto the Good (6), The Far Shore (5), Camp Borden (3)

- Close Chorley Park [1]; **City Jobs on Merit or Leave the Lodge Its Jobs** [34]; No Swastikas at the Beaches [35] (the law is *invented*); Boiled Milk, compulsory in 1938 [1]; The White Trillium, 1937 [1].
- The bridge and the tunnel; coal from Ohio and Pennsylvania, an inference of the dossier (section 8); the Kenora line, two elections in September 1883 and London's ruling of 1884 [31]; New Customers (*invented*).
- Camp Borden and Worthington [43]; the tank battalions of 15 December 1936 [41].

**Could a player take everything worth having? No.** Beside the four paths and the two choices kept from the shared branches there are seven forks: the cheque (three ways), the contracts, the seaway, the mining tax, the town debts, the town halls and
the city's jobs. Five of them leave a lasting spirit with a cost on at least one side. About 53 of 107 focuses fit before 1945.

## 4. Spirits

It starts with four, the limit: the two shared ones, *Carrying Confederation* (what remitting costs and buys) and *The Contracts Torn Up* (cheap power, frightened lenders). The dossier also proposed *Towns in Receivership* and *The Premier Is in Florida*. They are a branch and the root focus instead.
Every negative spirit has a way out, given in its `source` line in the data. *Married Women Are Sent Home* goes beyond the size guide at -20% output, so that the path is never worth taking.

## 5. People

Hepburn leads the Liberals, and again the coalition. Harry Nixon follows him if he retires in January. Drew, Sam Lawrence, McCullagh and Salsberg are each promoted by a focus. The Corporate State Committee is *invented* and has no named member, since no fascist of standing was found (section 2).
Tim Buck is left to Ottawa. Croll and Roebuck leave the cabinet if the constables are sworn in, as they did [1]. Worthington comes home in 1938. Harry Nixon and McCullagh are each written twice, as adviser and as premier, because a role arrives with the whole character.
There are two generals at the start and three from 1938: the officers commanding at London and Kingston were not found. Hepburn, Nixon and Drew have portraits; everyone else shows the game's generic one.

## 6. Events

Dated and historical: the premier comes home (27 January 1936; the day is chosen, the dossier says late January), Five in the Morning (9 April 1936), The Impatient North (2 September 1936), The Judges on the Power Act (20 November 1936), Oshawa (8 April 1937) and Forty-Four to Ten (18 January 1940, if Canada is at war).
The words said in them are ours. The hockey, the piano and the men from the lodges in the gallery are dressing.

**Quarrels a player can act on.** With Quebec: the contracts (offer, counter-price, or go without), a winter's current, or a pact against Ottawa. With Manitoba: Kenora and the grain rate. With New York: the seaway, which settles the shared `st_lawrence` dispute. With Michigan: one union on both sides of the river.
The dossier's day-one election in Toronto (1 January 1936) has no event. It is kept for the free city.

## 7. Room for the breakaways

Not built. A later session makes them countries. Focus ids below can be read with `ONT = { has_completed_focus = ... }`; the flag is set on ONT.

| Who | Regions | What sets it off | What holds it back |
| --- | --- | --- | --- |
| **Northern Ontario** | 682 and 866. Sudbury for a capital, resented by the Lakehead | `dsa_ont_the_evening_train`, or the flag `dsa_ont_north_refused` (The Impatient North, "There will be no vote"). Stronger if Ontario has left Canada (`dsa_ca_walked_out`): it wants to be a province, and there is nobody to ask | `dsa_ont_what_the_north_pays`, `dsa_ont_the_bush_camps`. Kenora may go to Manitoba instead, unless the line was closed (events 26 and 27) |
| **Windsor** | 1224 | `dsa_ont_an_accountant_in_every_town_hall`, which takes its treasury; worse if *Half the Factories, None of the Customers* or *Outside the Tariff* idles its plants | `dsa_ont_home_rule_for_windsor`, and the crossings kept open. The branch plant factory stands in 1224, so losing the city costs it |
| **Toronto** | 276 | A left government that has taken `dsa_ont_hydro_takes_the_mines` and `dsa_ont_cancel_the_town_debts`. Lowest priority: no such movement existed | Its power comes from 1222, which Ontario keeps. Two of the tree's factories can stand in 276 |

Croll is retired from Ontario if the constables are sworn in, so a free Windsor should define its own Croll.

## 8. For the merge

Quebec's session has written its own offer to renew the contracts (`dsa_que.53` to Ontario). Where Ontario accepts, it should run `dsa_ont_settle_power = yes`, so that the spirit goes whichever side writes first.

## 9. Budget and what is untested

On paper (`tools/audit_trees.py ONT --until 1945`): 7.0 factories against 6 to 8, 8 at most, and one more if New York signs the seaway; 6.4 research bonuses against 6, the shared slot included; no free claims; no days without a focus. The same holds when Ontario is started under each of the other three ideologies.

Nothing has run in the game. To look at first: how often the AI remits, bargains and withholds (the log has a line for each quarter: `ont remits`, `ont bargains`, `ont withholds`), whether Ottawa's gold survives an Ontario that withholds, and whether one province a quarter is too fast a way to empty Confederation.

## 10. For a Canadian reader

- Whether Hepburn sounds like himself, and whether the jokes at his expense are fair. He was neither a fascist nor a separatist, and the tree should not suggest it.
- The school question and Regulation 17, by a Franco-Ontarian reader. The Orange Order, by someone who knows both what it did for its members and what it did to everyone else.
- *Water From the North*, by First Nations readers of the Lake Nipigon and Long Lake country.
- *The Bush Camps*, by a Finnish Canadian reader. *No Swastikas at the Beaches* and *Christie Pits, Again*, by a Jewish reader from Toronto.
- Kenora, Windsor and the north, by people from there: the text says that Toronto does not listen to them, and should not do the same.
