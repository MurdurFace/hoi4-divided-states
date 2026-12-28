# Unit names

What the divisions of a state are called, and why. Data: `data/unit_names.toml` and `data/guard.toml`; code: `tools/unit_names.py` and
`tools/guard.py`, and `tools/canada.py` for the provinces. Every country with a Guard has a list except Idaho and Nevada (section 4),
and so has every Canadian province.

## 1. The problem

Until 1.6 no state had a list of names. A newly trained division was numbered by the game, and the militia on the map had names such as
"1. Connecticuter Militia".

## 2. The lists

- **Militia, every state:** 1st Connecticut Militia to 30th Connecticut Militia. The state's name, and not the word for its people.
- **Infantry, states in the data:** the real regiments first, each with a line of history in the division designer. Invented ones follow
  from a round number upwards (201st Connecticut Infantry), and have no line of history: that is how a player tells them apart.
- **Infantry, Canadian provinces:** the battalions of 1914 to 1918 under their own numbers, with the place that raised them (49th
  Battalion (Edmonton)), then the militia regiments of 1936 under their names. A province has no Guard and no militia list: its militia
  on the map keeps the names of the military districts.
- Militia called out and regiments raised with the buttons in Affairs of State take the next free name from these lists (from 1.7.2;
  before, all of them were called "State Militia" or "Guard Rifle Regiment"). Idaho and Nevada have no infantry list, so their raised
  regiments keep the plain name.
- The Guard regiments on the map at the start take their names from the same list, so the game cannot hand out a second 102nd Infantry.

## 3. Rules

- Every real unit has a source, and its line says only what the source says.
- No Confederate units. For the states of the old Confederacy that leaves the Guard regiments, the regiments of the Revolution, of 1812
  and of 1917, and the Union regiments raised there, Black and white. The generator refuses the word.
- Units formed after January 1936 may be listed. Their line begins "In another history", as elsewhere.
- No unit is named after an act against civilians or a strike, and no line boasts of one.

- Two real regiments can share a number (the 1st Delaware of 1775 and of 1861). The list has one place for each number, so one of
  them goes under a free number with a name that shows none (Haslet's Delaware Regiment), or is left out.
- The regiments of the United States Colored Troops keep their official name and stand in the list of the state that raised them.
- Several southern Guard regiments descend from Confederate ones. Their line leaves that out and tells the older or the later history.
- A division refitted to another template keeps its number and is named from the new template's list. A state with a list numbers its
  militia from 501, under the names 1st to 30th, in both lists, so the 1st Maine Militia keeps its name when it becomes a Guard regiment.
- The regular Army's division in New York has the state's list as well, since the AI builds its later divisions from that template.
- A regiment that did good service and also took part in an act against civilians is left out: the 1st Colorado of 1861, whose men were
  later at Sand Creek, the 2nd Kansas Colored, reported to have killed prisoners, and the 1st Nevada, sent on the Mud Lake expedition.
- No First Nations or Métis community is named in a province's list. The 107th and 114th Battalions are left out for that reason.
- The Canadian lines come from the guide to the battalions by Library and Archives Canada and the official lineages of the Department of
  National Defence. The one exception is No. 2 Construction Battalion, from Wikipedia.
- Large states have a choice of their regiments, not all of them. The invented numbers begin above the highest real one in the list.

## 4. Still to do

Idaho and Nevada have no list: Idaho's Guard was cavalry and Nevada's a military police company, and no infantry regiment of theirs has
a source good enough. New Mexico, Arizona, Utah, Montana and North Dakota have one real regiment each. New Hampshire's Guard on the map is still the invented "New Hampshire Guard": the real one was artillery. Cavalry has no
list yet: New York's and Texas's Guard Cavalry units on the map still have invented numbers.
