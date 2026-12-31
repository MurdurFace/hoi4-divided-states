# Testing 1.7, new breakaways

Full runs to January 1945, scored as in [testing_1_6.md](testing_1_6.md). The first of each pair has the historical AI off, the second on.
Every run ended by itself on the last date. The errors of ours in every log are the two known lines about the patrol craft; 1.7p and 1.7q had one more each, below.

| Games | What was new in them | States left | Wars a year, 1937 to 1942 | Dispute wars | Annexations |
| --- | --- | --- | --- | --- | --- |
| 1.7e to 1.7h | The breakaways, the choice a federation makes, the fixes of 1.6.2 | 27, 25, 25, 29 | 2.9, 2.5, 2.4, 2.2 | 7, 13, 8, 9 | 21 to 26 |
| 1.7k, 1.7l | Twelve quarrels; surrenders go to the game's own peace conference | 32, 26 | 2.9, 4.2 | 13, 16 | 21 to 26 |
| 1.7m to 1.7p | Protection and terms, conquered land, leagues a player founds, peace led by the players | 28, 32, 34, 31 | 2.0, 1.3, 0.9, 2.2 | 8, 7, 5, 9 | 17 to 22 |
| 1.7q, 1.7r | AI states less shy of attacking a state in a league; the fixes found in 1.7m and 1.7n | 31, 34 | 2.9, 1.6 | 11, 5 | 16, 19 |
| 1.7s, 1.7t | The build before the last afternoon's additions | 23, 29 | 2.4, 2.7 | 5, 10 | 27, 22 |
| 1.7w, 1.7x | The released 1.7.0 | 26, 25 | 3.3, 2.5 | 10, 12 | 25, 24 |

The targets are 15 to 32 states and two to four wars a year.

Two short games (1.7u, 1.7v) played the release build to January 1938, with what was added on the afternoon of 27 December: On Our Own Feet and the
seized plants, the starting factories of six states, party bans and censorship, the scoreboard and the dial bars. Both ended by themselves, without
a crash and without a new error of ours. The full games
1.7w and 1.7x followed after the release: no crash, no new error of ours, and every target for wars and the map met.

Two more full games, 1.7ac and 1.7ad, played the build of 1.7.2 before Rhode Island's border was moved: 29 and 31 states left, 3.8 and 3.1 wars
a year, no crash and no new error of ours. In 1.7ad seven provinces left Canada by 1941 where five is the most we aim for; in the five games before it, two
to four did. Nothing was changed for it. The new border was tested on 28 December 2026 in a new game to May 1936 and in a save of January 1941 made with the
old border, which ran on to July.

## What the runs showed

- **No region stayed occupied** after a war between states had ended, which was the reason for the change in 1.7k. Michigan (1.7q) and North
  Dakota (1.7r) were wholly occupied in January 1945, both still at war with the occupier in a world war.
- **Fewer wars from 1.7m on.** An AI kept 40% of its appetite for a dispute war on a state in a league (`league_deters` in `data/danger.toml`),
  and most states are in one. Raised to 75% after 1.7n: the average went from 1.6 wars a year in four runs to 2.4 in the four after it. Left there.
- **Terms are asked for and mostly accepted:** 13 deals and 3 refusals in 1.7m to 1.7p, nine for the disputed ground and four for resource rights.
  Nobody submitted. The run with the most deals (1.7p, eight) also had the most wars of the four, so the deals are not what keeps the peace.
- **Leagues answer in two days** and nearly always say yes.
- **Broken truces in 1.7m (40) are nearly all one state.** Kansas left a world war by its war limit in July 1943 and was called into the next one a week later.
- **Fixed after 1.7n:** a truce with a country whose tag a civil war had swapped was kept again every week; a state that founded a second federation
  got the same headline twice.
- **Fixed after 1.7p:** a defense treaty signed a non-aggression pact where there was one already (one error line).
- **Fixed after 1.7q:** a state leaving a federation while an enemy held its capital was given volunteers the game could not place.
- **Washington grew past its target in two of sixteen runs:** 37% of the lower 48 in 1.7s and 34% in 1.7g, where a third is the most we aim for.
  In the other fourteen it held 14% to 28%. In 1.7s most of it came by consent: 14 states were admitted.

## Seen on screen on 27 December 2026

