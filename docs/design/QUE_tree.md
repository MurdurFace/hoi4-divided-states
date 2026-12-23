# Quebec: the House of Ninety and the focus tree

Status: **built on 23 December 2026 for 1.2, checked by the tools, not yet run in the game.** Sources: the dossier
[quebec.md](../research/ca/quebec.md), cited as [n] for its numbered sources and "section n" for its sections. Shared Canadian rules:
[canada_shared.md](canada_shared.md). Rules: [standards.md](../standards.md), [lore.md](../lore.md).

| File | Holds |
| --- | --- |
| [data/world/QUE.toml](../../data/world/QUE.toml) | The House of Ninety, and the decisions |
| [data/focus/QUE.toml](../../data/focus/QUE.toml) | 94 focuses of its own; 23 shared ones are kept, so 117 are seen |
| [data/ideas/QUE.toml](../../data/ideas/QUE.toml) | Spirits, each with its source |
| [data/characters/QUE.toml](../../data/characters/QUE.toml) | People, each with a source |
| [data/events/QUE.toml](../../data/events/QUE.toml) | 31 events, eleven of them dated |

## 1. The idea

Every other province asks how to survive alone. Quebec nearly could, and has to decide **who it is for**. It starts with a government that may
fall in weeks, an opposition about to cheat its own reformers, and half of Canada's water power in private hands.

## 2. Its own rule: a majority of six

- The government holds a number of seats out of 90, shown in the decision category **The House of Ninety**. It starts at **48**; the majority line is **46**.
- **Bold focuses cost members:** one, two or four, always in the tooltip. Opening the books costs two, the women's vote one or two, taking the power company four.
- Below 46, the government is **beaten in the House** three days later (event 10). It may resign to the other side, dissolve, or, once in the
  game, spend a night buying members back.
- **Ways out.** The election of 17 August 1936, an election of the player's own (*Dissolve the House*), a coalition after a defeat, or the focus that ends each
  democratic path. All end *A Majority of Six*, the starting spirit. The number goes on counting afterwards, but nobody loses 76 seats by accident.
- *Talk to the Waverers* wins two members at a time, on a 120 day wait. The second and third uses each cost more stability than the one before; after that the price stays. The cost in political power stays at 35, because the decision format has no rising price.
- A fascist or workers' government closes the House. The workers' council can reopen it.

**Why the arithmetic works.** A Liberal who opens the books has exactly 46, with one more loss fatal until Godbout arrives. One who does nothing meets the accountant,
the letter of 11 June and August with nothing to show.

The seats are real [7][10]. Which measure costs how many is invented.

## 3. The branches

### Politics (47 focuses)

| Path | Focuses | Leader | Sources | Invented |
| --- | --- | --- | --- | --- |
| Opening | A Majority of Six, Open the Session | Taschereau | [2][7] | |
| **Liberal** | Open the Books, Call In Godbout, The Province Votes, The Mayor of Saint-Hyacinthe, Votes for Women, Schooling for All, A Pact Between Equals | Godbout | [2][4][12][16][40][45][70] | A Liberal win in 1936; the reforms are his from 1940, moved earlier |
| **Union nationale** | The Public Accounts, The Sherbrooke Caucus, Seventy-Six Seats, then a fork: Honor Mr. Gouin's Program or Drop the Program. Rural Credit, Our Powers, Roads and Bridges, Schools, Hospitals and Parishes, An Autonomous Quebec. A second fork: The Padlock Act (and The Second Law Is Easier) or The Law We Have | Duplessis | [1][2][3][10][11][17][18][26][35][36] | Honouring the programme; The Law We Have; the second law |
| **Action libérale nationale** | Hold Them to the Pact, Mr. Gouin Walks Out, A Government of the Program, The Social Restoration, Clean Elections, Light in the Country, a fork between A Council That Advises and A Council Instead of a House, The Grandson of Mercier | Gouin | [2][10][15][23][24] | A Gouin government |
| **Fascist** | La Nation, The Students' Hall, The Bundle, One Newspaper, The Corporate State, The Closing of the Clubs, Laurentie by Decree, then The Roman Friend or The Closed Port | Paul Bouchard | [25][27] | Everything after the newspaper |
| **Communist** | The Needle and the Loom, Clarté, One Union, The Dams to the People, Peace With the Parishes or War on the Pulpit, A Ballot the Party Can Lose | A council | [26][37][69][74][75] | Everything after the newspaper |

**The usual AI path** is the real one: the Union nationale, the programme dropped, the Padlock Act, investors welcomed, Dr Hamel gone in 1937, Godbout back in
October 1939 and the women's vote in the spring of 1940.

