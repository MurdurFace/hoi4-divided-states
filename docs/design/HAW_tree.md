# The Hawaii focus tree

Status: **first version built, untested in game.** Built for 1.5 from the plan in [hawaii.md](hawaii.md) (its newest version is on
the branch `claude/hawaii-confederation`). Sources: [HAW.md](../research/us/HAW.md) and
[HAW_land.md](../research/us/HAW_land.md), cited as [HAW n] and [land n]. Rules: [standards.md](../standards.md),
[lore.md](../lore.md). Most of the ideas are the_metal_waffle's.

| What | Where |
| --- | --- |
| Map: four regions, 629 and 1244 to 1246 | [data/splits.toml](../../data/splits.toml) |
| Food, trust, power, warnings, the moving modifier | [data/islands/HAW.toml](../../data/islands/HAW.toml), built by [tools/islands.py](../../tools/islands.py) |
| The monthly count, governments, risings, decisions | [data/world/HAW.toml](../../data/world/HAW.toml) |
| The tree, spirits, events, characters | data/focus, data/ideas, data/events, data/history, data/characters: `HAW.toml` in each |
| The outer islands' movement and the Hilo Kingdom | [data/movements.toml](../../data/movements.toml), [data/secessions.toml](../../data/secessions.toml) |
| The Converted Patrol Craft | [tools/patrol_craft.py](../../tools/patrol_craft.py) |

## 1. The famine

The islands need 100 food. They start with 35 grown at home [land 4] and 20 by ship (invented). A war with Japan halves the
ships. The Stockpile starts full, a year for a careful country, and falls each month by a sixth of the gap. At nothing, the
gap decides which spirit follows: Short Commons (above 0), Hunger (above 15) or Famine (above 35). When the fields reach 100,
Hawaii feeds itself for good, and the confederation opens.

The way out is land, ships or a patron. Decisions turn cane to food, pay passages home for people who ask to leave (nobody is
sent), and offer Pearl Harbor to the Coast, Britain or Japan. Whoever governs the other country answers.

On paper, by focuses alone, the median AI game closes the gap in the middle of 1938 and one in ten is still short in 1940.
Decisions and a patron come on top. That is close to the plan's target, "most by the end of 1938".

## 2. The five interests

| Interest | Trust | Power | Trusted, it gives | Its power rests on |
| --- | --- | --- | --- | --- |
| Sugar companies | 60 | 62 | consumer goods, trade | cane land: falls as fields go to food |
| Garrison | 45 | 75 | the army | the Stockpile |
| Statehood supporters | 60 | 50 | stability, political power | a Union or a Coast to join |
| Royalists | 40 | 35 | stability, recruits | the outer islands and the fields |
| Unions | 35 | 35 | building, dockyards | the fields |

Trust moves the modifier by up to three steps, up or down, and power makes the step larger. An interest with power above 59
(the sugar companies: 49, as every new field costs them some) and trust below 25 gives a warning of 120 days. Then:

- **the companies, the garrison or the unions rise**, a civil war on the islands they hold. They take more of the army the
  stronger they are; interests that trust the government keep theirs at home. The player may refuse and pay in stability;
- **the royalists do not march.** Their despair feeds the Outer Islands movement, and the outer islands leave as the Hilo Kingdom;
- **the statehood supporters walk out** of their offices. A civil war for a union that does not exist seemed wrong.

