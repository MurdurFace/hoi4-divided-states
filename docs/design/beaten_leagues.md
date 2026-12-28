# When a league's leader is beaten (1.8)

Decided by the user on 28 December 2026: when Washington or any other leader of a league is beaten, independent states are not annexed with it.
They may fight on alone, look for another league, or make their own peace. Ground the enemy occupies can still be lost.

## The problem

In run 1.8b Washington signed for its side in May 1939, two days after Maryland fell, and Ohio annexed fifteen countries on one day. Three were
Member States. Eleven were independent allies, among them Oregon, Idaho and Nevada, far from the war. Washington itself had not
capitulated. The base game lets the leader of a side offer a conditional surrender, and the peace conference then treats every member of its alliance
as a loser whose land can be taken. The day on which eight Member States vanished in run 0.10g (`federation.md`, section 11) fits the same cause.

## The rule

Written in `tools/spared.py`, for the game's own peace conference:

- **Who is spared:** an American country that is independent, in a league, not its leader, has not capitulated, and whose leader is among the losers of the
  conference.
- **What the winners can ask of it:** regions they hold. A demand for any other region, for the country as a subject or for another government costs more
  than any winner has, and an AI does not want it.
- **Who is not spared:** the leader itself, its Member States and other subjects, and an ally that has capitulated.
- It holds for people and AI countries, on both sides of the table, and for every league: also for a state in the Axis or the Allies.

The day after, the state decides what the peace is worth to it (event `dsa_spared.1`):

| Answer | What follows |
| --- | --- |
| Accept the peace | It stays in what is left of its league |
| Accept it, and look for a stronger league | It leaves, and a league nearby is asked to take it in |
| Fight on | It leaves and goes to war with the winner alone. An AI does this only against a neighbor it can hope to match |

Fighting on is not counted as a broken truce (`tools/truces.py`): the state never signed the peace.

## What the staged wars showed

Save of 1.8a, January 1941, AI only:

- **Washington beaten**, all its land taken, its league with seven independent American allies and six Member States. Without the rule all thirteen were annexed on the
  day of the surrender. With it the six Member States were, and the seven allies kept every region.
- **Georgia beaten by Virginia**, which also held one of North Carolina's four regions. Georgia was annexed, North Carolina lost the one region and kept three, and
  accepted the peace. Played again with the last answer forced, it was at war with Virginia the next day, alone, and was beaten in five weeks.

## What a whole game showed

Run 1.8c, February 1936 to February 1945, AI only, historical AI on, no crash. Twenty times an ally was spared, in nine defeats. Twelve times it accepted the peace.
Seven times it looked for another league: six were taken in within two days and one was turned away. Oregon fought on alone in December 1941 and was still independent in
1945. No more than three countries were annexed on one day, and those three were admitted to the Union.

35 states were left in 1945, where the runs before had 29 to 31 and the most aimed at is 32. One game does not show whether the rule is the cause.

Where two peaces were signed on one day the event came twice. It now comes once a week at most.

Not seen yet: a player at the table.
