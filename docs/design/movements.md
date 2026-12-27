# Movements

Status: **first version built, balanced in AI observer games (0.4.0).** Data: [data/movements.toml](../../data/movements.toml).
Code: [tools/movements.py](../../tools/movements.py). Background: [blocs.md](blocs.md) section 3.

Movements are the cross-state political networks of the 1930s: Share Our Wealth, Father Coughlin's Social Justice
movement, Farmer-Labor, the industrial unions, the far right and the others. Each has a **strength from 0 to 100
in every state**, seeded from the dossiers, and the strengths change every month.

## How strength changes (every month, for every state)

| Rule | Effect |
| --- | --- |
| **The Depression** | While a state still has the Great Collapse or the Slump Easing spirit, the protest movements (Share Our Wealth, Social Justice, the Townsend clubs, the far right, the Communist left, the veterans) grow by 0.3. |
| **Recovery** | Once the slump has ended in a state, those movements fade by 0.2 a month. |
| **Spread** | A movement at 40 or more in a state adds 0.5 a month to it in every neighbouring state nation where it is at least 10 weaker. This is how Long's clubs spread out of Louisiana. The gap keeps neighbours from pushing each other up to 100: in the first observer run, without it, most movements in most states reached 100 by 1940. |
| **Limits** | Strength stays between 0 and 100. |

## What strength does

- **Ideological drift.** Every movement pushes popularity towards its ideology, in proportion to its strength:
  0.0003 a day per point, so a movement at 40 adds 0.012. The drift for all movements is shown together in one
  "Movements" modifier on the country.
- **Demands for power.** A movement with a ruling ideology (Share Our Wealth and Social Justice: non-aligned; the
  far right and the veterans' leagues: fascist; the Communist left: communist; Farmer-Labor and production for use:
  democratic) that reaches 60 in a state whose government is of another ideology has a one-in-ten chance each month
  of demanding power. The government concedes (the ruling party changes) or refuses (stability falls by 10% and the
  movement loses 15). A human player always decides. The far right and the Communist left demand at 45. Until
  0.9 the thresholds were 75 and 55, and no demand fired in four runs: outside states already ruled by their
  ideology, the strongest such movements peaked at about 62, and the far right at 50.

## What a government can do

The Movements panel (from 1.7, [tools/movement_panel.py](../../tools/movement_panel.py)) shows the six strongest movements in the
state, strongest first: a brass dial laid flat with a needle, a red line where the movement makes its demand, an arrow while it grows or fades by itself, and a
word on what comes next. Pointing at a row tells who they are and what moves them; the last line lists all of them. The rows
change places once a week, never after a click, so that the next click does not hit another movement.

People act with the two buttons on a row. The AI uses decisions that people no longer see, and both run the same effects. For each
movement at 15 or more:
- **Crack down** (50 political power): strength falls by 20, stability by 3%. Usable again after 90 days.
- **Court** (25 political power): strength rises by 15 and its ideology gains 3% popularity. Usable again after 90 days.
  Each movement also gives something of its own for those 90 days (from 1.6; [courting.toml](../../data/ideas/courting.toml)):
  Industrial Unions 4% factory output, the Business Federation 5% construction speed, Civil Rights 5% recruitable population. The
  boycott wins opinion in Britain and France and loses it in Germany. The Veterans' Leagues and the Far Right cost stability.
  A game as Connecticut showed why: the movements it could court all gave the same thing.

**Movements for rights** have a Crack Down button of their own (added 27 December 2026, not yet tried in the game). From 1.0.1 until then they had
none: the ordinary crackdown was cheaper than suppressing their demand. That left even a fascist government waiting for the demand
before it could act, which players found odd. The button now does exactly what suppressing the demand does, at the same price: strength
falls by 15, stability by 8%, and the movement's suppression spirit runs for 730 days, during which neither can be repeated. It is open from a strength of
15 while a demand is unmet, and a communist government does not have it, as in the event. The AI has no such decision: it suppresses by
answering the demand.

The AI cracks down on a movement of another ideology once it reaches 50, and courts a movement of its own
ideology only while it is below 40.

## Movements and Political Actions

Status: **built on 27 December 2026, not yet tried in the game**; whether it ships in 1.7 or 1.7.1 is open. Code:
[tools/movements.py](../../tools/movements.py) (`BANS`, `CENSORSHIP`), numbers in `[settings]` of
[movements.toml](../../data/movements.toml).

### What the base game's actions do

Read in `common/decisions/political_decisions.txt`, version 1.20.2. None of them knew of our movements.

| Action | Offered to a state when | Cost | Effect |
| --- | --- | --- | --- |
| Ban Fascism, Ban Communism, Ban Democratic Parties | another ideology governs and the party has more than 0% (visible) but less than 20% (usable) | 100 political power, and stability of 0.66 times the popularity it wipes out: up to 13% | popularity to nothing at once, then -0.05 a day, until that ideology comes to power |
| Outlaw the non-aligned party | **never:** only countries on the generic focus tree get it, and no state uses that tree | | |
| Institute Press Censorship | always, one for the ideology in power | 150 political power | for 360 days: +0.03 a day for the ruling side, -0.01 for each other side |

**The AI never takes any of them in our states:** their AI weight is 0 except for a few named countries.

### Where popularity and strength touch

| Direction | Where |
| --- | --- |
| Strength moves popularity | the daily drift; the Rally focuses of the shared tree; Court, whose 3% comes with the click and not from strength |
| Strength decides on power | demands for power, whatever the party's popularity; the shared tree's "strong" and "dominant" conditions; the general strike |
| Both at once, by the same event or focus | the unique trees, events, strikes, emergency rule |
| Popularity moves strength | nowhere, and still nowhere: what a government does to a party now reaches its movement, how many vote for it does not |

### The rule

- **While a party is banned**, the movements of its side that want to govern lose 0.5 a month.
- **While the press is censored**, the movements of every other side that want to govern lose 0.2 a month. This follows the
  decision that is running, not the government of the day, as the censorship's own effect on popularity does.
- **Neither takes a movement below 20.** What is left goes underground. A banned movement can still demand power.
- **"Want to govern"** is `demands = true`: Share Our Wealth, Social Justice, Farmer-Labor, Production for Use, the Veterans' Leagues,
  the Far Right and the Communist Left. Unions, pension clubs and employers are not parties, and a ban that weakened the unions would have
  paid a government in fewer strikes. Movements for rights are not touched: they are not parties that seek office, and cracking down on them has its own full price.

**It is not the efficient way.** 0.5 a month is what one strong neighbour adds; against the slump's 0.3 it leaves a loss of 0.2. A ban costs
as much political power as two crackdowns, which take 40 points at once. A ban needs 40 months to take 20 from a
movement, and then stops at the floor. Censorship takes 2.4 a year from a movement for 150 political power.

**In the panel:** a line under the rows says both directions, and pointing at it shows the drift of each side today. A row
names the ban and the censorship among the things it falls with, its arrow follows them, and its last word is "Party banned" when nothing
more urgent stands there. The demand event no longer claims that the movement has "much of the vote".

