# Nation standards

Status: **in force.** These rules apply to every nation in the mod: the shared focus tree, each unique
tree, and Washington. A nation is not finished until it passes the checklist in section 12.

Related documents: [lore.md](lore.md) (the shared story and portrayal rules), [conventions.md](conventions.md)
(file and naming rules), [research/TEMPLATE.md](research/TEMPLATE.md) (what each dossier records).

## 1. What we learned from the base game

Measured from the base game files (version 1.20.2):

| | US focus tree | Generic focus tree |
| --- | --- | --- |
| Focuses | 135 | 56 |
| Total focus time | about 25.6 years | about 10.7 years |
| Standard focus length | 70 days; some 35 days | 70 days |
| Mutually exclusive choices | 15 | 10 |
| Focuses with an AI weight | 106 | 26 |
| Most common rewards | national spirits, events, construction, opinion changes, decisions unlocked, research bonuses, war goals | research bonuses, construction, spirits, factory slots |

The US decisions sit in nine categories, each built around one idea: war plans (pre-built war goals against
named neighbours), an intervention mandate that world tension unlocks step by step, aid to Britain,
foreign support, and civil war paths. The US also has a Congress system that gates political focuses.

**Worth borrowing:** choices that close other paths; decisions grouped around one mechanic per category;
war plans as prepared, conditional war goals; gating foreign adventures on a world condition; civil war
as a decision-driven path; AI weights on nearly every focus.

**Worth avoiding at our scale:** a 135-focus tree per nation (we need around 50 nations); custom interface
screens for every system; content that only makes sense for a superpower.

A game from 1936 to 1945 lasts about 3,300 days, room for roughly 45 standard focuses. A tree should offer
about twice what one playthrough can finish, so that choices matter and replays differ.

## 2. Principles

1. **Grounded.** Every unique focus, spirit, decision and event traces to a fact in the nation's dossier or to
   the shared lore. If it cannot cite one, it is generic content and belongs in the shared tree.
2. **Choices with costs.** A good tree forces trade-offs: ideology, economic model, foreign alignment, and how
   to answer the state's founding crisis. A choice is real only if each option gives something up.
3. **Balanced by tier, not equal.** States start as unequal as they really were. Balance means every state has
   a viable way to survive, something it does better than its neighbours, and a route to regional relevance.
4. **Multiplayer first.** Nothing removes a player's nation or decides for them without their consent.
   Nothing depends on chance in a way that can differ between machines.
5. **Readable.** A player can tell what a focus or decision does from its tooltip before taking it.
6. **Honest alt-history.** Real people and real grievances, but no New Deal (lore rules). Invented events are
   labelled invented in the design notes, never presented as real in game text.
7. **Portrayal rules hold everywhere.** Sensitive history is dealt with directly and critically, its costs are
   modelled, and violence against civilians is never a resource ([lore.md](lore.md)).

## 3. Power tiers and balance

Each dossier assigns a power tier from 1 (strongest) to 5 (weakest). Tiers set expectations and budgets.

| Tier | Examples | Starting role | Tree emphasis |
| --- | --- | --- | --- |
| 1 | New York, Pennsylvania, Ohio, Illinois, Michigan, California | Regional powers | Long industrial and military branches; hard internal politics; overextension risks |
| 2 | Texas, Virginia, Missouri, Wisconsin, Washington | Contenders | A strong niche (oil, navy, organisation) and a path to lead a bloc |
| 3 | Georgia, Kentucky, Louisiana, Minnesota, Maryland | Middle states | Alliances, one standout asset, defensive depth |
| 4 | Kansas, Arizona, Oregon, Iowa, Colorado | Small states | Defensive bonuses, diplomacy, specialisation |
| 5 | Nevada, Wyoming, Mississippi, North Dakota, Idaho | Minnows | Survival tools, protectors, a single sharp niche |

Starting budgets for focus rewards (to be tuned by test games):

| Reward | Tier 1 | Tier 2 | Tier 3 | Tier 4 | Tier 5 |
| --- | --- | --- | --- | --- | --- |
| Factories gained across the whole tree | 6 to 8 | 7 to 9 | 8 to 10 | 8 to 10 | 6 to 8 |
| Research bonuses | 6 | 6 | 7 | 7 | 8 |
| Free war goals or claims | 2 | 2 | 1 | 1 | 0 |
| Defensive bonuses (forts, defence spirits) | low | low | medium | high | high |
| Diplomatic tools (guarantees, protectors, faction entry) | low | medium | medium | high | high |

Weaker states catch up faster but have a lower ceiling: they gain relatively more, but cannot match a tier 1
state's total output without conquest or a bloc.

