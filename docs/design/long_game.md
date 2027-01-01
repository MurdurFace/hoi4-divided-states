# The long game (1.8)

Status: **designed and built on 23 December 2026, merged into 1.8 on 28 December, five games to January 1955 since then** ([testing_1_8.md](../testing/testing_1_8.md)). Data in
[data/long_game.toml](../../data/long_game.toml), generator in `tools/long_game.py`, spirits in
`data/ideas/long_game.toml`, focuses at the end of [data/focus/shared.toml](../../data/focus/shared.toml). Columbus's side is in
`tools/columbus_union.py`. Everything here is **invented** unless marked **Real**.

## 1. The problem

| What the runs show | Run |
| --- | --- |
| No war between states was found after early 1954, in a run left going to September 1960 | 0.10f |
| 8 of 29 states had no focus to take in January 1945, 20 of 25 in January 1951 and all 25 in January 1953; Kansas ran out in February 1944 | 0.10f |
| The median state held 233 unspent political power in January 1945, 588 a year later and 782 in January 1947 | 1.0c |
| 20 to 29 nations are left after 1945, and four to eleven states have at some time been giants (three regions more than they began with) | 0.10f, 1.0a to 1.1c |

So the late map has large states on it, with money and armies, and nothing asks anything of them.

**What a player who has won a region should fear:** another state that has done the same, and claims to be the lawful heir
of the Union. An army that wants to go home. A factory town built on war orders. A foreign power with money to lend.

**What they should want:** to be the one the others recognise. That is the prize no amount of land gives.

## 2. Rules

- A state's own past decides what happens to it, and the player can see it: how many arms plants it runs, whom it has recognised, how
  much it has grown. Nothing is drawn by lot except the day an event arrives.
- Consent, as in [federation.md](federation.md) section 2. A human player answers for their own state, and an event never
  takes land from one. A player's claim is lost only by their own answer, by losing a war over it, or by becoming a subject.
- Nothing here makes conquest or a proclamation harder. The secession rule and elections are untouched.
- No New Deal programmes or laws, including those of the 1940s: help for veterans is the state's own.

## 3. The choices

The recommended option was built in every row. B1, C1 and D1 were confirmed on 23 December 2026.

| | Question | Options | Built |
| --- | --- | --- | --- |
| A | What a giant wants after 1945 | **A1: recognition as the Union's lawful heir, contested between claimants (recommended).** A2: a score or a victory date. A3: nothing new, more war goals | A1 |
| B | Who may claim | **B1: a giant, by the rule already on the map, and a proclaimed Union (recommended).** B2: any state. B3: only Washington and Columbus | B1 |
| C | What a war between claimants decides | **C1: the loser drops its claim and gives up as many as four regions the winner holds, never its capital; a state of three regions or fewer is annexed (recommended).** C2: a white peace, as other wars end. C3: the winner annexes the loser whole | C1 |
| D | How the contest ends | **D1: a Continental Congress, once half of the states with no claim of their own back one claimant (recommended).** D2: it never ends. D3: the last claimant standing | D1 |
| E | The late focuses | **E1: two choices of one in three, 10 focuses of 24 to a game, spread by date from 1943 to 1949 (recommended).** E2: all 24 open to everyone. E3: a separate late tree that replaces the old one | E1 |
| F | Slump or boom | **F1: decided by whether a state has more arms plants than civilian ones (recommended).** F2: by chance. F3: a slump for everyone | F1 |
| G | What the AI's political power buys | **G1: four public works, each bought once, dearer as they go, and the contest (recommended).** G2: a tax on unspent power. G3: a lower cap | G1 |
| H | When Columbus gets Washington's powers | **H1: once it has proclaimed and Washington is gone, or has submitted to it (recommended).** H2: from its proclamation, with two Unions admitting states at once | H1 |
| I | Washington's old recognisers when Columbus wins | **I1: each is asked, and may say no (recommended).** I2: they pass to Columbus | I1 |

Two rows were overtaken by later releases and changed in the merge:

- **C** is no longer built. Since 1.7 every surrender goes to the game's own peace conference. The war decides the claim and the conference decides the land.
- **H:** Columbus has admitted states since 1.5, by *Admit* on its panel, so it gets no convention of its own. The rest of H1 stands.

A1 was preferred to more war goals because it gives small states something to sell, and a player who does not want a war something to do.

## 4. Late focuses for the shared tree

