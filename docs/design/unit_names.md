# Unit names

What the divisions of a state are called, and why. Data: `data/unit_names.toml` and `data/guard.toml`; code: `tools/unit_names.py` and
`tools/guard.py`. Written so far: Alaska and the six New England states; the others follow (section 4).

## 1. The problem

Until 1.6 no state had a list of names. A newly trained division was numbered by the game, and the militia on the map had names such as
"1. Connecticuter Militia".

## 2. The lists

- **Militia, every state:** 1st Connecticut Militia to 30th Connecticut Militia. The state's name, and not the word for its people.
- **Infantry, states in the data:** the real regiments first, each with a line of history in the division designer. Invented ones follow
  from a round number upwards (201st Connecticut Infantry), and have no line of history: that is how a player tells them apart.
- The Guard regiments on the map at the start take their names from the same list, so the game cannot hand out a second 102nd Infantry.

## 3. Rules

- Every real unit has a source, and its line says only what the source says.
- No Confederate units. For the states of the old Confederacy that leaves the Guard regiments, the regiments of the Revolution, of 1812
  and of 1917, and the Union regiments raised there, Black and white. The generator refuses the word.
- Units formed after January 1936 may be listed. Their line begins "In another history", as elsewhere.
- No unit is named after an act against civilians or a strike, and no line boasts of one.

## 4. Still to do

The other countries with a Guard, a few at a time, then the Canadian provinces (their lists need Canadian sources). New Hampshire's
Guard on the map is still the invented "New Hampshire Guard": the real one was artillery. Cavalry has no
list yet: New York's and Texas's Guard Cavalry units on the map still have invented numbers.
