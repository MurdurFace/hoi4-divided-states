# Testing 1.4, the rest of the world

Three runs to January 1945: one with historical AI on, and two with it off, which has never been tried. What to look at is in
[design/world.md](design/world.md) section 10. `tools/score_run.py` also says when Europe's war began, what Germany answered in 1937, whether
Japan ever declared war on the old `USA`, and which agendas the states drew with the setting off.

| Run | Historical AI | Reached | Result |
| --- | --- | --- | --- |
| 1.4a, in the background | On | January 1945, in 30 minutes | 24 of 26 targets. 25 states left, 15 states in federations, 2 governments fell by force. Germany answered *One more winter* and the hold worked: war came on 21 March 1940 instead of September 1939, through the Low Countries first, and Poland that summer. Missed: six provinces left Confederation (2 to 4), and 26 lines of one error (below). |
| 1.4b, in the background | Off | January 1945, in 25 minutes | **Does not count:** no country took any of its political paths, because their weights came to 0. Fixed after it. Otherwise every target but one, and no Divided States errors: 26 states left, 16 in federations, 6 governments fell by force. Missed: five provinces left Confederation by 1941 (2 to 4). |
| 1.4c, in the background | Off | January 1945, in 29 minutes | Every target but one, no Divided States errors. 47 countries took a path: 29 democratic, 10 non-aligned, 5 fascist, 3 communist (with the setting on it was 42 and 4). Germany waited and still fought Britain and France from June 1939. Missed: 34 states left (15 to 32). |
| 1.4d, in the background | Off | January 1945, in 35 minutes | No Divided States errors, 47 countries took a path, 26 states left. **The same game as 1.4b until 1938:** hands-off runs start from the same random seed. Runs from 1.4e on get their own. Missed: five provinces left by 1941 (2 to 4), the restored United States held 28% of the lower 48 (under 25%), 30 headlines (10 to 24), 13 of them about wars. |
| 1.4e, in the background | Off | January 1945, in 33 minutes | The first run with the new dice: 34 of 50 states drew another agenda than in 1.4b. No Divided States errors, 46 countries took a path. Missed: 34 states left (15 to 32), 25 headlines (10 to 24), and five provinces left (2 to 4), but six of nine were set to be wary, against three or four on average. |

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

**Fixed after 1.4d:** every roll of ours now follows the game's own seed (`tools/dice.py`). A hands-off game always starts from the same seed, so in
1.4a to 1.4e the first day's rolls, such as which provinces are wary of Confederation, came out the same or nearly so. From 1.4f on the runner throws a random
number of dice first. Count how many provinces leave from 1.4f only.

**To watch:** how many provinces leave (four in 1.3a, six in 1.4a, five in 1.4b).

**With historical AI off, in the background:** a hands-off start ignores the settings file and switches the setting on. The runner plays the first two
weeks, writes `historical=0` into the autosave and goes on from there. Its copy of the mod draws the agendas on day 28 (day 45 from 1.4e on), not day 3.
