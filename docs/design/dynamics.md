# Dynamics: disputes, politics and agendas

Status: **0.5 and 0.6 built and released (0.6.0 after its fourth observer run of 21 December 2026, section 10).** Builds on [blocs.md](blocs.md),
[movements.md](movements.md) and [FED.md](FED.md). Sources are the US dossiers, cited by tag as elsewhere
([OKL] is docs/research/us/OKL.md). Anything a dossier marks unverified is marked **(unverified)** here too, and
anything a dossier offers only as a design proposal (its section 10) is labelled **design**. Check each item
against its dossier before it goes into game text.

## 1. The problem

An observer run of 0.4.0 (AI only, 1936 to February 1942) produced a map that did not move:

- **No wars between states.** Every border was where it started.
- **No change of government.** The three states that started non-aligned (Virginia, Georgia, Louisiana) were the
  only ones still not democratic in 1942; average democratic popularity rose from 64 to 94 percent.
- **Every bloc formed and none broke.** All sixteen regional blocs and the Union Compact existed by 1942, so every
  state sat inside a defensive faction.
- **Washington reached 94 legitimacy** with four states recognising it, and a Compact of one.

Part of this was movement tuning, fixed in 0.4.0. The rest is structural:

1. Democracies in the base game cannot justify war goals until world tension is high, and the AI rarely attacks
   another democracy. Nearly every state is a democracy and nothing changes that.
2. There are no claims or war goals anywhere in the mod. "Old Claims" in the shared tree only makes justifying
   cheaper.
3. The AI has no strategy files for these nations, so it has no rivals, targets or protectors.
4. Blocs accept 70 to 75 percent of invitations and have no way to break ([blocs.md](blocs.md) section 5 describes
   fault lines; they are not built).

## 2. Goals and rules

The aim: by the late 1930s the continent should hold a few states fighting to stay independent, a few pushing to
restore the Union, a few expanding, and a few building blocs, chosen by each state's real situation and politics,
and able to change during the game.

Rules that hold throughout (from [standards.md](../standards.md) and [lore.md](../lore.md)):

- **Real quarrels first.** Every claim traces to a dispute in a dossier. Design-only claims exist, but only for
  states whose agenda or government makes them plausible, and they are weaker.
- **Multiplayer first.** Every step that targets another nation gives that nation's player a choice. Nothing
  removes a player's nation or changes its government without an event they answer.
- **Costs.** Pressing a claim, ruling by martial law and seizing power all cost something lasting.
- **Portrayal rules.** Emergency rule and coups are written as what they were: governors using the Guard against
  strikers, voters and officials. Violence against civilians is never a resource.
- **Budget by tier.** Claims and war goals stay within the standards' budget (tier 1 to 5: 2, 2, 1, 1, 0 free
  claims), so a minnow never starts with a war goal and a giant cannot collect many.

## 3. Disputes

### 3.1 Kinds of dispute

HOI4 claims and war goals work on whole game states, and most real quarrels were over something smaller: a river
line, a dam, a bridge, a Guard division. So disputes come in three kinds:

| Kind | What is at stake | How it resolves |
| --- | --- | --- |
| **Territory** | A whole game state, or a region we split out as one | Claim, war goal, cession by treaty |
| **Prize** | A dam, base, port, vault, shared division or depot inside some state | Whoever controls that game state holds it; a settlement can transfer units, buildings or a modifier instead |
| **Water** | A river's flow | Monthly modifiers on both sides (farm output, power, stability) that a compact or a war changes |

**Territory disputes get their own game states where the provinces allow it** (decision 2). A war over the Toledo
Strip should be a border war for the Toledo Strip, not for all of Ohio: small stakes make wars worth starting,
can be won or lost in a season, and leave both nations alive. The split uses the same tool as the New England and
Maryland splits (`data/splits.toml`): new states cut along existing provinces, with no map image editing. Built in
0.5 (each part touches the claimant by land, and what is left of the parent stays in one piece):

| State | Provinces | Taken from | Disputed with | Basis |
| --- | --- | --- | --- | --- |
| Toledo (1089) | 689, 3685 | Ohio (state 261) | MCH | The Toledo Strip [MCH][OHI] |
| Upper Peninsula (1090) | 709, 751, 4854, 5205, 10599 | Michigan (state 393) | WSC | The Green Bay islands and the Superior idea [WSC][MCH] |
| Kansas City (1091) | 10717 | Missouri (state 373) | KNS | The metro cut by the state line [KNS][MSO] |

The Idaho panhandle ("Lincoln") [IDA] was a candidate too, but no dispute is fought over it yet; it waits for the
secession movements (section 10, "Later"). The Upper Peninsula's population is a rough figure: the Michigan dossier
gives none.

Where the land in question is smaller than a province (the Twelve-Mile Circle is a river line; the Red River
bridges are crossings), the war is fought over the other party's state, and the truce rules end it short of
annexation. What a war wins: the stake state if there is one; for prize disputes and territory disputes with no
split, one building moved from the loser to the winner (a dockyard for the Portsmouth yard, a civilian factory
otherwise); for water disputes, "Water Rights Secured" and "Dry Ditches" for two years.

### 3.2 Data

A new `data/disputes.toml`, one entry per dispute, turned into decisions, events, claims and AI strategy by the
generator, as movements and blocs are now:

```toml
[disputes.red_river]
name = "The Red River"
kind = "territory"            # territory | prize | water
parties = ["OKL", "TEX"]      # first is the usual claimant; either may press it
states = []                   # game state IDs at stake (to be checked against the map)
grade = "A"                   # A: armed confrontation on record; B: litigated or live; C: design only
sources = ["OKL", "TEX"]      # dossiers that record it; the check script refuses an entry without one
since = 1931
desc = "..."
```

The check script refuses a dispute with no source dossier, and a grade A or B dispute whose dossiers do not
mention it.

### 3.3 The escalation ladder

Each dispute shows in a "Disputes" decision category for both parties.
Since 1.7.1 people see it as a panel (`tools/dispute_panel.py`), the hottest quarrel first: the other side's flag, where the dispute stands, and up to
three buttons. The first is always the next step up (Press Claim, Send Guard, Go to War, or Leave Bloc when we share one), the second a compact, the
third Washington. The AI keeps the decisions, and both run the same effects.

1. **Grievance.** The dispute exists and is listed. No effect.
2. **Press the claim** (decision or focus; political power and a little stability). Adds a claim on the state at
   stake, or for a prize or water dispute a "pressing" flag. The other party gets an event: protest (opinion),
   offer talks, or counter-press.
3. **Standoff.** Either party can send the Guard to the line, as Oklahoma did at the Red River and Arizona at
   Parker Dam. Both lose political power each month while it lasts, war support rises on both sides, and an event
   chain runs: back down, hold, or escalate.
4. **War goal.** A party that escalates a standoff gets a war goal through a direct effect, which works between
   democracies and below world-tension limits (decision 4). The war goal covers only the states at stake in that
   dispute. Using it costs stability and, if the target recognises Washington, Washington's legitimacy reacts
   (section 7). No standoff can escalate to a war goal before 1 July 1937, matching the standards' target that no
   state is annexed before mid-1937, unless the other party has already escalated.

Settlements close a dispute at any step before war:

- **Compact.** Both sign; both get a lasting benefit (the real interstate compacts were exactly this). Available
  for most water and prize disputes.
- **Arbitration by Washington.** Both parties must recognise Washington. The dispute closes on terms set by an
  event Washington's player answers, and Washington gains legitimacy (section 7).
- **Purchase or lease.** For prizes: political power, factories or equipment for the prize.
- **Cession.** The holder gives up the state or prize, with a large opinion and stability cost.

Grade A disputes start at the grievance step with history already behind them (for example, a starting opinion
penalty), grade B ones start at grievance, and grade C ones only appear for states with an expansion agenda or a
non-democratic government.

Built in 0.6 (untested in game): the nine grade C claims below are in `data/disputes.toml` with `grade = "C"` and
`by`, the claimant. Only the claimant can press one, and only while it has the "expand" agenda or a government that
is not democratic. None has a map split, so a war over one is fought for a factory (a dockyard for the Lower
Delaware and the Hudson waterfront), like the other territory disputes without a stake. Each was given one
opponent: Texas against New Mexico, Utah against Nevada, Alabama against Florida, Pennsylvania against Delaware, New
York against New Jersey, Washington against Idaho, Louisiana against Mississippi, Arkansas against Missouri and
Oregon against Washington.

### 3.4 Candidate disputes

**Grade A: armed confrontation already on record**

