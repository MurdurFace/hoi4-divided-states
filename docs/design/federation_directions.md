# What a federation is for (1.7)

Status: **built on 26 December 2026** with the recommended choice in all five questions of section 8, in `tools/federation_roads.py`
and `[roads]` of `data/federation.toml`. The idea is Luigi IV von Limingly's, from a Steam comment on
25 December 2026: regional nations should be a stepping stone to something larger. To be credited in the 1.7 change notes.

## 1. The problem

A league can become one nation ([federation.md](federation.md)), and then has little to do that it did not have before. In the
six 1.6 runs the first member entered between 3 January and 4 April 1940, and 8 to 20 states entered in each run, 75 in all.
Massachusetts took in 23 of them, Minnesota 11, Colorado 9, Arizona and Georgia 8 each. So most games have several federations
with five years ahead of them to 1945, and nothing that says what they are for.

## 2. The choice

Ninety days after its first member enters, a federation's leader is asked what it is for. The event has three answers, and a
decision panel, "Our Federation", then shows the road taken: its steps, what each needs and what it costs. The panel already
exists for restless members.

| | Rejoin the Union | Lead a new Union | Stay a separate nation |
| --- | --- | --- | --- |
| In a line | Go home together, on our own terms | The old one is over; we write the next | Good neighbors, and nobody's province |
| What the player does | Bargains | Recruits, and faces a rival | Signs treaties |
| What it ends in | A region inside the Union with rights in writing | A second Union, and a crisis with the first | A confederation of countries that stay countries |
| Main risk | A Union that breaks the terms, or collapses | War with Washington or Columbus; restless members | Never large; a giant next door |

Rules for all three:

- **Everyone gets the choice**, AI and human, by the same rules. No hidden counts: every step shows what it needs.
- **A direction can be changed once**, after two years, for 100 political power and 10% stability. A step that has been signed
  is not undone.
- **Members care.** Changing direction is one more thing that counts as bad treatment for members that entered before the change
  ([breakaways_1_7.md](breakaways_1_7.md) section 5).
- **Base game only.** Decisions, events and spirits; no DLC is needed.

## 3. Rejoin the Union

For a federation with an elected or traditional government, while Washington or Columbus is a possible partner: Washington once
it has proclaimed the Union, Columbus once it has proclaimed its own.

1. **Write the terms.** The federation asks for two of four:
   - *Our own Guard:* it keeps command of its divisions.
   - *Our own courts:* the Union does not apply emergency rule there.
   - *Work for our mills:* one civilian factory a year for three years, paid for by the Union in consumer goods.
   - *A voice for each state:* every member state counts as a recognition, so the Union gains more legitimacy.
2. **Send them.** The Union accepts both, accepts one, or refuses. A Union with little legitimacy accepts more readily, because
   it needs the region more than the region needs it. If it accepts only one, the federation decides whether that is enough. After a refusal the terms can be sent again in a year.
3. **Enter as a Member State.** The federation becomes one, under the same status that Washington's Compact members can already
   take: it keeps its government, its focus tree and **its player**. Full admission stays a separate step that it may refuse.

The Union has broken its word if it has a fascist or communist government, if its legitimacy is under 40, or, where *our own courts* was
agreed, if it rules by emergency order. The federation may then leave without a war.

Columbus has the same status for this road (`autonomy_dsa_columbus_member`). An AI federation inside a Union on terms accepts full
admission a third as readily as other states.

## 4. Lead a new Union

For any federation, until somebody else has proclaimed a new Union. A federation that recognises Washington or Columbus gives that
up by choosing this road; the AI never does.

1. **Write a constitution.** 100 political power and 180 days. The choice in it is strong states or a strong center: the first
   makes members less easily restless, the second gives more political power and factories.
2. **Invite beyond the league.** Today only members of the league can enter. With a constitution, up to three neighbors in other
   leagues or in none can be invited once a year. Each decides for itself, and its league leader takes offense.
3. **Proclaim it.** At fifteen regions, with five states that entered by consent. The federation takes a new name, such as the Union of the
   Great Lakes, and is counted as a restoration beside Washington and Columbus.
4. **The other Unions answer.** The crisis that Washington and Columbus already send each other: merge, or refuse. A refusal gives both
   a war goal. The war that follows decides which of them is the Union.

Only one new Union can be proclaimed in a game, so the first to get there closes the road to the rest; they are told, and may choose
again for free. It gets **no claims or cores** on the rest of the country: it grows by invitation. (Washington's old cores on every
state are the likely cause of the odd peaces in runs 0.10f and 0.10g.)

## 5. Stay a separate nation

For any federation. It gives up admitting more states and turns to its neighbors, including Canadian provinces and Mexico.

