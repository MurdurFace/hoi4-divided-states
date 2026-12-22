# Canada: playable provinces, breakaways and free cities

Status: **agreed on 22 December 2026 for 1.2; nothing here is built.** Section 7 has the choices, all settled. Facts cited as
[CAN] are from [docs/research/foreign/CAN.md](../research/foreign/CAN.md), by section. Anything marked (unverified) is
general knowledge and needs a source first.

## 1. The idea

A player should be able to pick a province of Canada in the lobby, as they pick a state. This reverses the decision made
earlier the same day to leave Canada as one country. The lore already allows it: the western provinces default, Ottawa
cannot bail them out, and Confederation is suspended province by province ([lore.md](../lore.md)).

Canada should not feel like more American states. Its own question is different: **not who inherits a fallen union, but
whether one that is only suspended is worth going back to.** Ottawa still stands, the Crown is still shared, and Britain
is still owed loyalty.

## 2. The provinces

Leaders are the premiers of 1 January 1936.

| Province | Leader | What makes it worth playing | Evidence |
| --- | --- | --- | --- |
| **Ontario** | Mitchell Hepburn | Most of the factories; quarrels with Ottawa, Quebec's power companies and the unions | [CAN] 5 |
| **Quebec** | Louis-Alexandre Taschereau | A Liberal machine about to fall to Maurice Duplessis; autonomy, the Church and the padlock law | [CAN] 5, 7 |
| **Alberta** | William Aberhart | A radio preacher elected in 1935 to abolish poverty with new money, about to default | [CAN] 5, 6 |
| **British Columbia** | Duff Pattullo | A "Little New Deal", the Pacific coast, and an eye on the Yukon and Alaska | [CAN] 5, 8.16 |
| **Saskatchewan** | William Patterson (unverified) | The worst of the dust and debt; the 1935 Regina riot; a rising farmers' left | [CAN] 5 |
| **Manitoba** | John Bracken (unverified) | Winnipeg, the grain trade and the memory of the 1919 general strike | [CAN] 5 |
| **Nova Scotia** | Angus L. Macdonald (unverified) | Halifax, the navy's Atlantic base, and the Maritime Rights grievance | [CAN] 5 |
| **New Brunswick** | Allison Dysart (unverified) | Between Maine, Quebec and the sea; a large Acadian minority | [CAN] 5, 8.7 |
| **Prince Edward Island** | Walter Lea, who dies that month (unverified) | The smallest country on the map; a challenge run | One province on the map, inside Nova Scotia's state |
| **Newfoundland** | The Commission of Government | Not Canadian at all: a bankrupt dominion ruled from London, which can win self-government back | [CAN] 5 |

**Ottawa** plays Washington's part, but stronger: it keeps the capital, the territories, the RCMP and the small navy.

## 3. Breakaways

These arrive in play through the secession system the American movements already use.

| Breakaway | From | Basis |
| --- | --- | --- |
| **Acadia** | New Brunswick, Nova Scotia | Real people and grievance; a state of their own is invented |
| **Red River** | Manitoba | The Metis government at Red River in 1869, and a second in Saskatchewan in 1885, are real (unverified); a 1936 revival is invented and needs Metis sources |
| **Northern Ontario** | Ontario | A mining north ruled from Toronto; separatist talk existed (unverified) |
| **Cape Breton** | Nova Scotia | A separate colony until 1820, and a coalfield of bitter strikes (unverified) |
| **Vancouver Island** | British Columbia | A separate colony until 1866 (unverified) |
| **Cascadia** | British Columbia with Washington and Oregon | Invented; crosses the old border |

First Nations and Inuit content follows the rule used for the Navajo Nation: real people, real grievances, sources from
the communities, and nothing invented until that research is done.

## 4. Free cities

All invented, each resting on something real. A city becomes a country by event, or by a player's choice.

| City | Why it might go alone |
| --- | --- |
| **Montreal** | Canada's largest city and its banking centre, with a large English-speaking minority in a Quebec turning nationalist |
| **Toronto** | Ontario's money, if Ontario turns on it |
| **Vancouver** | The Pacific port, where 4,000 relief camp strikers gathered in 1935 [CAN] 5 |
| **Winnipeg** | The city of the 1919 general strike: a workers' commune |
| **Windsor** | Detroit's twin across the river; could join it |
| **Halifax** | The harbour Britain cannot afford to lose |

Each has its own province on the map, or needs one checked. Toronto and Ottawa now share one state, and so do Montreal and
Quebec City, so both states must be split.

## 5. What changes underneath

- **How independent they start.** The provinces are on the map from the first day as subjects of Ottawa with
  wide freedom, each able to walk out, be let go, or bargain for a new Confederation. The lore's suspension is then
  something players do. Canada is itself a British dominion, so this makes subjects of a subject. The game has an option
  for that (`keep_subjects`), but it has to be tried first. If it fails, the provinces start independent in a league led by
  Ottawa.
- **War.** A subject cannot freely declare war, and Canada is in the Allies. A province that leaves must leave both, or
  every quarrel over Alberta brings in Britain.
- **Disputes.** Nine disputes with the American states pass to the province that holds the ground: the seaway to Ontario,
  Trail to British Columbia, Memphremagog to Quebec. `data/foreign.toml` has to follow the owner.
- **Balance.** The base game gives all of Canada 13 civilian and 5 military factories. A province alone would have
  one or two. They need the same treatment the American states had.
- **The base game's Canadian focus tree** (95 focuses) assumes a whole Canada. Ottawa keeps it; the provinces get the
  shared tree, then their own.
- **More countries.** Ten more at the start, on top of 56. Speed needs measuring before and after.

## 6. Order of work

1. **Try the start** on the map: ten provinces, one test run.
2. **Research** a dossier for each province, to the standard of the American ones, with a section for each breakaway and
   city inside it. The present dossier was written for border disputes. Each opens with a page in plain language: what
   the place was in 1936, what people there argued about, and what an outsider gets wrong. The user wants to learn
   Canada from this work, so that page is written to be read on its own.
3. **1.2: the provinces.** All ten playable, each with its own focus tree, spirits, leaders, events and disputes.
4. **1.2 updates: the breakaways and the free cities,** each with its own tree, added a few at a time. A breakaway's or
   a city's tree can be smaller than a province's, since it starts later in the game.

That is 22 trees, close to the number the American states have, so it is the largest release since 1.0. Trees are written
in groups that share a history: the Prairies, the Atlantic, Quebec with Montreal, Ontario with its cities, the Pacific.

**Canadian readers.** Nobody on the project knows Canada from the inside. Friends who do should read each province's text
before release, above all Quebec's, with a French speaker for its names. What they say is a check on tone, not a source.

## 7. Choices

Settled on 22 December 2026.

| | Question | Options | Chosen |
| --- | --- | --- | --- |
| K1 | How does Canada start? | (a) whole, and breaks up by event; (b) provinces as subjects of Ottawa; (c) provinces fully independent | **(b)**: with (a) nobody can choose a province in the lobby, and (c) skips the best part of the story |
| K2 | When? | (a) after the Pacific release, as 1.2; (b) after the long game | **(a)** |
| K3 | Who gets a focus tree? | (a) four provinces first; (b) every province, breakaway and free city | **(b)**, the user's choice |
