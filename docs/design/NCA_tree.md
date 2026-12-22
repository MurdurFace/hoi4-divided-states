# The North Carolina focus tree

Status: **first version built on 22 December 2026, untested in game.** In data/focus/NCA.toml, with spirits in
data/ideas/NCA.toml and events in data/events/NCA.toml; the starting spirits, characters, machine and history events are
in data/ideas/start_NCA.toml, data/characters/NCA.toml, data/machines.toml and data/history/NCA.toml. Sources: the
dossier [docs/research/us/NCA.md](../research/us/NCA.md), cited as [NCA n] for its numbered sources. Rules:
[standards.md](../standards.md), [lore.md](../lore.md), [machines.md](machines.md).

North Carolina is tier 3, a member of the Southeastern Conference with the Chesapeake League as its alternative, with
the `join_bloc` agenda and the traits `machine` and `jim_crow`. It starts democratic under Governor Ehringhaus
(democratic 56, non-aligned 34, fascist 6, communist 4). Its regions are the Tobacco Piedmont (363, the capital), the
Mountains (1194), Charlotte and the Mill Country (1195) and the Coastal Plain (1196).

**The idea of the tree.** The state already pays its own teachers from its own tax [NCA 2][NCA 3], so it starts better
prepared than its neighbours. It also has no arms works, no shipyard and no steel, a mill country that struck in 1929 and
1934 [NCA 23][NCA 25], and a third of its people kept from voting [NCA 54]. The tree asks who runs the state (Shelby,
the tax revolt or worse), what the mills owe their hands, whether "progressive" means everyone, and which of two proud
neighbours to lean on.

## 1. What it keeps and what it replaces

The shared politics branch is replaced. The shared economy, military, foreign policy and agendas are kept, less Feed the
Organisation (the Organization has its own focuses) and Old Claims (replaced by The Washington District). 80 own focuses
and 40 shared ones make 120, the top of the standards' range. The four political paths, Hoey or McDonald, the compact or
the closed warehouses, the owners' peace or the loom law, the division, tanks or parachutes, Atlanta or Richmond, and the
park or the claim keep one game to about half.

## 2. The branches

| Branch | Focuses | Basis |
| --- | --- | --- |
| **The Old North State** (politics) | 29 | |
| The Primary of 1936 (democratic) | 10 | The three-way primary and runoff [NCA 7][NCA 8]; Hoey [NCA 9], McDonald, Bailey's manifesto [NCA 14]; Broughton's nine-month term, brought forward [NCA 51] |
| The Shelby Dynasty (non-aligned) | 6 | Gardner and his organisation [NCA 10]; Cannon and Love [NCA 30][NCA 31]; the consolidated university [NCA 16]; High Point, 1932 [NCA 10] |
| The Silver Legion (fascist) | 6 | Pelley, his fraud conviction and the "Christian Commonwealth" [NCA 17][NCA 18][NCA 19]; Reynolds as the bridge [NCA 12]. Written as a seedy takeover; mostly costs |
| Remember Gastonia (communist) | 6 | Gastonia, Ella May Wiggins and the 1934 strike [NCA 23][NCA 25][NCA 63]; Crouch [NCA 21]. Not before 1938 |
| **A Progressive State** (flavour) | 11 | The Durham Committee and Spaulding [NCA 59][NCA 60], 1898 [NCA 55], 1900 [NCA 54], Hocutt [NCA 58], the Eugenics Board [NCA 56], Burlington [NCA 26], Robeson County [NCA 61], the Qualla Boundary [NCA 62] |
| **Leaf, Loom and Chair** (economy) | 17 | Tobacco [NCA 28][NCA 32], textiles [NCA 30][NCA 31], furniture [NCA 29], Duke Power [NCA 33], the Coast Line [NCA 34], the Wilmington yard [NCA 47], Badin (section 3) |
| **Old Hickory** (army and air) | 12 | The 30th Division [NCA 37], Metts [NCA 35], Fort Bragg and the Board [NCA 39], Lee [NCA 43], Pope Field [NCA 41], Daniels [NCA 15] |
| **A Vale of Humility** (foreign) | 11 | Section 8: the division, the leaf belt, the mill country, the ceded western lands |

The entrenchment road carries only penalties beyond its 50 political power, and Strike Out the Literacy Test undoes it.
Every democratic leader here defended segregation in life, and Daniels's paper led the campaign of 1898; the texts say so.

**From general knowledge, not the dossier** (to be sourced before 1.0): the dates of ratification (21 November 1789) and
of the cession of Tennessee (1790), Hoey's dress, Reynolds's old Ford, the Eugenics Board's five members, Ella May
Wiggins's children, the 48-man test platoon, the fire direction centre (developed at Fort Sill, tested here at Bragg by
invention), Pinehurst, and the saying about the vale of humility. **Invented:** High Point's plywood wings, the Charlotte
shell shops, the Reynolds loan, the loom law, all the offers to neighbours and every end state.

## 3. Spirits

Starting spirits: The Guns at Bragg (kept), The Stretch-Out (now answered by either side of The Stretch-Out Question),
Two Carolinas (now ended by Strike Out the Literacy Test or a workers' government, or worsened by The Law of 1900 Stands),
and a fourth, **Three Cents on the Dollar**: research +3%, stability -3%, ended by Repeal the Sales Tax.

## 4. Events

Dated: The Silver Shirts of Asheville (10 February 1936, date invented), The Runoff (25 June 1936; a promise to repeal
the tax turns the AI towards McDonald) and The Old Gunner (13 March 1937, General Butner's death [NCA 42]). From focuses:
the Durham petition, the Burlington Six and the measuring of Robeson County, in life the work of a federal office under a
New Deal law and here a proposal to Raleigh. Offers: Old Hickory to Georgia, the Tobacco Compact to Virginia, South
Carolina and Georgia, and the Carolinas Compact to South Carolina.

The six events of the 0.9 library stay where they are, nine dated events in all, three over the standards' six. The 1941
shipyard event does not fire if the tree has built the yard, nor the 1942 airborne event after The First Parachute Platoon.

## 5. Budget

Factories: 7 from the shared economy, Burlington Rayon 1, the loom shops 1, the Wilmington dockyard 1 (10), and one more
on the communist path. Research bonuses: about 7 of the 11 on offer in one game. Claims: one route to the shared
prepared-claims spirit. On paper (tools/audit_trees.py) the AI takes about 6 factories by 1945, below the budget of 8 to
10 and close to Kentucky, Louisiana and Georgia.
