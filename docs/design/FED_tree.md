# Washington's focus tree and nation

Status: **first version built (0.8), untested in game.** Outline approved by the user on 21 December 2026. The tree for the Federal District (FED), in data/focus/FED.toml, with spirits in
data/ideas/FED.toml, events in data/events/FED.toml, characters in data/characters/FED.toml and its mechanics
(Federal Pay, federal claims, the autonomy ladder, military rule) in data/washington.toml, built by tools/washington.py.
Sources: the D.C. dossier [docs/research/us/FED.md](../research/us/FED.md), cited as [FED n] for its numbered sources and
"dossier section n" for its sections; the nation design [FED.md](FED.md); rules in [standards.md](../standards.md) and
[lore.md](../lore.md). Decided questions: FED.md section 10.

Washington is tier 5 by its start and unique by its ceiling. It begins with four spirits (Capital Without a Country,
The Unpaid Army, Blood on Pennsylvania Avenue, Disfranchised City), legitimacy 10 and no factories. The tree follows
FED.md's three acts: **Survive** (1936), **Reassert** (1937 to 1939), **Reunion** (from the proclamation), with a short
**Reconstruction** after it.

## 1. What Washington keeps and what it replaces

| Shared area | For Washington | Why |
| --- | --- | --- |
| Politics (26) | **Replaced** by the succession crisis and its five paths | The dossier has real people for every path but the Commune (dossier section 2) |
| Economy (20) | **Kept** | The Great Collapse answer is the same; Washington needs factories as much as anyone. Its traits hide the oil, steel, mining, farm, machine and dockyard branches |
| Military: the Guard (17) | **Replaced** by The War Department | Washington's army is the Regular Army's staff and the District Guard, not a governor's Guard |
| Foreign policy (13) | **Replaced** by The Union Compact and Federal Claims | Washington is the other side of every state's Recognise or Reject; its foreign policy is the Compact |
| Agendas (15) | **Not included** | Washington's restore agenda focuses are written for states that recognise a restoration |

Size: 70 own focuses and the 13 kept shared economy focuses Washington's traits leave visible, 83 in all, within the
standards' 80 to 120. Five exclusive paths, the three-way reckoning with the Bonus marches and two other choices keep one game to about half.

## 2. Act I: Survive (1936)

| Focus | Effect | Source |
| --- | --- | --- |
| **Curtis Takes the Oath** (root, 5) | 25 PP; tooltip: the Acting President is 76 and unwell | Curtis, Vice President, died 8 February 1936 [FED 1] |
| Hold the City | Two bunker levels on the Washington province, 1,000 infantry equipment | the city's bridges and the garrison posts at Fort Myer and Fort Washington [FED 54][FED 55] |
| Talks at Annapolis | Event to Maryland: a non-aggression pact and +20 opinion both ways, or refuse; Maryland's player decides | Maryland's claim on the ceded land [MRY 221] |
| Talks at Alexandria | The same with Virginia | Virginia's part retroceded in 1846 [MRY 221] |
| Pay the Troops | Opens The Treasury (section 5); treasury +20; removes The Unpaid Army | lore: the Treasury stopped paying the Army in 1935 |
| A London Loan | Treasury +40; spirit Foreign Creditors (trade opinion of Britain, -5% PP gain) for two years | federal debt held abroad (dossier section 8) |
| **Reckoning with the Bonus Marches** (choice of three) | | the 1932 eviction and two killings, the 1933 deaths of the lore [FED 19] |
| Amnesty and the Bonus | Removes Blood on Pennsylvania Avenue; treasury -20; +5% stability; veterans' movement weakened | the bonus the marchers asked for [FED 19] |
| A Public Inquiry | Removes Blood on Pennsylvania Avenue; -5% stability for a year; Glassford becomes an advisor | Glassford fed the marchers and opposed the eviction [FED 15] |
| The Army Was Right | Keeps the spirit; 75 PP, army experience 15; Hurley becomes an advisor | Hurley defended the eviction [FED 6] |

The **succession crisis** is an event on 8 February 1936 (FED.md section 10, question 1). Its five options set the
government, the leader and the path; the AI takes the 1886 Act almost always.

| Option | Path | Government and leader |
| --- | --- | --- |
| The Act of 1886: the Secretary of State takes the oath | Constitutional | democratic, Henry Stimson [FED 3][FED 47] |
| The Chief Justice presides over a caretaker council | Constitutional, slower | democratic, Charles Evans Hughes; +5 legitimacy, spirit The Caretaker Council (-10% PP gain, +5% stability) for a year [FED 2] |
| General Craig declares a military administration | Army | non-aligned, Malin Craig; legitimacy capped at 80 [FED 9] |
| The councils take the city | Commune | communist, the Washington Council of Veterans and Federal Workers [FED 19][FED 20] |
| The plotters find their general | Directorate | fascist, George Van Horn Moseley; -10 legitimacy [FED 14][FED 21] |

