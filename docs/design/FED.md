# Washington, D.C.: the Federal Remnant (FED)

Status: **built in 0.8.0, observed in two runs.** The starting spirits (section 2), federal legitimacy and its decisions,
the Union Compact and the proclamation (sections 3.1, 3.2 and 6) since 0.4.0, from
[data/federal.toml](../../data/federal.toml) by [tools/federal.py](../../tools/federal.py). Since 0.8.0 the autonomy
ladder, Federal Pay and federal claims (sections 3.2 to 3.4), from [data/washington.toml](../../data/washington.toml)
by [tools/washington.py](../../tools/washington.py), and the focus tree with the succession crisis (sections 4 and 5),
designed in [FED_tree.md](FED_tree.md). Research: [docs/research/us/FED.md](../research/us/FED.md).
Real history is marked **Real**, with **(unverified)** where it comes from memory and still needs a source.
Everything else is invented for the mod and must fit [docs/lore.md](../lore.md).

## 1. The fantasy

Washington is the hardest start in the mod and the only nation that can rebuild the United States as the
United States. It begins as one city with a famous name, a stranded federal bureaucracy, a handful of troops
and no money, surrounded by states that would like its buildings and do not want its authority back.

A skilled player can survive 1936, earn back legitimacy state by state, and finish the war years as the
restored Union. A careless one is annexed by Maryland before the first winter. The AI should almost never manage it.

## 2. Starting situation, 1 January 1936

### Map
- **One province, one state.** Province 3957 (Washington: coastal, urban, a supply hub and rail junction,
  worth 40 victory points in the base game) is split out of state 361 into a new state, "District of Columbia".
  The rest of state 361 stays with Maryland. No map image editing is needed.
- This split is part of the "reach 48" roadmap step that already splits Maryland and Delaware.

### The government
In the lore, Hoover leaves office when the money runs out in December 1935, after refusing to sign the
ordinance that dissolved the Union. What stays behind is a caretaker government that most of the continent
no longer recognises:
- **Real:** Vice President Charles Curtis, Hoover's running mate in 1932, died on 8 February 1936 **(unverified)**.
  In the mod he is the nominal Acting President for the first five weeks, and his death opens a succession crisis.
- **Real:** Chief Justice Charles Evans Hughes (on the Court 1930 to 1941) **(unverified)**, the most respected
  federal figure still in the city.
- **Real:** General Malin Craig became Army Chief of Staff in October 1935, succeeding Douglas MacArthur **(unverified)**.
- A rump Congress: the members who did not go home. Too few for a quorum.

### Military
- **Real, from the Maryland dossier:** the District's National Guard answered to the President, not a governor,
  and was under an acting commander, Col. John W. Oehmann. Fort Washington held a battalion of the 12th Infantry.
- Start with 2 weak units at 60% equipment (data/guard.toml): the District Guard, three battalions, and the 12th Infantry
  from Fort Washington, two. Until 1.1 they were two six-battalion divisions at 80%, more than Maryland had.
- Bolling Field and the Naval Gun Factory at the Navy Yard **(unverified)** give tiny air and naval research
  footholds that no other state has.

### Assets other states want
- The **federal records and seals**: needed to give any reunification legal standing.
- The **Naval Gun Factory and the War Department's staff**: a research and command bonus.
- The **capital itself**: 40 victory points and the symbolic claim.

### Starting national spirits
| Spirit | Effect | Basis |
| --- | --- | --- |
| Capital Without a Country | No civilian factories of its own, very low manpower, consumer goods cost does not apply, large penalty to political power until removed | The city of about 487,000 had no economy beyond government employment (Maryland dossier) |
| The Unpaid Army | Low army morale and organisation, high chance of desertion events | Lore: the Treasury could not pay the Army in 1935 |
| Blood on Pennsylvania Avenue | Stability penalty and a lasting opinion penalty with every state; cannot be removed by suppression, only by the reconciliation focuses | Real: the Army cleared the Bonus Army in July 1932. Lore: the second march in May 1933 ended in deaths |
| Disfranchised City | Low war support; the democratic path must enfranchise residents before its later focuses | Real: no resident of the capital could vote for any office (Maryland dossier) |
| Hostile Neighbours | Maryland and Virginia start with claims on the District | Real: Maryland ceded the land in 1791 and Virginia's part was given back in 1846 (Maryland dossier, both marked unverified) |

