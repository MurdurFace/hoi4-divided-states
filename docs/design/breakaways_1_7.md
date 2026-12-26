# New breakaways and federations that can split (1.7)

Status: built for 1.7, checked by the tools, **not yet played**. Data: `data/movements.toml` (the movements),
`data/secessions.toml` (the countries), `data/events/state_breakaways.toml`, `data/focus/{SUP,FRK,LNC,CHC}.toml`,
`data/ideas/{SUP,FRK,LNC,CHC}.toml`. Generators: `tools/secessions.py`, `tools/federation_split.py`.

New tags: **SUP** Superior, **FRK** Franklin, **LNC** Lincoln, **CHC** Chicago. (CHI is China in the base game.)
New region IDs: **none**. Every region a new country needs was already cut in 0.7 and later.

References such as [MCH 54] are entries in the dossiers under `docs/research/us/`. Web sources are listed at the end and
cited as [S1], [F1], [L1], [C1].

## 1. What the record supports

| Country | Asked for before the 1930s | In the 1930s | So in the game |
| --- | --- | --- | --- |
| Superior | Yes: 1858 (Ontonagon), 1897 | Nothing found. The next campaign on record is 1959 to 1975 [S1][S2] | It sleeps until Lansing causes it |
| Franklin | Yes: 1784 to about 1789; the 1840s; the convention of 1861 [F1][F2] | Nothing found. The region's grievance is real: a machine in Memphis runs the state [TEN 10] | It sleeps until Nashville causes it |
| Lincoln | Yes: 1860s, 1901, 1907, 1915, 1921, and a late 1920s version [L1][L2][L3] | Nothing found, but only a few years earlier | Awake from the start, weak |
| Chicago | Yes: the City Council's resolution of June 1925, passed without a dissent [C1][C2] | Nothing found; the 1901 districts still stood | Awake from the start, weak |

This follows `canada.md`: a country without a basis in the 1930s stays in the mod, but something in play must cause it.
No source gives any of the four a leader in the 1930s. Superior, Franklin and Lincoln are led by conventions, which are
invented collectives named after the towns where the older ones met. Chicago is led by its real mayor, Edward J. Kelly
[ILL 22], because he governs the city whatever the city becomes; no source has him asking for a separate state, and the
data says so. B. Carroll Reece was the congressman of East Tennessee's First District [TEN 17]. Nothing links him to a new
Franklin, so he is not given one.

None of the four has a fascist road of its own, and only Superior has a road of the left with a real organization behind
it. Nothing on record supports more. The four names for each government type exist because the game needs them.

## 2. The four movements

| | Host and region | Wakes when | Strength | What raises it | What lowers it |
| --- | --- | --- | --- | --- | --- |
| Superior | Michigan, 1090 Upper Peninsula | Michigan takes Police the Ranges, stops being a democracy or is put under emergency rule, and has not invested in the north | 40 | +1 a month while that lasts | Invest in the North: -15 once |
| | Wisconsin, 1188 The North | Superior exists | 35 | The common rules | The Superior harbor: -10 once |
| Franklin | Tennessee, 1165 East Tennessee | The Guard closes the Greeneville convention (event The East Votes), or the state stops being a democracy or is under emergency rule with the Grand Divisions unreconciled | 40 | +0.5 with the Grand Divisions spirit, +0.5 for the closed convention or an unelected Nashville | The mountain Republicans in office: -15 once |
| Lincoln | Idaho, 1112 Lincoln | From the start | 25 | +0.5 until Boise's first concession; +0.5 once Lincoln exists | Concessions |
| | Washington, 1130 Inland Empire | From the start | 20 | +0.5 after the pumpers win the Grand Coulee argument; +0.5 once Lincoln exists | Spokane's Hinterland: -15 once |
| Chicago | Illinois, 1162 Chicago and Cook | From the start | 15 | +0.4 while Springfield and City Hall are at war; +0.6 while the Organization does not govern, or under the judges, fascism or emergency rule | -1 a month while the Organization governs; Redraw the Districts: -25 once |

The common rules (slump, low stability, war, emergency rule, a lost dispute) and everything after the demand are those of
`movements.md` and were not touched. Waking is announced by an event with two answers: send commissioners and listen
(25 political power, and the movement falls), or call it talk.