1. **Offer a treaty** to one neighbor at a time, up to four in all, 25 political power each. The neighbors of a partner count too. The kind is one of three:
   - *Customs:* trade and a little less spent on consumer goods, for both.
   - *Rivers and rails:* faster building and longer supply range, for both.
   - *Defense:* a guarantee each way, and non-aggression.
2. **Found the confederation** with three treaties. It takes a name, and its countries get a small stability and war support bonus.
   It is a set of treaties, not a new army: a partner is not called into an attack that another partner began.
3. **Stand together.** While it lasts, a partner fears a giant only if its army is three times as strong as the partner's own, and not one and a half
   times ([federation.md](federation.md) section 4).

The reward is safety and steadiness, not size. A treaty ends if its two sides go to war, and a partner that attacks another partner loses its treaty.

## 6. What the AI does

| Leaning | Rejoin | New Union | Separate |
| --- | --- | --- | --- |
| Recognises Washington or Columbus | x3 | never | x1 |
| Agenda "restore" | x3 | x1 | x0.3 |
| Agenda "expand" or "build" | x0.5 | x3 | x1 |
| Agenda "survive" | x1 | x0.3 | x2 |
| A giant nearby | x1.5 | x1 | x1.5 |
| Fascist or communist government | never | x1 | x2 |

The aim is that no road takes more than half of the federations over several runs. With the historical setting off, all three weigh
about the same.

**Targets for the runs.** The map targets do not change (15 to 32 states left in 1945; nobody but the Union above a quarter). In most
runs at least two different roads are taken, and a new Union is proclaimed in no more than one run in three.

**First two full games (1.7a, 1.7b, 26 December 2026).** Fifteen choices, five for each road. Two federations entered the Union on terms
and one of them left again; two confederations were founded; no new Union was proclaimed, because a constitution came late and any
war stopped the invitations. Since then a state fighting the same enemies can be invited, an AI accepts terms it wrote itself more
often, and a federation on a road seldom enters another. 25 states were left in 1945 in both, Washington held 22 and 24 percent.

## 7. Portrayal

- A new Union is not a Confederacy. The Southern road that [lore.md](lore.md) allows is a separate piece of work and stays out of this.
- The terms of rejoining are never a way for a state to keep segregation or forced work by treaty: *Our own courts* covers emergency
  rule and nothing else.
- Washington is weak, not gone. Its answers come from a caretaker government with little money and a Congress short of a quorum.

## 8. Choices for the user

1. **How is each road played?** (a) **Recommended: decisions and events.** Quick to build, and it works for every league leader, with or
   without a tree of its own. (b) A focus branch of four or five for each road. Prettier, but three branches must fit into some thirty
   trees that are already full.
2. **How does a federation rejoin?** (a) **Recommended: as a Member State,** so its player goes on playing. (b) It is absorbed, as single
   states are now, and its player's country ends.
3. **Can the new Union go to war with the old ones?** (a) **Recommended: yes, through the crisis that exists.** (b) No: they recognise
   each other and share the map.
4. **Who gets the choice?** (a) **Recommended: federations by consent and by conquest;** a conqueror can take any road but cannot
   proclaim a new Union until five states have entered by consent. (b) By consent only.
5. **May a federation change its mind?** (a) **Recommended: once, at a price.** (b) Never.

## 9. Order of work

1. The question, the panel and the AI's weights.
2. *Stay a separate nation,* the smallest and useful to every federation.
3. *Rejoin the Union,* first with Washington, then with Columbus.
4. *Lead a new Union,* last, because it touches the crisis between the restorations.
5. Two full games side by side after each road, scored against section 6.

## The scoreboard

From 1.7 the panel *Restoring the Union*, third in the decisions of every state, shows the claims side by side ([tools/claims.py](../../tools/claims.py)):

| Row | The bar | Beside it |
| --- | --- | --- |
| Washington | Legitimacy out of 100, with a mark at 80, where it can proclaim | States that recognize it, share of the old Union's regions it owns |
| Columbus | The same, once Ohio makes its claim | The same |
| A New Union | States that joined by consent, out of the five it needs | Those states, and its regions out of 15 |

The third row shows the federation that has proclaimed a new Union, or else the one on that road with the most members. A claim that does not exist keeps
its row and says so. Pointing at a row tells what the claim still needs and names the states that recognize it. The numbers are counted once a day, for people
only. The panel shows things and changes nothing: recognizing a claim is still an ordinary decision under the rows. Washington keeps its own gauge.

## The panel

People see the road, its steps and the member states in one panel of rows and buttons, Our Federation (`tools/federation_panel.py`, on the
shared `tools/board.py`). The AI keeps the decisions; both run the same effects (`dsa_federation_actions.txt`). The complaints of a restless
member stay a mission, in a category that people see only while one is running. A person's constitution ends with the hidden event
`dsa_road.17`.
