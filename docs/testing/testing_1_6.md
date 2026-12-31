# Testing 1.6, the other half of the map

Full runs to January 1945, scored as in [testing_1_5.md](testing_1_5.md). Arizona's tree was also run alone, on its own branch, before
the merge ([design/ARZ_tree.md](../design/ARZ_tree.md)).

| Games | Reached | Result |
| --- | --- | --- |
| Start test of the merge | April 1936 | No errors of ours |
| 1.6a, historical AI off | January 1945, complete | No errors of ours. Every target met. 29 states left. Washington restored the Union in September 1937 and held 21% of the lower 48 at the end, twelve states admitted by consent |
| 1.6b, historical AI on | January 1945, complete | No errors of ours. 29 states left. One target missed by one: nine governments fell by force, against eight at most. Two were in states with new trees: Kansas turned fascist and Maryland non-aligned for half a year |
| 1.6c, historical AI off | January 1945, complete | With the courting effects and seventeen unit lists. Only the two known patrol craft lines in the log. Every target met. 31 states left. Washington restored the Union in late 1937 and held 23% of the lower 48 at the end |
| 1.6d, historical AI on | January 1945, complete | The same two lines. 20 states left, eight federations in the headlines. One target missed by one: six provinces left Canada by the end of 1940, against five at most |
| 1.6e, historical AI off | January 1945, complete | With the AI pushed to end the slump in the five states with new trees. The same two lines. Every target met. 25 states left. Washington turned fascist in March 1944 |
| 1.6f, historical AI on | January 1945, complete | The same. The same two lines. 27 states left, 23 headlines. One target missed: Delaware was lost before the end of 1938 |
| Names, officers and texts merged | January 1942 | Nothing new of ours in the log. All 102 new officers and all 112 name lists are in the save |
| The final build, with the new trees' texts rewritten | January 1937 | Only the two patrol craft lines are ours |
| 26 combinations of the expansions, every event forced | February 1936 | All 26 reached the date. No kind of error that 1.5 did not have |

## The five new trees

| State | 1.6a | 1.6b |
| --- | --- | --- |
| Arizona | Alive, 51 focuses, 37 military factories | Alive, 52 focuses, 44 military factories |
| Kansas | Alive, 52 focuses | Alive, 52 focuses, fascist from March 1940 |
| Florida | Until July 1943, 41 focuses | Until January 1940, into a federation |
| Connecticut | Until February 1940, into a federation | Until January 1940, into a federation |
| Maryland | Joined the Union in October 1939 | Joined the Union in September 1939 |

None ran dry or grew too strong. On paper (`tools/audit_trees.py`) the new trees bring 8 to 11 factories by 1945 where the older ones
bring 4 to 8, Connecticut most with 11.3 against a budget of 8 to 10. In the AI's hands it does not matter, as Connecticut is gone by
1940. It does for a player, so it is left until somebody has played it.

To watch: Maryland was still there in 1941 or later in the last seven runs of 1.5, and rejoined Washington in 1939 in both of these. In 1.6c and 1.6d it
stayed until May 1942.

## The Far Right is stronger than in 1.5

In 1.6b, 1.6c and 1.6d Washington handed power to the Far Right (December 1943, May 1943, January 1945). It was fascist at some point
in two of the 26 games of 1.5. When a movement above its threshold demands power, the AI concedes three times in ten, whatever the
party's popularity; Washington's fascists stood at about 20% in 1.6c.

| January 1944 | Last sixteen games of 1.5 | 1.6a to 1.6d |
| --- | --- | --- |
| The Far Right in Washington | 17 to 44 | 40 to 53 |
| Average of the other states | 24 to 36 | 38 to 41 |

It was so before the courting change (1.6a, 1.6b), so courting is not the cause. By 1938 to 1940 the rise is largest in Ohio and the
Carolinas, and a movement above 40 spreads to its neighbours.

**The cause found: the slump did not end in the five states with new trees.** Their own focuses crowded out the shared ones that end
it, and the Far Right grows in a state for as long as the slump lasts. By January 1943 it was over in 83% of cases in 1.5 and 20% in
1.6a to 1.6d; states with a regional branch (85%) and with older trees (38%) had not changed. The AI of Arizona, Connecticut, Florida,
Kansas and Maryland now gives the five focuses that lead out of it three times the weight. Luck had a part as well: the AI conceded 25
of 48 demands at odds of 30%, and an early event in Michigan went the Far Right's way in all four games.

| Average strength of the Far Right, all states | January 1941 | January 1944 |
| --- | --- | --- |
| Thirty games of 1.5 | 25.5 | 27.6 |
| 1.6a to 1.6d | 28.0 | 34.3 |
| 1.6e | 27.1 | 29.8 |
| 1.6f | 22.7 | 24.6 |

The slump was over in nine of the ten cases by the end of 1940 and in all ten by the end of 1941, sooner than in 1.5 (54% by the end
of 1940). The average is back in the range of 1.5; two games cannot say more. Washington still turned fascist in one of them.

## Courting and unit names

A short game to December 1936 took all seventeen courting decisions at once: the sixteen spirits came and were gone within 90 to 100
days, and the boycott changed the three opinions. Guard regiments and new divisions take their names from the lists. Two faults showed:
a militia refitted as a Guard regiment kept its number and took a name from the other list (or shared a number with a real regiment),
and New York's later divisions had no list, being built from the regular Army's template. Both are changed in the generator. A game to February
1941 confirmed it: militia keep their names, and New York's thirteen new divisions there use the list. A few numbers still come twice
(two 8th Connecticut Infantry). When a state joins another, its units take names from the new state's list under their old numbers.

## With other mods

Tested on 26 December 2026 with short games, the mods loaded side by side as the launcher does it. "Declared" means that our
`descriptor.mod` names Map Immersion Overhaul under `dependencies`.

| Mods, in the order listed | Not declared | Declared |
| --- | --- | --- |
| Ours, then Map Immersion Overhaul | Crash before the first day | Played to 1937 |
| Map Immersion Overhaul, then ours | Played to 1937 | Played to 1937 |
| FPS Map, Modifier Icons, Extended Projects, Large Combat View, Map Immersion, then ours | Crash on the first day, twice | Played to 1937 |
| The same with Majors Tank Blueprints, and Map Immersion last | Not tried | Played to October 1937 |
| The first four, then ours | Played to 1937 | Played to 1937 |
| Ours alone | (every other test) | Played to 1937 |

So it is declared. Map Immersion's `map/buildings.txt` has none of our 168 added states, and is the only file it shares with us. The
other five share none. With ours loaded after it, its connected lines of bunkers go back to the base game's places. We do not know why the third order
crashed when ours was last. These games ran hidden. A
game started from the launcher the same day, with ours listed before Map Immersion Overhaul and FPS Map, loaded without a crash, and the map
looked right zoomed in and out. Not tested: what the launcher shows a player who does not have Map Immersion.
Kaiserreich and KaiserreduX replace whole folders and would remove about 1,260 of our files; they are not supported.