A branch of its own under foreign policy and the agendas, from *What Is the State For?* (January 1943).

**What the state is for.** One of three, four focuses each:

| | Gives | Costs |
| --- | --- | --- |
| **A Workshop State** | Civilian factories, roads, faster building | A smaller draft |
| **A State Under Arms** | Organisation, training, jets and rockets, doctrine, arms plants | Dearer consumer goods |
| **A State of Schools** | Research speed and a research slot, hospitals, a growing population | Dearer consumer goods |

**Its place among the states.** One of three, three focuses each, from mid-1944:

| | Gives | Asks |
| --- | --- | --- |
| **The League Comes First** | Stability and power for every member; at the end, members and leaders readier to become one nation | To be in a league |
| **An Open Table** | Trade, goodwill from every neighbour, two factories | Slower war goals |
| **A Hard Border** | Core defence, forts, reserves; at the end, the state may press its settled disputes again | Worse trade |

Two more are open to every state: *The Men Come Home* (1945) and *Since the Union* (1949).

**The test: could a player take everything worth having?** No. A state gets 10 of the 24. It cannot have the research slot and the
arms plants, or reopen its disputes and lead its league into one nation. The 10 take about two years of focus time, and their
dates spread them from 1943 to 1949. On paper (`tools/audit_trees.py --until 1950`) they halve the idle time of a state on this
tree but do not end it: five states checked against the old tree go from 1,480 to 1,880 idle days by 1950 down to 700 to 1,090.
The rest of a small state's time goes on continuous focuses and the decisions below. Since 1.8 the branch also stands at the end of every state's own tree: in run 1.8f 14 of the 27 states left in January 1949 had no focus to take, all of them with trees of their own.
Breakaways do not have it.

**The Canadian provinces** have a branch of their own (`data/focus/canada.toml`, 20 focuses from June 1944, of which a province gets 10). One
choice of two: *Power as a Public Service* (factories, wires to the farms) or *A Hospital in Every District* (health, veterans at the
university, a research slot). One of three, by where the province stands: *A Share of the Taxes* under Ottawa, *Not a Province Any Longer*
once it is free, *The Open Line* to the American states for either. **Real:** the tax agreements of 1947, the Trans-Canada
Highway Act of 1949, and Saskatchewan's union hospital districts stand behind it, moved and changed. Newfoundland does not
have the branch: its texts speak of a province.

## 5. After the war

For every state, whatever its tree.

1. **The Men Want to Come Home.** Once a state is at peace after June 1945, within four months. Send them home (two years
   of building and a small army), keep them under arms (the opposite), or pay for a place for every man (100 political power).
2. **The Orders Stop.** Nine months later. A state with more arms plants than civilian factories gets a slump and can
   ride it out, buy its way out, or keep ordering. *Reconvert the Plants* turns two arms plants into two factories and ends it.
   A state with more civilian factories gets a boom, and chooses what to do with it.
3. **A Mission from Abroad.** From June 1946, every two and a half years, an AI great power sends a mission to a state in no foreign
   alliance: credit with strings, a trade treaty, or nothing. A claimant can ask for recognition instead.

## 6. The question of the Union

From 1946, in the decision category *The Question of the Union*. The contest asks for quiet at home, not for full peace: a state may not be
at war with another state, a war overseas does not matter. In run 1.8f the world war never ended, and nobody could claim anything.
Sending the men home, the slump and boom and the reconversion still need full peace.

- **Claim the Succession** (100 political power). A giant, at peace with the other states and no one's subject. Washington and Columbus hold a claim
  once they have proclaimed, without paying.
- **Ask for Recognition** (50). Any state with no claim of its own can back one claimant, and is free to refuse or to change its mind.
  Recognising Washington or Columbus counts as backing it. A state that turns to another claimant withdraws that.
  The same claimant asks again after 270 days, but a person who refused is left alone for three years.
- **Offer a Place in the Nation** (75). After a year's backing, a state can be asked to enter the claimant's nation, as a
  league's member can. Washington and Columbus have their conventions for this.
- **Contest a Rival's Claim** (100, from 1947). The rival can step down, put it to the states (whoever has more backers keeps its
  claim), or refuse. After a refusal the challenger chooses: war, or lose face.
- **Call the Continental Congress** (150). With half of the states that hold no claim behind it, a claimant is the lawful heir.
  Its backers are all offered a place at once. Each rival claimant acknowledges it or stands apart.

