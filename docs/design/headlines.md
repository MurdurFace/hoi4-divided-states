# World News for North America

The base game's World News reports Europe and Asia. Until 1.2.1 nothing that happened on this continent appeared in it: Texas could
be annexed and a player in Oregon would find out from the map. This adds pop-ups for the biggest moments only.

The texts, pictures, buttons and thresholds are in [data/headlines.toml](../../data/headlines.toml). The script that fires each one
is in [tools/headlines.py](../../tools/headlines.py).

## 1. What is news

| Kind in the log | When | How often | Called from |
| --- | --- | --- | --- |
| `annexed` | A state is taken by force: the first one in the game, any large state, and Washington | Once for the first; once for each large state and for Washington | `on_annex` |
| `federation` | A bloc's first member enters its leader's new nation | Once per federation, never for later members | `dsa_federation_grows` |
| `union` | Washington proclaims the Union restored | Once | the decision in `tools/federal.py` |
| `congress` | A Continental Congress names the Union's lawful heir (1.3) | Once, unless that heir is gone and another Congress is called | the decision in `tools/long_game.py` |
| `claim_war` | A claimant goes to war with a rival over the Union (1.3) | Each time | event `dsa_long_game.4` |
| `province` | A Canadian province leaves Ottawa | Once per province | `dsa_ca_leave` |
| `country` | Part of a province becomes a country, or British Columbia becomes Columbia | Once per country | `dsa_br_release_*`, `dsa_csd_proclaim` |
| `giant` | One power outgrows the rest | Once per country, and not if its founding as a federation was news | the monthly check in `tools/federation.py` |
| `takeover` | A large state loses its elections to the far right, a revolution or rule by decree | Not again for the same kind of rule within two years, unless another came between | `dsa_agenda_after_seizure`, and the focuses and events that end elections |
| `bloc_war` | A bloc of five or more goes to war | Not again for the same leader within two years | weekly check |
| `world_war` | A bloc of three or more is at war with a great power that is itself fighting another | Once per bloc | weekly check |
| `landing` | An overseas army holds American ground and the country invaded calls for help | Once | `dsa_front.1`, the event of the common front |

**Large states** are New York, Pennsylvania, Illinois, Ohio, Texas and California: those with more than five million people in the
census of 1930. The first list was New York, Texas, California and Illinois. Pennsylvania was larger than three of those four and Ohio
larger than Texas, so leaving them out would have been hard to explain to a player.

The texts are written as news stories ([writing_standard.md](../writing_standard.md), section 3), rewritten for 1.6. A story has a dateline only
where the city is certain: Washington, Honolulu, and the capitals of the six large states and the provinces (`[datelines]`). The story of a
far-right seizure has none, because it comes from people who crossed the state line and not from the state's own papers.
Titles drop the article, and stay short because a country's full name can be long.

## 2. What is not

- Any other annexation. A game can have twenty, and most are states entering a federation or the Union by consent.
- A state that joins a nation by consent. The rule that does it sets `dsa_hl_by_consent` around the annexation, so that `on_annex`
  does not mistake it for a conquest.
- A member that follows its bloc into a war. The leader alone speaks for the bloc.
- Secessions within a state (Jefferson, Absaroka and the others), and a Union proclaimed in Columbus. Neither was on the agreed list.

## 3. How they are fired

Each is a scripted effect that the existing rule calls at the moment it already logs. It changes nothing about the rule. The countries
in the text are saved as event targets first, and the pop-up is fired at once, because a country that has just been annexed may not
answer to its name a day later.

`news_event` with `major = yes` reaches every country from a single firing. The buttons differ by reader, and each reader sees one:
the first in the list that fits. They have no effects, so the AI's choice does not matter.

For a seizure of power the text uses the plain name of the state, since the new government has just changed the official one.

A state's own focus tree can end its elections. The generator refuses to run clean if a large state's file does that without calling
`dsa_hl_takeover` on the next line.

The headline replaces two older reports, so that nobody reads the same news twice: the one on the Union's proclamation is gone, and
the one on a federation now comes only for the second member and those after it.

## 4. How many

The target is fifteen to twenty in a game that runs to January 1945. Counting the same moments in the logs and autosaves of ten earlier
runs gives 10 to 24, about 16 on average. The count is an estimate where a run left no log line: seizures by focus are read from
changes of government, and wars between blocs from monthly autosaves.

Each firing logs `headline <kind> about <TAG>`. `tools/score_run.py` counts them by kind, and fails a run in which one that should come
once came twice.

If there are too many, raise `bloc_members` first: wars between blocs vary most from game to game.

## 5. To check in the game

- The names in the title and text when the subject has just been annexed.
- That the pop-up for a federation comes once and that no annexation headline comes with it.
- That a bloc's war gives one pop-up and not one for each member.
- The pictures, and that the longest text fits the window.
