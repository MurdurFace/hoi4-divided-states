# Foreign armies in North America (1.8)

Status: **both stories are built for 1.8: the landing (section 11) and the guest (section 12). Discussed and tested on 28 December 2026 (section 9).** Everything here is **invented**. It adds the outside world to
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
- A distant country sends a fixed force through the event, set up behind the front. Its own army stays at home.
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

## 11. The landing, as built

`data/front.toml` holds the numbers and `tools/front.py` writes the script. It starts with the game, not with the long game.

| Part | How it works |
| --- | --- |
| The alarm | An overseas country takes a region of the mainland from an American owner it is at war with. Five days later the owner is asked whether to call for help |
| What is overseas | Any country that is neither American nor seated in North or South America. The islands (Hawaii, Puerto Rico, Guam, Samoa, Panama, Attu) and Newfoundland are not the mainland |
| The rings | Neighbors and allies at once; their neighbors after 8 weeks; all of North America after 17, or once the invader takes ground from a second country |
| The answers | Join, send 1,000 rifles, keep the truce and guard the coast, or stay out. An American ally of the invader chooses between leaving the alliance to join, leaving it to fight neither, and staying |
| Who agrees | Both sides, always. A truce holds only between countries that joined or chose to guard their coast. The invaded country agrees by calling for help. If it did not call, it is asked once more when the first neighbor acts, and until it agrees its other wars go on. The peace follows the game's own rule: a member of a league signs for itself, and the leader of a league signs for all of it |
| A second question | Whoever did not join is asked again when the fighting reaches its border or it is at war with the invader anyway: after 30 days, then every 120 |
| The truce | A year, renewed every half year while the front lasts. Members' wars with one another end in a white peace, and passage is opened |
| A distant member | An AI country moves two, four or six of its own divisions behind the front, by the size of its army. A player sends their own: the land is open to them |
| The command | The member with the most divisions. After six weeks a member 1.3 times as strong as the leader may ask for it. Refused, it can stay or go home |
| The end | Two weeks with no ground held. Each member carries on the war or makes its own peace. If the invader was given ground by treaty the front ends without a victory, and after two years it falls apart |
| Afterwards | Ground a member holds goes back to its owner. The leader gets 100 political power and the flag `dsa_front_led`, for the contest over the Union. If it leads a league, members without one are asked to join |

One front at a time. Ground lost to another power during a front, or in the 120 days after it, raises its own alarm later.

**Not built from the sections above:** the lasting cause over ground given by treaty (the
front ends with an event).

**A rule that had to give way.** In the first staged game that ran to the end, the war was over in July although Germany still held the coast. The rule that
ends a war between states after 180 quiet days had found one between Virginia and Ohio, which was in the Axis, and took both alliances out. It
now leaves a war with the invader alone.

**What the staged games showed** (save of January 1941, Germany lands 12 divisions in North Carolina, AI only):

- The first two versions looked right in the log and were not: most members had joined the front but were not at war. `add_to_war` takes a tag or a relative
  scope such as `PREV`, and does nothing, without an error, when it is given an event target.
- With that repaired, twelve countries had joined by May. Germany broke out all the same and held 19 regions in November, Washington, D.C. among them, and
  11 in February 1942. Pennsylvania, New York and Washington had declined in February 1941 and were not asked again.
- Played again from June with the second question: New York, Pennsylvania, Maryland, Washington, Tennessee, West Virginia, Missouri and Franklin joined on one day, New York took the
  command two weeks later, and California came at the end of the month. Germany held between 7 and 11 regions from then to May 1942, and did not get past northern Virginia and Maryland.

**What two whole games showed** (1.8a and 1.8b, February 1936 to February 1945, AI only, no crash):

- 1.8a, historical AI off: no alarm. No general war began in Europe, and no overseas army held American ground.
- 1.8b, historical AI on: two alarms, both over Germany. In March 1941 the ground was free again before the call went out, so nobody was asked. On
  11 November 1944 it was Canada's. Canada called its neighbors on the 16th, Wisconsin joined and took the command, Ontario sent arms, and Mexico,
  an ally of Germany, changed sides. The front had won by 12 December.
- The rest was as in 1.7: 29 and 30 states left, 1.8 and 3.1 wars a year, 23 and 22 headlines. In 1.8b Ohio held 29% of the lower 48 in 1940 and
  Michigan 31% in 1945, above the quarter aimed at, and eleven governments fell by force where eight is the most aimed at. The front did not take part in either.
- A country that was just being annexed has no capital, and the test for an overseas country wrote an error for it. It now looks for a capital in
  North America among the regions a country owns.

In run 1.8c the alarm sounded over Nicaragua, which held ground of Cedillo's Mexico in June 1944. The map counts Central America and the Caribbean as South America, so the
test for an overseas country had taken them for one from the start. It now leaves out both American continents.

Not seen yet: a front with a player in it.

## 12. The guest, as built

The numbers are in `data/front.toml` under `[guests]`, and `tools/guests.py` writes the script.