### Why this way

| Option | Verdict |
| --- | --- |
| **(a) Bans and censorship also weaken movements** | **Chosen.** The game can tell us that a decision is running (`has_decision`), so the monthly update only has to ask. No base file is replaced, no other country is touched, other mods' changes to the file survive, and there is no new button. |
| (b) The party actions inside the Movements panel, hidden from Political Actions | Not possible without replacing the base game's decision file or its category file, which every country and many mods use. |
| (c) Both | The same, and copies of the buttons in the panel without hiding the originals would put one action in two places. |

The AI goes on with its own hidden Court and Crack Down decisions. It never bans or censors, so games between AI states are unchanged.

## Links to the shared focus tree

Each ideology path draws on its own movements and works against its enemies (8 points each):

| Focus | Effect |
| --- | --- |
| Reconvene the Legislature | strengthens the democratic movements |
| A State Bill of Rights | weakens the fascist movements |
| Emergency Powers | strengthens the non-aligned movements |
| Silence the Opposition | weakens the democratic and communist movements |
| The Veterans' Legions | strengthens the fascist movements |
| Rallies and Rough Squads | weakens the communist movements |
| The Unemployed Councils | strengthens the communist movements |
| The Councils Take the Capitol | weakens the fascist movements |

## Planned: rights and self-government

Added on 22 December 2026; **all are built: Civil Rights in 1.0.1, the other five in 1.1.** The real basis of each is general knowledge unless a dossier is
cited, so each must be sourced before it is written.

| Movement | Release | Real basis (unverified) |
| --- | --- | --- |
| **Civil Rights**, repaired | 1.0.1 | The NAACP, the Black churches, the tenant unions; the National Negro Congress, founded in Chicago in February 1936 |
| **Black self-determination** | 1.1 | Garvey's followers, and a Chicago campaign of the 1930s for a Black "49th State" |
| **Mexican American rights** | 1.1 | LULAC; the farm and pecan workers' strikes; resistance to forced repatriation |
| **Native sovereignty** | 1.1 | Tribal governments pressing treaty claims, the Lakota and the Haudenosaunee among them ([regions.md](regions.md) section 8) |
| **Pacific labour and exclusion** | 1.1 | Japanese, Chinese and Filipino American organisations against the exclusion laws, and field and cannery unions |
| **Boycott of Nazi Germany** | 1.1 | Jewish organisations and unions; tied to Germany as a foreign patron |

- **They ask for rights, not for power.** The other movements demand the government at 60 strength. These make demands a
  state can grant, refuse or suppress: the vote, jobs, an end to segregation or exclusion, treaty land.
- **Granting brings real gains,** such as the manpower a poll tax costs. Refusing brings strikes, departures and worse
  relations. Suppression follows the portrayal rules in [lore.md](../lore.md): it is never the efficient choice.
- **Organisations, not peoples.** A movement speaks for named groups with their own disagreements. No strength stands for
  how many of a people live in a state, and no movement is a fifth column for a foreign power.

### Civil Rights, as built in 1.0.1

Status: **built, untested in game.** Data in [data/rights.toml](../../data/rights.toml), code in `tools/rights.py`, which the
five movements of 1.1 can share.

- **Strengths.** Twenty more states have a starting strength of their own; New York and Illinois were at the default of 6
  and now have 20 and 22. They are design values set by what the dossiers record of organisation, not by population.
- **Growth.** From a strength of 10 it gains 0.4 a month, up to 60, until its demand is met.
- **The demand,** from a strength of 25. In twelve states, the South and Oklahoma, it is the vote. In the border states and
  Washington it is the repeal of segregation laws, and elsewhere equal relief, jobs and open hotels, theatres and schools. A state that has already restored the franchise by focus is
  never asked for it.
- **Three answers.** Granting costs 50 political power and brings The Franchise Restored or Fair Employment for good, and
  ends a poll tax or white primary spirit. Refusing costs 3% stability and a year of departures, the movement grows, and it asks again
  after 540 days. Suppressing costs 8% stability and two years of lost people, recruits, output and political power.

### The movements of 1.1, as built

Status: **built, untested in game.** Research in [docs/research/movements/](../research/movements/black_self_determination.md), data in
`data/rights.toml` and `data/ideas/rights.toml`. They follow the rules of Civil Rights above, with these differences.

| Movement | Asks for | Events | Strongest in |
| --- | --- | --- | --- |
| Black Self-Determination | charters for Black towns, land and schools of their own | 3 | ILL, MCH, NYK, MSO |
| Mexican American Rights | one school and one school fund; in New Mexico a court for the old grants; no removals | 3 | TEX, CAL, NMX |
| Native Sovereignty | the treaties kept by the state that holds the land | 9, each naming the nation that asks | SDK, WSH, NYK, NMX, ALK |
| Boycott of Nazi Germany | nothing German bought with public money | 2 | NYK, NJE, MAS, ILL, OHI, PEN |
| Pacific Labor and Exclusion | land, leases and trades open to everyone; in Alaska an end to labour contractors | 4 | CAL, WSH |

- **Strengths** follow the research weights: strong 18 to 24, present 10 to 14, slight 4 to 8 (which never grows alone), none 0. They
  stand for documented organisation. Such a movement spreads only to states where it was found organised.
- **They are no road to another government.** Black Self-Determination and Native Sovereignty push non-aligned popularity a little,
  but the shared tree's non-aligned path neither draws on them nor strengthens them.
- **A focus can settle a demand first:** repealing the land laws in the California or Washington tree.
- **The boycott closes the later steps of the German patron ladder** (`barred_by` in `data/patrons.toml`). Refusing it pushes no
  state towards Germany.
- **Left out on purpose:** state-funded emigration, which white supremacists wanted; any link to Japan's or China's influence; the
  1935 act that gave Asian veterans citizenship, which was Roosevelt's.
- **Hawaii** has strong plantation unions in the research but is not yet a state the movements cover (1.5).

## Not built yet

