# Testing 1.6, the other half of the map

Full runs to January 1945, scored as in [testing_1_5.md](testing_1_5.md). Arizona's tree was also run alone, on its own branch, before
the merge ([design/ARZ_tree.md](design/ARZ_tree.md)).

| Games | Reached | Result |
| --- | --- | --- |
| Start test of the merge | April 1936 | No errors of ours |
| 1.6a, historical AI off | January 1945, complete | No errors of ours. Every target met. 29 states left. Washington restored the Union in September 1937 and held 21% of the lower 48 at the end, twelve states admitted by consent |
| 1.6b, historical AI on | January 1945, complete | No errors of ours. 29 states left. One target missed by one: nine governments fell by force, against eight at most. Two were in states with new trees: Kansas turned fascist and Maryland non-aligned for half a year |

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

To watch: Maryland was still there in 1941 or later in the last seven runs of 1.5, and rejoined Washington in 1939 in both of these.
