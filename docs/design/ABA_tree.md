# The Alberta focus tree

Status: **first version built, untested in game.** Files: [focuses](../../data/focus/ABA.toml), [spirits](../../data/ideas/ABA.toml),
[people](../../data/characters/ABA.toml), [events](../../data/events/ABA.toml) and [the rule](../../data/world/ABA.toml). Source: the
Alberta dossier, [docs/research/ca/alberta.md](../research/ca/alberta.md), cited as "section n" or [n] for its numbered sources.
Rules: [standards.md](../standards.md), [canada_shared.md](canada_shared.md). The Prairie Union is described in
[MNB_tree.md](MNB_tree.md).

Alberta is tier 3. It keeps three shared Canadian branches (the provincial books, the military district, the Ottawa question: 32
focuses) and adds 65 of its own, 97 in all. A game reaches about half.

## 1. The rule: Faith against Credit

The premier promised every adult $25 a month within eighteen months, in a province with no right to print money (section 6). Two
numbers from 0 to 100 are always shown in the decision category *Faith and Credit*.

| | Faith (starts at 70) | Credit (starts at 40) |
| --- | --- | --- |
| Measures | Belief in the dividend | Whether anybody takes Alberta's paper |
| Rises | Broadcasts, certificates, a veto by Ottawa | Coupons paid, sound budgets, treasury branches |
| Falls | 2 a month while nothing is paid | Certificates, bills, the default, the dividend |
| High | from 60: They Believe It | from 60: Paper Worth Having |
| Low | below 30: Nobody Believes It | below 25: No Scrip Taken Here |
| At its end | below 10: the backbenchers revolt (event 17) | below 10: the shops refuse the scrip (event 16) |

Most acts that raise one lower the other. Only oil raises both, by half a point a month. The starting values, the steps of 10 and
the monthly drifts are design figures.

- **The dividend.** *A Cheque on the First* opens it. At $5 it holds, if Credit has reached 55 first. At $25 it takes 7 Credit a month
  until the shops shut. The arithmetic is meant to bite (section 9, "what must not be implied", 6).
- **Bills.** *License the Bankers*, *Accurate News* and the decision *A Holiday From Debt* do not take effect at once. While
  Alberta is Ottawa's subject, the Act goes to Canada, which lets it stand, disallows it or offers a trade. Each veto can raise Faith by
  20 and lowers Alberta's standing. Outside Confederation a bill becomes law directly.
- **The end of the promise.** Paying is one way out. Confessing (Manning, event 5), or losing office, sets
  `dsa_aba_promise_over`: Faith then drifts to 50 and no longer matters much.

The scripts are `dsa_aba_faith_up`, `_faith_down`, `_credit_up`, `_credit_down`, `_settle_numbers`, `_settle_the_promise`,
`_end_the_dividend`, `_send_bill`, `_bill_becomes_law` and `_drop_the_bill`.

## 2. Starting spirits

The two shared ones, plus **The Unpaid Dividend** (removed by paying, confessing or leaving office) and **The Eugenics Board**
(section 9). The board is a penalty only. *Repeal the Sterilization Act* is open to every government but the commission, costs
political power, and gives nothing but the end of the penalty and a little democratic support. No focus keeps or widens the Act.

## 3. The branches

"Invented" marks what has no source; everything else is in the section given.

### Politics: Eighteen Months (33)

| Path | Focuses | Sources |
| --- | --- | --- |
| **Social Credit** (non-aligned, the start) | Register for the Dividend, Prosperity Certificates, Send for the Major, then *The Social Credit Board* (License the Bankers, Accurate News) **or** *Mr. Manning's Government* (A Cash Surplus), then Treasury Branches and A Cheque on the First | Section 10 branch A; [1][2][12][16][17]. Manning six years early is invented |
| **The People's League** (democratic) | Recall the Premier, The Unity League (Duggan), Meet the Bondholders, Freedom of the Press, then *The Farmers Return* **or** *The Calgary Program* (Irvine), What a Province Can Do, A Loan Council on Written Terms | Branch B; [17][18][26][28] |
| **The Pass and the Square** (communist) | Tim Buck Boulevard, Remember Market Square, A Front with the Study Groups, One Union in the Pass, The Workers' and Farmers' Province (Lakeman), Nationalize Royalite, Farm Debts Canceled, The Miners' Battalions | Branch C; [35] to [41] |
| **The Provincial Credit Commission** (fascist) | The Money Power, Loyalty Pledges, An End to Parties, Open Ballots, The Registered Citizen, The Books Are Opened | Branch D. The commission is invented and has no named member |