## 3. The five paths (politics, 33)

Each path opens only after its option in the crisis (an `available` flag), and the first focuses are mutually
exclusive.

**Constitutional (democratic): Stimson or Hughes, then a government of the United States.**

| Focus | Effect | Source |
| --- | --- | --- |
| The Act of 1886 / The Chief Justice's Council | +3 legitimacy / +5 legitimacy | [FED 47] / [FED 2] |
| The Rump Congress Confirms | +3 legitimacy, 50 PP | the members who stayed (dossier section 1) |
| Enfranchise the District | Removes Disfranchised City; +5% democratic; -3% stability | no resident voted for any office [FED 61] |
| Delegates from the Member States | Needs the Compact convened; +5 legitimacy | FED.md section 4, Act II |
| The Articles of Reunion | Needs legitimacy 50; Member State offers cost half | invented |
| Open the Compact to All | Needs legitimacy 60; invites every state outside a bloc, recognising or not | FED.md section 4 |
| The Government of the United States | Elections allowed; spirit The Union's Government (+10% stability, +5% PP gain) | invented end state |

**Army (non-aligned): Craig, a General Staff, and the bases.**

| Focus | Effect | Source |
| --- | --- | --- |
| The Military Administration | 50 PP, army experience 15 | Craig, Chief of Staff from 2 October 1935 [FED 9] |
| Rebuild the General Staff | Army experience 25; Embick becomes available as chief of staff | Embick and the War Plans Division [FED 12] |
| Cable Manila | Event: MacArthur returns, as field marshal or as leader in Craig's place; -3 legitimacy either way | MacArthur sailed in October 1935 [FED 10]; FED.md section 10, question 2 |
| Reclaim the Bases | Restore Federal Property claims at legitimacy 25 instead of 40, and for 50 PP instead of 75 | FED.md section 3.4 |
| The Army of the Republic | Needs the Army paid; spirit +10% organisation, +5% recruitable population | FED.md section 4, Act II |
| Martial Law in the District | +10% stability, -5% democratic, 50 PP | invented |
| Return to Civilian Rule | Needs legitimacy 60; democratic government under Stimson or Hughes; lifts the cap; +5 legitimacy | FED.md section 10, question 3 |

**Directorate (fascist): written critically.** The plot of 1934 was alleged, not proven [FED 21], and Moseley never led
a coup [FED 14]; the path is the far right's real search for a general turned into a government, with its costs.

| Focus | Effect | Source |
| --- | --- | --- |
| The Plotters Find Their General | Spirit The Directorate: +15% PP gain, -10% stability, -0.3 legitimacy a month | [FED 14][FED 21] |
| The Khaki Shirts | +10% war support, 2,000 manpower; -5% stability | Waters's call for Khaki Shirts, July 1932 [FED 17] |
| Dissolve the Rump Congress | 100 PP; -10 legitimacy | invented |
| The Loyalty Boards | Weakens the democratic and communist movements; -5% stability; no economic gain | invented; the portrayal rules |
| Reunion by Decree | Not before 1937; opens Restore Federal Property, which then needs no legitimacy and costs none | FED.md section 5 |
| The American National Directorate | Fascist end state; spirit: +10% war support, -10% trade opinion | as built in nations.toml |

**Commune (communist): no Compact; councils and appeals instead.**

| Focus | Effect | Source |
| --- | --- | --- |
| The Councils Take the City | Convene the Union Compact closed for good; +10% communist | the WESL in the Bonus Army [FED 19] |
| The Council Votes | Removes Disfranchised City; +5% stability | invented |
| Seize the Treasury Building | Treasury +30; -5% stability | invented |
| Fraternal Delegates | Opens Call on the Councils: a state's communist movement grows, and its player decides whether to tolerate or suppress it | FED.md section 5 |
| A Union of Workers' Republics | Opens a decision that creates the Commune's own faction and invites communist states; joining counts like the Compact | FED.md section 5 |
| The Washington Commune | Communist end state; spirit: +10% stability, +10% factory output, -10% trade opinion | invented |

## 4. Act II: Reassert (1937 to 1939, 14)

**The capital's institutions (shared by all paths, 7).** Not before 1937.

