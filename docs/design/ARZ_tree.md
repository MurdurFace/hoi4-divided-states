# The Arizona focus tree

Status: **first version built for 1.6, run in five short games and one full one** (section 7). The tree is in data/focus/ARZ.toml, its spirits in data/ideas/ARZ.toml, its events
in data/events/ARZ.toml and its wars in data/world/arizona.toml. Source: the Arizona dossier
[docs/research/us/ARZ.md](../research/us/ARZ.md), cited as [ARZ n] for its numbered sources and "ARZ section n" for its
sections. Rules: [standards.md](../standards.md), [lore.md](../lore.md).

## 0. The idea of the tree

Asked for by a player on Steam on 24 December 2026: an expansionist Arizona, with copper, citrus and the entire Colorado
River watershed. The history leans that way already. Arizona refused the river compact of 1922 until 1944 [ARZ 47], and in 1934
its governor sent the Guard and two ferryboats to stop California's dam [ARZ 2][ARZ 29]. That the whole watershed is
rightfully Arizona's is **invented**, and the tree is written in the voice of a government that believes it.

The dossier judged the state too small for a full tree in the first release. It is a small state still: tier 4, one factory
and four regions. The tree gives it a long, hard road to being a large one.

## 1. What Arizona keeps and what it replaces

| Shared area | For Arizona | Why |
| --- | --- | --- |
| Politics | **Replaced** by Phoenix: four paths, the democratic one ending in a choice of governor | ARZ section 2 |
| Economy | **Kept**, less Reopen the Mines; Copper hangs off it, Water and Oranges stands beside it | |
| Military | **Kept**; the Desert Guard hangs off it | |
| Foreign policy | **Kept**, less Old Claims | replaced by The River |
| Agendas | **Kept** | Arizona's agenda is `expand` |
| The Mountain West branch | **Gone** for Arizona | its four Arizona focuses were rewritten here |

Size: 69 focuses of its own, 124 seen, about 55 done by 1945 in the audit's estimate, with about 8 factories.

## 2. The branches

