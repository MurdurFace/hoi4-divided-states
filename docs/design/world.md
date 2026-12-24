# The World Without America

Status: **agreed on 22 December 2026. The Pacific is built for 1.1 (section 9) and was run three times before its release. Europe, Latin America and the historical or random AI are built for 1.4 (section 10) and have not been run in the game.** The choices, all settled, are in section 8. How the game works
today was checked against the game files (1.20) and the seven 0.10 observer runs. Everything about how it should behave is
**design**. The history behind each country still has to be researched and sourced (section 7).

## 1. The idea

In 1936 the United States was the world's largest economy, the holder of the Philippines, the author of the Monroe
Doctrine and the power Japan planned against. In this mod it is gone. The rest of the world should notice.

So the next expansion is not a full rebuild of Mexico. It already falls into civil war in the base game, and
that is dynamic enough. It needs an AI that understands what is north of it. The same is true of every country that had
serious dealings with the United States: each gets a reaction, sized to how much it depended on America.

## 2. What happens today

**The world war does not change.** First declarations in the seven 0.10 runs:

| Run | Japan on China | Germany on Poland | Germany on the Soviet Union | Japan on the Philippines |
| --- | --- | --- | --- | --- |
| 0.10a | 4 July 1937 | 31 August 1939 | 24 June 1941 | 3 October 1941 |
| 0.10b | 2 July 1937 | 31 August 1939 | 12 June 1941 | 18 September 1941 |
| 0.10c | 2 July 1937 | 31 August 1939 | 20 May 1941 | 30 September 1941 |
| 0.10d | 4 July 1937 | 31 August 1939 | 12 June 1941 | 18 September 1941 |
| 0.10e | 3 July 1937 | 27 July 1939 | 3 April 1941 | 18 September 1941 |
| 0.10f | 2 July 1937 | 31 August 1939 | 23 June 1941 | 18 September 1941 |
| 0.10g | 3 July 1937 | 31 August 1939 | 8 May 1941 | 18 September 1941 |

**Japan fights a country that is not there.** In all seven runs it declared war on the "United States" on the day it
attacked the Philippines. That is the base game's `USA`, which holds no land in this mod. It is not Washington (`FED`). The
base game's history makes the Philippines a colony of `USA`, and the mod does not change that, so the likely reason is that
attacking Manila calls in an overlord that no longer exists. California, which holds the Pacific battle fleet, was attacked
by Japan in one run of seven (0.10d, August 1944).

**The Philippines are still a colony.** [lore.md](../lore.md) says they become fully independent. They do not, and 25
focuses in their tree mention `USA`. This is a fault in 1.0, repaired in 1.0.1.

**Many of the base game's paths expect the old country.** `USA` is named about 1,770 times in the base game's focuses,
decisions, events and AI files, its own included. Four of the focuses that ask for it to exist, read one by one:

| Country | Focus | What it asks for |
| --- | --- | --- |
| Japan | `JAP_form_the_jikyoku_iinkai` | `USA` exists |
| France | `FRA_arms_purchases_in_the_us` | `USA` exists and may sell arms |
| China | `CHI_reach_out_for_help` | A democratic, independent `USA` |
| Brazil | `BRA_natal_naval_base` | `USA` exists and is at war |

Others ask only about its government or its wars, such as Britain's `tizard_mission_focus`, Canada's
`CAN_permanent_joint_defense_board` and Mexico's `MEX_focus_aztec_eagles`. What the game answers for a country with no land
has to be tried in the game. Some, such as China's `CHI_send_the_first_lady_abroad`, accept another country in its place and
still work. The full list has to be made focus by focus.

Thunder at Our Gates adds a branch shared by Britain, France, the Netherlands, Australia and Indonesia (ABDACOM). Two of its focuses are
only for `USA`. `ABDA_maintain_strategic_flexibility` leads nowhere and stays shut. `ABDA_naval_procurement` blocks the last focus, so the decision
"Old American Destroyers" (`data/world/pacific.toml`) stands for it. It uses `unlock_national_focus`, which marks the focus as done for
every member and gives no reward; `complete_national_focus` runs the base game's reward and fills the log with errors, because the game will not build ships for a country that does not exist.