| Focus | Effect | Source |
| --- | --- | --- |
| The Old Flag | +2 legitimacy, 25 PP | the 48-star flag the District flies |
| Recover the Gold | Opens claims on the gold's states: Kentucky (from 1937), New York, Pennsylvania, Colorado | Fort Knox filled from January 1937 [FED 59] |
| A Federal Dollar | Needs Recover the Gold; spirit: +10% trade opinion; treasury +1 a month | federal notes printed in the city (dossier section 3) |
| Recognition from London | Event to Britain: recognise (+5 legitimacy, loans cheaper) or decline; Britain's player decides | foreign interests (dossier section 8) |
| The Naval Research Laboratory | Radar (electronics) research bonus | Taylor and Page's pulse radar, 1934 to 1936 [FED 41][FED 42] |
| The Bureau of Standards | Two research bonuses (industry, electronics) | Briggs, director from 1933 [FED 43] |
| The Reconstruction Finance Corporation | Needs the economy's state bank; two civilian factories; Meyer becomes an advisor | Meyer, the RFC's first chairman [FED 31] |

**The War Department (military, 10).**

| Focus | Effect | Source |
| --- | --- | --- |
| The War Department (root) | Army experience 10 | the General Staff in the city [FED 9] |
| The District Guard | 3,000 manpower, 500 infantry equipment | the District Guard under the President [FED 60] |
| The Regulars at Fort Myer | Reconnaissance research bonus (the base game has no cavalry research); army experience 15 | 3rd Cavalry squadron [FED 54] |
| The Army War College | Land doctrine -50% once | the War College at Fort Humphreys [FED 56] |
| Guns from the Navy Yard | Artillery research bonus; one military factory | the Navy Yard as gun factory [FED 51] |
| The Potomac Line | Two more bunker levels on the Washington province | invented |
| Bolling Field | Air experience 15, air base +2 | the 14th Air Base Group [FED 53] |
| Pursuit Aviation (choice) | Fighter research bonus | Arnold, Assistant Chief from December 1935 [FED 30] |
| Bombardment Aviation (choice) | Tactical bomber research bonus | Westover, Chief of the Air Corps from December 1935 [FED 29] |
| Stark at the Bureau of Ordnance | Navy experience 15, naval doctrine research bonus | Stark, chief of ordnance [FED 25] |

## 5. Federal Pay (mechanic, decisions)

A treasury value (variable `dsa_fed_treasury`, 0 to 200) shown in a decision category, **The Treasury**. It decides
whether the Army is paid (FED.md section 3.3).
- **Income each month:** 1, plus 1.5 for each Member State, 0.5 for each Compact member, 0.5 for each controlled state
  with a naval base (customs), and the Federal Dollar's 1.
- **Spending each month:** 1, plus 0.2 for each division.
- **The Army unpaid:** when the treasury reaches 0, the spirit **Arrears** (-10% organisation, -10% recruitable
  population) and a 10 percent chance a month of a mutiny event (lose manpower and stability, or pay at once with
  political power); the Army of the Republic and Reclaim the Bases cannot be taken while it lasts. Paid again, the
  spirit goes.
- **Decisions:** Customs at the Ports (cooldown); Print Federal Notes (treasury +25, -5% stability, rising cost); a
  London Loan after Recognition from London (treasury +50, Foreign Creditors); Assess the Member States (needs
  legitimacy 60: treasury +5 per Member State, -1 legitimacy).

## 6. Federal claims (mechanic, decisions)

A decision category, **Federal Claims** (FED.md section 3.4). No claim before 1937 (standards section 10).
- **Restore Federal Property:** a decision for each of fifteen former federal installations (data/washington.toml:
  the bases of the `federal_installation` states, opened by Federal Property Register, and the bullion at Fort Knox
  and the mints, opened by Recover the Gold). It costs 75 PP and 5 legitimacy (a war of
  choice) and gives a war goal on that one state. Opened by Federal Property Register (foreign branch); cheaper on the
  Army path.
- **Answer an Appeal:** on a state in civil war, or under a government that took power by coup (politics.py's junta
  spirit). 25 PP, +3 legitimacy; a war goal against the rebels or the junta.
- **Retaliation:** whenever a state declares war on Washington or a Compact member, Washington gains a war goal on it
  and +2 legitimacy (on_declare_war). Always on.

## 7. The Union Compact and the autonomy ladder (foreign, 9)

| Focus | Effect | Source |
| --- | --- | --- |
| Envoys to Every Capital (root) | 25 PP, +2 legitimacy | FED.md section 3.1 |
| Federal Property Register | Not before 1937; opens Restore Federal Property for the bases | FED.md section 3.4 |
| The Right of Appeal | Opens Answer an Appeal | FED.md section 3.4 |
| The Compact's Charter | Needs the Compact convened; +3 legitimacy; members +10 opinion of Washington | FED.md section 3.2 |
| The Member States | Needs legitimacy 60; opens Offer Member Status | FED.md section 3.2 |
| Federal Taxation | Needs The Member States; Member States pay 1 more a month | FED.md section 3.1 (taxation at 60) |
| A Common Defence | Needs the Compact convened; army experience 15, members +5% stability | invented |
| Envoys to Ottawa and Mexico City | +25 opinion with Canada and Mexico, +2 legitimacy | FED.md section 8 |
| The Old Treaties | +2 legitimacy, 25 PP | the Union's treaties still in force (invented) |