## 3. Core mechanics

### 3.1 Federal Legitimacy (0 to 100)
One number, shown in a decision category, for how far the continent accepts Washington as the government of the
United States. It drives almost everything else.
- **Starts at 10.**
- **Raised by:** focuses, holding sessions of Congress, honouring federal debts, winning wars against states that
  attacked Washington, states joining the Compact, foreign recognition, and keeping the capital through 1936.
- **Lowered by:** losing territory, using force against a state that had not attacked first, broken promises to
  member states, coups, and atrocities.
- **Built (0.4.0):** +0.2 a month, +0.2 more while stability is above 40%, +0.1 a month for each state that has
  recognised Washington, and +0.05 for each Compact member. Sessions of Congress (+6) can be held every 360 days
  and envoys (+3) sent every 240. In the first observer run, with those at 180 and 120 days and no gain from
  recognition, the AI reached 94 by 1942 with four states recognising it.
- **Thresholds** unlock new decisions: 25 (envoys), 40 (the Compact), 60 (federal taxation of members),
  80 (proclaim the restored Union).

### 3.2 The Union Compact
The peaceful road. Other nations can join Washington as **member states**, using the game's subject system with a
custom autonomy ladder:

| Level | What the member keeps |
| --- | --- |
| Associated State | Its own army and laws; joins Washington's faction |
| Member State | Its own government; pays a share of industry; Washington controls foreign policy |
| Federated State | Integrated: annexed into the restored Union with cores intact |

Members move down the ladder over time if legitimacy stays high and up (toward independence) if it falls.
A member can secede back to independence at the Associated level.

**Multiplayer:** when another player's nation is invited, that player gets an event and decides. A member state
stays fully playable as a subject inside Washington's faction until it is federated, and federation of a
player-controlled state needs that player's consent. Nobody loses their country to a decision they did not make.

### 3.3 Federal Pay
Washington has no tax base. It pays its way with a small treasury value that decides whether the Army is paid:
- **Income:** member state contributions, customs from controlled ports, foreign loans (with strings attached).
- **Spending:** army upkeep and debt service.
- An unpaid Army raises the chance of mutiny and coup events and blocks the military path's best focuses.

### 3.4 Federal claims
Washington cannot simply declare war on its neighbours. It gains the right to by:
- **Restore Federal Property:** a claim on a state that holds a former federal base (Fort Knox, Norfolk,
  San Diego, Fort Leavenworth and others from the dossiers).
- **Answer an Appeal:** a state in civil war, or a minority government, asks for federal help.
- **Retaliation:** any state that attacks Washington or a member state gives a free war goal.
Wars of choice cost legitimacy; wars of defence earn it.

## 4. Focus tree outline

Three acts. Each act is gated by legitimacy or a date, so a player cannot rush to the end.

### Act I: Survive (1936)
- **Curtis Takes the Oath** → the succession crisis when he dies in February. The choice of successor sets the path:
  - The Secretary of State, Henry Stimson, takes the oath under the Succession Act of 1886 → **Constitutional** path (section 10, question 4).
  - The Chief Justice is asked to preside over a caretaker council → **Constitutional** path with a legitimacy bonus and slower start.
  - General Craig, or a recalled MacArthur, declares a military administration → **Army** path.
  - The veterans' and federal workers' councils take the city → **Commune** path.
  - The plotters of 1934 find a general → **Directorate** path (see section 5).
