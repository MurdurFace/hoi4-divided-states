# The other half of the map: regional branches (1.6)

Twenty-three states had no focuses of their own until 1.6. Each now has a home: a regional branch on the shared tree, or a
tree of its own. Facts come from the dossiers in [../research/us/](../research/us/); the numbers in brackets are their
sections. What a focus lets a government do is invented for the mod, in line with [../lore.md](../lore.md).

## 1. Who lives where

| Home | States | What the branch is about |
|---|---|---|
| New England | Maine, New Hampshire, Vermont, Rhode Island, **Delaware** | Small states whose mills are closing beside a neighbour who could run them |
| The Plains | Nebraska, Iowa, North Dakota, South Dakota | Who carries the debt on a farm in a drought, and who sells the wheat |
| The Mountain West | New Mexico, Colorado, Wyoming, Nevada, Idaho, **Oregon** | Who owns what the Union left behind: rivers, metals, range and dams |
| The Deep South | South Carolina, Mississippi, Arkansas | Land and the vote: whether half the people are citizens |
| Trees of their own | Maryland, Florida, Connecticut, Kansas, Arizona | Section 7 |

The list was checked against `data/focus/`: these are the state nations without a file there. The Navajo Nation and Alaska
use the shared tree too, but they are not among the 23, and Alaska belongs to 1.5.

**What does not fit.**

- **Delaware** belongs to no region. Its dossier material is one company, a river fort and relief left to charity. It is
  housed with the small states of New England because it shares their question, how a very small state stays one, but the
  mill focuses are hidden from it and it has a branch of its own instead: whether to tax the du Ponts or lean on them.
- **Oregon** is neither mountain nor desert. It is housed in the Mountain West because its great question is the same one,
  public or private power from a river, and because the 41st Division tied it to Idaho and Wyoming. Its timber is its own.
- **Arkansas** is half hill country, and Mississippi and Louisiana pull it both ways. The Deep South branch is about the
  plantation delta, which is the half that decided its politics.
- **Nebraska, Iowa and Kansas** could each carry a tree. Kansas got one, and left the Plains branch. Nebraska is the next
  candidate.

## 2. How a branch works

- It stands at the right of the shared tree, columns 88 to 108. No state sees two, so the four use the same columns. In
  `data/focus/shared.toml` a focus has `region = "plains"`, and one for particular states has `tags = ["NEB"]` as well.
  `tools/content.py` turns both into an `allow_branch`.
- **Two forced choices.** The first is the region's great question; the second is how the state deals with its neighbours,
  and in the Deep South who may vote. Each side has its own spirit and its own follow-ups. Two states of one region can
  therefore end up unlike each other in four ways.
- **A row for each state,** four focuses that name what it has and pay in what it has. For Vermont, South Dakota,
  Nevada, Oregon, Delaware and Mississippi the row has a forced choice of its own.
- **The test: could a player take everything worth having? No.** The choices are mutually exclusive and cannot be undone
  (the closed rolls of the Deep South can, at a price). A state sees 22 or 23 regional focuses, Delaware 18, and can finish
  about 18 of them. It sees about 100 in the whole tree and on paper finishes 56 by 1945.
- **Money is not the prize.** The shared economy already gives about seven factories, near the top of the budget for tiers 4
  and 5 ([../standards.md](../standards.md) section 3). A regional branch gives one factory on either side of its first
  choice and at most one more in a state's own row, and otherwise spirits, movements, research, experience and
  infrastructure. Its 22 focuses compete with the shared ones for time, so on paper these states now finish with 7 to 9
  factories where they finished with 9 before. They no longer run out of focuses before 1945.
- Some focuses are a second way out of a starting spirit, for the states whose shared way out made little sense.

## 3. New England

