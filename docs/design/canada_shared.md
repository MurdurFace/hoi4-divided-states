# What every Canadian province shares

Status: **built on `dev/1.2` on 23 December 2026, not yet run in the game.** The plan is [canada.md](canada.md). This page is for whoever writes a
province: what already exists, and where the province's own content goes.

## What exists

- **A shared Canadian tree** (`data/focus/canada.toml`, 69 focuses). A province without a tree of its own uses all of it, and a breakaway or free city
  may too. It has four roots, and a province's own tree keeps whole branches of it with `[[include]]`:

| Root | Branch | Columns | In a province's own tree |
| --- | --- | --- | --- |
| `dsa_ca_the_suspension` | Politics, four short paths | 1 to 13 | Leave it out and write the province's own |
| `dsa_ca_the_provincial_books` | Economy: debt, works, power, plants. Up to 8 factories, one research slot | 17 to 27 | Keep it, or hide parts and replace them |
| `dsa_ca_the_military_district` | Militia | 32 to 38 | Usually keep |
| `dsa_ca_the_ottawa_question` | Mend Confederation or live without it | 44 to 50 | Usually keep. Hidden from Newfoundland |
| `dsa_ca_lg_plans_for_the_province` | After the war, 1944 to 1949 | 56 to 73 | Added to the nine provinces' own trees by `tools/content.py`: never include it by hand. Hidden from Newfoundland |

- **The bargain with Ottawa** (`data/world/canada.toml`, `data/events/canada.toml`). Nine provinces have a **standing** with Ottawa from 0 to 100, which starts at
  50 and falls by 1 a month until new terms are signed. Each may ask for a loan, ask for new terms, vote on leaving, or go back. Ottawa spends the Bank of
  Canada's gold ($180.5 million at the start) to hold provinces up, and can proclaim a new Confederation once five have signed. Leaving takes a province
  out of Canada, its wars and the Allies.
- **Two starting spirits:** *Confederation Suspended* (removed by either answer to the Ottawa question, or by new terms) and *Six Years of Hard Times*
  (removed by *Wages Paid in Money*). A province adds one or two of its own; four is the limit.
- **Ladders:** `dsa_ca_strengthen_government`, `_militia`, `_camps`, `_relief`, `_works` and `_primary` add a spirit that grows in three steps.
- **Words:** `[ROOT.GetDsaTheHead]` gives the governor, the premier or the government; `[ROOT.GetDsaTroops]` gives Guard, Militia or Troops.
- **Triggers and effects:** `dsa_is_province` (all ten), `dsa_ca_founding_province` (the nine under Ottawa), `dsa_ca_leave`, `dsa_ca_come_back`,
  `dsa_ca_raise_standing`, `dsa_ca_lower_standing`. The provinces are not state nations, so American leagues, movements and disputes between states
  do not reach them. Quarrels with a state across the border do (`data/foreign.toml`), through the province that holds the ground.

## Where a province's content goes

| File | Holds |
| --- | --- |
| `data/focus/<TAG>.toml` | Its tree |
| `data/ideas/<TAG>.toml` | Its spirits, the starting ones with `start_for` |
| `data/characters/<TAG>.toml` | Its people. A leader here replaces the one in `data/canada.toml` |
| `data/events/<TAG>.toml` | Its events, dated and otherwise |
| `data/world/<TAG>.toml` | Its own rule: decisions, monthly effects, scripted effects and triggers. The format is in `tools/pacific.py` |
| `docs/design/<TAG>_tree.md` | Its design note |

`data/canada.toml` has each province's start: regions, popularities, militia, stability, tier.

## Choices made while building

| | Question | Built |
| --- | --- | --- |
| S1 | Does Ottawa fight to keep a province? | **No.** It has one militia division and a police force. It can be generous or close the account |
| S2 | How many AI provinces should leave? | Two or three of nine by 1940, decided by standing and by each tree. In the 1.2a run none left, because every AI province asked until Ottawa signed. Now each one rolls at the start whether it means to leave (`dsa_ca_wary`: Quebec and Alberta 55 percent, Nova Scotia and British Columbia 45, Ontario and Saskatchewan 35, the rest 25). Such a province asks Ottawa for nothing and votes once its standing is under 35 or it has taken *A Province Apart*. In the 1.2b run the two that meant to leave reached that focus so late that they left in 1940 and 1943, so now they start on it early |
| S3 | What happens to a province's wars when it leaves? | They end, and it leaves the Allies |

## To look at in the first run

- Whether a province that leaves is really free, out of the Allies and at peace.
- Whether the provinces hold up in Canada's wars. An AI province follows Ottawa into any war it shares with Britain, within a month; a human one may
  decline. Leaving ends those wars with a white peace.
- How many provinces sign, leave and return, and when. The log has a line for every decision.
- The gold: it should fall while Ottawa is generous and never run out in the first year.