### Laurentie (9 focuses)

It hangs from the shared focus *A Province Apart*, and opens only when Confederation has failed: Quebec has left, Ottawa is at war, another province has walked out, or
standing is below 30. That is the condition Groulx's circle set [27]. Is This the End of Confederation?, The Francœur Question [56][73], Estates General
for everyone (15 weeks) or among ourselves (5 weeks), a vote that can be lost, The State of Laurentie, the King or a republic, Those Beyond the Border. The convention governs and has no named head,
because no democratic leader of a free Quebec was found. Leaving uses the shared `dsa_ca_leave`. A no vote may be asked again after two years.

### Economy (15 focuses, and 5 shared)

The Lapointe Report [40], then one of three answers for good: **The Electricity Commission**, **Take the Company**, or **Come and Invest**. After it: Beauharnois (Montreal section), Arvida [66], the
Mauricie mills [37], Gold at Rouyn and Asbestos and Chrome [39], newsprint [37][38], three universities, Canadian Vickers [78], The Norseman [80], The Dominion Arsenal [81], The Davie Yard [82].
Hidden shared focuses: The Primary Producer, The Power Line, The Branch Plants, The Crown and the Province, and what hangs from them.

Factories: 7.0 on average and 8 at most, against a budget of 7 to 9.

### Bread, land and the city (10)

Montreal's relief and debt [51][52][55]: carry the debt or let the city tax itself. The Botanical Garden [49]. The Hospital Boards [33], a new invented case and not Dr Rabinovitch's. The Road to Abitibi [42][43]:
**ask before surveying, or survey first**. The Twenty-Fourth of June (section 7).

### The army (8, and 11 shared) and the neighbours (5, and 7 shared on Ottawa)

The Royal 22e Régiment [54], orders in French or in two languages, Vanier [62][76], the Citadel, tanks at Trois-Rivières after 15 December 1936 [59], and Volunteers Only or A Law of
Service. Coal for Newsprint (New York), A Letter From Lowell, The Labrador Offer [47][48] and Wheat Through Montreal.

## 4. What a player gives up

Five political paths; the programme or its price; the Padlock Act or the House's patience; regulate, buy or welcome the trusts; Montreal's debt or its tax; ask or
survey; the language of command; volunteers or a law of service; a wide convention or a fast one; the King or a republic. Nobody can take everything.

## 5. Quarrels with neighbours

| With | What the player does | Who answers |
| --- | --- | --- |
| Vermont | *Write to Vermont About the Dam*, on Lake Memphremagog [CAN 8.6]. If refused, open the gates or not | Vermont's player |
| Ontario | *The Broken Power Contracts* that Hepburn declared void in 1935 [72] | Ontario's player |
| Newfoundland | *The Labrador Offer*, or *Accept the Labrador Line*. No war goal: there is none in the tree | Newfoundland's player |
| New York | *Coal for Newsprint* | New York's player |

The lake is also in the shared disputes (`data/foreign.toml`), which decides ground and treaties. The decision here is about the gates alone, and changes no dispute.

## 6. Events

| Date | Event | Basis |
| --- | --- | --- |
| 15 February 1936 | La Nation goes on sale | Real [27] |
| 24 March 1936 | The House meets | Real [2]; the absent member is invented |
| 7 May 1936 | The accountant | Real [2][70][84]; no sums, since the newspapers disagree |
| 11 June 1936 | The premier's letter | Real [2] |
| 20 June 1936 | Sherbrooke | Real [2][10] |
| 17 August 1936 | The election | Real [2], 76 to 14 |
| 31 August 1936 | Mayor Houde resigns | Real [55] |
| Spring, from 1937 | The suffrage delegation, every year until the answer is yes | Real [45] |
| June 1937 | The abbé Groulx's sentence on a French state | Real [27] |
| About 230 days after the Act | The first padlock, on *Clarté* | Real [3], on 9 November 1937 |
| 25 October 1939 | Godbout beats Duplessis, 70 to 15 | Real [3][7] |

Undated: a defeat in the House, an election called by the player, Dr Hamel leaves (real, June 1937 [3][17], tied here to dropping the programme), the interns, Lowell, the vote on Laurentie, the letters to
neighbours, and the bells (invented).

## 7. How hard things are written

- **The Padlock Act** buys only slower communist growth, and costs stability, war support, research and trade. *The Law We Have* costs two members and 25 political power
  once, and gives stability. *Take Off the Locks* repeals it.