A tree must also pay out in the time there is. The AI finishes about 45 focuses by 1944 in any tree, and a unique tree
shows about 125, so in the 0.9e run states with their own trees had 3.2 factories from focuses against 7.1 on the
shared tree. The generator now raises the AI's weight on focuses that give factories (five times) and research (twice),
and on those that lead to them, in unique trees (`GROWTH` in `tools/content.py`); `tools/audit_trees.py` compares the
result with the budgets.

**Measuring balance:** observer games with the AI. Targets for a 1936 to 1945 run: no state annexed before
mid-1937 in most runs; every tier 4 and 5 state survives past 1938 in at least half of runs; no single state
controls more than a quarter of the lower 48 by 1940 in most runs. Washington has its own targets
([design/FED.md](design/FED.md)).

## 4. Focus trees

### Size and timing
- **Shared tree:** 60 to 80 focuses, used by every state without a unique tree, with state-specific branches
  unlocked by what the state has.
- **Unique tree:** 80 to 120 focuses, with about half reachable in one playthrough.
- **Lengths:** 70 days standard; 35 days for quick political steps and for any focus whose whole reward is small
  (`tools/small_focuses.py` lists those still at 70 and says what counts as small); 105 days only for major projects.
- **The first 10 focuses** must answer the state's starting crisis, and be reachable by mid-1937.

### Branches
Every tree covers these five areas. Names and content vary; the areas do not.

| Branch | Purpose | Minimum |
| --- | --- | --- |
| Politics | One path per ideology, each with its own character, leader and spirit changes | 4 paths of 6 or more focuses |
| Economy | Industry, resources, money (state scrip, banks, relief) shaped by the state's real economy | 12 focuses |
| Military | Turning the National Guard into a national army; air and navy only where the state has a real claim | 12 focuses |
| Foreign policy | Neighbours, blocs, Washington and the Union Compact, the outside world | 10 focuses |
| Flavour | The state's own story from its dossier: its crisis, its people, its grievances | 8 focuses |

### Each focus
- Does something tangible; no empty focuses.
- Has an AI weight, search filters, a 2 to 4 sentence description in period voice, and a bypass where the
  goal can already be met. One that needs a country or an open dispute, with more focuses after it, also needs a bypass
  for when that is gone (`tools/dead_ends.py` checks).
- Shows hidden effects in its tooltip.
- Uses `available` conditions to make sense, not to hide content.
- Ideology paths are mutually exclusive; at least two other points in the tree force a choice.

## 5. Decisions

- **Two to five categories per nation**, each built around one mechanic or one problem.
- **Costs** in political power: 25 (minor), 50 (standard), 75 (major), 100 or more (decisive).
- **Missions** (timed decisions) for crises the player must answer, with a clear penalty on failure.
- **Targeted decisions** for diplomacy with neighbours: trade, Guard exchanges, border settlements, envoys.
- **War plans** in the style of the base game US: conditional, prepared war goals against named neighbours, based
  on a real dispute from the dossier.
- **No repeatable exploits:** every repeatable decision has a cooldown and a rising cost.
- Every decision has an AI weight, or is marked as player-only with a reason.

## 6. National spirits

- **Two to four at game start**, each tied to a dossier fact and named in the dossier.
- **Every negative spirit has a way out**: a focus, decision or event that removes or improves it.
- **Magnitude guide:** minor effects 5 to 10 percent, standard 10 to 20 percent, defining 20 to 35 percent.
  Anything larger needs a written reason in the design notes.
- Spirits show what they do and why, in one or two sentences of description.

## 7. Events

- **Three to six historical events per nation** from the dossier's timeline, adapted to the lore.
- Every option is a valid choice with a cost. No "obviously correct" button.
- **Events that affect another nation give that nation's player a choice.** The AI may answer automatically; a
  human player always decides.
- **No event ends a player's nation without consent**, except through war.
- Random events are allowed only through the game's own random functions, which stay in sync in multiplayer.

## 8. Characters

- **Country leaders:** one or two per ideology, real people with dates, tied to the state and alive in 1936.
  Where no real candidate exists, say so in the dossier and use a collective name (a committee or council),
  not an invented person.
- **Advisors:** about six political advisors; army, navy and air chiefs where the state has those forces.
- **Generals and admirals:** 3 to 6 per state, real officers, with traits that reflect their record.
- **Portraits:** public-domain photographs only, recorded with their source.
- **Name lists:** the dossier's given names and surnames for generated officers, replacing the shared list.

## 9. Mechanics

- **At most one unique mechanic per nation**, and only where the history clearly calls for it.
- **Prefer the shared library** for anything several states have in common:

| Shared mechanic | Who uses it |
| --- | --- |
| Union Compact and federal legitimacy | Washington, and every state's answer to it |
| Movements (strength per state, spreading between neighbours) | Every state; see [design/blocs.md](design/blocs.md) |
| State scrip and banking | Every state (no federal currency) |
| The Guard question (who commands the Guard, and what it will do) | Every state |
| Farm unrest | Plains and Midwest states |
| Machine politics (a boss behind the governor) | Missouri, New Jersey, Tennessee, Illinois and others |
| Inherited federal installations (bases, yards, arsenals) | Every state that holds one; see [design/installations.md](design/installations.md) |

- Custom interface screens only when a mechanic cannot be shown with decisions and spirits.

## 10. War and expansion

- **Claims come from research**: a real boundary dispute, an old territorial claim, a shared resource, or the
  lore's federal property claims. No arbitrary land grabs from focuses.
- **No free war goals before 1937.** States need a breathing year; players can still justify war goals normally.
- **Integration costs.** Conquered states keep resistance and their own identity; annexation by force carries
  lasting penalties unless a peaceful route was offered.
- **Blocs over conquest.** Every tree has at least one route to a regional alliance that does not require war.
- **Restoring the Union** is Washington's path; other states may form successors, under their own names.

## 11. Writing and flavour

How news, cables, orders and reports should sound is set in [writing_standard.md](writing_standard.md).

- Every unique focus, spirit and event cites its dossier source in the design notes (not in game text).
- Game text is plain, period-appropriate English. No modern slang, no jokes at the expense of real victims.
- Real names, places, organisations and dates wherever possible; invented ones are marked invented in the notes.
- Name who is missing. "Nobody is left to pay them" is weaker than "the Treasury cannot pay them". Use "nobody", "somebody" and "everybody" only where
  no office, group or person would be truer, and do not close a sentence on ", and nobody ...". (The text had 526 in December 2026.) The same goes for a run of sentences that end ", and X has not ...".
- Fascist and communist paths are written critically: what the regime does, to whom, and at what cost.

**Washington is weak, not gone.** A caretaker government still sits there, with a Congress that cannot raise a quorum
([lore.md](lore.md)). Say that it cannot pay, enforce or decide; never that there is no Congress, Senate, Supreme Court or
Washington. `tools/check.py` looks for the plain cases.

## 12. Checklist: definition of done for a nation

- [ ] Dossier complete and verified; design notes cite it for every unique item.
- [ ] Tier assigned; focus rewards within that tier's budget, or the exception is written down.
- [ ] Five branches present; four ideology paths; at least two non-ideology choices.
- [ ] First 10 focuses answer the starting crisis and are reachable by mid-1937.
- [ ] Two to four starting spirits, each with a way out if negative.
- [ ] Decisions in two to five categories; no uncapped repeatables.
- [ ] Three to six historical events; cross-nation events give the other player a choice.
- [ ] Leaders, advisors and generals real and dated; portraits public domain and recorded.
- [ ] AI weights on every focus and decision; the AI's default path matches the history.
- [ ] Every tooltip shows what happens; localisation complete; no missing keys in the error log.
- [ ] Observer test run: no errors from this nation; behaves within the balance targets.
- [ ] Multiplayer test: no desyncs, no player-hostile forced outcomes.

## 13. Settled questions

Decided on 22 December 2026. The options and reasons are in
[decisions_for_1_0.md](history/decisions_for_1_0.md).

1. **States keep the real inequality of 1936**, balanced by catch-up and niches. A flatter start is looked at again
   only if the 1.0 balance runs miss the survival target for tiers 4 and 5 (section 3).
2. **The AI follows each state's history by default**, through its weights and the game's own chances, not a script.
3. **The base game alone is enough.** No content requires a paid expansion. An owned expansion's feature may add to
   the mod behind an expansion check, and each new check is tested in multiplayer.
4. **The shared tree came first** (0.2), then Texas's (0.7) and the other unique trees. Closed.
5. **A choice of historical or random AI waits until after 1.0.** It will use the base game's "historical focuses"
   setting, not a rule of the mod's own.

## 14. The shared-tree standard

Eighteen states have no tree of their own. Such a state is finished when it has, from its dossier: two to four starting spirits with
ways out; its agenda, disputes and movements; real leaders for each ideology it can reach, advisors and generals; three to six
historical events; and no errors in an observer run. The full checklist in section 12 stays the bar for unique trees.
`tools/audit_shared.py` measures this, and `tools/check.py` refuses a state that falls short of the hard requirements.