| Part | How it works |
| --- | --- |
| Asking | *Ask Our Allies for Divisions* under Foreign Patrons: 50 political power, once a year, for a state in an alliance with an overseas country that has more than 30 divisions. The alliance's leader is asked first. An AI state asks when it is at war with a neighbor or under pressure from one |
| Sending | An AI country sends 3, 6 or 10 divisions out of its own army, which land after 30 days. A player who is asked moves their own |
| The news | Two divisions of an overseas ally in one region make a country a host, whether it asked for them or not. Its neighbors hear of it once a year and can demand that they leave, protest or let it be |
| The demand | One neighbor speaks for all. The host sends them home, which its ally resents, or refuses. After a refusal an AI is half as likely again to join a front against the guests |
| The alarm | Guests stand in a region that the host or their own country has taken from an American neighbor. The invader is the country they came from. Ground the host took counts as the invader's until it is free |
| In peace | An AI keeps a twentieth of its army with a host that is not at war with another American country (`camp_share`). Without that they left within days |
| Guests on both sides | An invaded country that has foreign guests of its own raises no alarm over a neighbor's. That is a war between two alliances. A landing from the sea still raises it |
| Who is the host | Only a country beside that ground. A state elsewhere in the same alliance gets the ordinary choice of section 11 |
| The host's choice | Send them home and make peace, or stand by them. It cannot stay neutral |
| *Send the Foreign Troops Home* | A decision for as long as there are guests. In peace the troops leave and none come for a year. Against a front that fights its own alliance the host also leaves that alliance, and all its wars end in a white peace. An AI does it once it has lost 15% |
| Siding with the host | A country in no alliance that is asked to join the front can join the host's alliance. An AI does so only if it has the host's kind of government |

**Leaving lasts a year.** A country that left the invader's alliance over a front, as host or as ally, cannot go back to it or be asked back for 365 days.

**What the staged games showed** (save of January 1941, North Carolina put into the Axis, AI only):

- With ten German divisions and an army of 26, North Carolina took months to cross a border. In the third game its guests entered South Carolina in October. South
  Carolina called, North Carolina sent them home the next day, the front formed against the Germans left behind and had won by 24 November.
- Without a stronger army North Carolina was overrun by Georgia before its guests arrived.
- North Carolina left the Axis and joined it again a day later, by ordinary diplomacy. Hence the year.
- Out of the Axis, it was still at war with Canada, Britain's allies and South Carolina, because it had made peace with the front only. Now all of its wars end.
- It was named as the host when Germany took ground in Indiana. Hence the rule that a host lies beside the ground.
- Made to refuse and then to lose two regions, it sent the guests home the next day and had no war with an American country left except with Ohio and Michigan, which
  had stayed in the Axis when North Carolina joined the front itself three weeks later. It is now asked no sooner than 120 days after.
- Germany sends divisions to Cedillo's Mexico by itself. Texas heard of it and demanded that they leave, and Cedillo refused.

**Guests on both sides** (1 January 2027, same save). In game wm10 Washington's Swedish guests crossed into Mexico, which had Italian guests of its own, and California and
New York City went to war for Mexico. Staged again with German guests in North Carolina and the same mark on South Carolina: no alarm in the 19 days the Germans held its
ground. With the mark taken away the alarm came the next day, and the neighbors joined.

**The full game** (1.8d, historical AI, AI only, 1936 to 1945): no crash, 28 states left, 2.4 wars a year.

- Five alarms: Italy in Tennessee (August 1940, North Carolina's guests), Germany in Texas (January 1942, Mexico's guests), Britain in Jefferson (February 1944),
  South Africa on Washington's ground (July 1944, Virginia's guests) and the Belgian Congo in Quebec (January 1945, Ontario's guests). Four were won and the fifth had
  only begun. North Carolina asked Germany for divisions, and Nevada and Virginia asked Britain. Demands to leave were agreed to once and otherwise refused.
- **Texas was lost.** Mexico stood by its guests and annexed Texas on 21 April 1942, before the second ring had fought its way there. Another 20 or so countries joined after
  that. The front counted as won in March 1943, and Mexico still had Texas in 1945: ground that an American host annexes is neither taken nor given away in the front's
  eyes, and a host that was not overrun is spared at the peace. Section 13 is the answer to it.
- **Passage was open one way only.** `X = { diplomatic_relation = { country = Y relation = military_access } }` lets X into Y, and the check read it the other way round, so
  the second half of each pair was never set. Now both are. In a staged front all 42 pairs of its members were open for six weeks. Two members then became Member States of the
  Union, which ends a country's own treaties, and lost their passage through three others.
- **Washington lost six divisions** that were set up in a region held only in part. The place now has to be held in full.
- 33 headlines against a target of 24, ten of them about a state entering the World War. One game, left as it is.

## 13. The return of annexed countries, as built

- Every week the front notes whose land each region of its members and of the country invaded is. If one of them is gone and an ally of the invader owns its land, those regions
  are marked. A marked region counts as taken for as long as that ally holds it and is at war with a member, so the front goes on.
- When the front has won, the host, the invader's other allies and every AI country hand the marked regions back, and a country without land exists again. It keeps its government,
  its leader, its technology and its focus tree, and gets three divisions, 3,000 rifles, and a year's truce with the members and with the host.
- A player who holds marked regions chooses. Keeping them costs the good opinion of the countries that fought beside them.
- A country does not come back if the front falls apart after two years, if it was annexed while there was no front, or where an overseas power owns its land by treaty.

**What the games showed** (28 December 2026):

- North Carolina annexed South Carolina in two staged games. When it backed out three days later, South Carolina was back on the day of the victory, 12 days after it had
  gone. When it fought on, the front went on with it and South Carolina came back in May. It had three divisions at first and still three at the end of June.
- The choice and the headline were looked at on screen, playing Georgia.
- The full game 1.8e (historical AI) met every balance target (31 states left, 3.1 wars a year, 20 headlines) with nothing new in the error log. It had no alarm, so it says nothing about a front.
- In a staged war Mexico, already with Texas and 50 divisions, attacked Louisiana beside German guests. 43 countries joined, and 16 months later the front had not won. Their armies
  did arrive: 13 divisions of Washington's stood in West Texas, others in Baja California and Louisiana. Arizona was annexed on the way without any staging and was marked. The game
  ended before that front did. Open passage does not make a front too strong.
