# The Nova Scotia focus tree

Status: **built on 23 December 2026, not yet run in the game.** Source: [the dossier](../research/ca/nova_scotia.md), cited as [NVS n] by its
numbered sources or by section. What every province shares is in [canada_shared.md](canada_shared.md).

| File | Holds |
| --- | --- |
| [data/focus/NVS.toml](../../data/focus/NVS.toml) | 75 focuses of its own, 103 seen with the shared branches |
| [data/world/NVS.toml](../../data/world/NVS.toml) | The threat to leave, and the harbor |
| [data/ideas/NVS.toml](../../data/ideas/NVS.toml), [events](../../data/events/NVS.toml), [characters](../../data/characters/NVS.toml) | Spirits, 33 events, 19 people |

## 1. What it keeps

The shared economy, militia and Ottawa branches. Hidden: *The Branch Plants* (with the arsenal and tools behind it), because one company already owns the
heavy industry, and *A Marketing Board*, replaced by *The Lobster Factories*. On paper the AI gains 8.1 factories (budget 8 to 10), 8.5 research
bonuses, and finishes 53 focuses by 1945.

## 2. What a player must give up

| Choice | One side | The other |
| --- | --- | --- |
| Politics | Four paths, one government | |
| The Highland Province or Gaelic in the Schools | A factory and tourists | Stability, and the real thing |
| The Unity Committee or The Card Count | A vote, and one union by consent | Quicker, and leaves half the miners angry |
| Public Mines or A Guaranteed Contract | A civilian factory, coal and stability | An arms factory and output, and the company's lawyers |
| New Machines or The Shorter Shift | Coal, for jobs | Jobs, for coal |
| No Trawlers or Let the Trawlers In | Villages | A factory and convoys |
| A Berth for the Royal Navy, Our Own Dockyard or The Closed Port | Britain's money, our own yard, or being left alone | |
| A Better Place in Canada or The Repeal Resolution | Terms and standing | Threat, and the road out |
| The Treaties Bind Us or The Matter Is Closed | Slower, and right | 50 political power and a harm no focus removes |

## 3. Its own rule: the threat to leave

The dossier's pattern is grievance, threat, better terms (section 5). The threat is a number from 0 to 100, shown in its decision category.

- It starts at 45 and falls by 1 a month. Focuses, a repeal meeting, and neighbours who come to the table raise it by 10.
- Four demands (relief by need, freight rates, the coal subvention, money for the harbour) each need 40. Using one costs 25 and lowers the **ceiling** by
  15 for good. After four uses the ceiling is 40, so the threat is worn out exactly when everything has been asked for.
- Ottawa, or its player, pays or refuses. The AI pays more often when the threat is above 60 or its gold is above $40 million.
- A refusal has to be answered: climb down, or let the people vote. That vote is the shared *A Vote on Leaving*.

**When it leaves, Cape Breton does not want to.** The court house meeting of May 1886 is held again [NVS 12][NVS 37]. The player guarantees the coal,
or loses a fifth of its output until *Settle With Sydney*.

## 4. For the later session: Cape Breton and Halifax

- **Cape Breton** rises when the flag `dsa_nvs_cape_breton_wants_canada` has been set for some time: Nova Scotia has left and refused the court
  house meeting its terms. It wants to stay in Canada. The flag clears if the province settles or goes back.
- **Halifax** becomes a question when the province has walked out (`dsa_ca_walked_out`) and holds `dsa_nvs_harbor_closed`, set by *The Closed Port*. London and
  Ottawa impose it. The city does not ask for it.

## 5. Where each item comes from

**Politics.** Root *Province House*: the Assembly, section 1; the building's street is from general knowledge.

| Path | Focuses and sources |
| --- | --- |
| Liberal, the AI's usual path | *A Law Professor from Dunvegan* [NVS 2]; *Pensions and Pavement* [NVS 2]; *The Highland Province*, *Gaelic in the Schools* [NVS 39][NVS 41]; *A Trade Union Act*, real in 1937 [NVS 2][NVS 20]; *Clean Voters' Lists*, the scandal of 1933 [NVS 2]; *Need, Not Population* [NVS 2][NVS 16]; *A Speech in Two Accents*, invented |
| Governor in Council | Invented as a programme, under a real office and holder [NVS 57]. *Ask London for a Bookkeeper* follows Newfoundland's commission |
| Committee | Invented throughout. No fascist leader was found, so it has no name, no reward worth having, and a spirit nothing removes |
| Communist | *A Hall in Glace Bay*: 28.1 per cent in 1935 [NVS 20]; *The Pit Committees Govern*, invented; *The Unity Line* and *McLachlan Will Not Move* [NVS 19][NVS 20]; *The Company Store Is Closed* [NVS 17]; *A Ballot at Every Pithead* after the two pit votes of 1932 [NVS 20]; *Fish, Coal and Steel*, invented |

**Coal and steel.** The two unions, their cards, the unity movement and the oaths [NVS 20]; the 1934 law [NVS 20]; Dosco's holdings and Bell Island's ore [NVS 21];
102 days' work in 1932 [NVS 18]; the fight over machines in 1938 [NVS 20]; William Davis [NVS 17][NVS 18]. *Public Mines*, *A Guaranteed Contract* and
*The Shorter Shift* are invented answers.

**Co-operatives.** Study clubs, credit unions and the Glace Bay office [NVS 26][NVS 20]. *No Trawlers* and its opposite rest on a source seen only in summary, so the text
gives no date or law. *The Lobster Factories*, *A Laboratory for Fish* and *Coal and Fish Under One Roof* are invented on the movement's own aims.

**The harbour.** The port between the wars [NVS 27], No. 5 Squadron [NVS 35], the militia of 1936 [NVS 28], schooners and rum [NVS 49]. The leases, the closed port and the
net are invented.

**Confederation.** The Jones Commission [NVS 15], Howe [NVS 10], Fielding and the plan for three provinces [NVS 11][NVS 12], London's refusals [NVS 10][NVS 69]. *The
Boston Road* is invented on real migration [NVS 13].

**Justice.** The treaty of 1752 in court [NVS 44]; the residential school [NVS 45]; the reserves policy [NVS 42][NVS 43]; the law of 1836, seen in summary; Africville [NVS 46];
French speakers [NVS 5] and Comeau [NVS 1]. No nation or community is named, as no Mi'kmaw source has been read.

**Events.** Dated: Moose River [NVS 51], Davis Day [NVS 18], the election of 1937 [NVS 8], the attack at Trenton in October 1937 [NVS 71][NVS 72], McLachlan's
death [NVS 19], Macdonald's call to Ottawa in 1940 [NVS 2]. The rest are invented meetings about real quarrels. **The quarrel with a neighbour** is the winter
trade against Saint John, an inference in the dossier (section 8): the player opens it, New Brunswick's player answers it.

## 6. For a Canadian reader

- The Trenton event and the Africville and school texts.
- Whether the Gaelic pair is fair to the people who spoke it.
- The noon gun on Citadel Hill, the Stellarton rescue men, and Hollis Street, which come from general knowledge.