| Dispute | Parties | Kind | Basis |
| --- | --- | --- | --- |
| The Red River | OKL, TEX | Territory / prize (the bridges) | The Red River Bridge War, July 1931: Murray declared martial law and posted the Guard at both ends; Oklahoma claims both banks under the 1819 line [OKL][TEX]. Greer County and riverbed oil **(unverified)** |
| Parker Dam and the lower Colorado | ARZ, CAL (NEV for Hoover Dam) | Prize, water | Arizona refused the 1922 Compact; Moeur declared martial law at the dam site and sent about 100 Guardsmen and the ferry "Arizona Navy"; *US v. Arizona*, 1935 [ARZ][NEV][CAL]. The dossiers disagree on the date: November 1934 [ARZ], 1935 [CAL] |
| Raton Pass | CLR, NMX | Territory (the border) | Governor Johnson declared martial law on the southern border on 18 April 1936 and the Guard manned a checkpoint at Raton Pass; New Mexico threatened a boycott; revoked 29/30 April [CLR]. Falls inside the game, so it can be a dated event |
| California's border posts | CAL against ARZ, NEV, ORE | Incident | From 3 February 1936 Los Angeles police held 16 crossings to turn back migrants; the state attorney general called it illegal and it ended after about two months [CAL]; also in [lore.md](../lore.md). A dated event in which the neighbours answer |
| The Oyster Wars | MRY, VIR | Water (fisheries), territory (the Potomac) | An armed fisheries conflict from 1865 to 1959 under the 1785 compact [MRY][VIR] |

**Grade B: litigated or live in 1936**

| Dispute | Parties | Kind | Basis |
| --- | --- | --- | --- |
| The Twelve-Mile Circle | NJE, DEL | Territory (river line) | *New Jersey v. Delaware*, ruled 5 February 1934, decree 1935: "a fresh, live grievance" [NJE] |
| The Toledo Strip and Lake Erie line | MCH, OHI | Territory | The land was settled in 1836; the water line stayed disputed until 1973 [MCH][OHI] |
| The Green Bay islands | WSC, MCH | Territory | The Supreme Court ruled on 16 March 1936; in our timeline the ruling never comes and the case stays open [WSC] |
| Muscle Shoals | TEN, ALA | Prize | Wilson Dam and the nitrate plants, idle federal property; Hoover vetoed public operation on 3 March 1931 [TEN][ALA] |
| The 35th parallel | GRG, TEN | Territory, water | An 1818 survey put the line about a mile south of the parallel and cut Georgia off from the Tennessee River [GRG] |
| The Rio Grande and Elephant Butte | NMX, TEX, CLR | Water | Unsettled until the 1938 Rio Grande Compact; Elephant Butte water also owed to Mexico [NMX] |
| The Arkansas River | KNS, CLR | Water | Kansas sued in 1902, ruling 1907, a second round ended 1943, compact 1949 [CLR][KNS] |
| The Columbia and Vancouver Barracks | ORE, WSH | Prize, water | Bonneville, the salmon, forts on both banks; Vancouver Barracks and Pearson Field on the Washington side [ORE][WSH] |
| West Virginia's debt and partition | VIR, WVA | Territory, money | The Virginia debt of $12,393,929.50 set in 1915 and paid until 1939 [WVA]; Virginia's 1863 partition grievance; West Virginia coal reaches the sea only through Virginia's piers [VIR][WVA] |
| The North Platte and the Laramie | NEB, WYO, CLR | Water | Nebraska's suit against Wyoming **(unverified)**; Laramie River with Colorado, 1922 and 1932 [NEB][WYO] |
| The Savannah River | GRG, SCA | Territory (islands, mouth) | The 1797 Treaty of Beaufort line, at the Supreme Court in 1923 [GRG][SCA] |
| The Portsmouth Navy Yard | NHA, MNE | Prize | New Hampshire's claim to Seavey's Island [NWE] |
| The Ohio River line | KTY against IDN, OHI | Territory | The 1792 far-bank line gives Kentucky the river; about two miles of Kentucky land near Henderson on the Indiana side [KTY][IDN] |
| The split cities | MSO with KNS (Kansas City), MSO with ILL (St. Louis) | Territory | Each metro is cut by a state line [MSO][KNS] |
| The Truckee and Lake Tahoe | NEV, CAL | Water | The Derby diversion and Pyramid Lake [NEV] |

**Grade C: old claims and prizes, only for expansion agendas or non-democratic governments**

| Claim | By | Basis |
| --- | --- | --- |
| The 1836 Republic's borders, to Santa Fe | TEX | The Republic's claims, sold in 1850 [TEX] |
| Deseret to its 1849 lines | UTA | **Design**: starting with Nevada, the Arizona Strip and the Mormon counties of Idaho and Wyoming [UTA] |
| West Florida and Pensacola | ALA | Mobile taken from Spanish West Florida in 1812 to 1813 [ALA]; the 1869 purchase offer **(unverified)** |
| Delaware and south Jersey | PEN | **Design**, via the Fourth Naval District [PEN] |
| The Hudson waterfront | NYK | **Design** [NYK][NJE] |
| The Idaho panhandle ("Lincoln") | WSH | The Lincoln secession idea [IDA]; claims **design** [WSH] |
| A Share Our Wealth sphere over Arkansas and Mississippi | LOU | **Design**, "no historical legal claim" [LOU] |
| Texarkana and the Missouri Bootheel | ARK | **Design** [ARK] |
| Clark County, Washington | ORE | **Design** [ORE] |

**Woken in 1936 (from 1.7).** Eight states had no claim on anyone, so twelve more disputes sleep until an event between February and
June 1936 wakes them (`spark` in `data/disputes.toml`, sources in [quarrels_1936.md](../research/quarrels_1936.md)). A hidden event rolls
the chance on the day, so each game wakes a different set. The state can press at once and for free, offer a compact, or let the matter
rest for good. From then on it is an ordinary dispute.

### 3.5 Shared Guard divisions

Multi-state divisions are the most immediate prizes: each is a ready-made alliance and a ready-made quarrel
([blocs.md](blocs.md) section 7, item 4). Each becomes a prize dispute whose settlements are "share it under a
joint command" (only inside one bloc), "split it" (each takes its own units) or "claim it" (the headquarters state
keeps it and the rest get a grievance).

| Division | States | Note |
| --- | --- | --- |
| 29th | MRY, VIR, FED | Headquartered in Washington under a Maryland general [VIR][MRY] |
| 30th ("Old Hickory") | GRG, NCA, SCA, TEN | Headquartered at Macon under a Georgia general; the [NCA] dossier proposes "Who Commands Old Hickory?" |
| 31st | FLA, ALA, LOU, MSP | Headquarters at Bartow, "a prize the four states will quarrel over" [FLA]; breaks up when Blanding leaves on 30 January 1936 [ALA] |
| 32nd | MCH, WSC | [MCH][WSC] |
| 34th | MIN, IOW, NDK, SDK | [MIN] |
| 35th | MSO, KNS, NEB | The three "already quarrelled over who commanded it" [MSO] |
| 38th | IDN, KTY, WVA | Trains at Fort Knox [KTY][IDN] |
| 41st | WSH, ORE, IDA, MTA, WYO | [ORE][MTA] |
| 44th | NJE, NYK | Half belongs to New York (**design** framing) [NJE] |
| 45th | OKL, CLR, ARZ, NMX | The Southwest Defence Pact's glue [ARZ][NMX] |

Inherited regulars are prizes too: the mechanised regiment at Fort Knox, whose other half (the 13th Cavalry) may
sit in Kansas **(unverified)** [KTY]; the unpaid brigade at Fort Warren [WYO]; the 4th Cavalry at Fort Meade [SDK];
the stranded regulars around Washington [MRY].

### 3.6 Guards and militias

Every state starts with one to six generic "Guard" divisions sized by population (about 100 in all, with the
inherited federal units), and most have exactly one, all on the same template. Armies that small and that alike give
the AI's `strength_ratio` weights little to go on and give states no reason to arm. Two changes fix that.

- **The Guard muster (built in 0.5.0, untested in game).** On 1 January 1936 every state fields its own share of the 1936 National Guard, from
  `data/guard.toml`, one cited entry per state like `data/forces.toml`, in place of the population formula. Units
  are State Guard regiments and brigades (under-strength infantry, a little artillery), plus Guard cavalry where the
  dossier records it. The base game's 18 Guard divisions, which it places by corps area (Pennsylvania's 28th in
  Maryland, the 41st in California), are dropped. For a multi-state division (section 3.5) each state gets its own
  regiments, and the headquarters state's brigades carry the division's name. Coast artillery, engineers, tank
  companies and naval militia are not modelled yet. In 1.0.1 (untested in game) regiments no longer stand in
  brigades of two, and every state also has one or two **invented** Local Militia units of two battalions (`[militia]` in the
  data file), so nearly all start with three units or more: about 195 in all where there were about 98. In 0.5.0, starting armies fall from 658 battalions to 455 and now differ:
  Texas has 37, New York 41, Nevada and New Hampshire 2 each.
- **Calling out the militia (built in 0.5.0, untested in game).** A Militia decision raises two militia divisions
  (poorly armed infantry) for manpower, political power and a year of "Militia Under Arms" (less stability and factory output, more war
  support). A state can muster three times in all, answers included, for 40, 80 and 120 political power: uncapped,
  the fourth observer run reached 153 militia divisions by mid-1938. Each neighbouring state is told and answers: raise its own militia,
  protest, or keep calm. This is the arms race: one state's muster gives its neighbours a reason to muster, and a
  state with more men on the line is likelier to press, hold and escalate its disputes.