The interests are interests and not peoples (the plan's rule). No text ties one to a race.

## 3. The tree (78 focuses, with the shared economy, Guard, foreign policy and agendas)

**Whose Islands? (politics, 29).** Five governments. They do not exclude one another on the tree, so that a forced change of
government still opens its branch; each needs trust, and no other interest may govern.

| Government | Focuses | Leaders |
| --- | --- | --- |
| The Commonwealth | The Convention; The Delegate Comes Home or The Engineer of the Pali Road; An Elected Governor; The Star That Waited; A Civil Service for the Islands | Judd at the start [HAW]; Samuel Wilder King or John Wilson |
| The Crown | The Crown Returns, then **The Modern Kingdom** or **The Crown Unbound** | Abigail Kawananakoa, then David; the Privy Council |
| The company republic | The Board Meets; One Shipping Line; Company Stores; A Republic of Shareholders | Walter Dillingham |
| The garrison | Orders from the Department; The Department Takes the Mills; Curfew; Hand Back the Keys | The Department: no real commander is named |
| The unions | One Union; Minutes in Seven Languages; The Docks Hire Themselves; A Commonwealth of Labor | The union council |

**The Crown Unbound** is the fascist road, led by an invented Privy Council and never by a real person. Three focuses there lead to
a register, the loss of citizenship and expulsion. The AI may take them, seldom (section 6), each step can be refused, and each one only costs: food,
hands, stability, trust and standing abroad. There is no mechanic for killing.

**Citizens of the Islands (5).** Citizenship for the first generation, the language schools and commissions open to all; or the
Loyalty Campaign, which gives a register and nothing else.

**Land and Bread (20).** Emergency planting and fishing, a survey (event 19, quick or careful), Two Just Claims (events 16 and 17),
Break Up the Agencies, then the land branch of whoever governs, and A Fair Price.

| Land branch | Government | What it buys | What it costs |
| --- | --- | --- | --- |
| Homesteads and Harbors | Commonwealth | food and building; the money is voted again every year | one missed vote loses trust fast |
| King Cane | companies | goods, ships, factories | the unions; food stays short |
| The Crown Lands | Modern Kingdom | factories | the unions; less food |
| From the Mountains to the Sea | Modern Kingdom, Unbound | food, recruits, stability | building slots |
| The Fields to Those Who Work Them | unions | food at once | the companies may arm; ships stop |
| Requisition | garrison, Unbound | food at once | everyone's trust |

**The Empty Harbor (8)** and **The Islands' Own Arms (7).** Fuel, an inter-island line, the Navy Yard, Midway and Johnston, the
patrol wing, Yarnell's exercise; the garrison's oath, marines, landing boats, the forts and the small craft.

**The Pacific Confederation (8).** Only for the Crown, and only once the islands are fed. The Modern Kingdom writes: to Samoa, to
London and Paris, to Wellington. Each decides for itself. Wellington can be asked once Britain is losing at home or New Zealand is
already free; if it accepts, it leaves Britain, the Allies and their wars and joins as an equal ally (decided by the user on 24 December
2026). Islands it holds may vote to become cores after three years. The Pa
focuses need New Zealand in the confederation. The Unbound road gets war goals and no cores, and New Zealand then gets the
Lessons of the Pa for itself.

**The Pan-Pacific League (1).** The other four governments' way to a faction, asked for by the user on 24 December 2026. It follows
A Consul from Everywhere, needs the islands fed and Hawaii free and in no faction, and founds the league. Samoa, Guam and the
Philippines are invited when they are independent and unattached, and each decides (events 35 to 37). The league is invented. Its
model is the [Pan-Pacific conferences](https://en.wikipedia.org/wiki/Pan-Pacific_Union) held in Honolulu from 1920 and the
[Institute of Pacific Relations](https://en.wikipedia.org/wiki/Institute_of_Pacific_Relations), founded there in 1925.

## 4. What the research changed

[HAW_land.md](../research/us/HAW_land.md) corrected the plan: the chiefs did not get most of the land in 1848; the "two years to
claim" ran before the act of 1850; the Crown lands were taken in 1894; Samoa pledged itself to follow Hawaii, so a
"confederation of equals" is a new offer and not the old deed; the Gilberts belong to an earlier mission. The texts follow the
dossier. **Left out as unverified:** that a pa could be built in two to fifteen days, and stocks of food or fuel in 1936.

**Invented, and marked here:** the numbers of section 1 and 2; the outer islands as the royalists' stronghold (the petitions of
1897 were strong everywhere [land 10]); a restoration in the 1930s; the doctor in "Struck from the Rolls"; the Hilo Council; every
event after 1 January 1936 that data/history/HAW.toml does not date.

## 5. The Converted Patrol Craft

A hull of its own that The Small Craft unlocks: no steel, 150 production before its engine and gear, 8 strength, speed 16, range
1,200, 50 crew and one slot. Three designs come with it. Without Man the Guns there is one fixed submarine hunter. It is one
commit, which can be reverted by itself.

**To confirm in the first test:** that a hull may cost no steel when its archetype costs two; that the game only logs a reminder
for a hull missing from `script_enums.txt`; that the AI builds it.

## 6. Choices for you

The recommendation is built in each case.

| # | Question | Built | The alternative |
| --- | --- | --- | --- |
| 1 | What do angry statehood supporters do? | They resign, and stability and power suffer | A civil war, like the other three |
| 2 | Is the expulsion branch in the tree at all? **Decided on 24 December 2026: it stays** | Yes: hidden from no one, only losses. An AI under the Crown Unbound takes it seldom and usually stops at the register or the decree; the ships are World News | Leave the three focuses out; the Loyalty Campaign stays |
| 3 | Can a player refuse a rising? | Yes, for 15% stability | The war always comes |
| 4 | May the Crown Unbound farm the old way? | Yes | Only the Modern Kingdom |
| 5 | Does the mosquito fleet ship in 1.5? | Yes, as its own commit | Hold it until it has been tested alone |
| 6 | Hawaii's flag | The base game's flags stay; the company republic has its own | Our own drawing for each government |
| 7 | New Zealand (decided 24 December 2026: an ally) | Joins as an ally with its own government | A subject of Hawaii, as the plan's first draft had it |

## 7. What a test run should look at

The targets are in the plan, section 10. First: does the famine end or a patron come by the end of 1938 in most runs; are there
at least three different governments in 1940 across five runs; does a rising happen in some and not in all; does the civil
war give the rebels the right islands and end with one Hawaii; do the outer islands leave together. The register, the lists and
the ships should be very rare in an AI game, and never appear without the Crown Unbound.

## 8. Later

Readers from Hawaii for the text; portraits; Tonga, which the base game has no state for; the harbor as an installation if
[installations.md](installations.md) grows one for fleets.
