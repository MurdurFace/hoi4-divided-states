# Foreign armies in North America (1.8)

Status: **a design, discussed on 28 December 2026. Nothing is built. Its three risks were tested the same day (section 9).** Everything here is **invented**. It adds the outside world to
the long game, whose first design (`docs/design/long_game.md` on the branch `dev/long-game`) is almost wholly about who inherits the Union.
Names of decisions and events are working titles.

## 1. The problem

Ten full games of 1.7 to February 1945 (1.7s, 1.7t and 1.7w to 1.7ad):

| What they show | Where |
| --- | --- |
| Several North American states were at war with at least one great power by the end of every game, usually from between 1938 and 1941 | All ten |
| States stood on opposite sides: Alabama in the Axis and Florida in the Allies; Wyoming, Washington State and Nebraska in the Axis | 1.7ad, 1.7ab |
| A fascist Britain, allied with Germany, beat Washington's alliance and was given its land at the peace of December 1943. The two held 33 of 186 regions of the lower 48 and the mainland, and no other state answered | 1.7ac |
| Britain occupied eight regions around Montana and North Dakota | 1.7x |
| The other games of the last eight had no region of the mainland owned or occupied by an overseas power in January 1941 or at the end. Shorter landings in between would not show | 1.7w, 1.7y to 1.7ab, 1.7ad |

So foreign armies do come, and nothing in the mod notices. The states should be able to set their quarrels aside and push them out, and a state
that brought them in should have to live with it.

## 2. Two stories

**The landing.** An overseas power takes American ground for itself. Nearly everyone has a reason to unite against it.

**The guest.** An American state is allied with an overseas power, whose divisions come to help in a war against another American state. That
splits the continent. States join the Axis and the Allies in most games.

One rule covers both: **what counts is whose ground they are on, not who asked them in.**

| Case | Alarm? |
| --- | --- |
| Foreign divisions stand in the country that invited them | No. The neighbors get news of it (section 3) |
| They hold a region of an American country that did not invite them, by landing, by marching in or by treaty | Yes |
| They defend an American country that is attacked, on its own ground | No |
| They cross from there into the attacker's country | Yes, and it does not matter whose side they are on. Britain and Germany are treated alike |

- **American** means every country of the mod on the mainland, Canada, its provinces and Mexico. An army of one of them is never an overseas power here.
- A country that owns land in North America from the start (the Caribbean colonies, Greenland, Newfoundland under Britain) sets off nothing by
  holding it.
- An overseas power that holds ground through a subject of its own counts as holding it.

## 3. The guest, step by step

North Carolina is fascist, has courted Germany, joins the Axis and declares war on Tennessee.

1. **Foreign Troops in North Carolina.** The first German divisions arrive. The countries around it hear of it. One of them can demand that they
   be sent home. North Carolina agrees, and loses some of Germany's goodwill, or refuses, and its neighbors are readier to join a front later.
2. **North Carolina attacks Tennessee alone.** A war between two states, under the rules there are now ([dynamics.md](dynamics.md), [truces.md](truces.md)).
3. **Germans cross into Tennessee.** The alarm. The front's enemies are Germany and its **host**, North Carolina.

**The host cannot be neutral** while its guests fight other Americans. A state that is merely in the same alliance can be, as long as it neither
fights the front nor lets the troops through.

**Who started it matters.** If Tennessee attacked first and was thrown back, its neighbors are much less willing to help.

**Not everyone rallies to Tennessee.** A state of the invader's ideology, or in its alliance, may side with the host or stay out. An American
front against an American Axis is a wanted outcome.

**The way out: Send Them Home.** A host at war with a front can break with its ally at any time before it surrenders. It leaves the alliance, the
troops lose their passage, and the front makes peace. It keeps the land it had before the war and gives back what it took. A host that holds on
sits at the peace table as one of the losers. The AI looks for this way out once the war has turned against it.

## 4. The call goes outward

The strongest alliance on the continent may be in California when the landing is in North Carolina, so the call goes by distance first and strength second.