- **At the Capitol (built in 1.0.1, untested in game).** Four decisions for every state, from `data/capitol.toml` and
  `tools/capitol.py`. Raise a Regiment: a half-equipped Guard Rifle Regiment at once for 3,500 men and 40, 70 or 110 political
  power by the size of the army, every 90 days; it alarms nobody. Call for Volunteers: 3 men for each thousand people, from
  2,000 to 20,000, for 25 political power and 4% war support. Address the Legislature: 75 political power for 4%
  stability. Call in Favors: 50 political power for 5% of the ruling party's popularity, every 180 days and only above 45%. The AI raises regiments only at war or in a standoff, up to 12 divisions and every 270 days, calls volunteers
  only when out of men in a war, and goes to the legislature, or calls in favors if its party is above 65%, only when nearly out of political power.
- **Regional units (0.6).** Named templates built from base-game unit types where a dossier supports them: the
  Texas Rangers as cavalry, mountain infantry in the Rockies, naval militia as marines on the coasts, Kentucky's
  mechanised cavalry (already built). Unlocked by "The Guard Answers to the State".
- **Movement militias (0.6, with emergency rule and coups).** The veterans' leagues, the shirts, union defence
  squads and Share Our Wealth clubs raise units for a government they back, or against one they do not.

## 4. Politics that change

### 4.1 Elections on real dates

Most states held statewide elections in 1936, 1938 and 1940. An election event fires on the dossier's date in each
democratic state. The winner is weighted by party popularity and by movement strength (a Farmer-Labor slate in
Minnesota, a Share Our Wealth slate in a Southern primary, a business slate where the federation is strong). The
player sees the result and chooses how to respond: accept it, or (only with the emergency-rule ladder below)
postpone it at a cost.

In the one-party South the Democratic primary was the real election, so there the event is a primary fought between
factions (machine against reform, planters against populists), mapped onto movements rather than parties.

Dates as the dossiers give them (check each before scripting):

| Pattern | States |
| --- | --- |
| Two-year terms: governor in November 1936, 1938 and 1940 | NEB, NMX, the six New England states [NWE] (Maine voted in September **(unverified)**), NYK, OHI, TEN, TEX, WSC, SDK, KNS, MCH, MIN, NDK, ARK, ARZ, CLR, GRG, IDA, IOW |
| Four-year terms, governor elected November 1936 (next 1940) | UTA, WSH, WVA, IDN, ILL, MSO, NCA, FLA, MTA |
| Four-year terms, next governor November 1938 | NEV, ORE, PEN, SCA, WYO, MRY, CAL, OKL, ALA |
| Odd years | NJE (three-year term: 1937, 1940), VIR (1937), KTY (1939), MSP (1939), LOU (primary January 1940) |

Southern primaries fall earlier in the year: Texas 25 July 1936 [TEX], Arkansas 11 August 1936 [ARK], Tennessee
6 August 1936 [TEN], Georgia 9 September 1936 decided by county unit votes [GRG], Florida 2 June 1936 [FLA].

### 4.2 Emergency rule

The dossiers are full of governors using the Guard and martial law as instruments of rule. That record is the
historical basis for pushing states away from democracy without inventing it:

| State | Record |
| --- | --- |
| GRG | Talmadge ruled by executive order; martial law over the Highway Board in 1933; the treasurer and comptroller removed by force on 24 February 1936; 4,000 Guardsmen and internment of pickets in the 1934 textile strike [GRG] |
| LOU | Partial martial law and the seizure of the New Orleans registrar's office, 1934; martial law in Baton Rouge with criticism of officials forbidden, January 1935; state boards over local government; the 1938 city election cancelled [LOU] |
| OKL | Murray's 30 or more martial-law declarations; Marland's martial law around the Capitol to drill on state land, 1936 [OKL] |
| IDN | The 1933 Reorganization Act put every board under the governor; martial law at Terre Haute from July 1935, still in force at game start and lifted in early February 1936 [IDN] |
| SCA | Johnston declared the Highway Department in insurrection and occupied it with machine guns, October to December 1935 [SCA] |
| NDK | Langer refused to leave office, declared martial law and signed a "Declaration of Independence" in July 1934; the Guard did not back him [NDK] |
| IDA | Ross's repeated martial law, including the Teton pea strike of 1935 and Pierce in August 1936 [IDA] |
| RIS | The 1935 "Bloodless Revolution": the state Supreme Court vacated and the boards purged [NWE] |
| Others | Martial law in the East Texas oilfield, 1931 [TEX]; Minneapolis, 1934 [MIN]; Omaha, 1935 [NEB]; Gallup, 1933 [NMX]; Colorado's border, 1936 [CLR]; machine rule in Memphis [TEN], Kansas City [MSO], Jersey City [NJE] and Virginia [VIR] |

Mechanic: a three-step **emergency rule** ladder in states with such a record (a trait in `data/blocs.toml`, as
`machine` is now):

1. **Martial law** in a region (decision): stability up for a time, democratic popularity and the democratic
   movements down, a monthly cost while it lasts.
2. **Rule by decree**: elections can be postponed; the next election event becomes a choice to hold it or not.
3. **Suspend the constitution**: the government becomes non-aligned (or fascist where the far right is strong),
   with lasting penalties and a grievance for every neighbour that recognises Washington.

The AI climbs the ladder only in states with the trait, low stability and a strong non-democratic movement.

People climb and step back in the panel Emergency Rule (`tools/emergency_panel.py`), which also shows the waiting times and the next election.
The AI keeps its decisions; both run the same effects (`dsa_emergency_actions.txt`).

### 4.3 Coups

A coup event can fire when a state's veterans' leagues or far right are strong, stability is low and its Guard or
inherited regulars are unpaid. The government's player chooses how to answer: give in, buy off the officers, or
fight (a short civil war with the base game's mechanics). Candidates with a basis in the dossiers:

- **The far right:** the Black Legion in Michigan and Ohio [MCH][OHI]; the Silver Legion at Asheville, Spokane and
  in Minnesota [NCA][WSH][MIN]; the White Shirts' 1938 "revolution" plan at Chattanooga [TEN]; the Black Shirts in
  Georgia [GRG]; Winrod's Defenders in Kansas [KNS]; the Christian Front in New York and New England [NYK][NWE].
  The Butler testimony concerned a plot against Roosevelt, so in our timeline it did not happen [PEN].
- **Unpaid soldiers:** Fort Warren [WYO], Fort Meade [SDK], the regulars around Washington [MRY], with the
  dossiers' proposed military directorates.
- **The left** (councils and general strikes rather than coups): Teamsters Local 574 in Minneapolis [MIN],
  Communist-run Sheridan County in Montana [MTA], the miners' unions in West Virginia and Kentucky [WVA][KTY].
  Built in 0.9 as general strikes and councils in fourteen states with a recorded strike ([movements.md](movements.md),
  "The left's road to power").

### 4.4 Starting governments

No more non-democratic starts. Instead, **states with martial law in force on 1 January 1936 start on the first
step of the emergency-rule ladder** (decision 3), so the first choice of the game is whether to climb or step down:

- **Indiana** starts with martial law at Terre Haute in force [IDN]. In early February 1936, the month it was really
  lifted, an event asks McNutt's government to lift it or keep it. Keeping it opens the dossier's path where McNutt
  suspends the term limit and rules through the Legion and the Guard (**design**, [IDN]).
- The check script lists any other state whose dossier records martial law in force at game start, so the rule
  covers them too.

Georgia, Louisiana and Oklahoma, with the strongest records, can climb the ladder in the first year.

## 5. Agendas

Each state gets one agenda in `data/blocs.toml`, taken from its dossier's posture, which sets the AI's weights
and switches on a short branch of the shared tree:

| Agenda | What the AI does | States (from the dossiers) |
| --- | --- | --- |
| **Survive** | Seeks a protector or armed neutrality, settles disputes cheaply, builds forts | NEV, IDA, WYO, SDK, NDK, MSP, ARK, FLA, DEL, NHA, VMT, SCA, KTY (armed neutrality on the 1861 model), WVA (an outlet to the sea) |
| **Restore the Union** | Recognises Washington, joins the Compact, arbitrates | FED; MRY (Washington's protector); OHI (its "Columbus Restoration" casts Ohio as the lawful successor to the Union's forms, **design**) |
| **Expand** | Presses its disputes up the ladder, uses grade C claims | TEX, UTA, ARZ, CAL, WSH, PEN, VIR, TEN, MCH |
| **Build a bloc** | Convenes its bloc, absorbs members over time, manages the fault line | MAS (New England), NYK, ILL, MIN, OKL, LOU, CLR, MSO, KNS, IDN, WSC, GRG, NMX |
| **Join a bloc** | Joins its home bloc and follows the leader | NEB, IOW, NCA, ALA, MTA, ORE, NJE, RIS, CNT, MNE |
| **Seek a patron** | Climbs the foreign ladder of section 9 | None at the start. A state takes it on when its government's ideology matches a patron's, or when it is losing and isolated (survive states first) |

An agenda can change: a coup or emergency rule in a "join" state can make it "expand"; losing a war can turn
"expand" into "survive"; a bloc leader whose bloc breaks may turn to expansion.

Built in 0.6 (untested in game): `agenda` in [data/blocs.toml](../../data/blocs.toml) for every nation (Alaska,
not in the table, is "survive"), generated by `tools/agendas.py`. Each state starts with its agenda as a country
flag and a spirit with a small modifier. The AI strategies of section 6 are written for every agenda and switched on
by the flag. In disputes, expanders press, hold and escalate half as often again and settle half as often; survivors
and restorers settle twice as often and press half as often. A coup or a suspended constitution turns a "join"
state into an "expand" one, and capitulating in a dispute war turns an "expand" state into a "survive" one. Bloc
acceptance by agenda and the bloc-break change are built with section 8. The shared tree has a three-focus branch for
each agenda (x 65 to 83), shown only to a state holding that agenda's flag; changing agenda redraws the tree. Not
built yet: "seek a patron".

## 6. AI

- **Strategy entries from data.** The generator writes an AI strategy file for every state from its disputes and
  agenda: conquer or antagonise the other party in its grade A and B disputes when its agenda is "expand";
  protect and befriend its likely protector when "survive"; befriend Washington when "restore"; befriend its bloc
  partners when building or joining a bloc.
- **Bloc acceptance** depends on agenda, ideology, opinion and shared movements, not a flat 70 to 75 percent.
- **AI focus weights** for agenda branches, so the default path matches the dossier's posture (the standards'
  checklist asks for exactly this).