Chicago mirrors Egypt on purpose. If the Organization wins Illinois, the south wants to leave; if it loses, the city does.
Redrawing the districts calms Chicago and adds 10 to Egypt.

**Rates.** The model of `movements.md` was run with these hosts (4,000 runs, 1936 to 1942). With the AI conceding about one
month in twelve, the four together leave about 0.4 times a run, Superior most often and Chicago almost never, because an
AI Illinois never lets it go and a rising needs a strength of 70. It is a sketch of the AI, not a measurement.

## 3. After independence

- **A player may go with them.** When a human host loses a region to one of the four, an event asks which country is
  theirs. The first answer changes nothing. The second moves the player to the new country. This is the only way to play
  the four trees, so it is worth testing first.
- **Recognition.** Each tree can ask the old capital for recognition. A host that signs gives up its claim and gets a
  non-aggression pact. A host that refuses loses nothing.
- **Coming home.** Each tree can instead offer to return for home rule. The host decides. A region that came from the
  second host goes back to that host.
- **A league.** Each tree can ask the leader of a neighboring league for a seat. The leader decides.

## 4. The trees

Each keeps the shared economy and Guard branches and has its own politics, region, foreign and flavor branches. Each has
three exclusive roads after a founding focus.

| | Roads | Region | Real things used |
| --- | --- | --- | --- |
| Superior | A state like any other; the co-operative road; the mine managers' council | Copper, iron, ore docks, cutover farms, forests | The 1913 to 1914 copper strike and Italian Hall [S3]; Central Co-operative Wholesale, Superior, Wis. [S4]; Calumet and Hecla [MCH 53]; the Soo Locks and ore docks [MCH 54]; the Gogebic mines [WSC 45]; the Menominee forest [WSC 51]; the mining college at Houghton |
| Franklin | The courthouse republic; the valley's plants; the mountain neutrals | Aluminum, rayon and film, the Cove Creek dam site, the Smokies | Alcoa [TEN 29]; Tennessee Eastman [TEN 30]; Bemberg [TEN 5]; Cove Creek [TEN 33]; the 117th Infantry [TEN 38]; Sevier's state [F1] |
| Lincoln | The two valleys' state; the Spokane businessmen's state; the workers of the woods and mines | Silver, lead, white pine, wheat, falling water | Bunker Hill [IDA 42]; Sunshine [IDA 43]; Potlatch [IDA 45]; the 1936 strike in the woods [IDA 31]; the Nez Perce treaties [IDA 63]; Washington Water Power [WSH 52]; the 161st Infantry, Felts Field [WSH 32] |
| Chicago | The Organization's city; the reformers' charter; the labor city | Steel, stockyards, rail, the port and the canal | Kelly and Nash [ILL 22][ILL 23]; the university; the covenants of the Hansberry case; police shootings of strikers; the Sanitary Canal; the 8th Infantry's armory in Bronzeville |

Portrayal follows `docs/lore.md`. The mine managers' council and the closed roads cost stability and are never the
efficient choice. The Nez Perce focus is about treaty rights and pays for keeping them. Chicago's focuses on the covenants
and the police reward the end of the covenants and an open inquiry.

**Invented:** all four conventions, every government after independence, the countries' flags except Chicago's (after the
city's flag of 1917), and every treaty. **Left out as unverified:** any 1930s leader or party for the four.

## 5. Federations that can split

See `federation.md` for how a state enters one. From 1.7 each member that entered by consent is remembered, with the kind
of government it entered under.

- **Cause** (widened on 26 December 2026: these are uncertain times, and people will take their chance). A member is badly treated while
  the federation has a government opposed to the one the member entered under (elected and unelected-but-ordinary governments
  count as compatible); is under emergency rule or a coup it never agreed to; has an enemy army in the member's regions; has less than 35%
  stability; is at war with less than 30% war support; has lately lost a dispute; drafts beyond Extensive Conscription; has jailed or
  driven out people who asked for their rights; or has an open bill for forced work. The list is `[[split.wrong]]` in
  `data/federation.toml`. The mission shows every line and which are not met. There is no counter.
- **Never in the first two years after a member enters, and never for conquered land.** Conquest and proclamation are not
  touched. Only consent can be withdrawn.
- **Warning.** One restless member at a time gets a visible mission of 180 days. It ends by itself if the cause ends. A
  decision (50 political power) buys three quiet years. An AI takes it unless it is at war or below 45 percent stability.
  If the cause ends by itself, the matter rests for a year and a half.
- **The question.** If the time runs out, the federation's government is asked. It can restore the member's terms (75 political power,
  three quiet years), let it go in peace, or refuse in one of two ways:
  - **By law:** 8 percent stability, and the member's regions are Held Without Consent for a year and a half (fewer factories, less ore,
    fewer recruits). It never becomes a war.
  - **With the Guard:** 4 percent stability and nothing held, but an even chance that the member rises in arms with four divisions. A rising works
    like a region's: beaten, its land is held by conquest, without cores; if it still has its capital after a year, there is peace and it is
    free. The AI does this seldom, never at war, and more often under a fascist or communist government.