| Ring | When | Who is asked | In the example |
| --- | --- | --- | --- |
| 1 | Within days | The invaded country's own league, and the countries that border it | Virginia, Tennessee, South Carolina, Georgia, Washington |
| 2 | After about 60 days, if the invader still holds ground | The countries around those | Pennsylvania, New York, Ohio, Louisiana |
| 3 | After about 120 days, or once a second country has lost ground | All of North America | California |

The invaded country raises the alarm itself. If it is already gone, its strongest neighbor does.
A small landing beaten in a month stays a local war. Only an invasion that lasts brings in the continent.

**The answer.** Each country asked chooses for itself, a player always:

- **Join the front.** War with the invader, its alliance and any host, the truce of section 5, and passage for the other members.
- **Send arms and money.** Rifles, fuel or political goodwill, no war. The likely answer of an AI far away.
- **Guard our own coast.** The truce, but no divisions. Sensible in the West when Japan is on the invader's side.
- **Stay out.** No cost, and no part in what is settled afterwards.

What moves an AI: how near the ground is, its opinion of the invaded country, its ideology and the invader's, who started the war, whether it is
fighting a war already, and whether the host was asked to send the troops home and refused.

## 5. The common front

- **Not an alliance.** A country can be in only one, so merging leagues would break them up and pull every member into the others' wars. The leagues
  stay as they are and fight side by side. A member in no league can be invited into the leader's.
- **A truce among members.** Wars between them stop at once, and hold until the invader is gone and about 180 days more. Occupied ground goes back.
- **Passage** through each other's land, or an army cannot reach the coast.
- **The leader** is the strongest of those who joined, not the strongest on the continent. A weak neighbor leads if nobody stronger will.
- **The lead can change hands.** A member with the largest army on the front can ask for the command. The leader can hand it over, or refuse, and
  risk that the other goes home. This is California's reason to cross the continent, and the eastern states' reason to be uneasy when it does.
- **It ends** when no overseas power holds ground it took, when every host has made peace, or when the front has no member left at war.

## 6. Afterwards

- Freed ground goes back to its owner. If that country is gone it is set up again where its core regions are free. If that cannot be done, whoever freed the ground keeps it.
- The leader at the end has a strong claim in the contest over the Union in 1.8, where it holds a claim at all. The other members remember who came and who stayed out.
- The members can be offered a lasting league. This is the one place where leagues may merge, by choice and once the war is won.
- A defeated host is dealt with by the game's own peace conference, like any other loser.
- Ground given to an overseas power by a treaty (1.7ac) does not start a war by itself. It gives every American country a cause against the holder that does
  not lapse, and the call can go out again from there, at the third ring.

## 7. What the game offers

Checked in the files of version 1.20 on 28 December 2026:

| Need | Means |
| --- | --- |
| Notice a landing | `on_naval_invasion` (ROOT the invading country, the scope the region) and `on_paradrop` |
| Notice ground taken over land | `on_state_control_changed` (ROOT the new controller, FROM the old one, FROM.FROM the region) |
| Notice guests | `divisions_in_state`, asked weekly of the great powers at war beside an American country. Its cost with 200 regions has to be measured |
| Join against one enemy only | `add_to_war` with `single_target_only = yes` |
| Stop the members' own wars | `white_peace`, `set_truce` and the mod's truces (`tools/truces.py`) |
| Passage | `give_military_access` |
| Point an AI's army at a front | the AI strategies `front_unit_request`, `area_priority` and `put_unit_buffers` |

The base game's precedent is China: *The United Front* of its communists asks the other Chinese countries in by event. It makes one
alliance of them, which section 5 avoids.

## 8. What could go wrong

1. **The war spreads to everyone.** Even with a single named enemy, the invader's allies may be called in, and a landing in Maine puts forty
   countries in the world war. Tested: it brings in the invader's alliance and no more (section 9).
2. **A distant AI never arrives.** At the end of the last six games between 0 and 27% of the American divisions were on another continent, in three of them about 1%. Tested: a
   Californian army does not cross to Carolina either (section 9).