## 7. Washington's part

- **Arbitration.** A dispute between two states that recognise Washington can be sent to it. Washington's player
  answers an event setting the terms; a settled dispute adds legitimacy. This gives states a concrete reason to
  recognise Washington, which the observer run showed they lacked.
- **Wars between recognising states** cost Washington legitimacy unless it intervenes.

  Built in 0.6 (untested in game): a state that recognises Washington can send an open, pressed dispute with
  another such state to Washington for 25 political power (`Send It to Washington`). Washington awards it to either
  side or splits the difference (`dsa_arbitration.<n>1`), and the AI leans to the weaker side and to the split. The
  side ruled against (`.<n>2`) abides, losing without war, or defies Washington and withdraws its recognition. When
  two recognising states go to war over a dispute, Washington (`.<n>3`) imposes an armistice for 50 political power
  or stands aside. Legitimacy: +3 for an award that holds or a split, −3 for a defiance, +2 for a mediation, −3 for
  standing aside (`data/federal.toml`). States can also recognise Washington by decision outside the shared tree
  (50 political power, double after rejecting it or defying an award, and not for a year after defying one). The AI
  recognises freely only with the "restore" agenda; a survive, join or build state does it only while a neighbour
  presses a claim on it, and an expander never does. The Compact invitation is weighted by agenda too. In the 0.5
  release run one state of 48 recognised Washington; in the first 0.6 run, with a weight for every survive and join
  state and +5 legitimacy each, 26 did within five days and Washington proclaimed the Union in March 1936. In the
  second, at +3 each and +0.1 a month per recognising state, 17 recognised by September 1936 and Washington reached
  100 in October. A recognition is now worth +1 and 0.02 a month. A state that recognises Washington after the
  Compact is convened is invited at once (it invited only once before, so the Compact stayed at four members), and a
  state answering a claim from another recognising state can send it to Washington straight away. In the third run the
  Compact still stayed at five, because 13 of the 17 recognising states sat in other blocs and states that declined
  were never asked again. Washington now re-invites recognising states outside any bloc once a year, and the
  proclamation counts recognition, not membership: legitimacy 80 with 16 states recognising Washington or 16 held
  (from 0.10, a third of the states still standing, 16 at most: section 12.7).
  The Compact also lost Washington itself in that run: the base game's rules handed its lead to Indiana in January
  1939, and when Indiana elected a non-aligned government in November 1940 the democratic members left. It is now
  created from a faction template whose leader never changes, and Washington can convene it again if it ever finds
  itself outside a faction.
