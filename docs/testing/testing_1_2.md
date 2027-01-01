# Testing 1.2, Canada

Two runs before release: a short one as a province, then an observer run. Close the game and switch it to the 1.2 build first
(`python3 tools/install_dev.py` from the `dev/1.2` checkout).

## Run 1: play Ontario, about 20 minutes

Start a new game on 1 January 1936 as Ontario. A crash while loading, or on the first day, matters most.

1. **The tree.** Open it. It should be Ontario's own, with no overlapping titles. Take a first focus.
2. **Spirits.** *Confederation Suspended*, *Six Years of Hard Times* and Ontario's own. No Monroe Doctrine.
3. **Decisions.** *The Suspended Confederation* should show a standing of 50 and Ottawa's gold near $180 million. Ask for a loan: an answer should come within a week.
4. **Leave.** Late in 1936, take *A Vote on Leaving* (type `pp 500` in the console if needed). Forty days later the vote comes in. After
   leaving, Ontario should no longer be a province of Canada, should be out of the Allies, and should be at war with nobody.
5. **Go back** with *Go Back to Confederation*, and see that Ontario is a province again and in the Allies.
6. Click on the other nine provinces and look at their trees, flags and leaders. Tag into any that looks wrong with `tag QUE` and so on.

## Run 2: observer, to January 1945, about 30 minutes

New game, not Ironman, monthly autosaves, then `observe` in the console, speed 5. It is recorded and scored as before; the scorer also judges the leaving, the new terms and the trees of the provinces.

| Look at | Target |
| --- | --- |
| Errors in the log | None |
| AI provinces that leave Confederation by 1940 | 2 to 4 of 9 |
| Provinces that sign new terms by 1940 | At least 2 |
| Ottawa's gold | Falls, and is not empty before 1938 |
| Every province finishes focuses and builds factories | No province stuck on one focus |
| Provinces still in Confederation | At war beside Canada within a month of Britain's war, and still finishing focuses |
| Provinces that left | Out of Canada's wars |
| The war in Europe | Starts between 1938 and 1941 |
| The American states | The 1.1 targets, unchanged ([testing_1_0.md](testing_1_0.md)) |
| Speed | About as long to January 1945 as the 1.1 runs |

## Before release

- A Canadian reader for each province's text, and a French speaker for Quebec's.
- The release checks (`python3 tools/release.py`), then the upload as usual.

## Results for 1.2.1

| Run | Reached | Result |
| --- | --- | --- |
| 1.2.1a, observer | January 1945 | 20 of 21 targets. No new Canadian country appeared, so the AI was made likelier to let one go. |
| Manitoba, by hand | March 1938 | The works decisions, their bill, Winnipeg's request, loading as Winnipeg and its stores all worked. |
| 1.2.1b, observer | January 1945 | 22 of 24 targets, no Divided States errors. Northern Ontario left Ontario on 1 January 1939, and there were 19 headlines. Missed: 39 states left (15 to 32) and 23% of disputes settled (25%). |

**To watch in the next runs:** the states left in 1945. The last six runs ended with 26, 28, 27, 34, 30 and 39. If it stays above 32,
look first at the works decisions, which 1.2.1 gave to every small country.
