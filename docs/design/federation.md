# Federations and giants

Status: **built for 0.10 on 22 December 2026, first run in the game in 0.10b (section 7).** Data in [data/federation.toml](../../data/federation.toml),
generator in `tools/federation.py`, spirits in `data/ideas/federation.toml`.

## 1. The problem

In the 0.10a observer run (1936 to January 1945) the map settled early. States went to war over disputes seven times in
1937, four in 1938, two in 1939 and once in 1940 to 1943. Seven states disappeared, none after June 1942, and 43 of the
lower 48's 50 nations were still there in 1945. Eight league leaders led a league of one for most of the 1940s.
Washington stood near 100 legitimacy for years and admitted three states.

For a player that is an empty board: a state that keeps growing meets some forty small neighbours that have stopped.
More late wars would hand it weaker targets. So the AI states consolidate by consent, and answer a state that outgrows
them.

## 2. Rules

- **Consent.** A state enters a federation because it accepts. A human player always answers for their own state.
- **Conditions a player can see.** A charter, a year in the league, compatible governments, opinion, and a giant next
  door that is on the map. No hidden count.
- **The same for everyone.** Nothing asks whether the giant is a human or an AI.
- **Refusal is normal.** Regions keep their character because many states stay out.
- **Base game only** (standards section 13, point 3).

## 3. Leagues that become nations

From 1940 the leader of a league with a charter ([blocs.md](blocs.md#bloc-charters-09)) can **Propose One Nation** (100
political power, once a year). Every member that has been in the league a year and has a compatible government is asked. Until
24 December 2026 both sides had to be at peace, so the world war stopped federations for years. Now members that fight beside the
leader, and have no enemy of their own, are asked too; never during a war over a dispute. Elected and traditional governments can live under one constitution; fascist and communist ones only
with their own kind.

Each member can:
- **Enter.** The leader annexes it, with its troops, and gains cores on its core regions. The first to enter gives the
  leader the league's name as a nation (the Columbia Federation, the Hudson Commonwealth). Each entry costs the leader
  3% stability and starts a year of the Federal Convention (less political power, a little unity).
- **Refuse.** It is not asked again for 540 days.
- **Leave the league**, paying the exit cost of every article. A state that fears a giant does not.

The AI enters more readily if it joins leagues or looks for shelter by nature, likes the leader, values the charter's
articles, is unstable, or fears a giant (two and a half times). It is reluctant if it is strong (tiers 1 and 2), means to expand or
build its own league, dislikes the leader, or if the leader is itself a giant.

**Reopening the conference.** From 1938 a leader can invite the free states on its league's borders once a year (50
political power), and also leagues of one, which dissolve if their leader accepts. This is what the lone leaders lacked.

Washington has no charter and does not use this. It admits states by its own ladder (dynamics.md section 12.4). In run 1.0b
it led eighteen states, sixteen of them Member States, and had merged with two by 1945, because it asked one state at a
time and most said no. Now, once the Union is proclaimed, it can **Call a Convention of the States** every 210 days (50
political power, 15 legitimacy). Up to three states are asked, Member States first, and each decides for itself. A Member
State, a state in the Compact after 1940 and one that fears another giant accept more often.

The leader keeps its own flag under the new name until a federation has one of its own.

**By conquest (1.0.1; Texas did it in runs 1.0b and 1.0d, Virginia in 1.0c).** From 1938 a state that owns three fifths of a league's home regions, and at least
one more than any one state began with, can **Proclaim** that league's nation without asking anyone (`[proclaim]` in the data
file, `tools/proclaim.py`). Only a state whose home or second league it is can do so, so two can never proclaim the same one.
It costs 150 political power, takes 180 days at peace, and costs 10% stability on the day and two years of Proclaimed, Not
Ratified. It brings no cores. Those follow region by region with **Seat the Delegates**, once a region has more than 25 compliance: 40
political power, 60 days and 2% stability each. A federation formed by consent can seat delegates in regions it takes too.
Consent stays the better way: 100 political power for the whole league, cores at once, and the members' armies.

People do both in the panel The Proclamation (`tools/proclaim_panel.py`): a row for each league they could announce, with the regions they own
of those it needs, and then a row for each taken region without seats, the ready ones first. The AI keeps the decisions.

## 4. A giant among the states

A **giant** holds at least three more regions than it started with, counted from the map each month. It stops being one
if it loses them. A state is **threatened** when a giant outside its league, with an army half as strong again as its own, is its
neighbour or its neighbour's neighbour. A state that recognises Washington does not fear it while it is
small, since it grows only by consent. Once Washington holds 12 regions it frightens those outside its Compact as well,
and a state that fears Washington is less likely to enter the Union, not more.

A threatened state:
- gets an event, at most every two years: ask the nearest league in, recognise Washington, guarantee threatened
  neighbours (league leaders), or dig in for a year (+10% core defence, war support, dearer goods);
- accepts league invitations, federation and admission to the Union more readily;
- as an AI, builds more infantry and turns against the giant.

A federation can become a giant too, so one federation gives its neighbours a reason for the next.

## 5. Lost regions

A host that let a region secede could buy a war goal to reclaim it, but the AI never used one: Illinois paid four times
for Egypt in the 0.10a run. An AI host three times as strong and at peace now goes to war when it takes the decision,
and the war ends as a rising does. A player still gets the war goal.

## 6. Targets for the observer runs

