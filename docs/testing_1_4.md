# Testing 1.4, the rest of the world

Three runs to January 1945: one with historical AI on, and two with it off, which has never been tried. What to look at is in
[design/world.md](design/world.md) section 10. `tools/score_run.py` also says when Europe's war began, what Germany answered in 1937, whether
Japan ever declared war on the old `USA`, and which agendas the states drew with the setting off.

| Run | Historical AI | Reached | Result |
| --- | --- | --- | --- |
| 1.4a, in the background | On | January 1945, in 30 minutes | 24 of 26 targets. 25 states left, 15 states in federations, 2 governments fell by force. Germany answered *One more winter* and the hold worked: war came on 21 March 1940 instead of September 1939, through the Low Countries first, and Poland that summer. Missed: six provinces left Confederation (2 to 4), and 26 lines of one error (below). |

**Fixed after 1.4a**
- The error: Mexico's decision to look to San Antonio asked for a state that no longer spoke for the border. Every such decision now asks
  whether somebody speaks first.
- France bought no aircraft in ten years, though it could pay for them. Its AI is now likelier to, twice as much while its squadrons
  are short.

**Seen in 1.4a:** Britain bought trucks and shells six times, patrol aircraft once and three loans. Germany asked for a promise to sell to nobody
three times, and nobody gave one. The restored Union came into the war against Germany in March 1940 with eight member
states. Nobody demanded the Canal. Moscow sent no aid, though North Carolina had a communist government for a while. The Soviet Union was still fighting in 1945.

**To watch:** how many provinces leave (four in 1.3a, six here).
