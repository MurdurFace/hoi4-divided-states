# Truces in a crowded continent

Built on 24 December 2026 for 1.5. Rules in `data/truces.toml`, script in `tools/truces.py`, spirit in `data/ideas/truces.toml`.

## The problem

After a peace, two countries have a truce for 180 days. Neither can declare war on the other, but either can still join a war
against the other, and the base game then charges up to 200 political power for each truce broken. A great power in the base game
rarely holds more than a few truces. A state here can hold twenty: our own peaces end a war for a whole league at once, and
the enemy may be a league as well. In run 1.6az thirteen states were called back into the world war a week after such a peace,
and paid for years. In run 1.5f nineteen American states broke 4 to 20 truces each, and four of them owed more than 400.

## What the AI does

Test games (Britain and eight states make peace with Germany, then Britain fights on) showed that the charge does not restrain
the AI at all: at 200 and at 10, the same eight states went back to war at the same hour. It falls after the decision. So the
charge punished states for something they had never weighed.

| Tried | Went back to war |
| --- | --- |
| The base game's charge of 200 | all eight |
| A charge of 10 | all eight |
| `dont_join_wars_with`, against Britain, Germany or every ally, up to 99,999 | all eight |
| The right to decline a call to war | all eight |
| Refusing calls from Britain | all eight (the Canadian provinces called them) |
| No wish to join any ally's war (`ai_join_ally_desire_factor`) | none, but a state would not defend its own league |
| Refusing calls from every ally | none |

## The rules

For every state, Washington, every province and every breakaway:

1. **The AI keeps its truces.** While its alliance is at war with a country it has a truce with, it refuses calls to arms. When
   the truce runs out it answers them again.
2. **A Broken Word.** Joining a war against a country under truce, for a player or an AI, brings a year of less stability, war
   support, political power and trade, and the wronged country's anger. A second breach renews nothing and adds nothing within
   30 days. A state is half as likely to enter the federation of a leader that broke its word. A subject, which has no say, is
   not blamed, and neither is the side that was already fighting.
3. **A truce kept** brings 2% stability and 15 political power, at most once in 180 days, and goodwill on both sides.

The first full games found three gaps, closed on 25 December 2026:

- **Blame.** A country joined the war if it was not yet fighting an ally of the other side. The first rule blamed eight states when
  Germany joined Virginia's war against them (run 1.5k).
  Now a breach is judged an hour after it happens, because a state that joins an alliance is at war before the game counts it as a
  member (run 1.5n). The side that attacked, or that was not yet fighting an ally of the other, is blamed.
- **New allies.** The list of refused allies is renewed the hour anyone joins a faction, not only weekly. A new member's call ended
  five months of refusals by Missouri (run 1.5k).
- **New leagues.** A country also refuses whoever is at war with its truce partners, ally or not. New York had truces with 45
  countries, joined Romania's league against them, and was at war at once (run 1.5j).

An AI state may still join an alliance that is at war with its truce partners. Telling it not to want to (`diplo_action_desire` and
`diplo_action_acceptance` with `join_faction`) only delayed eight of eight forced states by some weeks. It is left as a choice with a
price: A Broken Word.

The charge itself is a define, which the game reads once for the whole world. It is now 10 instead of 200. The great powers'
AI does not weigh it either, so what changes for them is what they pay, not what they decide.
