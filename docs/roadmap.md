# Roadmap

What is planned, and what has shipped. The change notes for each release are in [workshop/changelog.md](workshop/changelog.md). How the
releases up to 1.7 were planned and tested is kept in [history/roadmap_to_1_7.md](history/roadmap_to_1_7.md).

## Next

| Release | Theme | What is in it |
| --- | --- | --- |
| **1.8** | The long game | Something to do after 1945: a contest over who is the Union's heir, the end of the war economy, late focuses and yearly programs. American states may rally against an overseas power that lands an army, or that a state brings in as its guest ([design/common_front.md](design/common_front.md)). In testing ([testing/testing_1_8.md](testing/testing_1_8.md), [testing/testing_world.md](testing/testing_world.md)) |
| **After 1.8, not yet numbered** | Foreign focuses without America | Base game focuses of other countries that lead nowhere because America is gone, China, Britain and the Philippines first. Still to be planned. The list with a proposed fix for each is [research/foreign/world_audit.md](research/foreign/world_audit.md) |
| **2.0** | The Caribbean | Puerto Rico, Cuba, Hispaniola and the Canal |

**Base game updates come first.** Paradox has announced *The Giant Wakes*, an expansion for the first quarter of 2027 that reworks the United
States, Canada and the Caribbean. Its free patch changes files this mod replaces, so a compatibility release follows it, whichever version is due then.

## Under consideration

- A tree of its own for Nebraska, the first of the eighteen states that share one.
- A narrow, costly path to a revived Confederacy, within the portrayal rules of [lore.md](lore.md).
- Border skirmishes, an all-volunteer army, and a Union founded at Philadelphia.
- Portraits for people who still have none.

## Not planned

A full rebuild of Mexico, navigable Great Lakes, and a ship-by-ship fleet list. The wartime removal of Japanese Americans and Japanese Canadians needs a
careful review of its own before anyone writes it.

## Released

| Release | Theme | Date |
| --- | --- | --- |
| 1.7 | New breakaways, federations that can split, leagues and peace conferences led by players | 27 December 2026 |
| 1.6 | Focuses for the 23 states that had none, real officers and unit names | 26 December 2026 |
| 1.5 | Alaska, Hawaii, Guam and Samoa | 25 December 2026 |
| 1.4 | Europe and Latin America react to the collapse | 24 December 2026 |
| 1.3 | Local companies | 23 December 2026 |
| 1.2 | Canada's provinces and their breakaways | 23 December 2026 |
| 1.1 | Japan, China and the Philippines react to the collapse | 23 December 2026 |
| 1.0 | The lower 48, finished | 22 December 2026 |

## Release policy

- A new second number (1.7 to 1.8) brings new systems and gets full observer games. A third number (1.7.3) is for fixes.
- Every release passes `tools/release.py`. The steps are in [workshop/releasing.md](workshop/releasing.md), the test records in [testing/](testing/).