In a hidden game as Nevada: the protection event and the terms, the Conquered Land panel, the Leagues panel, founding a league, its charter
convention up to the first article, naming the nation, the Movements panel. In a peace conference with an AI ally of equal score, the player took
all of Utah for 4 points and the ally asked for nothing; the same with Player-Led Peace Conferences loaded beside it.

As Nevada, Texas, Prince Edward Island and Washington: the panel On Our Own Feet. Nevada commandeered a plant and had its factory and 500 rifles
after 60 days; 34 AI countries had taken one by the middle of March 1936. As a fascist Georgia: a ban on Communism took the Communist Left from 40 to
39.2 in four months, against the slump that feeds it, and a crackdown took Civil Rights from 45 to 30 for 8% stability and locked for 730 days.
As Texas: the scoreboard in Restoring the Union with all three claims made by script, and with only a restored Washington.
The dial bars in both panels, as Texas.
Not seen: press censorship at work, and On Our Own Feet closing once every row is done.

## Still to be seen by a player

1. A peace conference with two or more players among the winners, and one from the losing side.
2. The three roads of a federation, as Massachusetts or Minnesota.
3. A charter convention to its last article, and the nation it makes.
4. Taking in a conquered region as a core, from home rule to the end.
5. The Court and Crack Down buttons in the Movements panel in multiplayer.
6. Whether anyone desyncs at the start. The cause of the desync in the match of 26 December 2026 is not known.

# Testing 1.7.1, the panels in the decisions window

The night of 27 December 2026, all in hidden games. The full games are scored as above.

| Games | What was tested | Result |
| --- | --- | --- |
| 1.7y, 1.7z | Full games to January 1945, before Across the Border had its panel | 28 and 27 states left, 2.2 wars a year in both, Washington 31% and 20%. Every target met |
| 1.7aa, 1.7ab | Full games to January 1945 with every panel | 30 and 31 states left, 2.4 and 3.8 wars a year, Washington 29% and 11%. Every target met |
| mk1 to mk3, st1 to st5 | Every country with a panel presses open buttons at random each month, with stages forced in st1 to st5 | About 32,400 presses, no crash |
| ev | What each button does, run once for every country it is meant for, whether it was open or not | 875 runs, no error a player could cause |
| tips, st5, mk3 | The texts of the panels written out and searched for broken words | About 90,000 texts, nothing broken |

## Stages seen on screen

| Country | Stages |
| --- | --- |
| Georgia, Ontario, Hawaii | Puppeted, freed, fascist, at war, at peace, communist, in a civil war, annexed, released, puppeted as soon as released, freed again |
| Texas with Oklahoma | A dispute from quiet to war, peace, closed again. As the founder of a league: two, three and four members, a third article, a repeal, war, puppeted, a member of another league, annexed, released |
| Georgia | A federation on each of its three roads: terms sent and accepted, a restless member, a constitution, a new Union. By conquest: announced, the regions lost and won back, proclaimed, seats given, war, low compliance |
| Washington | A Treasury that is full, taxed, empty with the Army unpaid, lent to by London, at war, puppeted, annexed, released |
| New York, Mexico, California, Ontario, Texas, Washington State | Quarrels across the border |
| Columbia, Winnipeg, Toronto, Montreal, Halifax, Acadia | As new countries |

## Found and fixed

- A puppet could press a claim and go to war over it, and an overlord could do so to its own puppet.
- When one side of a standoff was annexed or became the other's puppet, the survivor kept the spirit of the standoff for good.
- British Columbia stayed on the map when Columbia was proclaimed.
- Several closed buttons gave no reason. Generation now stops on a lock that hides its own reason.
- An envoy could be sent without the 25 political power it costs, which left a debt. Generation now stops on a button that takes political power without checking for it.
- The Disputes lamp in Affairs of State was dark during a dispute war.
- The quarrels with Mexico and Canada, the charter of a league, Washington's Treasury and the parts of a province were still plain lists.

## Saves

Saves from the released 1.7.0 (January 1941 and February 1945) and from this build (January 1941) load, and their panels read right. A quarrel
settled before the update shows "Closed" without its days.

## One crash not explained

A save of February 1945 made by 1.7.0, loaded in this build, crashed twice while the console command `tag` moved the player through eight countries.
Both times the stack was the same, in the game's own military AI (its general and theatre managers), with four games running at once. The same
steps then ran 16 times in this build and 16 times in 1.7.0 without a crash, eight rounds of each with four games running. Untouched, the save ran
twice, to April and July 1945. No game without `tag` has crashed. The reports are not in the repository.
