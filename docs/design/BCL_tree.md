# The British Columbia focus tree

Status: **first version built, untested in game.** The tree is in [data/focus/BCL.toml](../../data/focus/BCL.toml), the customers
and the quarrel with Alberta in [data/world/BCL.toml](../../data/world/BCL.toml), with spirits, people and events in the files of the
same name under [ideas](../../data/ideas/BCL.toml), [characters](../../data/characters/BCL.toml) and
[events](../../data/events/BCL.toml). Source: the dossier [british_columbia.md](../research/ca/british_columbia.md), cited here by its
own numbers as [n]. Shared rules: [canada_shared.md](canada_shared.md), [standards.md](../standards.md), [lore.md](../lore.md).

British Columbia is tier 3. Other provinces look at Ottawa. This one looks at the sea.

## 1. The rule: four customers

Four buyers want the coast, and each sale to one makes others nervous. The player sees four numbers from 0 to 100 in the decision
category *Customers for the Coast*.

| Customer | Starts at | Selling to it (+10) costs 5 each with | At 60 it signs | At 20 it turns |
| --- | ---: | --- | --- | --- |
| Tokyo | 35 | London; California, unless California sells Japan oil itself | The Yokohama Contract | The Surtax Again |
| London (and Ottawa) | 55 | Tokyo, Olympia | Imperial Preference | London Shops Elsewhere |
| California (`@PACIFIC`) | 35 | London, Olympia | The San Pedro Run | Gray Ships off Cape Flattery |
| Olympia (Washington state) | 35 | Tokyo, California | The Open Strait | Nobody Loads for Vancouver |

- A contract is lost below 50, and bad blood ends at 30. So a player holds two contracts comfortably, three with work, and never
  four for long.
- Every number drifts by 1 a month towards a resting place of 40. The last focus of the customers' branch moves the resting places,
  and is therefore the choice the whole branch leads to.
- A sale is an offer. The buyer gets an event and may refuse it (events 30 to 33). Nothing is sold for a player without consent.
- When a customer turns, it says so (events 9 to 12), at most once in two years. The player may appease it or stand.
- An envoy to the most nervous customer costs political power and offends nobody, once a year. It is the slow way out.
- London's displeasure also costs standing with Ottawa, 1 a month.

**Fit with 1.1.** California is always reached through `@PACIFIC`, so a successor in California inherits the seat. The rule reads
California's oil agreement with Japan and writes nothing into the 1.1 Pacific system.

## 2. The branches

74 focuses are the province's own and 106 are seen, counting the shared economy, militia and Ottawa branches. The shared politics
branch is replaced. Budget: about 8 factories in the audit (7 shared, 1 at Trail), 9 with the yard on Burrard Inlet and 10 if
the communist path also occupies the mills, against 8 to 10 for the tier.