The dossier found no fascist of standing, so the last path is short and is a failure: each step costs stability, people or Credit,
and its last focus is the way out, back to a democratic government.

### Turner Valley (9)

*Royalties No. 1* opens on 16 June 1936 [45]. *Boom in the Valley* gives 5 oil at once and loses 4 in 1941. *The Conservation Board* gives 2,
with better fuel and a field that lasts [48]. After the refinery, one pipeline of three: Regina, the coast or Montana (all invented; no such
line existed). Then the Athabasca sands, and *Drill at Leduc*, not before 1945 and after a hundred dry wells.

### What the Land Pays (9), The Road Allowances (7)

The dry belt, Lethbridge sugar, Medicine Hat gas, two kinds of coal [49], the prize for Calgary **or** Edmonton [83], the railway shops and
the Peace country. Then the Métis settlements as *Farm Colonies* **or** *Land as a Right* (section 9, the Ewing report and the law of 1938),
the sterilization law, the treaties, the large school divisions [1] and the Hutterites.

**Treaty and Title** (data/world/treaty_and_title.toml, built beside this tree) owns the Ewing report, the Métis association's demands and the closing of the boarding schools,
so none of them is repeated here. *Land as a Right* sets its flag `dsa_title_metis_settled`, so that the claim is not brought again, and is bypassed if the claim
was granted there first.

### Militia (4), neighbors (3)

Currie Barracks, a tank regiment without tanks [72][75], the Fifteenth Alberta Light Horse and Griesbach's veterans [77]. The gate at
Coutts, organisers sent into Saskatchewan, and *One Prairie Government*, which opens the Prairie Conference.

## 4. What a player gives up

1. One of four governments, and within two of them a second choice.
2. The boom or the board. More oil now, or oil after 1941.
3. One pipeline.
4. Calgary or Edmonton.
5. Colonies or title.
6. Faith or Credit, every month.

## 5. Events

| When | Event | Source |
| --- | --- | --- |
| 17 Feb 1936 | The Council and the Mayor (Blairmore) | [38][98] |
| 1 Apr 1936 | The First of April: the default | Section 6 |
| May 1936 | Who Keeps the Promises? | Invented, from section 9 |
| 16 Jun 1936 | A Column of Oil | [45][46] |
| Autumn 1936 | A File in Ponoka | Invented case; the law and the institution are section 9 |
| Mar 1937 | The Corona Hotel | Section 6, [17] |
| 1942 | The Land Sales Bill | [66][67] |
| 23 May 1943 | The Voice on the Radio Stops | [1] |

Fired by play: the stamp, the Major's letter and the shopkeeper's (the shopkeeper is invented; section 9 on antisemitism in the movement),
the lieutenant-governor's pen [31], three bills in Ottawa and their answers, and two crises. **The quarrel with a neighbour** is
*Social Credit Crosses the Line*: Saskatchewan debates the speakers, mocks them or turns them back, and both sides remember it.

## 6. The AI

It follows the history: Social Credit, usually the Board, the conservation board slightly more often than the boom, and no $25 dividend unless Faith is
nearly gone. On paper it ends non-aligned in about nineteen games of twenty, with about 10 factories by 1945.

## 7. Breakaways

None (section 10). Calgary against Edmonton is a quarrel over prizes and Blairmore is a town council.

## 8. Not tested, and for a reader

Untested: everything in game. Watch the bill events (Canada must exist and answer), the tooltips of the numbers, and whether an AI ever runs
Credit to nothing.

A Canadian reader should check: the tone of the Ponoka and treaty texts; the Major's letter; "Hell's Half Acre" as a
local name; that Bill Knight, Hugill and Henry Wise Wood are fair as advisers; and the officers' ratings, which are design figures. The revolt
of 1937 rests mostly on one article [17].