**Win Over a Region** (40) gives a state of any size a faster way to compliance in a region it has taken. It makes conquest pay sooner.

A war over a claim follows the rules for wars outside the disputes (stalemate after six months, a limit of two years) until
someone capitulates. The game's own peace conference then decides the land, and a claimant that capitulated loses its claim. Washington and
Columbus never lose theirs: they lose 20 legitimacy.

## 7. Public programs

A decision category of its own, *Public Programs*, for states, provinces and breakaways. Until 29 December 2026 the works, the regions and the
reconversion were in *At the Capitol*, which people have not seen since the panels of 1.7.1, so only the AI could use them.

**The works.** From 1943: the State Highway (100), a dam on the river (150), the State Laboratories (200) and the Great Terminal (250).
Each once, finished after 180 days. An AI saving for a claim or for the Congress puts these, the letters and the regions off. The AI buys one only when it has 75 more than the price, so its disputes and leagues come first.

**A program for the year.** From 1946, one at a time, open again when it ends: *Build Houses* (100: stability, population), *Lend to New
Industry* (150: a civilian factory at the end), *Fund Research at the Colleges* (125), *Hold a Trade Fair* (75: trade, goodwill of the
neighbors) and *Hold Maneuvers* (75, only at peace: experience, a readier army). They are for the 1950s, when the focuses have run out: the ten
survivors of run 1.8i went from a median of 389 political power in 1949 to 1,094 in 1955. The numbers are in `data/long_game.toml`.

## 8. Columbus

Once Columbus has proclaimed and Washington is gone or in its bloc:

- each state that recognised Washington is asked whether it recognises Columbus (choice I);
- two states that recognise Columbus can send it a dispute, and it can award or split it. An award that is kept raises its
  legitimacy and one that is defied lowers it.

If a Washington comes back, Columbus loses these until it is alone again.

## 9. The three Union Compacts

The cause, from the monthly faction lists of 0.10f:

1. Washington came back in August 1945 out of Minnesota's war on the Iron Range, and from October 1947 it was in every faction Minnesota was in: the
   Compact, the Comintern, the Missouri Valley Pact, the Allies. It was very likely Minnesota's **subject**. The recorder does not
   list subjects, so this is an inference.
2. When Minnesota left the Compact in May 1949 Washington went with it. The Compact went on under Kentucky.
3. *Convene the Union Compact* asked only that Washington be in no faction, so in June 1949 it founded a second one beside the
   first, and in August 1950 a third.
4. A monthly rule gave Washington back the lead of its Compact. It never asked **which** faction it was in, so
   Washington is listed first in the Comintern, the Missouri Valley Pact and, from 1951, the Allies. In run 1.1b it is listed first in the
   Chesapeake League for 22 months.

What changed: a subject cannot convene the Compact. Washington takes the lead back only in a faction that was its Compact. When it convenes
again, a Compact that went on without it is wound up and its members are asked back, unless it is at war or a human player is
in it. Then it keeps its members and becomes the Compact of the States. Members that left for a dispute war are also taken back only
into the Compact, not into whatever faction Washington is in.

## 10. What a test run should look at

`grep "long game" game.log` finds every line this release writes.

| Target | Runs to 1955 |
| --- | --- |
| At least two claimants by 1948, and no more than six | most |
| One to four wars over a claim between 1947 and 1955 | most |
| Median unspent political power in January 1948 under 400 (782 a year earlier in 1.0c) | most |
| No state on the shared tree out of focuses for good before 1949 | all |
| No state holds a third of the lower 48 by 1955 | most |
| One Union Compact at a time | all |

If the contest is too quiet, lower `rival_strength`. If it eats the map, lower `enter_base`. Both are in `data/long_game.toml`.

## 11. Open

- States still run out of focuses in the 1950s: 20 of 35 in January 1952 in run 1.8g, 12 of 16 in run 1.8h.
- No war over a claim in runs 1.8f to 1.8i. Congresses met in three of them, and in 1.8h three of four rivals gave up their claims there.
- Washington held 53% of the lower 48 at the end of 1.8h, nearly all by admission after its Congress. Whether that should count against the
  target of a third is not decided.
- Whether a federation should be able to split: yes, since 1.7.
- Portrayal: the State Under Arms is a real choice with a price. It gives nothing for using the army on the state's own people.