**What the mod already has:** six foreign patrons who answer states that court them (dynamics.md section 9), and fifteen
border disputes with Canada and Mexico ([foreign.md](foreign.md)). In both, the outside world reacts to the states. Nothing
reacts to the collapse itself.

## 3. Rules

1. **New pressures, not a new script.** A country gets a reason to act and a choice. It is not railroaded into a different
   fixed war.
2. **No event decides for a player.** The same rule as everywhere else in the mod.
3. **Add beside the base game, do not replace it.** AI strategies, events, decisions and spirits go in files of our own.
   A focus cannot be changed without replacing its whole file, which would break with each patch and conflict with other mods.
   So a closed focus gets a decision that does the same job with a real state.
4. **Real people and real policies,** sourced as the state dossiers are, under the portrayal rules in lore.md.
5. **The states stay the main story.** Nothing here should flood America with foreign armies before the 1940s.

## 4. Who speaks for America

Every reaction needs to know whom to deal with now that `USA` is gone. One shared set of triggers answers it, so no
country's content names a state directly:

| Question | Answer |
| --- | --- |
| Is there a United States again? | Washington, or Ohio, once it has proclaimed the Union |
| Who holds the Pacific? | California, or whoever holds its fleet ports |
| Who holds the Atlantic trade? | New York, or whoever holds its port |
| Who guards the Gulf and the Caribbean? | Texas or Louisiana, whichever is stronger |
| Who can sell arms? | The states with the most military factories |

The answers change as the map does. A restored Union should be met as a returning great power, which gives Washington's
road back an effect outside America.

## 5. The countries

**First: the Pacific.** This is where the base game breaks most visibly.

| Country | Pressure | Choices |
| --- | --- | --- |
| **Japan** | Its rival is gone, but so are its oil, cotton and silk trades. California holds both the oil and the fleet; Texas and Louisiana sold the cotton; New York bought the silk [JAP] 7 | Buy California's oil and neutrality; trade cotton for silk; press the Dutch for oil; and strike south once Europe is at war. An attack on California comes only late, after a refused treaty |
| **The Philippines** | Independent ten years early. America took 80% of its exports and nearly all its sugar in 1935, and held its reserves [PHI] 4, 7 | Take over the Scouts and the forts; find a new buyer for the harvest; sound out London, as Quezon really did in 1937; or come to terms with Tokyo |
| **China** | Its best customer and banker is gone now, and the backer it would need by 1941 will never come [CHI] 7 | Sell the silver hoard; choose a patron (Germany until it turns to Japan, the Soviets from 1937, or Britain); or raise money and airmen among the Chinese of the American states |

**Second: Europe.**

| Country | Pressure | Choices |
| --- | --- | --- |
| **Britain** | No loans or factories to fall back on | Rearm early at a cost, appease for longer, or buy from the states one contract at a time |
| **France** | The same, with less time | Order aircraft from the states that build them, or lean harder on Britain |
| **Germany** | The one power that could tip a long war is gone | Move sooner, and compete with Britain for friendly states |
| **The Soviet Union** | Revolution in America is possible for the first time | Back the workers' governments, or stay out and keep Britain's goodwill |

**Third: the Americas.**

| Country | Pressure | Choices |
| --- | --- | --- |
| **Canada** | A collapsed neighbour and a distant Britain | Moved to its own release: [canada.md](canada.md) |
| **Mexico** | Civil war with no Washington to favour a side | Base game content stays. Its AI learns which states border it, and each side can look to one of them |
| **Brazil and Argentina** | No Monroe Doctrine, and two rivals for first place | Lead the continent, or sell bases to the highest bidder |
| **Cuba and Panama** | The guarantor is gone, and the Canal has no protector | Neutrality, a new protector, or a scramble for the Canal |

The dossiers for the first three ([Japan](../research/foreign/JAP.md), [China](../research/foreign/CHI.md), [the
Philippines](../research/foreign/PHI.md)) each propose an opening event and four decisions in section 9.

Each country needs three things: AI strategies, one opening event about the collapse, and two to four decisions. That is far
smaller than a state's focus tree.

## 6. Order and tests

