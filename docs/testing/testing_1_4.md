# Testing 1.4, the rest of the world

Three runs to January 1945: one with historical AI on, and two with it off, which has never been tried. What to look at is in
[design/world.md](../design/world.md) section 10. `tools/score_run.py` also says when Europe's war began, what Germany answered in 1937, whether
Japan ever declared war on the old `USA`, and which agendas the states drew with the setting off.

| Run | Historical AI | Reached | Result |
| --- | --- | --- | --- |
| 1.4a, in the background | On | January 1945, in 30 minutes | 24 of 26 targets. 25 states left, 15 states in federations, 2 governments fell by force. Germany answered *One more winter* and the hold worked: war came on 21 March 1940 instead of September 1939, through the Low Countries first, and Poland that summer. Missed: six provinces left Confederation (2 to 4), and 26 lines of one error (below). |
| 1.4b, in the background | Off | January 1945, in 25 minutes | **Does not count:** no country took any of its political paths, because their weights came to 0. Fixed after it. Otherwise every target but one, and no Divided States errors: 26 states left, 16 in federations, 6 governments fell by force. Missed: five provinces left Confederation by 1941 (2 to 4). |
| 1.4c, in the background | Off | January 1945, in 29 minutes | Every target but one, no Divided States errors. 47 countries took a path: 29 democratic, 10 non-aligned, 5 fascist, 3 communist (with the setting on it was 42 and 4). Germany waited and still fought Britain and France from June 1939. Missed: 34 states left (15 to 32). |
| 1.4d, in the background | Off | January 1945, in 35 minutes | No Divided States errors, 47 countries took a path, 26 states left. **The same game as 1.4b until 1938:** hands-off runs start from the same random seed. Runs from 1.4e on get their own. Missed: five provinces left by 1941 (2 to 4), the restored United States held 28% of the lower 48 (under 25%), 30 headlines (10 to 24), 13 of them about wars. |
| 1.4e, in the background | Off | January 1945, in 33 minutes | No Divided States errors, 46 countries took a path. Missed: 34 states left (15 to 32), 25 headlines (10 to 24), and five provinces left (2 to 4), but six of nine were set to be wary, against three or four on average. |
| 1.4f, in the background | Off | January 1945, in 29 minutes | Every target, no Divided States errors. 32 states left, 8 in federations, 47 countries took a path. Four provinces were wary and four left. The agendas were the same as in 1.4e. |
| 1.4g, in the background | On | January 1945, in 30 minutes | Every target, no Divided States errors. 26 states left, 15 in federations. Germany waited a winter: war in March 1940. Four provinces were wary and four left. |
| 1.4h, in the background | Off | January 1945, in 31 minutes | The first run with its own dice. No Divided States errors, 25 states left, 13 in federations. Six provinces were wary (about one game in thirteen has six or more) and eight left, so only one signed. Also missed: 24% of disputes settled by agreement (a quarter), 29 headlines, eight of them those provinces, and the restored United States at 25%. |
| 1.4i, in the background | Off | January 1945, in 31 minutes | No Divided States errors. **The Axis conquered much of America.** Britain left democracy in 1937 and joined Germany in 1939; Washington's bloc, with communist France in it, went to war with them that November and lost. The peace of June 1943 ended 16 states at once, after Texas in March. In 1945 there were 19 states left, Britain held 36% of the lower 48, and Washington was fascist. Missed: that 36%, and five provinces left (three wary). |
| 1.4j, in the background | On | January 1945, in 29 minutes | 27 states left, 13 in federations. Germany waited a winter: war in February 1940. One error of ours: Washington State took Oregon into its bloc while Oregon was at war with the bloc. Missed too: 19% of disputes settled by agreement (a quarter), and seven provinces left (three wary). |
| 1.4k, in the background | Off | January 1945, in 29 minutes | No Divided States errors, 33 states left (one over), 8 in federations, 48 countries took a path. Three provinces left and five signed. Ontario let Windsor go at the third asking. Everything else met. |
| 1.4l, in the background | Off | January 1945, in 30 minutes | No Divided States errors, and nobody joined a bloc it was at war with. A quiet game: 5 wars to 1942 (0.9 a year, under two), 33 states left (one over), 5 in federations, the restored United States at 28%. Five provinces were wary; two left and six signed. |
| 1.4m, in the background | Off | January 1945, in 29 minutes | The first run with elections that vary: North Dakota, New York, Arkansas, New Mexico and Minnesota changed hands. No Divided States errors, 26 states left, 10 in federations, 7 governments fell by force. Germany moved sooner: war in Europe in August 1938. All four wary provinces left and five signed. Missed: Oregon was gone by the end of 1938, and the restored United States held 26%. |
| 1.4n, in the background | On | January 1945, in 30 minutes | No Divided States errors, 32 states left, 5 in federations. Two provinces were wary; only Quebec left and seven signed, so one short of the target. The restored United States held 27%. It attacked North Dakota in April 1944, two days after that state joined the Allies, and so was at war with Britain and France. |
| 1.4o, in the background | Off | January 1945, in 29 minutes | No Divided States errors, 24 states left, 11 in federations. Only two governments fell by force. Five provinces left (four wary) and four signed. The restored United States took in 15 states, six of them in 1939, and held 31%, the most so far. |
| 1.4p, in the background | Off | January 1945, in 29 minutes | Every target, no Divided States errors. 29 states left, 16 in federations. Four of the five wary provinces left and four provinces signed. |
| 1.4q, in the background | On | January 1945, in 29 minutes | No Divided States errors, 33 states left (one over), 9 in federations. New Jersey took all of Delaware in November 1937, in a war over the Twelve-Mile Circle, before a small state should fall. Only 10% of disputes settled by agreement (a quarter); that target is met in 9 of the 12 runs from 1.4f. Two of four wary provinces left and four signed. |
| 1.4r, in the background | Off | January 1945, in 29 minutes | No Divided States errors, 32 states left, 8 in federations. Six provinces were wary: five of them left by 1941 and two provinces signed. The restored United States held 27%. Seven states took a fascist or communist path, and eight were fascist in 1945. |
| 1.4s, in the background | Off | January 1945, in 29 minutes | No Divided States errors, 27 states left, 12 in federations, 6 governments fell by force. All four wary provinces left by 1941, and Prince Edward Island as well: one over the target, the only one missed. Four signed. The Soviet Union annexed Alaska. |
| 1.4t, in the background | On | January 1945, in 32 minutes | No Divided States errors, 25 states left, 14 in federations. Two wary provinces left and four signed. Disputes settled by agreement: 15% (a quarter), the only miss. Washington was at war with Britain and France from June 1943: Oregon had gone to war to reclaim Jefferson, and Britain came in 11 days later. |
| 1.4u, in the background, with every DLC below | Off | January 1945, in 35 minutes | Every target, no Divided States errors. 26 states left, 12 in federations; three provinces left and four signed. The restored United States held 27%. War in Europe in July 1939. |
| 1.4v, in the background, with only Arms Against Tyranny, No Step Back and By Blood Alone added | On | January 1945, in 31 minutes | Every target, no Divided States errors. 26 states left, 15 in federations. Two provinces left and seven signed. War in Europe on 1 September 1939. |
| 1.4w, in the background, with every DLC | On | January 1945, in 34 minutes | Every target, no Divided States errors. 26 states left, 14 in federations. Quebec left and seven provinces signed. War in Europe in May 1940. Washington's AI asked nobody for recognition, and Mexico's government had fallen by January 1940: both fixed below. |