| Target | Runs |
| --- | --- |
| At least two states enter a federation by 1945 | most |
| Fifteen to thirty-two of the lower 48's nations left in 1945 | most |
| No state holds a quarter of the lower 48 by 1945, or the restored United States a third (since 1.4) | most |

The first target had an upper limit of fourteen until the 0.10f run. The scorer counts 50 nations at the start, so 32 left
means at least 18 gone, and in the 0.10b to 0.10f runs no more than four a run went any other way than by federating. The
two targets could only just be met together.
The floor of fifteen left is what guards against too much merging.

If the map empties too fast, lower the base weight for entering (`dsa_federation.1.a` in `tools/federation.py`) or
raise `declined_days`. If nothing federates, look first at whether leaders have the 100 political power.

What an observer run cannot show is whether this holds back a player. That needs a game played to win.

## 7. The 0.10b run

The rules worked, on too few leagues. Ten proposals to January 1945: Maine, New Hampshire, Rhode Island and Vermont
entered Massachusetts' federation and the Navajo entered Arizona's. Washington admitted Maryland, Indiana, Oregon and
South Dakota and held 9% of the lower 48. Massachusetts and Washington became giants. 41 nations were left, over the
target of 15 to 32.

Four leagues had been founded by 1940, against thirteen in 0.10a, and the Compact took twenty states. On paper both
builds found leagues at the same rate (44% of leaders by 1940). Now the AI of a state with its own tree that could lead
a league leans to the two focuses that found one (94% on paper).

## 8. The 0.10c and 0.10d runs

Both had the league founding rule above. In 0.10c 16 states federated and 32 were left in January 1945; in 0.10d 7
federated and 40 were left. Oklahoma refused Texas three times in 0.10d, and Missouri twice. Nothing was changed: the two
runs fall on either side of the targets. If the next run also ends near 40, raise the weight for entering.

## 9. The 0.10e run

13 states federated and 37 were left in January 1945. More federations would not have fixed that, as the target allows 14:
Washington admitted nobody. It now proclaims with a third of the remaining states behind it, and can admit a state in
wartime (dynamics.md section 12.7).

## 10. The 0.10f run

21 states federated and 28 were left in January 1945. Ohio won the restorations' war and annexed Washington in April 1939,
so the rules changed after 0.10e were not tested by 1945.

The run was left going to September 1960. 24 nations were left in 1950, 21 in 1955 and 18 in 1960, when Washington State
held a fifth of the lower 48 after taking Arizona in. No war between states was found after early 1954. Washington came
back in August 1945 on the Iron Range, when Minnesota put down the rising there, most likely in the peace, since the
proclamation gave it a core on every state. It then admitted four states, all in peacetime.

## 11. The 0.10g run

10 states federated and 29 were left in January 1945, but eight of the 21 lost went in one day. On 23 July 1944 the war
between Washington's side and Ohio's ended in a peace that wiped out eight Member States and gave their land to Washington
and to a second United States. The log has no capitulation that day, so what ended the war is not known. Washington's cores on
every state are the likely cause, and also of its return in 0.10f. The proclamation now gives cores only on what
Washington holds and claims on the rest; a state's regions become cores when it is admitted. Columbus follows the same rule.
Neither has been run in the game yet.

22% of the grade A and B disputes were settled by compact or arbitration. Compacts were refused three times in four over
the 0.10 runs, so the AI now signs more readily, most of all between even sides (`tools/disputes.py`).

## 12. Open

- By 1960 three leagues were called the Union Compact, and the save listed Washington in two of them and in the Allies.
  Fixed in 1.3 ([long_game.md](long_game.md) section 9): Washington convened again while its old Compact went on without it, and a monthly
  rule made it leader of whatever faction it was in. Not yet seen in a run.

- Flags for the federations.
- Whether a federation should be able to break up again. Until 1.7 it could not. Now a member that entered by consent may
  ask to leave a federation that treats it badly, and the federation answers: see [breakaways_1_7.md](breakaways_1_7.md)
  section 5.

## 13. Protection and terms (1.7)

The giant of section 4 comes late: in the four merged 1.7 runs the first one appeared between September 1938 and February 1940. A small state
had no answer to a stronger neighbor before that. `tools/danger.py` adds one, from `data/danger.toml`.

- **When:** every week, for a state at peace and in no league, if a country with an army at least 1.3 times as strong presses a claim on
  it, is justifying a war against it or already has a war goal. One event in 150 days.
- **Protection:** ask a league that borders the state, or has a member that does; recognize Washington and ask for the Compact; or ask a stronger
  neighbor for a guarantee. A league answers in two days. An AI leader says yes about nine times in ten, less often to another
  form of government or a disliked state. A league that refuses is not asked again for a year, and the state looks for another the next week.
- **Terms:** ask the stronger country what it would accept. It can ask for the claim, for rights to the state's resources, or,
  from 2.5 times the strength, for submission, or it can refuse to give terms. Accepting brings the game's own non-aggression pact, which runs four years and cannot be
  broken in the first, and closes every dispute between the two. Nothing here is a mechanic of our own: the regions, the
  resource rights, the subject status and the pact are the base game's, and so is the shape, taken from the Soviet demands on the Baltic states.
- **Deterrence:** an AI is a quarter less eager (`league_deters`) to take a dispute to war against a state in a league, and cannot while a pact holds.

Tried in a short game on 27 December 2026 with every kind of terms forced once: Oregon gave up Jefferson, West Virginia its resource rights, and Nevada
its independence, the first two with a pact. Leagues took in Indiana and Wisconsin two days after they asked.