1. **1.0.1:** free the Philippines at the start (`tools/world.py`; built, not yet run in the game). The base game's `USA` also
   founds a faction with No Compromise, No Surrender, which is dismantled. Its start gives it no other colony and no
   guarantees. This is a repair, not part of the expansion.
2. **1.1, the Pacific:** section 4's triggers, then Japan, the Philippines and China. The dossiers add this work:
   - **Whether `USA` counts as existing** with no land decides what still fires. The first run's log will say
     (`tools/world.py`). If it does, Japan's AI still turns on `USA` once it takes `JAP_strike_the_southern_road`
     (`strike_usa`), and China's still courts it (`CHI_befriend_america`, only without No Compromise, No Surrender). Both then need strategies that cancel them.
   - **Japan's southern war needs triggers of ours.** Its historical AI plan takes that focus on a fixed schedule, so freeing
     the Philippines changes whom it fights, not when.
   - **Independence closes 28 focuses** in the Philippines: the defence branch, which the AI's historical plan heads into, and
     the way to MacArthur's coup. The
     Garrison Question ([PHI] 9) gives the same things by another road.
3. **1.4, Europe:** Britain, France, Germany and the Soviet Union.
4. **1.4, the Americas:** Mexico, Brazil, Argentina, Cuba and Panama.

Each stage gets its own observer runs. Proposed targets, to be settled before the first:

| Target | Runs |
| --- | --- |
| Japan never declares war on `USA` | all |
| Japan's southern war begins at different times, at least six months apart across five runs | the set |
| Japan has dealt with California, by treaty, threat or war, by 1942 | most |
| A general war in Europe begins between 1938 and 1941 | most |
| No foreign power holds a region of the lower 48 before 1940 | most |
| The 1.0 targets in [testing_1_0.md](../testing_1_0.md) still hold | as there |

The recorder keeps the states' data only. It needs a table for the great powers: wars, factions, capitulations and the
Pacific fleets.

## 7. Risks

- **Balance.** The base game's war assumes America joins it. How often the Axis wins by 1945 without it has not been
  measured, and should be before anything makes Germany bolder.
- **Expansions.** The mod requires none, and many of the focuses above belong to paid expansions. Each reaction must work
  without them.
- **The AI at sea.** Japan crossing the Pacific to fight California may be beyond it. Neutrality has to be a real outcome,
  not only the step before a war.
- **Patches.** The countries' files change with each expansion, so the list in section 2 has to be rebuilt after a patch.
- **Research.** Canada, Mexico, Japan, China and the Philippines have dossiers. Britain, France, Germany and the Soviet Union
  need short ones on their dealings with America from 1929 to 1941. What section 5 says of those four is a starting point, not a finding.

## 8. Choices

Settled on 22 December 2026, each as recommended.

| | Question | Options | Chosen |
| --- | --- | --- | --- |
| W1 | How far may the war move from history? | (a) same war, new diplomacy; (b) dates and sides can shift; (c) anything goes | **(b)**, under the base game's historical AI setting too, since the starting point is not historical |
| W2 | Does Japan go after California? | (a) never on its own; (b) only if California arms, or refuses a treaty; (c) usually | **(b)** |
| W3 | Where do the Philippines stand on 1 January 1936? | (a) independent and alone; (b) independent, with a treaty with California | **(a)**, as lore.md has it |
| W4 | Does a restored Union change the world? | (a) no; (b) yes, the powers react to it | **(b)** |
| W5 | One release or several? | (a) all in 1.1; (b) the Pacific in 1.1 and the rest after | **(b)**, since the first stage proves the approach |

Raised by the Pacific dossiers, and settled on 22 December 2026, each as recommended:

| | Question | Options | Chosen |
| --- | --- | --- | --- |
| W6 | Who gets the American fleet, gunboats and garrisons in Asia? | (a) California; (b) whoever pays: the men start unpaid, and California, the Philippines and China are each asked; (c) they vanish | **(b)**: it gives three countries a first decision about the same men, and California no free ships |
| W7 | China's silver, when the lore removes Roosevelt's law of 1934 | (a) keep the law; (b) China still took its silver into state hands in 1935, for its own reasons, and starts with a hoard and no buyer | **(b)**: it keeps the lore and the base game's start |
| W8 | The Philippine Commonwealth, when the lore removes Roosevelt's act of 1934 | (a) keep the act; (b) the earlier act of January 1933, which Congress really passed over Hoover's veto, stands. Manila really declined it that October; here it accepts an amended text | **(b)** |