- **A rival restorer: Columbus** (decision 1). Ohio's Columbus Restoration (**design**, [OHI]) becomes a
  playable second road back to the Union, built in 0.6. Ohio claims to be the lawful successor to the Union's forms
  and competes with Washington for the same recognitions: a state that recognises one cannot recognise the other.
  - Ohio has its own restoration legitimacy, raised by its decisions and its recognitions, and convenes its own
    compact around the Fifth Corps Area.
  - Ohio can proclaim a restored Union under its own name, without the claim on every state of the old Union that
    only Washington's proclamation carries.
  - When either proclaims while the other still stands, the other gets a crisis: submit, merge (Washington as the
    capital of an Ohio-led Union, or Ohio as the first state of Washington's), or refuse, which gives both war
    goals on each other. A war between two Unions is the mod's largest possible conflict. It decides which of them
    is the Union, so the side that capitulates is annexed by the other, while no human player is at war with either
    (a player gets the game's peace conference). If Ohio wins it takes Washington's place: its Union is proclaimed,
    with claims on every state of the old Union (cores until 1.0). Until the fourth 0.9 run this war ended in the white peace of any
    capitulation between states, and Washington lost it in three months and kept its legitimacy and its Union.
    The stalemate rule (section 9) leaves this war alone, since its front can sit still for months (seven in the
    fifth 0.9 run, which the rule ended in a white peace); the two-year backstop still applies.
  - Balance: Ohio is tier 1 and Washington tier 5, so Ohio's restoration starts slower (it needs more
    recognitions) and every state that recognises Columbus first denies Washington.

  Built in 0.6 (untested in game) from `data/columbus.toml` by `tools/columbus.py`. Ohio, while it holds the
  "restore" agenda, can proclaim the Restoration by decision from June 1936, which ends any recognition it gave
  Washington. Its legitimacy starts at 5 and rises each month, with each recognition (+3) and through three
  repeatable decisions. States recognise Columbus by decision; one that recognises either restoration cannot take the
  other's decision, and each recognition of Columbus costs Washington 1. The AI weights it for Ohio's home bloc
  (Indiana, Kentucky, West Virginia), for Ohio's neighbours while a claim is pressed on them, and for restorers other
  than Maryland; expanders never take it. At 40 Ohio convenes the Columbus Compact, or invites into the faction it
  already leads; at 80, with 8 members or 8 states, it proclaims a restored Union under a cosmetic name and Ohio's
  flag, with no new claims. Either proclamation sends the other restoration a crisis (`dsa_columbus.3`): merge into
  the proclaimer's faction, or refuse, which gives both a `topple_government` war goal on the other. Not built:
  arbitration by Columbus.

  Since 0.9 Ohio's own tree ([OHI_tree.md](OHI_tree.md) section 2.8) begins the Restoration with its root focus,
  Proclaim the Columbus Restoration (same date and agenda; the decision is no longer generated while
  `begin_focus` is set in data/columbus.toml), and feeds legitimacy through the Fifth Corps Area, a convention and
  envoys whose offer the valley states accept or refuse. Its Concord of the Restorations, if Washington accepts,
  inclines both restorations to merge rather than fight in the two-Union crisis.

## 8. Blocs that break

Build [blocs.md](blocs.md) section 5's fault lines on top of disputes: a dispute between two members of the same
bloc (the Toledo Strip inside a Great Lakes Council, the Arkansas River inside a Rocky Mountain Union) becomes a
bloc crisis the leader must settle, and an unsettled one can split the bloc. Shared-division disputes are the first
crisis inside most Southern and Plains blocs.

Built in 0.6 (untested in game): when an ordinary member presses a dispute claim on another member of its bloc, the
bloc's leader gets a crisis event (`dsa_dispute.<n>6`): rule for one side, impose a compact for 50 political power,
or stay out of it. The member ruled against (`.<n>7`) abides, losing the dispute without war, or leaves the bloc,
which frees it to escalate; a bloc builder left leading no one turns to "expand". Bloc invitations, requests and
protection now depend on the answering state's agenda, on whether the two governments share an ideology, and on
opinion (`data/events/blocs.toml`); they were a flat 70 to 75 percent. Not built: shared movements in acceptance,
and the other fault lines of [blocs.md](blocs.md) section 5 (a larger neighbour's pull, ideology, resources).

Built in 0.9 (untested in game) with the bloc charters ([blocs.md](blocs.md), "Bloc charters (0.9)"): a larger
neighbour's pull and resource quotas as fault lines, and a charter's articles in acceptance and walking out.
Ideology remains only the bloc events' ideology factor.
Membership stays open to foreign nations, by decision after the second 0.8 run. There, through the base game's
ordinary faction diplomacy, Mexico joined the Union Compact and the Callista junta, Romania, El Salvador, Venezuela
and the Dominican Republic joined Washington state's Columbia Federation. The blocs carry no joining rule (the
base game's `joining_rule_americas_only` would keep them to the Americas), so a foreign member can bring a great
power's war to America or call a bloc abroad. Revisit if later runs show that doing harm.

## 9. Foreign patrons

The shared tree already has fascist, communist and authoritarian paths, but nothing outside North America takes
any interest in the states, so no state looks abroad. A divided America is the biggest prize of the decade for
every great power, and the dossiers record a channel into most states. This section gives states a sixth agenda,
**seek a patron**, and gives the patrons a reason to answer.

### 9.1 The patrons and their channels

| Patron | What it wants | Channels the dossiers record |
| --- | --- | --- |
| **Britain** (with Canada) | Democracies that trade with it, and a divided America kept friendly and out of the Pacific | British American Tobacco's Louisville company and Bingham, Kentucky's own publisher, ambassador in London [KTY]; Courtaulds' American Viscose works at Roanoke [VIR]; Lancashire and British buyers for Southern cotton and leaf [MSP][NCA][SCA] **(unverified in part)**; Britain as the largest holder of securities traded in New York [NYK] **(unverified)**; the long Canadian border [MTA][NDK][IDA][WSC] |
| **Germany** | Fascist states, and an America too divided to intervene in Europe | Opel, wholly owned by General Motors since 1931, building trucks for the German army [MCH]; Goodyear-Zeppelin at Akron [OHI]; the Bund's national base and camps [NYK][NJE][PEN], its western district [CAL] and Chicago's party cells [ILL]; the Boston consulate behind the Christian Front [NWE]; Pelley's Asheville operation [NCA]. Several German-descended populations rejected the Bund [MSO][WSC], so the channel is narrower than the census suggests |
| **Japan** | The Pacific coast neutral, above all the battle fleet California inherits | The largest mainland Japanese American community, beside the fleet anchorage [CAL]; the Seattle consulate and community [WSH]; Portland and Hood River [ORE]; the consulate general in Honolulu [HAW] |
| **The Soviet Union** | Any state that takes the communist path | The party's national leadership in New York [NYK]; California's leaders moving between the state and Moscow [CAL]; the Birmingham district and its "Black Belt self-determination" line [ALA]; the Finnish communities [MIN] |
| **Mexico** | The Southwest's Mexican communities protected, and the oil border settled | Over a thousand miles of border and consulates in every main Texas city [TEX]; Arizona's border towns and the repatriations [ARZ]; California's consulates and Baja landholdings [CAL]. Mexico nationalises its oil in March 1938 (outside the dossiers; to be checked), which gives it a natural quarrel with Texas |
| **Italy** (minor) | Prestige among Italian Americans | Fascist clubs and press in New York [NYK], and probably New Jersey and Philadelphia **(unverified)** [NJE][PEN] |

### 9.2 The ladder

Like the dispute ladder (section 3.3), each step is a decision for the state and an event for the patron. A human
playing a great power answers its own events, so no state is ever taken into a faction or a subject relationship
without its patron's consent, and no human state without its own.

1. **Open a consulate.** Opinion and a small trade bonus. Patrons whose ideology differs refuse after 1938.
2. **A trade agreement.** The patron gets the state's goods (Texas oil, Michigan trucks, Southern cotton and
   leaf); the state gets political power and civilian factories while the Depression lasts.
3. **A military mission.** Equipment and a research bonus from the patron. This is the first step the neighbours
   and Washington react to (section 9.3).
4. **Alignment**, in one of two forms:
   - **Join the patron's faction** (the Allies, the Axis or the Comintern). The state keeps its independence but is
     drawn into its patron's wars: an Axis state is at war with Britain when Britain is at war with Germany.
   - **Accept a protectorate.** The state becomes the patron's subject. The precedent is Newfoundland, a
     Depression-bankrupt dominion that gave up responsible government in 1934 for a commission appointed from
     London (outside the dossiers; to be checked before any text uses it). Safety, at the price of real independence. Britain only offers it to democracies, and a state can
     only ask while its economy is still in the Great Collapse.
   - A state that joins a patron's faction through the base game's diplomacy, without the ladder, counts as aligned
     all the same: in the third 0.6 run South Carolina asked its way into the Allies after the military mission, and
     neither its neighbours nor Washington reacted. Now the same consequences follow (`on_join_faction`).

### 9.3 The Monroe reaction

A foreign patron should make a state stronger and more endangered at once, which is what makes this a source of
conflict and not an escape from it.

- When a state accepts a military mission or aligns, every neighbouring state gets a war goal on it, and the
  dispute rules on limited wars (section 3.3) do not apply to that war goal.
- Washington gains legitimacy for each state that aligns abroad, and gets a decision to "liberate" it with a war
  goal of its own. States that fear foreign meddling get a reason to join the Union Compact, which the observer
  runs showed they lack.
- States that share the patron's ideology are not threatened: a fascist neighbour of an Axis state may follow it.
- When the patron is a democracy, only fascist and communist neighbours get the war goal. In the 1.2a run Illinois joined
  the Allies by diplomacy, which gave every neighbour one whatever its government; democratic Wisconsin and non-aligned
  Indiana went to war with it and were taken into the Axis.

### 9.4 What it needs first, and the risks

- **Governments that change.** Patrons answer ideology, and in every observer run the map stayed almost entirely
  democratic. Elections, emergency rule and coups (section 4) must come first.
- **Great-power AI.** Germany, Japan, Britain and the Soviet Union ignore the states today. Each needs ai_strategy
  entries to befriend and protect its clients, generated from the patron table.
- **Balance.** Allied protection would make a small state untouchable. Britain only takes a democracy into the
  Allies once it is itself at war (from September 1939 in most games); before that the only British route is the
  protectorate, which costs independence.
- **The world war.** Axis and Allied states in North America turn the European war into an American one. That is
  exciting, but it can also drag the United Kingdom's AI into an Atlantic campaign it handles badly. It needs its
  own observer runs.
- **Portrayal.** The fascist channels are real organisations with real victims. The patron decisions follow the
  portrayal rules in docs/lore.md as the movements do, and nothing presents alignment with Germany as anything
  other than what it was.

### 9.5 Built in 0.6 (untested in game)

`data/patrons.toml` and `tools/patrons.py`. The six patrons of section 9.1 with their channel states (the New
England dossier's channel is given to Massachusetts; Hawaii is left out, not being a state nation). Each step of
the ladder is a decision for a channel state (25, 50, 50 and 75 political power) and an event for the patron, who
answers for itself. A consulate gives both sides an opinion bonus, and after 1938 a patron of another ideology
refuses one. A trade agreement gives the state 50 political power and a civilian factory, and the patron 25. A
military mission sends 1,500 rifles and a land doctrine research bonus. Alignment puts the state in the patron's
faction if the patron leads one (Britain only while it is at war), or, for Britain, makes a democracy still under
the Great Collapse its puppet. The mission and alignment give every neighbouring state of another ideology a
`topple_government` war goal on the client; alignment also gives Washington 3 legitimacy and an event offering a
war goal of its own. Patrons befriend clients from the consulate and protect them from the mission. The state AI
weights the ladder only with the "seek a patron" agenda or a government that is not democratic and shares the
patron's ideology (Britain also takes a threatened democracy that wants to survive); restorers never climb it. The
agenda is set when a coup or a suspended constitution brings in such a government in a state with a channel to a
patron of that ideology. Not built: the patrons' great-power ideology checks beyond the four base ideologies, and
any Mexican oil quarrel.

After the second 0.6 run, where Michigan went from consulate to military mission in two months and Illinois fought
it from early 1938 to 1941: a patron step can be asked 180 days after the last was granted, the Monroe war goals
expire after 180 days unused and Washington's after a year. A war between states that no dispute started, while no
human player is in it on either side (a player makes peace through the game's own peace screen), ends:
- in a white peace once neither side has gained or lost a state for `stalemate_days` (180), measured weekly as the
  states the first declarer and its bloc control. Neither this rule nor the next counts while the country is at war with an overseas army on
  American ground ([common_front.md](common_front.md));
- otherwise after `war_limit_days` (730, counted from `on_declare_war`, or from the first week a state is found at
  war with another state with no clock running) on the lines as they stand: the first
  declarer and each state fighting it keep at most `settle_regions` (2) enemy states they control next to their own
  territory, never a capital, and then make peace.

When a war ends either way, everyone on the other side and their blocs make peace with every state they fight outside
a dispute, so states that joined later cannot keep it going. A state that capitulates goes to the game's own peace
conference, whoever is fighting (from 1.7, section 12.8). Where a white peace cannot end a war,
because another country leads one side (a state in the Axis or the Allies), a limited peace conference with nothing
to share takes the loser out of the war alone. In the third 0.9 run Michigan joined the Axis through its German
patron, and Washington, the Compact and most of Michigan's neighbours stayed at war with it from November 1939 into
1942, through two capitulations, with no clock running: none of those declarations reached `on_declare_war`. The Compact still defends a member
attacked outside a dispute, and backs a member's offensive war outside a dispute too, by design (in the third
0.7 run Wisconsin's and Illinois's wars on a fascist Michigan drew in the whole Compact). Only dispute wars suspend
the member, since there Washington's arbitration choice decides whether the Compact joins. Until the second 0.7 run every such war ended in a white peace after one year, whatever
had happened in it, and each state that joined later had a year of its own, so the Compact was at war from June 1941
into 1943.

## 10. Build order and targets

**0.5:** `data/disputes.toml` with the grade A and B disputes and the shared divisions; the map splits for
territory disputes; the escalation ladder and settlements; claims and war goals within the tier budget; AI strategy
generated from disputes; elections on real dates; the emergency-rule ladder (with Indiana's start) and coups. The Guard
muster and the militia decision (section 3.6).

Built so far (0.5.0, untested in game): 19 grade A and B disputes in [data/disputes.toml](../../data/disputes.toml),
generated by `tools/disputes.py` into a Disputes decision category for each party. The ladder is press (a claim on the
other party's state, and an event: counter-claim, offer a compact or give way), standoff (the Guard on the Line spirit,
and an event: hold or back down), and after 60 days of standoff and not before 1 July 1937, war with a
`take_state_focus` war goal. A compact can be offered at any point short of war except a standoff's first 60 days (in the ninth observer run compacts the day after a standoff left 1939 and 1940 without wars), and a party in a bloc with the other
can leave or expel it. After 60 days of war the attacker is offered an armistice (checked weekly) on the lines as they stand: a side that
holds the stake it fights for takes it (from 0.7, section 12.7), otherwise the side nearer surrender loses the dispute,
or both drop their claims. A side a quarter of the way to surrender can concede the dispute; a refusal holds for 60 days. A compact closes a dispute for three years (five froze the map through 1939); a dispute won or lost reopens after two, when the loser's
spirit wears off, and only the loser may press it (from 0.10, section 12.7). Ending a dispute war makes peace between both sides' blocs, allies against allies included. A capitulation in a
dispute war goes to the game's own peace conference, and the dispute closes behind it (from 1.7, section 12.8). The winner and
loser get timed spirits for two years. AI
weights follow `strength_ratio`, and an ai_strategy file has each party antagonise the other while pressing and try
to conquer it while at war. Parker Dam starts pressed by Arizona. The Toledo, Upper Peninsula and Kansas City splits
are stakes: only the side without the state can press and escalate, the war goal is that state alone, and the winner
takes it. Every other dispute war wins a building or water rights (section 3.1); in the sixth observer run every war
ended in a white peace with only spirits changing hands. A state presses at most as many claims at once as its tier
allows (2, 2, 1, 1, 0); a tier 5 state never presses first but can answer a claim.

Also built (0.5.0, untested in game):
- **Shared divisions** ([data/shared_divisions.toml](../../data/shared_divisions.toml), `tools/divisions.py`): the ten
  divisions of section 3.5, each with its 1936 headquarters state from the dossiers (29th Maryland, 30th Georgia, 31st
  Florida, 32nd Michigan, 34th Iowa, 35th Nebraska, 38th Indiana, 41st Oregon, 44th New Jersey, 45th Oklahoma). The
  headquarters state can claim it (a staff spirit, army experience and command power; a two-year grievance for the
  others, who may decline it at a small stability cost); any member can put it under a joint command while every
  living member is in one bloc (checked monthly: it lapses if one leaves, and the division is open again); any member
  can split it, which closes the question. "Fight for it" is the grievance feeding the disputes and blocs, not a
  separate war.
- **Elections** ([data/politics.toml](../../data/politics.toml), `tools/politics.py`): an event on every date in
  section 4.1, scheduled at start-up, a primary event in the eleven one-party Southern states. The winner is drawn by
  weight, about the square of each ideology's popularity in tenths, times 1.5 for the party in power; movements count
  through the popularity they drift. On the eighth observer run's popularities that gives three to five changes of
  government by election from 1936 to 1940. Winning never ends elections. Delaware's dates are not in the table above
  and are marked unverified. A new government gets the game's generated leader for its party.
- **Emergency rule**: the three steps of section 4.2 as decisions for the thirteen states with the new
  `emergency_rule` trait (GRG, LOU, OKL, IDN, SCA, NDK, IDA, RIS, TEX, MIN, NEB, NMX, CLR), each step lasting 90 or 180
  days before the next. Martial law weakens the movements it was used against (Farmer-Labor, the industrial unions,
  civil rights, the Communist left). Rule by decree lets the government postpone an election that would remove it.
  Suspending the constitution keeps the governor, makes him non-aligned or fascist (fascist where the far right is at
  40 or the fascist vote over 25 percent), ends elections, and tells every neighbour that recognises Washington. The
  AI climbs only with low stability and a strong non-democratic movement. Indiana starts with martial law at Terre
  Haute and decides on 3 February 1936 whether to lift it.
- **Coups**: the thirteen candidates of section 4.3 (the left's general strikes are left for later). From 1937 a coup
  can come with a 10 percent monthly chance when stability is under 0.65 and a named movement is at 30, or for the
  unpaid soldiers when stability is under 0.55 (0.6 and 0.5 until the third 0.6 run, where only Michigan ever
  qualified). The government gives in, buys off the officers for 100 political power,
  or fights: the loyal Guard wins three times in five. Three years before the next.

Not built yet: the check that lists every state whose dossier records martial law in force at the start (only
Indiana is listed by hand) and named leaders for new governments. The left's councils and general strikes came in
0.9 ([movements.md](movements.md)).

**0.6:** agendas and their shared-tree branches; bloc acceptance and fault lines; Washington's arbitration; the
Columbus Restoration; grade C claims. Foreign patrons (section 9): the patron table, the ladder, the Monroe reaction and great-power
AI strategies, after elections and coups.

**Unique focus trees, from 0.7** (README roadmap step 5; [standards.md](../standards.md) section 4: 80 to 120
focuses each). They come after 0.6 because a unique tree mostly replaces the shared tree's political, economic and
foreign branches with ones built on the systems above (disputes, movements, elections and coups, agendas, patrons);
written earlier, they would be rewritten when those land.
- **0.7: Washington, D.C.** [FED.md](FED.md) already holds much of its design, and its tree hooks into legitimacy,
  the Union Compact and 0.6's arbitration.
- **Then one or two states a release**, the most game-changing starts first: Texas (the Oil Compact), Louisiana
  (the Long machine; its dossier does not ask for a full tree, but no start is more distinctive), Georgia
  (Talmadge), Ohio (the Columbus Restoration) and California (the Pacific fleet).
- **The rest of the 24 states whose dossiers ask for a full custom tree:** Alabama, Hawaii, Illinois, Indiana,
  Kentucky, Michigan, Minnesota, Missouri, Montana, New England, New Jersey, New York, Oklahoma, Pennsylvania,
  Tennessee, Utah, Virginia, Washington, West Virginia and Wisconsin. Contributors can write any of these in
  parallel ([CONTRIBUTING.md](../../CONTRIBUTING.md)).

**Later:** secession movements inside states, which the dossiers already record: Jefferson [ORE][CAL], Absaroka
[WYO][SDK][MTA], Lincoln [IDA], Superior [MCH], Franklin [TEN], Chicago and "Egypt" [ILL], Sequoyah [OKL] and New
York City [NYK]. Six of them (Absaroka, Jefferson, Sequoyah, the Iron Range, Egypt and New York City) were built in 0.9, after
the 0.7 regional map; their design is in [movements.md](movements.md), "Secession movements (0.9)".

**Targets for an observer run, 1936 to 1942** (alongside the standards' existing targets):
- Two to five wars between states, none before mid-1937 in most runs. Raised for 0.6: the 0.5 release run had ten from
  July 1937 to 1940, two or three a year, with no state annexed, which is the level of conflict wanted.
  Raised again after 1.0d, to between one and 4.5 a year (3.5 before): the 1.0.1 runs had 2.9 to 4.0, most of the rise in
  1937, for a reason not yet found. No state died early, none held a quarter of the country, and the map consolidated.
- One to eight changes of government by force. Until 0.10c the target was three to eight of any kind; the 0.10b and 0.10c
  runs had 18 and 22, most of them by election, and that is the liveliness wanted, so elections are no longer counted.
- At least one bloc breaks or loses a member.
- At least a quarter of grade A and B disputes settled by compact or arbitration rather than war. A third until 1.0d; runs
  1.0c and 1.0d had 28 and 29 per cent, and more timid AI states would have made a duller map.
- Washington reaches 40 in some runs and 80 in very few ([FED.md](FED.md)).

The fourth 0.6 run (AI only, to December 1954) met these from 1936 to 1942 except the last. Nine dispute wars
from July 1937 (seven won, two drawn) against 46 disputes won without war and six arbitrated by Washington; five
changes of government (communists elected in Washington state and fascists in New Jersey, the Black Legion's coup
attempt in Michigan crushed and the fascist coup in New York in July 1942); the Union Compact lost a member. But
Washington reached 80 in June 1937 and proclaimed the Union in July, as it reached 80 in three of the four 0.6 runs,
so that target was too strict for a remnant the AI states now recognise for good reasons. Left for 0.7: no state
was annexed and only Toledo changed hands in nineteen years, the Compact draws every dispute with a member into a
war across the continent, and the proclaimed Union has nothing further to pursue.

## 11. Decisions

Each open question was settled in favour of the more dynamic option.

1. **Ohio's Columbus Restoration is playable** (0.6), as a rival to Washington's restoration that competes for the
   same recognitions and can end in merger or a war between two Unions (section 7). Two restorers turn
   "restore the Union" from a slow solo project into a contest the other states choose sides in.
2. **Territory disputes get their own map states** where the provinces allow it (section 3.1). Small,
   self-contained stakes make limited border wars possible, where otherwise every war risks a whole nation.
3. **Indiana starts on the emergency-rule ladder** with martial law in force, and decides in February 1936 whether
   to lift it (section 4.4). The game opens with a real political choice, and the rule covers any state whose
   dossier records martial law in force at game start.
4. **War goals come by direct effect** from a standoff that escalates, bypassing world tension, but only for the
   states at stake, at a cost, and not before 1 July 1937 unless the other party escalated first (section 3.3).
   Waiting for world tension would leave the continent at peace until the European war.
5. **Everything works with the base game alone; owned expansions add to it.** Disputes, the ladder, elections,
   coups and restoration use only base-game effects (claims, war goals, civil wars, factions). Where an
   expansion's feature does the job better, such as faction goals and upgrades or intelligence operations, the
   script uses it behind an expansion check. Expansion checks must be tested in multiplayer, since the standards
   forbid anything that can differ between machines.

## 12. Consolidation (0.7)

Status: **choices made (A3, B1, C1, D1; section 12.6) and built (0.7.0 draft, untested in game; section 12.7).**
Built on branch `dev-0-7-consolidation` alongside the regional map ([regions.md](regions.md)), which is built on its
own branch; the two meet in `stake`.

### 12.1 What the fourth 0.6 run showed

The fourth 0.6 run (AI only, 1936 to December 1954) kept 1936 to 1942 as wanted and then stood still for twelve
years:

- **Nothing consolidates.** No state was annexed and only Toledo changed hands (to Michigan, November 1938). Wars
  were won again and again to no effect: Michigan beat Wisconsin over Green Bay three times, Pennsylvania took a
  dockyard from Delaware twice, and New Jersey and New York capitulated in five wars between 1944 and 1951 and came
  back each time. The capitulation guard (section 10) turns every collapse into a lost dispute and a white peace.
- **The Compact makes every member's quarrel continental.** Its fifteen members run from New Hampshire to Oregon.
  In the autumn of 1938 Washington state escalated the Columbia against Oregon and Michigan the Toledo Strip against
  Ohio, both Compact members, and all fourteen members and Washington joined: about fifty pairs of states at war.
  The same happened over Share Our Wealth (Louisiana against Mississippi, 1942), West Florida (Alabama against
  Florida, which brought in the Oil Compact, 1945), the Columbia again in 1943, 1952 and 1953, and Deseret in 1954.
  A member against a member cannot happen: escalation already needs the two to leave a shared bloc first.
- **The proclaimed Union has nowhere to go.** Washington proclaimed in July 1937 and sat at 100 legitimacy almost to
  1954 with cores on every state and nothing that used them. Legitimacy past the proclamation buys nothing.

What is wanted: about two to three dispute wars a year, each of which changes something that lasts, and no runaway
conqueror. The answers below keep the 1936 to 1939 guards and let consequences grow from 1940.

### 12.2 Wars that settle something

**Stakes move, and a stake can be a ladder.** A territory dispute with a `stake` already hands the stake state to
the winner (section 10). Today only three disputes have one, because only three states are split; the regional map
gives every territory dispute and grade C claim a stake region ([regions.md](regions.md) section 4). This branch
makes `stake` accept a list as well as one state: the war is fought over the first stake the defender still holds,
and the winner takes that one only. Texas's claim to the 1836 borders can then run Little Texas, Raton and the Rio
Grande heartland one war at a time, as regions.md proposes. A single number keeps working, so the regions branch's
data merges unchanged. Prize and water disputes keep their building and water rights.

**A dispute decided by war stays decided** (choice A). Today any dispute won, lost or abandoned reopens after two
years (`rematch_days`), which is why Wisconsin could lose Green Bay three times. Options:

- **A1, closed for good** (recommended). A dispute won by war (armistice, concession or capitulation) never opens
  again, except that a stake ladder moves on to its next rung after `rematch_days`. A dispute settled without war
  (given way, backed down, awarded, compact) reopens as now. With about 45 wars to 1954 against 28 disputes and
  their extra rungs, the quarrels thin out by the late 1940s, which is what consolidation looks like.
- **A2, closed for ten years**, then either side may press it again.
- **A3, revenge only.** Only the loser may press it again, after five years; the winner is satisfied.

**Defeat accumulates** (choice B). Each state counts its capitulations in dispute wars and other state wars from
1 January 1940 (`dsa_defeats`). Before 1940 nothing changes: the guard turns every capitulation into a lost dispute.
From 1940, at the threshold, the winner is sent "Terms for [loser]" in place of the automatic white peace:

- **Make it a subject.** The loser becomes the winner's puppet (the base game's subject), leaves its bloc, and
  joins the winner's faction if there is one. It keeps its government, its decisions and its player. A subject that
  later wins its independence back starts its count again.
- **Annex it.** The loser's states pass to the winner, the base game's annexation. Never offered against a state a
  human plays: a player's state can be made a subject but is only annexed if its player accepts in the event they
  are sent ("Accept the union" or "Submit as a subject").
- **Be generous.** A lost dispute and a white peace, as now.

Options for the threshold and the outcome:

- **B1, subject at the second defeat, annexation from the third** (recommended). New Jersey and New York would
  have become subjects in 1945 and 1946 and been annexable from 1947. The AI winner chooses subject three times in
  four at the second, annexation twice in three at the third, and less often against a much larger loser.
- **B2, annexation from the second defeat.** Faster consolidation; more risk of a snowballing winner.
- **B3, forced into the winner's bloc only.** The loser joins the winner's faction (leaving its own), and the map
  never changes colour. Gentlest, but blocs consolidate rather than states.

Whatever is chosen, a winner can hold at most two subjects from terms at once, so a single strong state cannot
swallow its region in a decade. Washington as a winner is offered the same terms, and a state it annexes joins the
proclaimed Union.

### 12.3 The Compact and its members' wars

A dispute war is a border war between two states and their neighbours' blocs. The Union Compact is a continental
faction with one leader who never changes, so the base game calls all fifteen members into any war against one of
them (choice C). Options:

- **C1, members stand aside unless Washington calls them** (recommended). When a dispute war starts and either
  party is in the Compact, every other member, Washington included, makes peace with the other side within the week
  (the same white peace the dispute's end uses, checked weekly so a member that is called in again is taken out
  again). Washington is sent "A Member at War":
  - **Demand an armistice** (50 political power). The attacker is sent the demand: accept, and the dispute closes
    as by compact and Washington gains as for a mediation; or refuse, and Washington loses legitimacy as for
    standing aside and the war goes on between the two. The AI attacker accepts in proportion to the Compact's
    strength against its own.
  - **Defend the member** (100 political power). Washington and every member join the war on the member's side
    (`add_to_war`), as in 0.6 but chosen. Legitimacy +3 if the member wins, −5 if it loses. The AI defends rarely:
    against a fascist, communist or foreign-aligned attacker, or one at war with Washington before.
  - **Leave it to them.** The member fights alone; legitimacy −3, as standing aside costs now.

  The existing "War Between Our Friends" event stays for two recognising states outside the Compact.
- **C2, the Compact is a shield.** No dispute with a member can become a war: escalation is replaced by a binding
  award from Washington, and a party that refuses it (an outsider, or a member that leaves the Compact) may then
  escalate against the member alone, with the Compact standing aside. Quiet, but fifteen states would almost never
  fight, which works against both two to three wars a year and consolidation.
- **C3, members stand aside, no event.** C1's release without Washington's choice. Simplest; Washington does
  nothing with its Compact.

### 12.4 After the proclamation

Proclaiming the Union gave Washington cores on every state (claims from 1.0, see federation.md section 11) and then nothing to do. The answer is reunion, by
consent first and by force only against states that have refused it (choice D; more than one may be chosen).

- **D1, admission by consent, paid in legitimacy** (recommended). After the proclamation Washington's legitimacy
  becomes something it spends. "Offer Admission to the Union" (365-day cooldown, 15 legitimacy, needs 80) invites
  one state that has been in the Compact for two years, or recognised Washington for three, has no war with
  Washington's members and shares its ideology group (democratic with democratic; any non-aligned or same-ideology
  government otherwise). The state answers: accept, and it is annexed into the Union with its states, cores and
  Guard; or decline, and it is not asked for two years. The AI accepts at about 60 percent with the "restore"
  agenda, 30 with "survive" or "join a bloc", 5 with "build" or "expand", higher when it is losing a war or under
  0.3 stability. Washington gains about 25 legitimacy a year from its Compact of fifteen and its decisions, so the
  cooldown, not legitimacy, sets the pace of one state a year, so the Union might hold six to twelve states by 1954 in an AI game. A player decides for their own state.
- **D2, the ladder of [FED.md](FED.md) section 3.2.** Admission goes through a subject stage: an accepting state
  first becomes a Member State (Washington's puppet, its own government and army kept), and after two years as one,
  with legitimacy at 80, Washington can federate it (annexation) by decision, which the member's player must
  accept. Slower and closer to FED.md; it needs the base game's puppet rules to sit well with the Compact faction.
- **D3, a war of reunion.** From 1940 Washington can declare a war of reunion on a neighbour of its Union that
  rejected it, defied an award or attacked a member (30 legitimacy, one at a time, two years between). The war is
  exempt from the year limit, and a capitulation in it ends with annexation (or a subject, if the loser is a human
  player and refuses union), the one place outside choice B where a state can be conquered. Legitimacy then falls by
  10 if the war is lost.
- **D4, Columbus the same way.** If Ohio proclaims, it gets D1 (or D2) for its own compact, paid in its own
  legitimacy, and admitted states join the Restored Union. Columbus claims no state that has not consented, so it
  gets no war of reunion. The two-Union crisis (section 7) is unchanged.

### 12.5 Targets for the 0.7 observer runs

Alongside section 10's targets for 1936 to 1942, which stay:

- Two to three dispute wars a year over the run, and from 1940 at least half of them change something that
  lasts: a stake, a subject, an annexation or a dispute closed for good.
- At least two stakes change hands by 1942 (with the regional map), and at least one state is a subject or
  annexed by 1950.
- No Compact member's dispute war brings in more than its two parties, their blocs and, if it chose to defend,
  Washington's Compact.
- A proclaimed Union admits between three and twelve states by 1954, and no single state other than the Union
  holds more than eight of the 48.

### 12.6 Choices for the user

| | Question | Recommended |
| --- | --- | --- |
| A | What happens to a dispute won by war | A1: closed for good, except that a stake ladder moves to its next rung |
| B | What repeated defeat brings from 1940 | B1: subject at the second, annexation from the third (replaced by B2, annexation after an overrun) |
| C | Compact members' dispute wars | C1: members stand aside unless Washington calls them, with an armistice demand |
| D | Reunion after the proclamation | D1 and D4: admission by consent paid in legitimacy, for Columbus too |

Chosen on 21 December 2026: **A3** (only the loser may reopen a dispute decided by war, after five years), **B1**
(subject at the second defeat from 1940, annexation from the third), **C1** (members stand aside unless Washington
calls them) and **D1** alone (admission by consent; no subject stage, no war of reunion, nothing new for Columbus). Also
decided: a stake ladder keeps its exception to A3, so a winner that took one rung may press for the next after
`rematch_days` while the loser still holds one.

**D4 added on 24 December 2026.** In run 1.5d Columbus annexed Washington in February 1940 and then had no way to admit a state.
Now a Union proclaimed in Columbus seats conventions on Washington's terms, and each state decides for itself. Once Washington is
gone, a state that recognised it counts as recognising the Union that is left, and may recognise Columbus too. Winning the war of the
restorations raises Ohio's legitimacy to 80, enough for a first convention.

### 12.7 Built in 0.7 (untested in game)

- **Stake ladders** (`tools/disputes.py`): `stake` in `data/disputes.toml` takes one state or a list. Pressing claims,
  and escalating declares war over, the first stake on the list the other side holds; the winner takes that one, and
  a side can press only while the other holds a stake. No dispute has a list yet; the regional map's stakes add them.
- **Decided by war** (A3): a dispute won by war (armistice, concession or capitulation) is never pressed again by the
  winner (`dsa_dsp_<id>_satisfied`), and by the loser only after `revenge_days` (1095, three years, since the first
  0.8 run, where five years left no dispute war from 1939 to 1943; `dsa_dsp_<id>_humbled`). One
  exception keeps ladders alive: when the winner took a rung and the loser still holds one, the winner may press for
  the next after `rematch_days`, as before. A draw or a compact reopens as in 0.6.
- **Decided without war** (0.10, after the 0.10d run): a claim given way to, a standoff backed down from and an award also
  satisfy the winner, and the loser may press again after `rematch_days`. In 0.10d the same side won the same dispute
  again in 17 of 33 such wins, Kansas over Colorado four times. A loss in any form clears the mark, so a dispute that
  each side has won once stays open to the last loser. Foreign disputes follow the same rule. A grade C claim
  that wins is closed for good, as only its claimant can press it. **Watch:** two to four of
  the nine to eleven dispute wars in each 0.10 run grew from such a repeat, so wars may become fewer.
- **Overrun** (B2, after the fifth 0.9 run; removed in 1.7, section 12.8): when an AI state capitulates to an AI state in a war between states, a
  dispute war or any other, the winner annexes it if the war ended in an overrun: the winner holds the loser's capital
  and more than half its regions, and the loser has no more than `annex_max_states` (3) regions. It is measured at
  capitulation, before the peace hands occupied regions back, and costs the winner `annex_stability_cost` (0.05)
  stability. Anything short of an overrun ends as before, with the dispute lost and a white peace. In a war outside the disputes
  the winner then keeps one region it holds next to its own, never the capital (1.6.2, asked for by the user on 26 December 2026). A human player's
  state is never annexed this way. A stability floor for the winner was tried and dropped in testing: a state that
  has just fought a war is rarely above half, so it blocked nearly every annexation. The victor of a war outside the
  disputes is the state holding the loser's capital.
  This replaced B1, a count of capitulations from 1940 that offered the winner a subject at the second and
  annexation from the third: the count was invisible in play, and it ignored how the war had gone.
- **The Compact stands aside** (C1): when a dispute war starts with a Compact member as a party, the member leaves the
  Compact just before war is declared (`dsa_dsp_<id>_suspended`) and Washington readmits it at the start of the first
  month after the dispute is settled in which it is at peace (`dsa_compact_readmit`), so the Compact is not called in. The
  game does not let a country leave a faction at war, so a member whose Compact is already at war stays in, and the
  Compact fights beside it (the `defended` flag, as if Washington had brought it in). In the first 0.7 run every member, Washington included, made peace with
  the other side instead (`dsa_dsp_<id>_release`, still run weekly for anyone called in another way), and as
  Washington led the defence its peace ended all five Compact members' wars within days. Washington is sent "A Member at War" (`dsa_arbitration.<n>4`): demand an armistice of the attacker for
  `armistice_cost` (50) political power, bring the whole Compact in for `defend_cost` (100), which stops the release
  (`add_to_war`; +3 legitimacy if the member wins, −5 if it loses), or leave them to it (−3). The attacker answers the
  demand (`.<n>5`): accept, closing the dispute as a compact would (+2), or refuse (−3). The AI demands an armistice
  three times in four with the political power for it, and brings the Compact in mostly against an attacker that is
  not democratic. The 0.6 mediation event stays for two recognising states outside the Compact.
- **The lines as they stand** (first 0.7 run): the armistice offered after `truce_days` gives a side the stake it
  holds (controls) at the time, before surrender is weighed. Under surrender alone neither side of a war over one
  small region got past 10% in two to four months, so Green Bay and Share Our Wealth were drawn.
- **Conventions** replaced the single offer below after run 1.0b: up to three states at once ([federation.md](federation.md)).
- **Admission by consent** (D1, `tools/federal.py`): after the proclamation Washington can "Offer Admission to the
  Union" every 210 days (`admit_cooldown`) at 80 legitimacy or more, spending 15 whether or not the offer is accepted. It
  goes to a state no one else's subject that has been in the Compact for two years or recognised Washington
  for three, and shares Washington's ideology (any non-aligned state if Washington is not democratic); restorers
  first. The state accepts (annexed into the Union with its troops) or declines and is not asked for two years
  (`dsa_compact.3`). The AI accepts about three times in five with the "restore" agenda, three in ten with "survive"
  or "join a bloc", one in twenty otherwise, twice as often under 0.3 stability.
- **Reunion as the map consolidates** (0.10, after the 0.10e run): the proclamation needs a third of the states still
  standing to recognise Washington, 16 at most. The fixed 16 moved out of reach as leagues federated: in 0.10e 40 states
  were left by 1941, 14 or 15 recognised Washington, and it proclaimed only in November 1943. Ohio then declared war
  within days, which barred every Compact member from admission, so none entered by 1945. A state at war can now be
  admitted when each of its enemies is at war with Washington or allied to a country that is. Any other war would vanish
  with the state, so a state in one waits, as does a party to a dispute war or a state that has capitulated.

### 12.8 Surrenders belong to the game (1.7)

Decided by the user on 27 December 2026: a small neighbor annexed by an aggressive one is a realistic outcome, and the mod should not
fight the game's own rules to prevent it.

- **Removed:** the peace made in `on_capitulation_immediate`, the hidden event an hour later that gave the land back, the overrun rule and
  the ceded region. They caused two bugs in which a state stayed occupied for good: New York in the first multiplayer match, and Ohio in
  run 1.7e, where the weekly check closed the dispute in the hour between the two steps. A state that surrenders goes to the game's peace
  conference, in dispute wars, other wars between states and foreign disputes alike.
- **Kept:** the armistice after 60 days, the offer to concede before a surrender, the peace after 180 days of stalemate and the
  limit of two years, all between states that have not surrendered. Where one of those settlements ends a war with a state that has surrendered
  (an ally of the loser, say), a peace conference is held between the two alone, because a white peace would leave it occupied.
  The wars that decide which Union is the Union still end in annexation (section 5 and `tools/federation_roads.py`).
- **Next:** protection that is quick to find (fear of a stronger neighbor that claims land or justifies a war, and leagues that answer in
  days), and ways to appease a stronger neighbor built from the game's own pacts, resource rights and subjects.