**The empty mills.** Textile work had been leaving for years, and the Amoskeag closed on Christmas Eve 1935 [NWE 3, 6].
*Let the floors* follows what Amoskeag Industries did: many small tenants under one roof. *Keep the looms running* pays the
old employers to stay, and brings the unions in. **Boston.** *A chair at Boston's table* takes the small state into the
region's councils; *nobody's county* keeps it out. The governors really did found a standing conference in 1937 [NWE 5]; meeting earlier
is the lore's idea.

Own rows: Maine (Bath, Kittery, the northern woods), New Hampshire (the shoe towns, Winant), Vermont (Springfield's machine
tools, and Aiken's farmers against marble and power, a third choice), Rhode Island (Newport, the textile strike's dead),
Delaware (the du Pont question, neoprene, schools, Fort DuPont).

## 4. The Plains

**The farm debt.** *The farmer keeps the farm* makes the moratorium permanent, as the Farm Holiday asked [IOW 5, NEB 5];
*the note is good* pays the creditors and keeps the state's credit, as Landon's Kansas did [KNS 5]. **The wheat.** *A pool of
the wheat states* takes up the embargo that failed in 1933 for lack of partners [NDK 5]; *sell to whoever pays* does not wait for them.

Own rows: Nebraska (one house, public power, the Platte),
Iowa (the granary, tractors, a machine that counts), North Dakota (the state bank and mill, the reservations' bottomland),
South Dakota (Homestake's gold, the treaty of 1868).

## 5. The Mountain West

**Who owns it.** The Union's land, dams and leases fall to the states that hold them. *The state is the landlord* keeps
them public; *lease it to those who can dig* gives them to the companies. **The river.** *A compact of the rivers* against
*what falls here is ours*: the interstate decrees have no court behind them [WYO 8, CLR 8].

Own rows: New Mexico (Goddard, potash, Gallup), Colorado (molybdenum, the tunnel,
Ludlow), Wyoming (Teapot Dome, Fort Warren), Nevada (the dam, Hawthorne), Idaho (silver, Morrison-Knudsen, a road north),
Oregon (Bonneville, the timber workers).

## 6. The Deep South

Written under [../lore.md](../lore.md), "Portrayal of sensitive history".

**The land.** *A contract in writing* gives tenants a written lease, a court and the right to join the Southern Tenant
Farmers' Union, which was integrated [ARK 5]. *The planter's settlement* leaves the landlord in charge of the books.
**The vote.** *Open the rolls* begins the end of the poll tax and the white primary. *Keep the rolls closed* is the old order's own
programme. It is playable because it was real, and it is a loss on every line: a lasting spirit that costs manpower,
stability and output, no factory, no manpower, no political power, a stronger civil rights movement and envoys who are no longer received. The
AI nearly never takes it. The spirit cannot be bought off cheaply either: the way back is a longer road through the same work.

The reform side costs stability at first and is opposed, because it was. It pays slowly: the franchise spirit, then
workers who stay.

Own rows: South Carolina (the Santee, Honea Path, Charleston), Mississippi (factories bought with bonds, and whom they
hire; Camp Shelby; the levees), Arkansas (bauxite, the Peacher case, the river).

## 7. Trees of their own

Chosen for strength, for what their dossiers hold, and for being different from trees that exist.

- **Maryland** ([MRY_tree.md](MRY_tree.md)), tier 3: Sparrows Point, Middle River and Aberdeen beside a capital that has lost its country.
- **Florida** ([FLA_tree.md](FLA_tree.md)), tier 4: the Navy's flying school, no income tax and a door to the Caribbean.
- **Connecticut** ([CNT_tree.md](CNT_tree.md)), tier 3: the continent's gun shops and its submarine yard, between New York and Boston.
- **Kansas** ([KNS_tree.md](KNS_tree.md)), tier 4: the only solvent state, with the Army's staff college and Wichita, and its
  western third blowing away.
- **Arizona** ([ARZ_tree.md](ARZ_tree.md)), tier 4: copper, oranges and a claim to the whole Colorado River. Asked for by a player.