**Fixed after 1.4a**
- The error: Mexico's decision to look to San Antonio asked for a state that no longer spoke for the border. Every such decision now asks
  whether somebody speaks first.
- France bought no aircraft in ten years, though it could pay for them. Its AI is now likelier to, twice as much while its squadrons
  are short.

**Seen in 1.4a:** Britain bought trucks and shells six times, patrol aircraft once and three loans. Germany asked for a promise to sell to nobody
three times, and nobody gave one. The restored Union came into the war against Germany in March 1940 with eight member
states. Nobody demanded the Canal. Moscow sent no aid, though North Carolina had a communist government for a while. The Soviet Union was still fighting in 1945.

**Fixed after 1.4b**
- The political paths. Their weight was set to 0 and then raised, and the game keeps the 0. Now it is only raised. The scoring asks whether
  countries take paths at all.
- France, made likelier to buy after 1.4a, bought aircraft almost every year to 1944. It now mostly stops after its third contract, which is
  the last that brings its factories anything.

**Seen in 1.4b:** Germany, on its own timetable, attacked Austria in July 1938 and France and the Soviet Union that September, and was a
democracy at peace by July 1941. Britain only came in that spring. The restored United States let the communists into power in December 1941, when
their movement demanded it.

**Fixed after 1.4g: the dice.** Runs kept drawing the same agendas. Three short games from one start, with only the game's own seed changed, showed why:

| Roll | Differs from game to game |
| --- | --- |
| Plain `random_list`, from a weekly or monthly pulse, or in an event it fires | Always |
| The same with `seed = random`, or `set_variable_to_random` | Never: it goes by the country and the date |
| Anything rolled in an event scheduled from `on_startup` | Never: the event keeps a random state that is the same in every new game, players' games included |

The agendas and the provinces wary of Confederation are now rolled plainly in Canada's first daily pulse. In three more short games 29 to 40 of the 50
states drew differently. The AI's answers to events scheduled at the start do vary: 34 of 36 in 1.4a to 1.4g. A `seed = random` on every roll of ours was tried
in 1.4e to 1.4g and taken out again. A hands-off game also starts from the same seed each time, so 1.4a to 1.4e are not independent of each other;
from 1.4h on every run has its own dice.

**Fixed after 1.4j:** a state at war with a bloc, or with any member of it, can no longer join it.

**Fixed after 1.4l: elections.** Every general election and primary was scheduled from the start, so the winner was drawn with the same dice each
time: Florida, Maine, Missouri, Maine again, South Carolina, Oklahoma and Oregon changed hands in that order in six runs out of twelve. Players of 1.0 to 1.3
have had this too. The day now only sets a flag, and the state's next daily pulse draws the winner.

**Decided after 1.4s:**

- One to five provinces may leave Confederation by 1941; it was two to four. From 1.4f to 1.4s 4, 4, 8, 5, 7, 3, 2, 4, 1, 5, 4, 2, 5 and 5
  left: 4.2 on average. How trust in Ottawa works stays as it is.
- The restored United States may hold a third of the lower 48 by 1945. Every other country keeps the limit of a quarter. It held 25 to 31% in
  1.4d, h, l, m, n, o and r, and 10 to 21% in the others noted.
- A democratic Washington's AI no longer takes a war goal on a state that has joined a democracy's alliance or become its subject
  (`tools/patrons.py`, event 91). In 1.4n that led to war with Britain and France. A player in Washington can still choose it.
- One overseas peace may still take many states at once, as in 1.4i.
- A state or breakaway at war with another may still join an overseas alliance. In 1.4t Jefferson seems to have joined the Allies ten days
  into Oregon's war to reclaim it, which set Washington against Britain and France. Left as it is.

**Played as Brazil without Trial of Allegiance, to July 1937:** the opening event, coffee for New York, first place in the south, Argentina's
offer of an understanding and the steel mill with Ohio all worked, and their texts and pictures fit. The base game's Monroe Doctrine spirit still
promised help from the United States; now it is the Post-Monroe Doctrine. With that DLC, 6 of Brazil's 171 focuses and at least 6 of Argentina's
150 cannot be taken here, because they need the old United States.

**Played as Brazil with Trial of Allegiance, to 12 January 1936:** Brazil has its own tree and our event still came. The closed focuses say
that the United States is missing. One was called "The Baltimore Accords", after the main city of the old capital's state; now it is the
Washington Accords again. The opening event's photo showed an American visitor; now it shows a conference.

**Read for what each DLC changes, 24 December 2026.** Both versions exist for starting tanks, ships, aircraft and their designs, transport ships, the
company system, colonies, the Statue of Liberty and the naval headquarters. Older fighters and the new airframes share a family, so aircraft firms
help with either. Two faults: 15 focuses and the patrons' military mission gave doctrine help through `add_tech_bonus`, which the base game never
uses for doctrines (all players; `check_script.py` now refuses it), and Kentucky's tanks did not suit No Step Back. The reading missed
one half of the second: see below.