- State-specific focuses and events that add to or draw on one movement (Coughlin's radio hour). Louisiana's tree
  is the first ([LOU_tree.md](LOU_tree.md) section 2.3): its focuses move Share Our Wealth's strength at home and in
  the neighbouring states.
- Balance: all rates are starting values for test games.

Movements as a route into a bloc, movement leaders as advisors and the six secession movements were built in 0.9
(below).

## The left's road to power: general strikes and councils (0.9)

Status: **built in 0.9, untested in game.** Data: [data/strikes.toml](../../data/strikes.toml). Code:
[tools/strikes.py](../../tools/strikes.py). Spirits: [data/ideas/strikes.toml](../../data/ideas/strikes.toml).

The far right takes power the way the dossiers record it planning to: shirts, legions and Guardsmen at the
statehouse ([dynamics.md](dynamics.md) section 4.3). The American left of the 1930s had no such plan and no such
following in the Guard. What it had was the strike: in 1934 three cities stopped. Toledo's Auto-Lite strike was
carried by the Lucas County Unemployed League's jobless pickets and ended with the Guard firing into the crowd and
the union recognised [OHI][12][13]. Minneapolis's truck drivers, led by the Trotskyists of Teamsters Local 574,
beat the deputies in the market, were shot down on Bloody Friday and still won when Olson's martial law could not
break them [MIN][21][22][24]. San Francisco's waterfront strike became a four-day general strike of about 150,000
after Bloody Thursday, and ended in arbitration that unionised every Pacific port [CAL][15][16]. Terre Haute's
"labor holiday" of July 1935 lasted 48 hours before McNutt's martial law [IDN][58][59]. The September 1934 textile
strike closed mills from Gastonia to Saylesville and was broken by the Guard in Georgia, the Carolinas and Rhode
Island [NCA][25][GRG][3][32][37][SCA][38][40][NWE][58][59].

None of them aimed at power. A council government is what happens when a strike of that kind meets a government
that can neither settle it nor break it: the strike committee is already issuing permits for milk and coal (Seattle
in 1919 is the precedent [WSH][65]), and the question becomes who governs the city, then the state. So the path has
three steps, and the government chooses at each one.

### Who can strike

A state can have a general strike only if its dossier records a general strike, a city-wide strike or an industry-wide
strike broken by the Guard. Each such state has an entry in `data/strikes.toml` with the place, the strikers and the
precedent, shown in the event text:

| State | Place | The strikers and the precedent | Sources |
| --- | --- | --- | --- |
| MIN | Minneapolis | the truck drivers of Local 574, 1934 | [MIN][21][22][24] |
| OHI | Toledo | the Auto-Lite strikers and the Unemployed League, 1934 | [OHI][12][13] |
| CAL | San Francisco | the longshoremen and the Labor Council, 1934 | [CAL][15][16] |
| ORE | Portland | the longshoremen, 1934, and the unions' warning that troops would mean a general strike | [ORE][38][39] |
| WSH | Seattle | the 1919 general strike, and the 1935 timber strike | [WSH][65][24][25] |
| IDN | Terre Haute | the labor holiday of July 1935 | [IDN][58][59] |
| MCH | Detroit | the auto workers and the Unemployed Councils of the Ford Hunger March | [MCH][28] |
| MTA | Butte | Mine Mill's 1934 strike against the Company | [MTA][12][39] |
| WVA | the coalfields | the mine wars, Paint Creek to Blair Mountain | [WVA][23][41] |
| NCA | Gastonia | the General Textile Strike, 1934 | [NCA][25][26] |
| SCA | the Piedmont mills | the flying squadrons of 1934 | [SCA][38][40] |
| GRG | the mill towns | the 1934 textile strike and the Fort McPherson stockade | [GRG][3][32][37] |
| ALA | Huntsville | the mills where the 1934 textile strike began | [ALA][55] |
| RIS | Saylesville | the 1934 textile strike and the shooting at Woonsocket | [NWE][58][59] |

Kentucky's Harlan miners and Pennsylvania's steel and anthracite towns have dossier paths that end in a general
strike [PEN] section 10, but no record of one in 1930s Pennsylvania was found, so they are left out until one is.

### The strike

Checked monthly from 1 July 1936 in each listed state that is not communist, with no strike in the last three years:

| Condition | Starting value |
| --- | --- |
| Labour strength: Industrial Unions plus the Communist Left | 50 or more |
| Stability | under 60% |
| The slump | still on (The Great Collapse or the Slump Easing spirit) |
| Chance | 2% a month; 4% under martial law or a later step of emergency rule (the Guard on the streets is the spark, as at Toledo, Minneapolis and Terre Haute) |

When it fires the state gets **General Strike** (factory output −25%, political power gain −30%, stability −5%) and
event `dsa_strike.1`. A human player always decides:

1. **Arbitrate** (50 political power): the strike ends with recognition, as in San Francisco and Minneapolis.
   Industrial Unions +10, the Communist Left −10 (a won strike drains the radicals), the Business Federation −10,
   democratic popularity +3%.
2. **Send in the Guard**: stability −5% at once, then a roll. Base 60 in 100 that the strike is broken, +15 if stability
   is 50% or more, +10 under emergency rule, −15 if Industrial Unions are at 50 or more (the Guardsmen come from the
   same towns). Broken: the Communist Left −20, Industrial Unions −15, democratic popularity −3%. Not broken: the
   councils (below).
3. **Stand aside**: the strike runs on. After 30 days (`dsa_strike.3`) the government can settle for 25 political
   power, or hold out: then the strike either collapses (both movements −10) or, half the time and only if the
   Communist Left is at 25 or more, becomes the councils.

### The councils

Event `dsa_strike.2`. The strike committee runs the city; **Dual Power** replaces General Strike (political power
gain −50%, stability −10%, factory output −15%). The government chooses:

1. **Hand over to the councils**: a communist government without elections, **Government of the Councils** for two
   years (stability −5%, political power +10%), the agenda reset as after a coup (`dsa_agenda_after_seizure`). Every
   neighbouring state where Industrial Unions are at 30 or more: the Communist Left +5.
2. **The government falls**: the governor resigns and an election is held within 30 days (restoring elections if they
   were suspended), with communist popularity +10% and democratic +5%. Industrial Unions +5. The vote decides.
3. **Crush the councils**: a roll, base 50, +15 if stability is 40% or more, +10 under emergency rule, −15 if the
   Communist Left is at 50 or more. Success: the Communist Left −30, Industrial Unions −20, stability −15%, war
   support +3%. Failure: as option 1, with stability −10%.

Every outcome is logged (`DSA-LOG ... strike`), and the state cannot strike again for three years.

### How often (targets)

AI weights: at the strike, arbitrate 40 (×1.5 for a democratic government, ×0.25 for a fascist one), the Guard 40 (×1.5
non-aligned, ×2 fascist), stand aside 20; at the councils, hand over 10, fall 40 (×0.25 fascist), crush 50 (×1.5
fascist). With those weights about one strike in five reaches the councils and about one in three councils ends in a
council government, so roughly one strike in twelve. Six to eight states are eligible in 1937, most of them lose the
slump by 1939, so the expected count is one to three strikes a run.

**Targets for the observer runs (1936 to 1942):** one to three general strikes per run; the councils in no more than
one state per run; a council government in fewer than one run in four. Like the coups, the measure is the log.

### What it does not replace

The Communist Left's demand for power at 55 stays; the shared tree's communist path stays (its General Strike focus
now draws on movement strength, below). The strike is the route for a state whose government is not on that path.

## Movements in politics (0.9)

Status: **built in 0.9, untested in game.** Code: [tools/movements.py](../../tools/movements.py); data in
[data/movements.toml](../../data/movements.toml) (`[[leader]]` and `[pulls.*]`).

### The shared tree's political paths

Until 0.9 a path's focuses moved the movements (the table above) but never asked how strong they were. Now each
path draws on its own movements, through two triggers and one effect generated for each ideology:

- **A strong movement**: any movement of the ideology at 40 or more in the state.
- **A dominant movement**: any movement of the ideology at 55 or more.
- **Rally the movement**: popularity for the ideology of +2% if its strongest movement is at 25, +5% at 40, +8% at 55.

| Focus | Change |
| --- | --- |
| Reconvene the Legislature | available also with a strong democratic movement |
| Emergency Powers | available also with a strong non-aligned movement |
| Honest Elections, Rule by Proclamation, Rallies and Rough Squads, The General Strike | add Rally the movement for their ideology |
| Constitutional Government, A Governor Without a Term, The Emergency Council, The Councils Take the Capitol | available also with a dominant movement of their ideology and at least 25% popularity |
| The four first focuses | AI weight ×3 with a strong movement of their ideology |

So Minnesota (Farmer-Labor 60) can reach Constitutional Government without a democratic majority, Michigan (Social
Justice 55) can take Emergency Powers whoever governs, and a state whose Communist Left has passed 55 can let the
councils take the capitol with only a quarter of the vote. A strong movement opens a path; it never closes one.

### Movement leaders as advisors

Real people from the dossiers, as political advisors in their home state, available while their movement there is
at 30 or more. Hiring one strengthens the movement by 10. The AI hires one only when its government shares the
movement's ideology or the movement is at 50. Nobody is invented; Share Our Wealth's leader, Gerald L. K. Smith, is
already a Louisiana character ([LOU_tree.md](LOU_tree.md)) and is not repeated.

| Person | State | Movement | Trait | Source |
| --- | --- | --- | --- | --- |
| Father Charles E. Coughlin | MCH | Social Justice | Propaganda Expert | [MCH][7][10][27] |
| Dr Francis E. Townsend | CAL | Townsend Clubs | Popular Figurehead | [CAL][28] |
| Upton Sinclair | CAL | Production for Use | Social Reformer | [CAL][8][9] |
| Harry Bridges | CAL | Industrial Unions | Left Trade Unionist | [CAL][16][129] |
| Howard Costigan | WSH | Production for Use | Propaganda Expert | [WSH][14][15][16] |
| William Lemke | NDK | Farmer-Labor | Social Reformer | [NDK][17][33] |
| Philip Murray | PEN | Industrial Unions | Veteran Trade Unionist | [PEN][10][25] |
| Vincent R. Dunne | MIN | The Communist Left | Permanent Revolutionary | [MIN][21][23] |
| Charles E. "Red Flag" Taylor | MTA | The Communist Left | Communist Revolutionary | [MTA][20][21][22][57] |
| Angelo Herndon | GRG | The Communist Left | Communist Revolutionary | [GRG][17][60] |
| Anne Burlak | RIS | The Communist Left | Communist Revolutionary | [NWE][25][26] |
| William Dudley Pelley | NCA | The Far Right | Fascist Demagogue | [NCA][17][19] |
| Gerald B. Winrod | KNS | The Far Right | Fascist Demagogue | [KNS][7] |

Pelley and Winrod are written as what they were: antisemitic agitators, Pelley with a fraud conviction behind him
[NCA][19]. The leaders of every state's governments are another session's work (`data/characters/`); if a person
there is also listed here the generator stops with an error, so one of the two is removed at merge.

### Movements pulling a state towards a bloc

Where a movement is the backbone of a bloc, its strength in other states pulls them towards that bloc's leader:

| Movement | Bloc (leader) | Basis |
| --- | --- | --- |
| Share Our Wealth | Share Our Wealth League (LOU) | the clubs across the Gulf South, Long's 1932 tour for Caraway [ARK][14], [LOU_tree.md](LOU_tree.md) |
| Farmer-Labor | Cooperative Commonwealth (MIN) | the 1934 Cooperative Commonwealth platform [MIN][9]; the Farmer-Labor bloc of [blocs.md](blocs.md) section 3 |
| Production for Use | Pacific Union (CAL) | the Commonwealth Builders, founded on the model of EPIC [WSH][8] |

Each month, in a state other than the leader:
- **At 40 or more:** the state's opinion of the leader +20 for 90 days, renewed while the movement holds. Opinion
  already counts in the bloc invitation and admission events.
- **At 50 or more**, outside any faction, with the leader leading one and not at war with it: a 5% chance a month of
  "The Movement Wants the League". Ask to join (the leader gets the ordinary request, `dsa_bloc.2`; the movement +5),
  or refuse (the movement −10, stability −3%). The AI asks half the time, more with a join_bloc or survive agenda,
  less with build_bloc or expand. Once a year at most.

## Secession movements (0.9)

Status: **built in 0.9, untested in game** (designed for 0.7, moved to 0.8 and then to 0.9). Data:
[data/movements.toml](../../data/movements.toml) (the movements, `kind = "secession"`) and
[data/secessions.toml](../../data/secessions.toml) (the rules and the new nations). Code:
[tools/secessions.py](../../tools/secessions.py). The design below is kept as it was agreed; where the build differs,
"Built (0.9)" at the end of this section says how and why. Decided with the regional map ([regions.md](regions.md) section 7, decision 4): six
movements that want to take a region out of its state, Absaroka, Jefferson, Sequoyah, the Iron Range, Egypt and New
York City. Sources are the US dossiers, cited by tag and reference number as in regions.md; anything a dossier marks
unverified is marked **(unverified)** here, and anything without a dossier behind it is labelled **design**.

### How they differ from the other movements

A secession movement is a movement like the others (a strength from 0 to 100 in a state, changed every month, with
the crack down decision), with five differences:

- **It lives only in its host states.** Its default strength is 0, and it is listed only for the states named in
  its table. It never spreads to neighbours by the 40-point rule; the only spread is to a named second host.
- **It pushes no ideology.** Its strength adds nothing to the "Movements" drift. Its ideology is the ruling party
  of the nation it would create.
- **It is tied to a region.** Each host has one region the movement wants out (a state in `data/splits.toml`). While
  the host does not own that region (occupied, ceded, lost in a dispute) the movement is frozen.
- **It demands secession, not power,** at 60 rather than 75, and not before 1 January 1937 (the same date as coups).
- **Court becomes concessions.** In place of courting, a host can make concessions (roads, seats and revenue for
  the region: 50 political power, strength falls by 15, no stability cost, 180 days before it can be used again).
  Cracking down works as for the other movements (strength falls by 20, stability by 3%).

The AI makes concessions once a secession movement reaches 40 and cracks down only if its stability is above 60%.

### How strength changes

| Rule | Effect |
| --- | --- |
| **The slump** | Movements marked `protest` grow by 0.3 a month while the host has the Great Collapse or Slump Easing spirit, and fade by 0.2 once it has recovered, as the protest movements do. |
| **Neglect** | +0.5 a month while the host's stability is below 50%. |
| **Someone else's war** | +0.5 a month while the host is at war. |
| **Rule by the Guard** | +0.5 a month while the host is under martial law or a later step of emergency rule ([dynamics.md](dynamics.md) section 4.2). |
| **A lost dispute** | +0.5 a month while the host has a lost-dispute spirit. |
| **Its own grievance** | One rule per movement, in the tables below, tied to a spirit, a focus or a movement already in the game. |
| **Concessions and crackdowns** | As above. |

A troubled host (low stability, at war, under martial law) gives a movement about 2 a month, enough to go from 20 to
60 in under two years; a quiet one barely moves it. That is the intent: secession happens where a state is failing
its region, not on a timer. All rates are starting values for the observer runs; the target is that a demand fires
in most runs and a region leaves in some, not most.

### The demand

At 60 or more the movement has a one-in-ten chance each month of demanding secession. The host gets an event (a
human player always decides):

1. **Home rule.** 50 political power. The movement falls by 30 and cannot demand again for two years. The region
   gets a "Home Rule" state modifier for those two years (a small cut in the factories and manpower the host draws
   from it).
2. **Let it go.** The region becomes a new nation, released with its buildings, its share of manpower and the
   movement's ideology in power. The host loses 5% stability. A territory dispute between the two opens at once with
   the region as its stake, so the host can try to take it back through the ordinary ladder (press, standoff, war
   goal; [dynamics.md](dynamics.md) section 3.3).
3. **Refuse.** Stability falls by 10% and the movement by 15, as for the other demands. If the movement was at 80 or
   more when refused, the region rises instead: it is released at war with the host. The war is fought as a dispute
   war over the region (the 60-day armistice check and the capitulation guard both apply): if the host wins, it takes
   the region back and the movement falls to 10; if the rising holds, the new nation keeps it.

The AI chooses home rule unless it is much stronger than the movement's region (refuse) or near collapse (let go:
stability under 30% or already at war elsewhere).