3. **The truce fights the dispute wars.** A front called every year would end them all. The rings are the brake; count the fronts in a run.
4. **A front that never ends** because an overseas power holds one island or has lost the means to be beaten. It needs a limit, as the dispute wars have.
5. **It is used as a weapon.** A player should not gain by inviting guests, crossing a border and sending them home. The host gives back what it took, and that is enough
   only if the guests' ground is counted as the host's.

## 9. What the tests showed

Five short hidden games on 28 December 2026, all from one save of January 1941 (game 1.7z, historical AI on), so each result was seen once or
twice, not proved. In three of them Germany takes North Carolina's coast with 12 divisions, and Virginia, Tennessee, Georgia, South
Carolina, Washington and California are added to the war against Germany alone, with passage through one another's land.

| Question | Result |
| --- | --- |
| Does it pull in the world? | It pulls in the invader's alliance, whatever `single_target_only` says: five enemies after a week, 13 after a month, 17 at the most. Among them were Ohio, Michigan and Oklahoma, which were in the Axis. The Soviet Union and Japan stayed out, and so did Illinois, Utah, Minnesota and Washington State. Partners in the members' leagues, such as Florida and Alabama, came in |
| The same with Germany in no alliance | Three enemies: Germany and two of its subjects |
| Does a minor member's landing bring in the alliance? | Yes, in one game with Romania as the invader. Within a day or two North Carolina was at war with Romania, Germany, Italy, Hungary and four others, with Ohio and Oklahoma within a week and Michigan and Venezuela within a month: 14 in all. California, added against Romania alone, had 14 enemies six weeks later. Bulgaria, a member too, stayed out |
| Does the landing last? | Yes. With reinforcements Germany had 28 to 40 divisions in the Southeast after three to four months, and had reached Virginia |
| Does Washington's army come? | Yes, without any push, but slowly: 13 and 17 of 31 divisions were in the Southeast by May in the two games that ran that long, against 2 in April in the third |
| Does California's army come? | **No.** None of its 18 divisions reached the Southeast in any of the three. With the Axis in the war, 12 marched into Mexico against a nearer enemy. With Germany as the only enemy they stayed at home, with `front_unit_request` at 400 and an open path through countries that let them pass |
| Does Germany send guests by itself? | Yes, but few. With North Carolina in the Axis and at war with Tennessee, three German divisions and an Italian one were there by April and gone by August. They did not cross the border |
| What does hosting cost the host? | North Carolina was at war with 38 countries, since the Allies came in too |
| Can the mod see it? | Yes. `on_state_control_changed` caught the ground taken and `divisions_in_state` the divisions in the host's regions |

**What follows for the design**

- A front fights the invader's whole alliance, whoever in it lands first. The call must say so, and an AI should weigh the strength of the alliance, not of the invader alone.
- American members of that alliance become enemies of the front at once. Each needs the choice of section 3 on the day it is formed: leave the
  alliance, or fight.
- A distant country sends a fixed force through the event, paid for in its own manpower and rifles, and set up behind the front. Its own army stays at home.
- The guest is the rarer and smaller story while Germany is busy at sea. If it is to matter, the host needs a decision that asks for
  divisions.

## 10. Open

| | Question | Recommended |
| --- | --- | --- |
| A | Before 1945 as well, or only in the long game? | From the start of the game: the wars begin between 1938 and 1941 |
| B | Do Canada, its provinces and Mexico take part like the states? | Yes |
| C | Is Newfoundland under Britain American ground? | Only once it is independent or part of Canada |
| D | Hawaii, Alaska's islands, Puerto Rico | A landing there warns the mainland but calls only their own league. The mainland is the third ring |

Rules that bind all of it: a player's answer is always the player's, no event takes land from one, and hosting a foreign army never makes persecution pay
([../lore.md](../lore.md)).

**Not part of this:** American armies sent to Europe or Asia by choice, and great powers that back rival claimants after the war. Both were discussed
the same day as other pieces of 1.8.