- **Hold the City:** fortify the Potomac bridges, buy time with Maryland, win the first test of strength.
- **Pay the Troops:** the first Federal Pay decisions and the first foreign loan.
- **Reckoning with the Bonus Marches:** amnesty, inquiry, or denial. This is how "Blood on Pennsylvania Avenue" is removed.

### Act II: Reassert (1937 to 1939)
- **Constitutional branch:** reconvene Congress with delegates from member states, enfranchise the District,
  draft the Articles of Reunion, open the Compact to all states.
- **Army branch:** reclaim federal bases one by one, rebuild the General Staff, the Army of the Republic.
  Faster, more war, lower legitimacy ceiling.
- **Shared:** recover the gold (held at the mints and assay offices in other states, not in Washington **(unverified)**),
  a federal currency to replace state scrip, recognition from Britain and others.

### Act III: Reunion (1939 onward)
- **The Restored Union:** at 80 legitimacy, controlling Washington and enough of the country (section 6),
  proclaim the United States again.
- After reunification: a short "Reconstruction" tree for integrating federated states, settling the
  1930s grievances and facing the world war.

## 5. Ideology paths

Decided: all four paths are playable. The Directorate and Commune follow the portrayal rules in docs/lore.md:
they are written critically, their costs are real, and violence against civilians is never a resource.

| Path | Ideology | Leader candidates | Character |
| --- | --- | --- | --- |
| Constitutional | Democratic | Henry Stimson under the 1886 Act; Charles Evans Hughes as caretaker | Slow, legitimacy-driven, best end state, needs the Compact to work |
| Army | Non-aligned | Malin Craig; Douglas MacArthur | Fast, warlike, legitimacy capped at 80 until it hands power back |
| Directorate | Fascist | George Van Horn Moseley; Walter W. Waters (dossier section 2). Basis: the alleged 1934 "Business Plot", which Smedley Butler told Congress he was recruited for and refused | Reunification by force and decree; huge legitimacy costs, high instability |
| Commune | Communist | A collective council (no real leader with dates; dossier section 2). Basis: the communist-led Workers' Ex-Servicemen's League inside the 1932 Bonus Army | Reunification by revolution; cannot use the Compact, uses uprisings in other states instead |