**A second host.** Two movements cross a state line (Absaroka, Jefferson). The first host to let its region go
creates the nation. After that the movement in the other host demands to **join** it: the same event, with "let it
go" transferring the region to the new nation instead of releasing one.

**The new nation.** Each gets its own tag, with cores only on its movement's regions, a name and flag from the
record, a capital in its region, the movement's ideology in power and a leader from the record (or the game's
generated leader where the record has none). It starts with a "Newly Independent" spirit (stability and political
power penalties for two years, as for the 1936 states) and is tier 5. It is AI-controlled unless a player takes it
over; it is never a player's starting nation, since none exists at the start.

### Tags

Checked against the base game's tags: **ABS** Absaroka, **JEF** Jefferson, **SEQ** Sequoyah, **IRR** the Iron Range,
**EGT** Egypt, **NYC** New York City. The obvious alternatives are taken by the base game (EGY is Egypt, TRI is
Trinidad and Tobago, NAV is Navarre), so the Navajo nation will need a tag like **DIN**.

### Data

The movements go in `data/movements.toml` with three new keys:

```toml
[movements.absaroka]
name = "Absaroka"
kind = "secession"           # new: secession movements follow the rules in this section
ideology = "democratic"      # the ruling party of the nation it creates; no drift
protest = true
demands = true               # demands secession, at demand_threshold
demand_threshold = 60
default = 0
release = "ABS"              # new: the tag it creates
regions = { WYO = "Absaroka", SDK = "The Black Hills" }   # new: the region it wants from each host
desc = "..."

[strength.WYO]
absaroka = 25
```

