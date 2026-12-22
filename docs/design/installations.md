# Inherited federal installations

Status: **first version built (0.10), untested in game.** A shared mechanic from the table in
[standards.md](../standards.md) section 9, built by tools/installations.py from data/installations.toml. Used by every
nation that holds one, on the shared tree or its own; Pennsylvania's tree is the first to build on it
([PEN_tree.md](PEN_tree.md) section 2.9).

## The idea

The lore leaves the Union's property where it stood: regular units went to whichever state could pay them, ships
stayed in their home ports, and the yards, arsenals, posts and depots passed to the states they stood in
([lore.md](../lore.md), "What happened to federal assets"). Washington wants some of them back (its property register,
data/washington.toml, and [FED_tree.md](FED_tree.md)). The states have a plainer question: the federal payroll has
stopped, and somebody has to decide whether to pay the men at the gates.

## How it works

- **Twenty-nine installations** in data/installations.toml, one or more for each of the fifteen nations with the
  `federal_installation` trait. Each names its state, the nation holding it in 1936 (checked against
  data/nations.toml) and, where there is one, the matching entry in Washington's property register.
- **Kinds** set the numbers: navy yard, naval base, arsenal, army post, depot and air station. Each has a reopening cost
  in political power, an upkeep (a daily political power cost and consumer goods) and what it gives while it runs
  (dockyard or military factory output, experience gain, fewer air accidents, lower supply use). An installation may
  replace its kind's gifts, as the Middletown Air Depot does.
- **Every installation starts on care and maintenance**: no cost and no use. The lore's collapse stopped the federal
  payroll, and starting them all running would have charged every holder at once.
- **Decisions** (category Federal Installations, shown to any country controlling one): **Reopen** (the kind's
  political power; then upkeep), **Lay Up** (free; the same nation cannot reopen it for 180 days) and **Strip** (25 PP;
  a one-off of stores, equipment or experience, and it can never be reopened). Running, laying up and stripping are
  the whole choice: pay for the use, save the money, or cash it in.
- **One dynamic modifier**, Federal Installations, sums the upkeep and gifts of every running installation a country
  controls. It is recalculated whenever one opens or closes and every month, so a captured installation's cost and use
  pass with its state: the conqueror inherits it, as the states did.
- **Focuses and events** call `dsa_fi_open_<id>` to reopen one without the political power, and the shared Seize the
  Federal Installations calls `dsa_fi_seize`, which reopens every idle installation the state holds that has not been
  stripped. Scripted triggers `dsa_fi_running_<id>`, `dsa_fi_holds_any` and `dsa_fi_runs_any` are there for trees.
- **The AI** reopens when it has the political power to spare, more readily at war or under world tension, lays up
  when its political power goes negative in peacetime, and strips installations it cannot run at war or that it took
  from someone else.

## Numbers (starting values for observer tests)

| Kind | Reopen | Upkeep | Gives | Strip |
| --- | --- | --- | --- | --- |
| Navy yard | 75 PP | 0.10 PP a day, 2% consumer goods | +10% dockyard output, +10% naval experience | 60 PP |
| Naval base | 50 PP | 0.08 PP a day, 1% consumer goods | +15% naval experience | 40 PP |
| Arsenal | 50 PP | 0.05 PP a day, 2% consumer goods | +5% military factory output | 1,500 infantry and 150 support equipment |
| Army post | 50 PP | 0.05 PP a day, 1% consumer goods | +10% army experience | 1,000 infantry equipment, 10 army experience |
| Depot | 25 PP | 0.03 PP a day, 1% consumer goods | -5% supply consumption | 200 support and 500 infantry equipment |
| Air station | 50 PP | 0.05 PP a day, 1% consumer goods | +10% air experience, -10% air accidents | 15 air experience |

## Not built yet

- **Handing an installation back to Washington** for legitimacy, for a Compact member; and Washington's own use of
  installations it recovers through Restore Federal Property.
- **More sites.** The list follows Washington's property register and the trait; dossiers name more (West Point and
  Watervliet in New York, Carlisle Barracks in Pennsylvania), to be added as their trees are written. California's
  tree added Mare Island, the Presidio of San Francisco, Benicia Arsenal and March Field; Virginia's added Fort
  Monroe, Quantico and Fort Myer; Massachusetts's added Springfield Armory and Fort Devens; New Jersey's added
  Picatinny Arsenal, Lakehurst and Camp Dix. Named by their trees but not listed yet: Fort Sill, Jefferson Barracks,
  Maxwell Field, Fort McClellan, Fort Harrison, Fort Lewis, Ogden Arsenal and Fort Douglas.
- **Ships in the yards.** A reopened yard could finish the hulls on its ways; for now it gives only output.