## 9. The Pacific, as built for 1.1

Code in `tools/pacific.py`, data in `data/world/pacific.toml`, `data/events/pacific.toml` and `data/ideas/pacific.toml`. Another region
needs only another file in `data/world/`.

**Who speaks for America.** Scripts write `@PACIFIC`, `@ATLANTIC` or `@GULF`: whichever state nation controls California's coast,
New York's port, or the stronger of Houston and New Orleans, found again every month. A foreign occupier silences the voice.
"Who can sell arms" from section 4 is not built, since nothing in the Pacific asks it yet.

**Japan's southern war.** The base game's plan still takes its southern focus in September 1941. An AI strategy now holds the
attack back until *The Southern Question* has been put and answered.
- From January 1940, once Europe is at war, the question has a chance to come up each month. The base is 10 in 100. The fall of the
  Netherlands or France, a refusal in Batavia and a navy-first Japan raise it. Californian oil, a Dutch quota and the war in China
  lower it.
- Going south takes the same war goals as the focus. Manila is a separate choice, and breaks a treaty if there is one.
- Putting it off lasts 240 days.

**California** is at risk only after it refuses the oil offer or arms, then refuses a fleet ratio, and not before June 1940 (W2).

**Differences from the dossiers**
- One hired-airmen spirit stands in for a wing of aircraft, because aircraft types differ between expansions.
- The Asiatic Fleet gives experience and men, not ships, so nobody gains free warships.
- The Portland fliers, a purchase of aircraft and the labour treaty are left out.

**Run 1.1a (AI only, to January 1945; not counted).** Japan never declared war on `USA`, and no foreign power held land in the
lower 48. But the southern war began on 18 September 1941, the day it did in most earlier runs, though Japan had not
answered event 12 with a yes: the base game's southern focus gives war goals and the AI uses them the next day, whatever
the `conquer` strategies say. An AI Japan no longer takes that focus; a yes to event 12 unlocks it. China fell in late 1944.
Moscow agreed to be China's patron three times and left within months each time; China no longer asks while Moscow has a
pact with Tokyo or is losing at home. The Asiatic Fleet's event could not fire (a startup scope error, fixed).
States refused 131 rights demands, against 56 in run 1.0d, at 3% of stability each for good; eleven governments fell by force
before 1942 and median stability was 46% in January 1944. The 3% now lasts a year, with the rest of the refusal.

**Run 1.1b (AI only, to January 1945; not counted, the build changed after it).** 17 of 18 targets. Japan, leaning to its navy and
refused by California and the Indies, chose the south in February 1940 and left Manila alone; the Netherlands, then
Britain and France, were at war with Germany already, and France still fell and the Soviet Union still stood. China
capitulated by October 1942. Median stability was 58% in January 1944 and six governments fell by force before 1943.
Washington agreed to merge with an Ohio it was at war with and lost its Compact for nothing (the one error in the log):
the two Unions are now asked only once neither is at war, and the stronger one seldom gives way.

**Run 1.1c (AI only, to January 1945, on the released build).** 17 of 18 targets and no errors. Japan, leaning to its army, bought oil from
California and took a quota from the Indies, then chose the south in October 1940, eight months later than in 1.1b, and left
Manila alone. China was still fighting in 1945. Washington, now starting with 5 battalions, survived 1936, restored
the Union in 1939 and held 12% of the lower 48. Six of 28 disputes were settled in peace (21%, against a quarter).

**To look at in the first run**
- When the southern war starts, and whether the restraint holds: the log has `world JAP`, and `powers.csv` the wars.
- Whether Japan still declares war on `USA`.
- Whether the AI of the three countries spends too much political power on decisions.
- Whether the starting penalties slow Japan enough to change its war in China.

## 10. Europe and the Americas, as built for 1.4

**Status: built and checked by the tools. No game has been run with it.**

Data in `data/world/europe.toml` and `americas.toml`, with events and spirits of the same names in `data/events/` and
`data/ideas/`. The dossiers are in `docs/research/foreign/`. The format is the Pacific's (section 9).