The grievance rule for each movement is generated from a short list of named rule types (a spirit present, a focus
taken, another movement's strength above or below a value) so no game script is written by hand.

### The six movements

#### Absaroka (WYO, SDK; MTA see below)

| | |
| --- | --- |
| Name | Absaroka |
| Ideology | democratic (a ranchers' statehood movement; its quarrel was with the legislature, not with democracy) |
| Protest | yes: the slump and the drought drove it |
| Hosts and regions | Wyoming: Absaroka (the ten counties of the 1939 map). South Dakota: The Black Hills (second host). |
| Starting strength | WYO 25; SDK 10 |
| Its own grievance | +0.5 a month while Wyoming's capital region (Cheyenne and Laramie) is the only one to have received a building since the start: the Union Pacific corridor getting everything is the whole complaint. Simpler fallback: +0.3 a month in WYO until the host takes a concession decision once. |
| If it wins | **ABS**, the State of Absaroka, capital Sheridan, leader A. R. Swickard, Sheridan's street commissioner who styled himself governor. The Black Hills join by the second-host demand. |
| Evidence | Organised from 1935 around Swickard; claimed northern Wyoming and parts of Montana and South Dakota; peaked in 1939 with licence plates and a "Miss Absaroka"; never pursued by legal means and treated by historians as half serious [WYO][45][18]. The ten Wyoming counties [WYO][60]. In the Black Hills, Professor C. M. Rowe of the School of Mines was a prominent backer and Lead and Deadwood threatened to follow over the ore tax [SDK][54]. Its real grievance included New Deal money, which the lore replaces with the corridor's dominance [WYO] section 5. |

Design notes: a starting strength of 25 makes Absaroka the most likely of the six to demand; that is deliberate
because it is the one with a 1935 organisation on record, and Wyoming is the weakest host. **The Black Hills are
claimed twice**: by Absaroka and by the Lakota ([regions.md](regions.md) section 8). If both exist, the second-host
demand in South Dakota goes to whichever nation exists first, and the other gets a grade C claim on the region.

**Montana.** The movement's map took four Montana counties, Big Horn, Powder River, Carter and probably Rosebud,
23,935 people and about a sixth of the Billings region [MTA][44][62]. The province map has two provinces in
Montana's south-eastern corner (7760 and 10587, by position) that could carry them as a fifth Montana region, the
Absaroka Counties. That breaks the cap of four (decision 1) for a region that matters only to this movement.
**Settled (21 December 2026): no Montana region.** Montana's Absaroka strength is not tracked; ABS gets a grade C claim
("Absaroka's Montana Counties") on Billings and the South-East, which it can press only if it holds the Black Hills
as well, and Montana keeps its counter-claim on the Sheridan country [MTA] section 8.

#### Jefferson (ORE, CAL)

| | |
| --- | --- |
| Name | Jefferson |
| Ideology | democratic (county boosters and mining men who wanted roads and a state that would build them) |
| Protest | no: the grievance was neglect by the state capitals, not the slump |
| Hosts and regions | Oregon: Jefferson (Curry, Josephine, Jackson, Klamath). California: the far north (Siskiyou, Del Norte, Modoc), see the border question below. |
| Starting strength | ORE 15; CAL 12 |
| Its own grievance | +0.5 a month while the host is at war or in a standoff: Salem and Sacramento spend on the front, not on the Siskiyou roads. |
| If it wins | **JEF**, the State of Jefferson. Capital Yreka, which the 1941 movement named its provisional capital, if California's part leaves first; Klamath Falls, the Oregon region's largest town, if Oregon's does. Leader: Judge John Childs of Crescent City, named governor on 4 December 1941, or Mayor Gilbert Gable of Port Orford, who proposed the state in October 1941 [ORE][59]; the other is an advisor. |
| Evidence | Curry, Josephine, Jackson and Klamath felt ignored by Salem over roads and mineral development [ORE][59]; earlier proposals for a State of Shasta (1852, 1855) and of Klamath (1853 to 1854) over the same gold country [ORE][59]; the Yreka road blocks on US 99 on 27 November 1941 and Childs's naming [CAL][88]. |

Design notes: the movement is historical but five years early; the collapse moves the grievance forward, since
neither capital has money for roads. Starting at 15 and without the slump rule, it should demand only if one of its
hosts goes to war or loses a dispute. That suits it: the real movement was half a stunt [CAL][88] and the tone should
stay closer to the half-serious end, as the CAL dossier's review warns.

**California's border.** California's three Jefferson counties are inside Central Valley and the North, its largest
region by area. Without a region of their own the movement has nothing to take in California. By position the
northernmost row of California provinces (3644, 6482, 6665 and 4331, west to east) lies between about 41° and 42°N,
which is where Del Norte, Siskiyou and Modoc are. **Settled (21 December 2026):** California gets a sixth region,
the Far North (Del Norte, Siskiyou, Modoc; about 38,000 people in 1930 **(unverified: not yet summed from the census
table [CAL][130])**; capital Yreka; three or four provinces), as a second exception to the cap, justified the way
stake regions are: it is the thing the movement is about. Central Valley and the North keeps Shasta and everything
south. The alternative, Jefferson in Oregon only with a grade C claim on all of Central Valley and the North, was
turned down because that claim is far larger than the movement ever made.

#### Sequoyah (OKL)

This is the Five Tribes movement of [regions.md](regions.md) section 8, which replaces the earlier plan for a
Sequoyah movement.

| | |
| --- | --- |
| Name | Sequoyah |
| Ideology | democratic (it would revive the 1905 constitution) |
| Protest | no: its grievance is the treaties and the land, not the slump |
| Host and region | Oklahoma: Tulsa and Sequoyah (the Cherokee and Muscogee nations, the Osage and the Quapaw corner) |
| Starting strength | OKL 20 |
| Its own grievance | +0.5 a month while Oklahoma is under martial law or later emergency rule (Murray's 30-odd martial law declarations are the memory it runs on), counted in addition to the general rule; −20 at once if Oklahoma takes the treaty question's self-government option, +20 at once if it takes the land ([regions.md](regions.md) section 8). |
| If it wins | **SEQ**, the State of Sequoyah, capital Muskogee (the 1905 convention's city; the constitution named Fort Gibson in the same county [OKL][18]). Its government is the Five Tribes' leaders with the old Indian Territory coalition behind them. Leaders from the record: not "the chiefs in office", since on 1 January 1936 the Cherokee had none; candidates are Ben Dwight (Choctaw), Roley Canard (Creek) and W. W. Hastings (Cherokee) [OKL] section 13. |
| Evidence | The 1905 convention at Muskogee, its constitution and the referendum, 56,279 to 9,073 for a separate Indian-governed state; Congress refused and merged the territories in 1907 [OKL][18]. Allotment stripped the nations of about 27 million acres [OKL][26]. The OKL dossier's "Sequoyah Reborn or Refused" proposal: recognise tribal governments within Oklahoma, allow a separate Sequoyah, or refuse [OKL] section 10. |

Design notes:
- **The region stays as drawn.** Section 8 of regions.md proposed redrawing it around all five nations. The
  research put the Choctaw and Chickasaw lands in Red River Country, and they have to stay there: Bryan County
  (Durant, the Choctaw Nation) is where the 1931 bridge war was fought [OKL][51], so the Red River stake cannot lose
  it. Tulsa and Sequoyah already holds the Cherokee and Muscogee nations and the convention's city, so it carries the
  movement unchanged. On independence, SEQ gets a grade C claim ("The Choctaw and Chickasaw Nations") on Red River
  Country, which collides with Texas's Red River stake and should.
- **Who it speaks for.** By 1905 most of Indian Territory's voters were not Native **(unverified share)**, and the
  1905 coalition was Native-led with white residents behind it (Murray sat at the convention as the Chickasaw
  governor's appointee [OKL][18]). The movement is written that way: a Native-led government for the old Indian
  Territory, not an ethnic state, and never as scenery for Oklahoma's tree ([regions.md](regions.md) section 8,
  rules).
- **The Osage** were not one of the Five Tribes, and their reservation was part of Oklahoma Territory under the 1890
  Organic Act [OKL] section 13. The
  province map is too coarse to leave it out, so Osage County goes with the region; the Osage get their own entry in
  Oklahoma's treaty question.
- **Cost to Oklahoma.** The region holds Tulsa, 32 percent of the state's people and most of its oil [OKL] section
  12, so letting it go is the most expensive choice any host faces. The AI should almost never take it; a human
  Oklahoma that wants to keep it has the self-government option.

#### The Iron Range (MIN)

| | |
| --- | --- |
| Name | The Range |
| Ideology | communism (the Finnish halls, the co-operatives and the Communist base on the Range [MIN] section 2) |
| Protest | yes |
| Host and region | Minnesota: Iron Range and Arrowhead |
| Starting strength | MIN 15 |
| Its own grievance | +0.5 a month while Minnesota has "The Range and the Steel Trust" spirit (absent owners); −0.5 a month while Farmer-Labor is at 50 or more in Minnesota (the Range's voice is in the government). |
| If it wins | **IRR**, the Range Commonwealth **(design name)**, capital Duluth (the ore docks are its leverage). No leader is on record for a movement that did not exist; the game's generated leader. John T. Bernard, the former miner elected to Congress for the Range in 1936 [MIN][17], is an advisor at most, since he was a Farmer-Labor man and not a separatist. |
| Evidence | The Range against the steel trust and against Twin Cities control, and its immigrant left with its halls and co-operatives [MIN][41][30]; public ownership of the mines was Olson's failed bill [MIN][5]; the 1907 and 1916 strikes [MIN][41]. **There was no historical Range secession** [MIN] section 12. |

Design notes: the whole movement is **design**, the only one of the six. It exists because the region is the one
place in the Upper Midwest where the 0.6 grievance about the steel states ([blocs.md](blocs.md)) can become a map
change. It is built so that it fades in a Minnesota that keeps Farmer-Labor in power and deals with the mines (the
spirit is removed by the shared tree's Reopen the Mines and Coal and Steel focuses), and grows in a Minnesota that turns right
or lets the mines sit idle. With the new nation at Duluth, the steel states lose their ore unless they deal with a
Communist government, which is the dilemma that makes the region matter.

#### Egypt (ILL)

| | |
| --- | --- |
| Name | Egypt |
| Ideology | neutrality (Southern-leaning county Democrats and downstate veterans, not the far right) |
| Protest | yes: the southern coalfield was the poorest part of the state |
| Host and region | Illinois: Egypt (Smith's 27 counties, from the Vincennes to East St. Louis line south, less St. Clair) |
| Starting strength | ILL 15 |
| Its own grievance | +1 a month once Illinois has taken the Feed the Organisation focus (Chicago's organisation has won and rules the state); +0.3 a month while The Mine War lasts. |
| If it wins | **EGT**, Egypt, capital Marion (the Williamson County seat, where the 1861 meeting talked of a separate state). Leader: John H. Stelle of McLeansboro, in Hamilton County inside Egypt, state treasurer in 1936 and the downstate veterans' candidate [ILL][43], who fits a non-aligned slot. |
| Evidence | The 1939 guide's Egypt, the southern quarter, and the 1861 Marion meeting that talked of making Egypt a separate state aligned with the South [ILL][63][66]; Smith's agreed boundary [ILL][64]; the 1930s "Egyptian Empire" of the southern 32 counties promoted by the Southern Illinois Development Association [ILL][65]; Herrin and "Bloody Williamson" [ILL][48]. |

Design notes:
- The 1861 precedent was about joining the South; the 1936 movement is about Chicago. Its trigger is the machine
  winning, which ties it to the dossier's Springfield and City Hall contest. A Horner government that keeps the
  machine out keeps Egypt quiet.
- **The name.** "Egypt" sits next to the base game's Egypt in every diplomacy list. Settled (21 December 2026): keep "Egypt" as the
  region's name and call the nation **Egypt** with the adjective "Egyptian", as the 1930s papers and clubs did
  [ILL][65], and rely on the flag to tell them apart. "Southern Illinois" was the clearer, duller alternative.
- The Klan's 1923 to 1925 campaign in Williamson County is unsourced [ILL] section 5 and stays out of the movement's
  text until it is; under the portrayal rules it could only appear as what the movement must not become.

#### New York City (NYK)

| | |
| --- | --- |
| Name | The Free City |
| Ideology | democratic (La Guardia's Fusion government) |
| Protest | no: the grievance is Albany, not the slump |
| Host and region | New York: New York City and Long Island (the five boroughs, Nassau and Suffolk) |
| Starting strength | NYK 25 |
| Its own grievance | +0.5 a month while New York has the "Two Capitals" spirit; +1 a month instead once the spirit has been removed by Rule by Proclamation or Purge the Legislature (an upstate government has stripped the city's home rule) or while New York is not democratic. The Constitutional Government focus, which also removes Two Capitals, sets the movement back by 15. |
| If it wins | **NYC**, the Free City of New York, capital New York City, leader Fiorello H. La Guardia. A non-democratic Free City takes Fernando Wood's 1861 name, Tri-Insula. |
| Evidence | Wood's January 1861 proposal that the city secede as a free city, Tri-Insula (Manhattan, Staten Island and Long Island), to keep its Southern trade [NYK][33][34]; the divided legislature, a Republican Assembly elected upstate [NYK][4]; the Fusion government [NYK][20]; the dossier's City and State balance, at one extreme of which "the city secedes as a playable or puppet free city" [NYK] section 10. |

Design notes:
- The region holds 7,394,554 of New York's 12.6 million people and most of its plants [NYK] section 12, so the Free
  City would be a tier 1 or 2 nation on day one and upstate New York would drop to tier 3 or so. The demand should
  therefore be rare, and the AI never lets the city go: it chooses home rule or refuses. A rising at 80 is the only
  way out against an AI New York.
- **Upstate keeps the capital.** Albany is in Hudson Valley and the Capital District, so New York survives the loss.
- New York's Hudson Waterfront claim on New Jersey ([regions.md](regions.md) section 6) passes to the Free City if it
  leaves, since the waterfront faces Manhattan, not Albany. The 1861 precedent is the city's, not the state's.
- The Two Capitals spirit and the City and State bar the dossier proposes [NYK] section 10 are the natural home for
  this movement in New York's own tree, when it is written.

### What this needs from the map

| Movement | Region | Change to regions.md |
| --- | --- | --- |
| Absaroka | Absaroka (WYO), The Black Hills (SDK) | none; Montana gets no region (settled) |
| Jefferson | Jefferson (ORE); the Far North (CAL) | a sixth California region, the Far North (settled) |
| Sequoyah | Tulsa and Sequoyah (OKL) | none: section 8's redraw is not needed, and the Red River stake keeps Bryan County |
| The Iron Range | Iron Range and Arrowhead (MIN) | none |
| Egypt | Egypt (ILL) | none |
| New York City | New York City and Long Island (NYK) | none |

Province counts by position: Absaroka has the five to seven northern Wyoming provinces of 13; Tulsa and Sequoyah four
or five of Oklahoma's 16; Iron Range and Arrowhead about four of Minnesota's 20; Egypt the five or six southern
provinces of Illinois's 24; New York City and Long Island three (3878, 859 and 13157) of New York's 34; the Black
Hills two of South Dakota's 12. Each clears the two-province floor. The lists themselves are drawn in the build step.

### Not in this release

Lincoln, Superior, Franklin and Chicago were left for later here. They were added in 1.7 under the same rules, with one
addition, a cause that wakes a sleeping movement: see [breakaways_1_7.md](breakaways_1_7.md).

### Built (0.9)

Untested in game. Everything below is in the generated mod; the observer runs are still to come.

**What exists.** The six movements, each with a strength in its hosts only (Absaroka in Wyoming 25 and South Dakota
10, Jefferson in Oregon 15 and California 12, Sequoyah 20, the Range 15, Egypt 15, the Free City 25); the monthly rules
of "How strength changes", frozen while the host does not own the region; each movement's own grievance; the demand
event with home rule, letting go and refusing; the rising; the second host's demand to join; concessions and
crackdowns in the Movements decision category; six new nations (ABS, JEF, SEQ, IRR, EGT, NYC) with names, flags,
starting governments, leaders from the record, militia, a Newly Independent spirit for two years and their claims.
Every step is logged (`DSA-LOG ... secession`), so the observer runs can count demands and secessions.

**Where the build differs from the design, and why:**

| Design | Built | Why |
| --- | --- | --- |
| Demand at 60, one in ten a month | At 50, 15% a month | The tuning (below): at 60 a demand almost never fired. |
| Home rule: strength −30, no demand for two years | −20, no demand for one year; the region's Home Rule modifier still lasts two years | The same. |
| Concessions: −15, AI from 40 | −10, AI from 45 (cooldown 180 days, 50 political power, as designed) | An AI that concedes at 40 holds every movement below 50 for good. |
| A rising if refused at 80 | At 70 | Few movements reach 80 against an AI that concedes. |
| AI: home rule unless much stronger (refuse) or near collapse (let go) | Weights: home rule 60 (x0.3 once granted before, x0.5 under 50 political power), let go 10 (x4 under 35% stability, x4 at war, x4 once home rule has been granted), refuse 35 (x0.3 when it would start a rising). Never lets Sequoyah or the Free City go | Every option stays possible, so a failing host can lose a region; a second demand after home rule is likelier to end in a secession. |
| Let go: a territory dispute opens | The host keeps its core on the region and, after a year, can **Reclaim** it (75 political power): a war goal on the new nation. The AI uses it when three times as strong and at peace | The dispute ladder's data are fixed pairs of state nations; the new nations are not state nations. |
| A rising is fought as a dispute war, with the armistice check and the capitulation guard | The host declares war (annex everything). If the new nation capitulates the host annexes it and the movement falls to 10; if the region still holds after a year, a white peace and it keeps the region | The same reason; the dispute war's machinery is keyed to the dispute data. |
| Grievances from a short list of named rule types | Raw triggers in data/movements.toml, checked against the game's documentation like every other script in the data | The repository's convention; the list of rule types would have had one user each. |
| Absaroka: the corridor rule, or the fallback | The fallback: +0.3 a month in Wyoming until it makes a first concession | The corridor rule needs every building's history. |
| Sequoyah: −20 for the treaty question's self-government, +20 for taking the land | **Recognise the Tribal Governments**, a one-time Oklahoma decision (75 political power, −20, stability −3%). The land seizure waits for the treaty question | The treaty question for every state is not built (regions.md section 8). |
| The Range: the game's generated leader | A collective name, The Range Committee | docs/standards.md section 8 asks for a collective name, not a generated person. |
| New York's Hudson Waterfront claim passes to the Free City | Not passed | The waterfront was merged into Newark and North Jersey (regions.md section 5, "Built"); the claim would be on the whole region. |
| The Black Hills claimed twice (Absaroka and the Lakota) | Absaroka only | The Lakota movement is not built. |

**The new nations.** All are AI nations; none is a state nation, so they have no movements, agendas, bloc
membership or disputes of their own. Leaders, by the host whose region leaves first: A. R. Swickard (Wyoming) or
Professor C. M. Rowe (the Black Hills) for Absaroka; Gilbert Gable (Oregon, capital Klamath Falls) or Judge John
Childs (California, capital Yreka) for Jefferson; Roley Canard, the Creek principal chief, for Sequoyah (Hastings died
in April 1938 and Dwight's Choctaw Nation lies outside the region [OKL] section 13); The Range Committee for the Range;
John H. Stelle for Egypt; Fiorello La Guardia for the Free City. Stelle and La Guardia are retired from Illinois and New
York when their region leaves. Claims: Sequoyah on Red River Country (the Choctaw and Chickasaw Nations); Absaroka on
Billings and the South-East once it holds the Black Hills. Flags are designs drawn by the generator, except the Free
City's, which is the city's blue, white and orange flag of 1915 without the seal; the sources are in
data/secessions.toml.

**Multiplayer.** A human host always chooses: home rule is the first option, so it is what the game takes for a
player who lets the event time out; letting go is only ever chosen by the player; a rising follows only from the
option labelled "Refuse. Let them try.", whose tooltip says the region will rise. Nothing takes a player's region
without that choice, except war.

**The history events.** Swickard's licence plates (Wyoming, 1939), Absaroka at its height (South Dakota, 1939) and the
State of Jefferson (Oregon and California, 1941) now move their movement: roads and concessions weaken it by 8 to
10, mockery strengthens it by 5.

**Tuning: zero to two secessions per observer run.** In the third 0.9 run three regions left their states in five
months of 1939, each let go by an AI host rather than lost in a rising. That stays: letting a movement go is a practical
answer for a state that cannot hold it, and the new nations make the map livelier, so more than two in a run is
acceptable. The rules were run through a small Monte Carlo model of
1936 to 1942 (84 months, 4,000 runs): each host's stability below 50% about a fifth of the time, war from 1937 rising to
a fifth of months by 1940, the slump ending between mid-1937 and the end of 1939, the grievances' spirits removed at
random times (Feed the Organisation taken in two runs in five, the Two Capitals removed in three in four), and the
AI conceding on about one month in eight once a movement passes its threshold. Results:

| Rules | Demands per run | Runs with a demand | Secessions per run | Runs with 0 / 1 / 2 secessions |
| --- | --- | --- | --- | --- |
| As designed | 0.0 to 0.1 | under 10% | about 0.01 | 99% / 1% / 0% |
| As built | 1.5 | 76% | 0.2 | 80% / 19% / 1% |
| As built, AI conceding twice as often | 0.7 | 47% | 0.1 | 92% / 8% / 0% |
| As built, AI never conceding | 3.9 | 99% | 0.55 | 54% / 38% / 8% (3: 0.5%) |

So the built rules meet the target ("a demand fires in most runs and a region leaves in some, not most") across the
plausible range of AI behaviour, and the outcome turns mostly on how often the AI takes the concessions decision.
Egypt (once Chicago's organisation rules) and the Free City (once Two Capitals has gone the wrong way) demand most
often; Egypt and Absaroka are the likeliest to leave; the Free City and Sequoyah never leave an AI host. The first
observer runs should count `secession ... demand` and `lets ... go` lines and adjust demand_threshold, demand_chance
and ai_concede_at in data/secessions.toml first.

**What New York's tree should do about the Free City.** New York's tree is being built on its own branch; the
movement touches New York only through data and triggers, and its hooks are these:
- The movement grows by 0.5 a month while New York has the Two Capitals spirit (`dsa_nyk_two_capitals_spirit`), and
  by 1 a month once the spirit is gone if New York is not democratic, or if the country flag
  `dsa_nyk_city_home_rule_stripped` is set, or after the shared tree's Rule by Proclamation or Purge the Legislature.
  A New York tree that strips the city's home rule (a proclamation, an upstate purge, a state commission over City
  Hall) should set `dsa_nyk_city_home_rule_stripped`.
- It falls by 15 once, after the shared tree's Constitutional Government or when the flag
  `dsa_nyk_city_charter_settled` is set. A tree that settles city and state (a new charter, the City and State bar's
  middle position [NYK] section 10) should set that flag.
- The tree can read the strength (`dsa_mv_free_city`) for its City and State bar, and move it with
  `add_to_variable`/`subtract_from_variable` and a clamp, as the history events do.
- La Guardia (`dsa_nyk_fiorello_la_guardia`) is retired from New York if the city leaves; a tree that makes him New
  York's leader should not let the city's movement grow while he governs (for example by setting the settlement
  flag).
- The AI never lets the city go; a rising (refused at 70 or more) is the only way out against an AI New York.

Illinois's tree (on its own branch) has a similar hook: Egypt grows by 1 a month while Illinois has the shared
Patronage spirit (Feed the Organisation) or the country flag `dsa_ill_machine_rules`, which the tree should set when
Chicago's organisation takes the state.

**Not built, or untested:**
- Nothing has been run in the game. Untested in particular: `release` creating the nation with the setup that
  follows; `create_country_leader` for La Guardia and Stelle, who are already characters of New York and Illinois (the
  game may reuse the retired character, which would be the intended result); the white peace and the annexation that
  end a rising; the Home Rule state modifier; the AI's use of the reclaim war goal.
- The Lakota, and the Absaroka collision over the Black Hills; Montana's counter-claim on the Sheridan country.
- The tuning model is a sketch of the AI, not a measurement; the observer runs decide.