- **The member's player.** A state that enters a federation is annexed, so its player no longer has a country, and the
  federation's player decides. If the federation's player lets the member go, they are asked whether to go with it.
- **The map still consolidates.** A federation that keeps an elected government never meets the rule. An AI restores the
  terms most of the time.

- **Last member out.** When the last member leaves a nation made by consent, the league's name goes with it.
- **Not covered.** If one federation enters another, it counts there as a single member, and its own members' terms are not
  passed on.

### What a test run should look at

- `DSA-LOG` lines: `secession superior wakes`, `secession ... demand`, `lets ... go`, `breakaway ... recognised`,
  `breakaway ... comes home`, `restless member`, `leaves the federation of`.
- Does a new country get its own tree, its spirits and its militia, and does going with it move the player? Does the old
  country's AI take over?
- A member released from a federation: is it free and not a puppet, with its own land, leader, focus tree and two divisions?
- Does the mission show the member's name, and end by itself when the emergency ends?
- Does a federation run by an AI keep most of its members to 1945?
- Chicago: how much of Illinois is left to play after it goes?

## 6. Choices for the user

The recommended option is built.

1. **Superior and Franklin without a 1930s basis.** (a) **Recommended: they sleep until the host causes them.** (b) Awake
   from the start and weak, so they appear more often. (c) Leave them out.
2. **Who leads Chicago.** (a) **Recommended: Mayor Kelly, since he holds the office.** (b) A collective, "The City
   Council".
3. **Does an AI Illinois let Chicago go?** (a) **Recommended: no, as New York and the Free City.** Illinois would lose
   half its people and most of its factories. (b) Yes, for a livelier map: remove `ai_lets_go = false`.
4. **Playing a breakaway.** (a) **Recommended: the host's player is asked whether to go with it.** (b) Never ask.
5. **A refused member of a federation.** **Decided on 26 December 2026: both**, as two ways to refuse.
6. **What counts as bad treatment.** **Decided on 26 December 2026: more than was built**, listed in section 5.

## 7. Sources from the web

- [S1] Wikipedia, "Superior (proposed U.S. state)": 1858, 1897, 1959, 1962, 1975.
- [S2] greatlakesecho.org and bridgemi.com, articles on the history of the Superior statehood campaigns.
- [S3] Wikipedia, "Copper Country strike of 1913-1914".
- [S4] Wikipedia, "Central Co-operative Wholesale": founded at Superior, Wisconsin, in 1917 by Finnish American
  co-operatives; renamed in 1931 when the Communist members left.
- [F1] Wikipedia, "State of Franklin": John Sevier; Jonesborough and Greeneville.
- [F2] Wikipedia, "East Tennessee Convention": Knoxville and Greeneville, May and June 1861.
- [L1] Wikipedia, "Lincoln (proposed Northwestern state)".
- [L2] spokesman.com, "100 years ago in Spokane", 3 and 8 March 1921 in the 2021 columns: the Chamber of Commerce poll;
  Yakima, Wenatchee and Pullman were cool, and the *Chronicle* preferred to join north Idaho to Washington.
- [L3] Merle Wells, 1953, as cited by [L1] for the version that took in western Montana. Not read directly.
- [C1] WBEZ, "The Great and Sovereign State of Chicago": Alderman John Toman's resolution.
- [C2] drloihjournal.blogspot.com, November 2019, on the same vote. The two differ by a day (26 or 27 June 1925).