**Who speaks for America** gains five voices: `@CHESAPEAKE` (Baltimore), `@LAKES` (the stronger of Detroit and Cleveland), `@BORDER`
(San Antonio), and `@ARMS`, the state nation with the most military factories, which section 4 asked for.

| Country | Opening | Decisions | Later |
| --- | --- | --- | --- |
| **Britain** | Rearm early, buy time, or buy from the states | Aircraft from Burbank; trucks and shells; a loan in New York; outbid Berlin | Takes over France's orders when France falls |
| **France** | Buy now, the workshops first, or closer to Britain | Fighters from Buffalo; bombers from Baltimore and El Segundo; a plain answer from London | |
| **Germany** | Barter, neutral promises, or do without | Cotton from the Gulf; pay the best-armed state to sell to nobody; the Opel shares | How much time there is (autumn 1937) |
| **The Soviet Union** | Help the comrades, trade, or keep London | Aid to a communist state; the party line; machines from the Lakes; reassure London | The Americans in Karelia (1937) |
| **Mexico** | Who is up there | In the civil war, each side may look once to San Antonio or Los Angeles; afterwards, a border table | |
| **Brazil** | Lead, sell, or look inward | Coffee for New York or for marks; two bids for a steel mill; Natal; first place, or an understanding | |
| **Argentina** | Lead, sell, or keep faith with London | Beef; first place, or an understanding | The Buenos Aires conference (late 1936) |
| **Cuba** | Neutral, or looking for a friend | Sugar for three buyers; Guantánamo, kept or leased | |
| **Panama** | Neutral, or looking for a protector | Three protectors; one roll | An expansionist state looks at the Canal (from 1938) |

All nine notice a restored Union.

**The war in Europe.** Germany's answer in 1937 moves it, and none of the answers prevents it (W1).
- *Sooner* takes 35 days each off `GER_fate_of_czechoslovakia` and `GER_danzig_or_war`, at the price of a rushed army.
- *On the timetable* changes nothing.
- *One more winter* holds an AI Germany back from Poland, France and the Low Countries until 1 March 1940 at the latest, with
  `declare_war` strategies of -2000. The base game holds back a granted war goal on Poland the same way.
- AI weights are 40, 35 and 25; with historical AI on, 24, 60 and 20.

**A sale is an offer.** Every purchase is an event to the state that would sell, and its player answers. The first contract
ends Britain's or France's shortage, the next two help its factories.

**Historical or random AI** (`tools/random_ai.py`). It reads the base game's setting. On, the default, the states behave as
before. Off, a tree's four political paths weigh about the same, with double for the one that suits the government,
among those the tree's own conditions allow. Three days in, each AI state draws its agenda again and keeps its dossier's
about half the time. Washington and players' states never draw. The openings in Europe also lean towards history when it is on.

**Differences from the plan in section 5**
- Aircraft are spirits, not wings, because aircraft types differ between expansions. Rifles and trucks are real equipment.
- Mexico's border table changes opinion and stability only, so it does not settle the disputes in [foreign.md](foreign.md).
- Cuba and Panama are light, and wait for 2.0.

**To look at in the first run**
- **When Germany attacks Poland,** and after which answer. After *One more winter*, whether the hold works: 1.1 showed that
  `conquer` strategies do not stop a granted war goal, and `declare_war` is untested here. If Germany attacks in 1939 after
  that answer, the hold has failed.
- Whether a general war still starts between 1938 and 1941 in most runs, and whether Germany after *One more winter* goes on with
  its plan or stalls.
- Whether any of the nine spends so much political power on decisions that its own focuses or laws suffer.
- Whether `@ARMS` finds a state (`dsa_arms_speaks`), and whether it keeps changing hands.
- How many contracts Britain and France sign by 1940, and whether the war goes differently for them.
- Which side of Mexico's war gets the rifles, and whether 1,500 of them decide it.
- Whether Moscow's aid goes to a state that is still communist when it arrives.
- Whether anybody demands the Canal. It should be rare.
- **With historical AI off:** which paths and agendas the states take, whether the errors log is clean on paths that have
  never been played, and whether more states collapse. This needs its own runs.
- In multiplayer, whether a player's state keeps its dossier's agenda after the third day.