**DLC combinations, 24 December 2026.** Ten expansions and country packs were tested: La Résistance, Battle for the Bosporus, No Step Back, By Blood Alone, Arms
Against Tyranny, Trial of Allegiance, Götterdämmerung, Graveyard of Empires, Peace for Our Time and Thunder at Our Gates. Not owned at first, so not
in the 22 games: No Compromise, No Surrender (at least 17 of the Philippines' focuses need the old United States). To the
Bitter End came later the same day and got three short games: alone, with all the others, and all the others without it. No errors of ours. No Compromise, No Surrender got the same three games, with the same
result; Japan, China and the Philippines have not been played to the war with it.

- 22 short games of five weeks: none, all, each alone and all but each, which is every on and off combination of any three. Each ran about 6,000
  of our focus rewards, spirits and decisions. No crash, and no error of ours that depends on a DLC. The same games without the mod gave the
  base game's own errors to compare with.
- With Arms Against Tyranny every company exists (Sikorsky only with Götterdämmerung, as in the base game), and all 49 home firms asked for
  their event at size 2. The upgrade came with it wherever the work was not shared out.
- Every country starts with the matching technologies in the older and the newer systems.
- The doctrine rewards are in the saved game, with and without the DLCs.
- Two long games, 1.4u and 1.4v in the table, reached January 1945 and met every target.
- **Two gifts were lost without an error.** The game drops equipment that the country has not researched: Kentucky's tanks without No Step Back,
  and Missouri's anti-aircraft guns for everybody. The technology now comes first, and `check_script.py` asks for it. All 22 short games were
  played again afterwards, with the same result.
- **On the final version, all twelve in 26 games:** none, all, each alone and all but each, with Washington's embassies and Cedillo in place. Every
  game ran to the end, and no error of ours depends on a DLC. (Sikorsky is missing with Arms Against Tyranny and without Götterdämmerung, by design.)
- The game only sees the DLCs while Steam is running.

**Seen on screen as Texas with every DLC, 24 December 2026:** Lufkin's tree, its event and its upgrade all work (research 10% to 12%), and so does
the tank designer. Each company has a built-in 5% research on top of our figures; Chrysler shows 12%. Fixed: the locked upgrade showed the name of a
flag, and Kentucky's tanks were hulls without guns with No Step Back. States start without military factories, so production cannot grow a home firm at first.

**Played as France with every DLC, to 7 January 1937:** the opening event came with France's own focus tree. London declined to
give a plain answer, in the stock letter, so France now has its own reply for a yes and a no. New York sold the fighters: *The Air Gap*
went and *American Wings* came. No Divided States errors. The opening event's picture showed palm trees and cavalry, and now shows mechanics
on an airplane. Not tried on screen: the bombers from Baltimore and El Segundo, and the two new replies.

**The destroyers for ABDACOM, in a short game with every DLC:** six went from California (72 to 66) to France (52 to 58). Naval Procurement was
marked as done for Britain, France, the Netherlands and Australia, and nobody received free ships. The focuses were unlocked by script, so
the decision has not been seen in a real war with Japan.

**Played as New York with every DLC, 24 December 2026:** the requests from Cuba, Brazil, Manila, China, Germany, Japan, France and Moscow, New York's own events and New Jersey's militia
name the right countries, with no new errors to October 1937. Fixed: New Jersey asked to join a league New York had not founded, and the only
answer was no; "the" was missing before full names in about 80 texts; Armed Neutrality's either/or line ran through *Look to Another League* in every
state tree, and the same fault stood in four provincial trees; the Create Faction button asked for a national spirit; spirits
showed other countries' emblems; elections and five of the six rights movements shared one crowd picture; the base game's Panay headline spoke of the American
government, and its capitulation headline left out "the". None of these fixes has been seen on screen yet.

**Played as Mexico with every DLC, 24 December 2026, to April 1940:** the opening event, Calles' rising, rifles from Texas, the oil strike, the decree and the
answers of New Jersey, New York and Texas all came. The player could not push the Junta back. General Cedillo's rising showed its event and no
rising: the game refuses a second civil war, and his ten divisions went to Calles, in this game and in all 42 test games with a log. Now he has a
country of his own. In a short game he rose three days after Calles with Tamaulipas, Coahuila and ten divisions; by January 1937 nobody had won a region.

**Washington's recognition campaign, in two short games with every DLC:** each government was asked and each price brought back. Legitimacy, the count
of embassies and the opinions moved as designed, with nothing in the error log.

**Fixed after 1.4w, tried in six games to June 1939, three at a time:**

- **Washington's requests** had a weight of 3 and were always outbid. With 25, seven to eleven governments recognised it in each game.
- **Mexico.** The logs of earlier runs show the Junta still at war in 1941 or later in six of seven, so the civil war was already getting stuck. With both
  regions and 4 divisions Cedillo took nearly the whole country; with 6 and 8 nobody had won by June 1939. He held most of Mexico's few
  factories. With Tamaulipas and San Luis Potosí alone the government won all three wars within about a year (6 divisions, 4 divisions, and 6 with a smaller army
  for Calles). The first of these is in the release.

**To watch:** who wins in Mexico, and when; how fast recognition abroad raises Washington's legitimacy; how many provinces leave (four in 1.3a, six in 1.4a, five in 1.4b).

**With historical AI off, in the background:** a hands-off start ignores the settings file and switches the setting on. The runner plays the first two
weeks, writes `historical=0` into the autosave and goes on from there. Its copy of the mod rolls the first dice on 7 February, not 2 January, and the save gets seeds of its own.