Real figures who could serve as advisors: Patrick Hurley (Hoover's Secretary of War), Ogden Mills (Treasury),
Henry Stimson (State), and Pelham Glassford, the police chief who sided with the veterans in 1932
**(all unverified)**.

## 6. Winning: the restored United States

Proclaiming the Union is a decision, not a focus, so it can happen whenever the conditions are met:
- Legitimacy 80 or more.
- Control Washington.
- Control, directly or through federated members, a majority of the 48 states including at least three of the
  seven largest (New York, Pennsylvania, Ohio, Illinois, Michigan, California, Texas).

**Effect:** the nation becomes the United States of America (reusing the base game's USA name, flag and
leader portraits where they still fit), gains cores on what it holds and claims on the rest of the 48 states, and unlocks the Reconstruction tree.
Remaining member states federate on a timer.

Other nations can reunify the country by conquest, but only Washington can do it as the United States. A conquering Texas or California would form its own successor with a different name.

## 7. How hard it should be

Targets for testing, not promises:
- **AI Washington:** survives 1936 in most games, reaches 40 legitimacy in some, reunifies in very few (under 5 percent).
- **A competent player:** survives reliably, reaches the Compact by 1938, reunifies in roughly a third of solo games.
- **In multiplayer:** reunification needs other players to join or be beaten, so it should be a campaign-long effort.

Tuning levers: starting legitimacy, the costs of the starting spirits, how fast members move down the ladder,
the AI's willingness to join, and the strength of Maryland's and Virginia's claims.

## 8. Effects on the other nations

- **Every state** gets an "Attitude to Washington" opinion and two or three events: the envoy arrives, the invitation
  to the Compact, the decision to recognise or reject.
- **Maryland and Virginia** get custom events and the option to seize the city early, at a cost.
- **The shared state focus tree** (roadmap step 4) needs a branch for "Join the Compact" and one for
  "Reject Washington", so every state has a real choice.
- **Foreign powers:** recognition, asked for one government at a time (section 11).

## 9. What has to change elsewhere

- **Lore:** add the caretaker government and Curtis's role (section 2) to docs/lore.md.
- **Map step:** the Maryland split must create three states: Maryland, Delaware and the District (one province).
- **Generator:** support a nation that owns a newly created state.
- **Research:** done, [docs/research/us/FED.md](../research/us/FED.md) (0.8).

## 10. Decided questions

Settled by the user on 21 December 2026, from the research in [docs/research/us/FED.md](../research/us/FED.md):

1. **Curtis dies on 8 February 1936, as in real history.** A dated event opens the succession crisis; the root focus,
   Curtis Takes the Oath, is 35 days and ends just before it. Every game starts the same way, which also suits
   multiplayer.
2. **MacArthur is recalled by event.** He sailed for Manila in October 1935, so Craig is the Army's chief at the start;
   on the Army path a focus cables Manila and an event brings MacArthur back, at a cost in legitimacy.
3. **A military government can proclaim the Union, then must hand power back.** Under military rule legitimacy is
   capped at 80, enough to proclaim. Admission by consent and the end of the Reconstruction tree need the Return to
   Civilian Rule focus first, which lifts the cap.
4. **The constitutional succession follows the Presidential Succession Act of 1886** (added question). After the Vice
   President the line ran through the cabinet, starting with the Secretary of State; the Speaker was not in it until
   1947. So Henry Stimson, kept on as Secretary of State in Hoover's second term, becomes Acting President, and the
   rump Congress confirms him rather than electing a Speaker. The design's tree is in [FED_tree.md](FED_tree.md).

## 11. Recognition from abroad (1.4)

Washington still calls itself the United States, and in 1.4 it can ask eleven governments whether they agree: Mexico, Canada,
Cuba and Panama from February 1936; Brazil, Argentina, France and China from 20 legitimacy; Japan, Germany and the Soviet
Union from 35. Britain is still asked by the focus Recognition from London. The decisions are in `data/world/washington.toml`, the
answers in `data/events/embassies.toml`.

- **Each country answers for itself:** it recognises Washington, names a price, or deals only with the states. Canada and Brazil
  name no price. After a refusal Washington may ask again in a year.
- **A yes** is worth 1 legitimacy, or 2 from a major power, and 25 opinion on both sides. States that reject Washington think 10
  less of the country that recognised it. The gains are small because the AI already ends most runs above 80 legitimacy.
- **The prices** are old quarrels: the Bucareli talks (Mexico), the Platt Amendment, which was never repealed here because
  Roosevelt was never president (Cuba), the Canal treaty (Panama), the beef ban (Argentina), the war debt (France), the
  American court in Shanghai (China), and recognition itself (the Soviet Union, for the same reason as Cuba).
- **Two prices are bad bargains by design.** Recognising Manchukuo for Japan, or keeping quiet about Germany's persecution of the
  Jews, costs 4 legitimacy, more than the recognition returns, and China closes its embassy over the first.
- **The democracies close their embassies** if the Directorate takes over.

Checked on 24 December 2026: the magistrate who freed five of the six men held over the *Bremen*'s flag in September 1935
(https://www.jta.org/archive/german-government-protests-brodsky-ruling), Canada's first legation abroad, opened in Washington in 1927
(https://history.state.gov/countries/canada), and Washington's recognition of Brazil on 26 May 1824
(https://history.state.gov/countries/brazil). Argentina may have been first, in 1823, so the text says "one of the first". The beef ban was
section 306 of the Tariff Act of 1930 (https://history.state.gov/historicaldocuments/frus1933v04/d787). Bucareli is in the Mexican
dossier. The lawyer from Frankfurt and other people without names are invented.