| Branch | Own focuses | What it asks | Sources |
| --- | ---: | --- | --- |
| The docks and the camps | 6 | Who runs the hiring hall: the union or the Shipping Federation? | [18] [34] [57] [58], CAN 5 |
| Pattullo and the Liberals (the AI's usual path) | 8 | Force the health act through or shelve it? Coalition or not? | [1] [2] [3] [9] [11] |
| The CCF | 8 | Connell's sermon or the Winches' platform? | [4] [5] [7] [8] [22] [29] |
| Government without parties | 6 | How long is an emergency? *Back to Politics* is always open | [10] [11] [22] |
| The workers' republic | 6 | Obey Moscow in August 1939, or not? | [18] [28] [59] |
| The council | 5 | Nothing. It is short and only loses things | [82] |
| Four customers | 13 | Whose friend is the coast? Four exclusive answers | [36] [38] [49] [52] [89], CAN 8 |
| The north | 7 | A road to Alaska or a port at Prince Rupert? | [1] [48] [62] [67] |
| Metal and wood | 6 | Does Trail stay with the railway's company? | [27] [36] [38] [41] |
| The coast | 5 | One harbour has guns | [31] [52] [87], CAN 4 |
| Who counts | 4 | Will you pay for doing right? | [25] [32] [35] [64] [69] [72] |

**The starting crisis** is the lost dock strike and the camps. *After Ballantyne Pier* and either hiring focus remove The Terminal City
by the summer of 1936; *Close the Camps* follows.

**What a player must give up.** Two choices are forced in the crisis year (the hall, the political path). Later: health, coalition,
the road or the port, Trail, and one flag on the coast. No game sees more than about two thirds of the tree.

**Government paths change hands honestly.** The CCF needs an election (event 18). The non-party cabinet needs support first and can always
be ended. The communist path needs 30 per cent support. The council needs stability below 30 per cent.

**The council** is led by a committee with no named member and no portrait. It gives no factory, no army and no bonus. *Scapegoats*
costs stability, people, trade and two friends, and the AI never takes it. The council breaks up through its own focus or, below
25 per cent stability, through event 40.

## 3. Events

| No. | Date | Event | Basis |
| ---: | --- | --- | --- |
| 1 | 4 January 1936 | The Surtax Comes Off | Real: ended 1 January 1936 [49]. The four telegrams are invented |
| 2 | February 1936 | A Question of Voters | MacInnis's motion [35] and the 1936 delegation [73] are real. The call at Victoria is invented |
| 3 | 11 June 1936 | The Island Would Like a Word | Real association and date [46] [90] [91]. The request for the hall is invented |
| 4 | August 1936 | The Reverend Leader | Real expulsion [7]. The dossier says three others left with him |
| 5 | January 1937 | A Kingdom for the Duke | Real rumour [46]. Does not fire if Edward VIII kept the throne |
| 6 | 2 June 1937, the day after the vote | The First of June | Real result: 31, 8, 7 [5] |
| 7 | 20 May 1938 | The Post Office | Real occupation [63] |
| 8 | When Japan is at war with China | Scrap for Yokohama | Real pickets of 1938 to 1939 [50] |
| 13 to 15 | After *The Yukon Terms* | The Yukon and the school at Dawson | Real talks. The school's role rests on **one newspaper column** [62] |
| 16, 17 | After *The Road to Alaska* | Alaska is asked | Real commissions and cost [48] [67] |
| 18, 19 | From the tree | The CCF's election; the line changes | The election is invented. The Pact is real |
| 20, 21 | From the tree | Washington state is asked about the sockeye and the smoke | Uses the disputes already in the mod |
| 34 to 38 | From decisions | The quarrel with Alberta | See below |

**The quarrel with a neighbour** is the Mountain Rate. British Columbia asks Alberta to share the cost of the mountain railway. If Alberta
refuses, the province may charge a fee on prairie grain. Alberta may tax coal in return. Either side can end it at the Great Divide, and
the agreement leaves both better off than the fee did. Freight rates were a real grievance against the *railways*, which made McGeer famous (dossier section 13); aiming it at
Alberta is **invented**.

## 4. What is invented

- The customers as a mechanism, their numbers, and all four endings of the branch.
- The governments of Bruhn, Evans and the council, and a CCF victory. The offices of the real people are not: each is shown with work they
  did or a post that the scenario gives them, and *characters/BCL.toml* says which.
- Seats abolished, the company province, the Federation's Peace, the occupied mills and the price.
- The purchase of the Trail smelter, the cold stores, the yard's naval order and the agreement with Alaska.
- Alberta's part in the freight quarrel.
- Small comic details: the biscuit tin, the stove, the ducks of Stanley Park.

**Left out on purpose.** The wartime removal of Japanese Canadians is not in the mod, in any form. McGeer, Odlum, Foster and Edgett do not lead the
council. "The Pacific Province", the 1933 attribution of "Work and Wages" and the size of the May Day crowd are unverified in the dossier, so
they are not in the text. There is no New Deal, "little" or otherwise.

**Exclusion is written as the wrong it was.** Leaving the law alone costs stability. *The Vote for All* costs more at first, less if the player spoke up
in 1936 or if the CCF governs, and then pays for ever in people who may serve, work and vote.

## 5. Later countries

None is built. Each would need its own tag, and this is what should set it off.

- **Vancouver Island.** Event 3 answered with a refusal (flag `dsa_bcl_island_refused`), and then a CCF government on the mainland or stopped
  interest payments. By vote or by a deal in London, never by war. Leaders: McKelvie or Twigg.
- **Vancouver, a free port.** The communist path or the council in Victoria, or two customers' bad blood at once, so that the port is shut. Under
  Mayor McGeer.
- **Columbia.** *One Shore* (flag `dsa_bcl_flag_shore`), the sockeye and smelter treaties both signed, and a consenting Washington or Oregon. By
  treaty and by vote on both sides. The word "Cascadia" is of a later time.

## 6. For a Canadian reader to check

1. The tone about Pattullo, Connell and the Winches. The jokes are the mod's own.
2. *Who Counts*, *The Vote for All* and event 2: is the province's law stated correctly and fairly?
3. *Hear the Claim* and The Unsurrendered Land: the few treaties on Vancouver Island and Treaty 8 are covered only by "in nearly all of".
4. *The Kootenay Villages*: the Doukhobor debt was called in 1938, and the focus can come earlier.
5. The school at Dawson, for its thin source.
6. *The Trek Turns Round* and *Close the Camps*: numbers and the wording about Regina.
7. *Scheme No. 1*: Sutherland Brown is treated lightly.

## 7. Untested

Nothing here has been run in the game. The checks are on paper: script, layout and a simulated AI. Watch in an observer run whether the
four numbers spread out or all sit near 40, how often Washington accepts events 20 and 21, and whether Ottawa parts with the Yukon.