**The ladder.** A Compact member starts as an **Associated State**: an ordinary faction member with its own army and
laws, free to leave. **Offer Member Status** (targeted, 50 PP, the member a year in the Compact, legitimacy 60) sends
the member an event; its player decides. Accepting makes it Washington's subject under a new autonomy state, **Member
State** (its own government; Washington controls war and peace; a quarter of its civilian industry and a tenth of its
military industry go to Washington; no DLC needed). A Member State is **Federated** through 0.7's admission by consent,
which now accepts Washington's subjects. **Going back up:** if legitimacy falls below 40, each Member State is asked
monthly whether to become an Associated State again, and its player decides. Nobody is moved down without consent.

## 8. Reconstruction (after the proclamation, 8)

Opens with the proclamation flag; builds on admission by consent.

| Focus | Effect | Source |
| --- | --- | --- |
| The Restored Union | +10% stability, 100 PP | FED.md section 6 |
| Admission Day | +10 legitimacy (one more offer of admission sooner) | dynamics.md section 12.4 |
| The Federated States' Guard | 5,000 manpower, army experience 25 | invented |
| Settle the Bonus | Needs Amnesty or the Inquiry; +5% stability, +5% war support | [FED 19] |
| A National Recovery | Two civilian factories, 10% faster construction for a year | invented |
| The Old Departments Reopen | Industry and infantry weapons research bonuses | invented |
| Face the World | +10% war support; army, navy and air experience 25 each; not before 1939 | invented |
| A More Perfect Union | Needs civilian rule (FED.md section 10, question 3); spirit: +10% stability, +10% PP gain, +5% factory output | the Preamble |

## 9. Characters

Built by a new generic tools/characters.py from data/characters/<TAG>.toml (any nation can use it; Louisiana's tree is
the next). Country leaders are promoted by the succession event and the path focuses; advisors open with their paths;
generals are recruited at the start or by events.

| Role | People [dossier section 2] |
| --- | --- |
| Leaders | Curtis (start), Stimson, Hughes, Craig, MacArthur (if recalled), Moseley, the Washington Council |
| Political advisors | Mills, Hurley, Meyer, Houston, Glassford, Hazen, Johnson; Ford (Commune); Waters and Murphy (Directorate) |
| Army chief, high command | Craig, Embick, Sultan |
| Navy and air chiefs | Standley, Stark, King; Westover, Arnold |
| Theorists | Taylor (Page and Briggs appear through the research focuses) |
| Generals and admirals | Craig, Embick and Sultan at the start; Drum (Rebuild the General Staff), Glassford (A Public Inquiry), Moseley (the Directorate), MacArthur (field marshal, Cable Manila); admirals Standley, Stark and King |

Portraits: the base game's where it has one (MacArthur, Stimson's small portrait, Stark, King, Arnold's advisor
icon), Curtis's existing import, otherwise the game's generic portraits until the 0.9 people pass imports Commons
photos.

## 10. Changes elsewhere

- **tools/federal.py (small):** admission by consent accepts Washington's own subjects and is closed under military
  rule; Convene the Union Compact is closed on the Commune path (flag `dsa_fed_no_compact`).
- **data/ideas/start_FED.toml:** the starting spirits' `removed_by` point to Washington's own focuses: Pay the Troops,
  Amnesty and the Bonus or A Public Inquiry, Enfranchise the District or The Council Votes. Capital Without a Country
  is still removed by the kept economy's The Slump Ends or Industrial Expansion.
- **tools/content.py:** Washington needed nothing new from the state-tree support: it was already a state nation with
  a tier, so `dsa_uses_shared_tree` leaves it out as soon as data/focus/FED.toml names it. Three small changes: it
  calls tools/characters.py and tools/washington.py; it checks that every character a script recruits or promotes is
  defined; and event options are lettered a, b, c, e and on, because a fourth option lettered d took the description's
  localisation key.

## 11. Not in this tree, written down for later

- **Portraits** for Hughes, Craig, Moseley, Mills and the rest: the 0.9 people pass (decided 21 December 2026).
- **Session of Congress and Send Envoys** keep their costs in data/federal.toml; the tree does not change them.
- **Byrns's death on 4 June 1936** (dossier section 6) would make a good event for the rump Congress.
- **AI behaviour** of the ladder and the claims needs observer runs against FED.md section 7's targets.
- **The Commune's union** counts like the Compact for admission by consent, but it is a plain faction whose leader
  can change; if a member takes the lead in testing, it needs the Compact's never-change template.