| Branch | Focuses | What it asks | Basis |
| --- | --- | --- | --- |
| Phoenix | 25 | Moeur or Osborn; Lewis Douglas and the mine owners; the Loyalty League; the miners' councils | ARZ sections 2, 5, 9. The governments are invented |
| The River | 14 | **Half a River** (a compact with California, our half of Hoover Dam's powerhouse, a commission of the basin) or **The Whole Watershed** (section 3) | [ARZ 43][ARZ 47][ARZ 49] |
| Water and Oranges | 9 | Oranges or cotton; a wage for the pickers or cheap hands; the canal to Phoenix, after either road on the river | Salt River Project [ARZ 44], Goodyear's cotton [ARZ 41], citrus [ARZ 30a] |
| Copper | 8 | The company digs, or the state buys at eight cents. Either way ends Five-Cent Copper; a further focus ends the Copper Collar | [ARZ 12][ARZ 23][ARZ 52] |
| The Desert Guard | 7 | The 158th; Luke Field; the 25th Infantry as part of one army, or kept apart at a lasting cost | [ARZ 37][ARZ 38][ARZ 45] |
| Who Is an Arizonan? | 6 | *Porter v. Hall*, the Navajo council, the trains to Mexico, Bisbee, the schools and the marriage law | ARZ section 9 |

Hearts of Iron has no copper. The base game shows Arizona's as steel, so Morenci adds steel, and brass and wire pay in a
military factory and in trade.

**Cheap Hands** pays at once (75 political power, fewer consumer goods factories) and sends its bill about a year and a half
later: raise the wage after all, or lose the crop for two years (event 15).

**Not sourced in the dossier, from general knowledge, to be checked:** Taft and the recall of judges; Hunt's white pyramid;
the capitol's dome, painted the color of copper; the Grand renamed the Colorado in 1921; the wagons lowered to the river in
Utah; the grove country under Camelback; the ballpark at Warren; the Copper Queen Hotel.

## 3. The wars for the river

No focus takes territory. Each focus sets a flag that opens decisions in **The Colorado River**; a decision costs 50 political
power and 2% stability, and gives a claim and a war goal on whoever owns the region then. A player has a year to use it. The AI
goes to war at once, and only on a country clearly weaker than itself.

| Focus | Regions | Not before |
| --- | --- | --- |
| Both Banks | Clark County (Nevada); the Colorado Desert (California) | July 1937 |
| Where the Gila Rises | Lower Rio Grande (New Mexico) | July 1937 |
| The Canyon Country | Central and Southern Utah; Carbon County and the Uinta | 1938 |
| Up the Green and the Grand | the Western Slope (Colorado); Rock Springs and the West (Wyoming) | 1939 |
| A Door on the Gulf, once Mexico has refused a lease | Sonora; not needed for Greater Arizona | 1938 |

**Bring the Water** turns a region won into a core with one more factory, once its people have settled down (compliance above
35). Owning all seven opens the last focus, **Greater Arizona**: a new name, and a lasting spirit.

**The Navajo Nation is never claimed.** The San Juan and the Little Colorado cross it, but the condition for Greater Arizona
leaves its two regions out, and the tree offers a treaty in place of a claim: grazing land, the vote and a guarantee (events 7
to 9). An Arizona that attacks it by other means gets nothing from this tree for doing so.

Between AI countries the usual rules on wars outside disputes hold ([dynamics.md](dynamics.md)): long stalemates end, and a
winner keeps two regions at most.

## 4. Events

1 to 3 the offer to California; 4 to 6 the pier on the Gulf; 7 to 9 the treaty of Window Rock; 10 to 12 the bill for Los
Angeles; 13 the map, sent to the neighbors; 14 Greater Arizona, sent to the neighbors; 15 the pickers' strike; 16 the ferries
sail again in the spring of 1936. The dated events of data/history/ARZ.toml stay; the compact of 1944 no longer comes to a
government that has claimed the watershed.

## 5. Choices for the user

1. Is the claim on Sonora wanted? It is outside the seven regions, and Mexico is a much larger country.
2. Should Greater Arizona need all seven regions, as now, or five of them?
3. The AI takes the watershed road a little more often than the treaty. Its wars are limited to weaker countries.

## 6. When this branch meets 1.5

Arizona needs an entry in data/start_screen.toml, which this branch does not have yet, like the other new trees of 1.6. The
name Greater Arizona can then move to a `[[name]]` in data/world/arizona.toml.

## 7. Tests

24 December 2026, five games to April 1936 with the focuses forced: the watershed road, and the treaty road under each of the
four governments. No script errors from Arizona's files.

- Every claim gave its war. With all seven regions handed over, Bring the Water made each a core with a factory, and Greater
  Arizona took its name.
- California signed the river compact once in four; Mexico leased the pier four times in four; the Navajo Nation signed three
  times in four.
- The forced Loyalty State fell within a week, because the base game turns a government out when over half the country backs
  democracy. The real focus needs 30% support or a fascist government. The spirit of the fallen government stayed behind.
- Since then a fascist Arizona can no longer take the focuses that repair the vote, the trains, Bisbee, Huachuca and the treaty
  with the Navajo. Script checks only.

The same evening, one full game (1.6az) to February 1945 with historical AI off. No Divided States line in the error log.

- Arizona finished 51 focuses, 20 of them its own, against 51 for Utah and Kansas and 50 for California.
- It chose the treaty, and California refused. California then took the Parker Dam dispute by war in February 1938.
- Arizona joined the Allies in April 1939 and was overrun in November 1939 and again in May 1943. It owned its four regions
  at the end, with 15 civilian and 13 military factories and no divisions.
- Its political power sat between -255 and -500 from January 1940. That is not the tree: the base game charges up to 200 for
  each truce broken by joining a war, and other states in the Allies paid it too.

Not seen yet: the AI on the watershed road, the claims' dates and strength limits at work, a river war fought to its peace
conference, and the tree and its texts on a screen.
