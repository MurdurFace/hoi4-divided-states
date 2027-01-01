# Canada on the map

Status: **checked against the base game files (1.20) and built on `dev/1.2` and run in the game to February 1937, on 22 December 2026**
([the test](../testing/testing_1_2_map.md)). The cut made 23 new regions, 1221 to 1243, in `data/splits.toml`; the countries are in `data/canada.toml`.
The plan below is kept as it was written. Two things differ from it: Regina is map province 12663, not the 12603 of the base game's order of battle, and
the regional populations of Manitoba, Alberta, British Columbia, Newfoundland and northern Quebec are estimates, marked so in the file. This page answers one question for
[canada.md](canada.md): does the map have a piece for each province, breakaway and free city? City pieces marked "read from the
map" were placed by eye and need a check before the split is written.

## What the game already separates

| Base game regions (IDs) | Real place |
| --- | --- |
| 276 | Southern Ontario, with Ottawa and Toronto |
| 682, 866 | Northern Ontario; the far north of Ontario |
| 468 | Southern Quebec, with Montreal and Quebec City. Its file is misnamed "Nunavut" |
| 466, 860, 861, 862, 863 | The rest of Quebec |
| 465 | New Brunswick |
| 464 | Nova Scotia, with Cape Breton and Prince Edward Island |
| 467, 867 | Manitoba, south and north |
| 469, 865 | Saskatchewan, south and north |
| 470 | Alberta |
| 473, 471 | British Columbia, south and north |
| 740, 739 | Vancouver Island; Haida Gwaii |
| 864, 472, 683 | The Yukon; the Northwest Territories, west and east |
| 331, 332 | Newfoundland; Labrador. **Britain owns both,** with a Canadian claim (core) |

## New regions needed

New IDs continue after 1220, the last one the mod uses.

| New region | Cut from | Map province | For |
| --- | --- | --- | --- |
| Prince Edward Island | 464 | 4360 | The province. The piece may also hold the Magdalen Islands, which are Quebec's |
| Cape Breton | 464 | 4430 | Breakaway |
| Halifax | 464 | 7361, with the naval base | Free city |
| Ottawa | 276 | 3778 and perhaps a neighbour | The federal capital |
| Toronto | 276 | 3775 and neighbours | Free city |
| Windsor | 276 | 9667, read from the map | Free city, facing Detroit |
| Montreal | 468 | 4345 | Free city |
| Quebec City | 468 | 12149, with the naval base | Quebec's capital, once Montreal is separate |
| Winnipeg | 467 | 4872 | Free city |
| Vancouver | 473 | 1408 | Free city |

Northern Ontario, Vancouver Island and Labrador need no cut. Acadia needs New Brunswick's north and east coast separated from the Saint
John valley. Red River needs a decision about its ground, after the research.

## Problems found

1. **Newfoundland is not Canada's.** It cannot simply start under Ottawa: the game gives it to Britain, as history did.
2. **Population is misplaced.** 468 holds 2.4 million recruits' worth of people and 276 has 3.1 million, but Saskatchewan's is a round 800,000
   and most of the Quebec regions are guesses. The dossiers' census figures should replace them.
3. **Saskatchewan's only city is Saskatoon.** Regina, the capital, has no victory point and must be added. Calgary, Hamilton, London and
   Sydney are missing too.
4. **Alberta has no oil** in the base game, though Turner Valley was producing. The figure comes from its dossier.
5. **Subjects of a subject.** The effect that makes a subject has an option to keep the subject's own subjects (`keep_subjects`),
   used by the Australian tree. Whether ten of them behave at the start can only be learned in the game.

## Tags

Free in both the base game and the mod: `ONT`, `ABA`, `SKW`, `MNB`, `BCL`, `NVS`, `NBR`, `PEI`, `NFL` for the provinces, and `ACA`, `RRV`,
`NOT`, `CBR`, `VIS`, `CSD`, `MTL`, `TOR`, `VCV`, `WIN`, `WND`, `HFX` for the rest. `QUE` already exists in the base game as Quebec and should be used.