- **The fascist path** loses stability, people, research and trade. Its gains are political power, a little army organisation and 1,500 Italian rifles, and the sum is well below any other path. Antisemitic measures are shown as crimes with victims. No focus gives a factory or manpower for them.
- **Adrien Arcand is not in the mod's Quebec.** He was a federalist, and cannot lead an independent one.
- **Duplessis is not a dictator:** his government always allows elections, and he usually loses the one of October 1939.
- **Montreal is never called an English city.**
- **The north is not empty.** *Survey First* has a lasting cost, *Go Back and Ask* is the way out, and no nation is named.
- **Labrador:** the text says that the people who live there were not asked.
- **Residential schools** are in the dossier's section 9 as a subject, without enough to write from. They are not in the game text. This is a gap, not a judgement.

## 8. Montreal as a free city (not built)

A later session writes `MTL`. Quebec keeps one flag for it, `dsa_que_montreal_aggrieved`, set when the city has a reason to go:

1. a fascist or workers' government closes the House;
2. independence is written or voted without the city (*Estates General, Among Ourselves*);
3. the city is left to default (the third answer to the mayor's resignation, which also gives *Montreal in Default*).

*Settle With Montreal*, *Carry the City's Debt* and *Reopen the Convention* clear it, whatever set it. Suggested trigger: the flag held for 90 days, and either a government that is not democratic, the spirit *Montreal in Default*, or Quebec out of
Confederation. A wide convention should make the city's exit unlikely. Mayor Houde can be hired as an adviser only while the flag is not set.

## 9. The base game's Quebec

`QUE` is a base game tag. What was checked:

- **Its history file** is replaced by ours. **Its party names** (Parti Radical, Mouvement Québécois) did not exist, so the start effect sets the real ones.
- **Ottawa's focuses** on conscription in Quebec, and its sabotage events, act on Canada's own spirits. They do not touch `QUE`.
- **France and Chile** have focuses that claim land with Quebec's cores. They still work, and are unlikely.
- **To look at:** when a country called `QUE` is released, the base game sets victory points for Montreal and Quebec City *in region 468*. Those towns are now in regions 1226 and 1227. If leaving Ottawa
  counts as a release, the log may show an error. The rule *Free Quebec* in the game's own settings does the same, and should be left alone.
- **Generated officers** use the base game's list for Quebec, which is full of marshals of France.

## 10. For a French speaker to check

**Terms.** Action libérale nationale; Union nationale; Parti national; La Nation; Clarté; Laurentie; Saint-Jean-Baptiste; abbé; *erreur*; *Oui ou Non* (an event title); Royal 22e Régiment; Fusiliers Mont-Royal; Le Régiment de
Joliette and Montréal-Saint-Jacques (sources only); Hydro-Québec (sources only, founded 1944); Honoré Mercier; Three Rivers Regiment (its English name, kept).

**People.** Louis-Alexandre Taschereau; Antoine Taschereau; Adélard Godbout; Paul Gouin; Maurice Duplessis; Paul Bouchard; Télesphore-Damien (T.-D.) Bouchard; Philippe Hamel; J.-Ernest Grégoire; Athanase David; Thérèse Casgrain;
Idola Saint-Jean; Camillien Houde; Joseph-Napoléon Francœur; Lionel Groulx; Marie-Victorin; Évariste Dubé; Thomas-Louis Tremblay; Joseph-Pierre-Urgël Archambault; Pierre-Édouard Leclerc; Georges-P. Vanier. In English names: Peter Bercovitch, Fred Rose, Sir Herbert Holt, Ronald Okeden Alexander, Charles Basil Price.

The collective leaders are shown as "The Estates General" and "The Workers' Council".

**Places.** Trois-Rivières; Gaspé; Rivière-du-Loup; Témiscamingue; Abitibi; Beauce; Beauharnois; Saint-Hyacinthe; Lauzon; Cartierville; Mauricie; Saguenay; Rouyn; Hull; Magog; Lake Memphremagog; Sherbrooke; Arvida. In English text, "Montreal" and "Quebec" have
no accent, except in the name of the Université de Montréal.

**Choices of wording.** "French Canadian" is used and "Québécois" is not, since in 1936 it meant a person from Quebec City (unverified, section 7). "Laurentian" is the adjective for Laurentie. "Estates General" stands for *états généraux*.

## 11. Open points

- Not run in the game. Look first at: the seat count in the tooltips, the defeat in the House, each change of leader, and the vote.
- Taschereau, Godbout, Gouin and Duplessis have portraits. Everyone else shows the game's generic one.
- Ontario has a letter of its own about the broken contracts (`dsa_ont.20`, on its branch). At the merge, event `dsa_que.53`'s acceptance should also call Ontario's `dsa_ont_settle_power`.
- The commander at Quebec City in 1936 is unknown (section 12).
