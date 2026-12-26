# Officers from the registers

Many countries had one, two or three commanders to choose from, and New Hampshire, Rhode Island and Alaska had few or
none who were real soldiers. This change adds officers found in the registers of 1935 and 1936. The data is in
`data/characters/`, under the heading "officers of the registers" in each file.

## Sources

| Source | Date | What it gives |
|---|---|---|
| Official National Guard Register for 1936 (War Department, Internet Archive `officialnational1936unit`) | 1 July 1936 | Governor and Adjutant General of each state; every Guard officer by unit, with grade, state and date of birth, schools, decorations and service |
| Official Army Register (War Department, Internet Archive `officialarmyregi1936unit`) | 1 January 1936 | Every Regular and retired officer: state and date of birth, state of appointment, schools, decorations and service |
| Navy Register (Navy Department) | 1 July 1935 | Officers by seniority, with present duty, state and date of birth and state of appointment |
| Defence Forces List, Canada, Part 1 (Internet Archive `31761120016050`, `31761120015839`) | November 1935, December 1936 | District, brigade and regimental commanders with dates of appointment; surnames and initials, but no birthplace |

All were read as scanned text, which has faults. Where the text was not legible the entry says so. The Navy Register
prints names and birthplaces in separate columns, so they were joined by their order on the page and checked against
officers already known: Kalbfus, King, Leahy and Pye all fall in the right place.

## Who goes where

1. Guard and militia officers serve the state or province whose unit they commanded, even when born elsewhere.
2. Regular and naval officers follow their home state: the state of birth, or for Alaska the place of appointment.
3. A person already in the data keeps the existing entry. In Canada one person may appear in a province and in the city
   that can leave it, as before.
4. The entry gives rank and post as the register does. Later careers are not mentioned.
5. The aim is at least four generals for each state, and an admiral for a coastal state where the register gives one.
   No country goes above six.

## Skill and traits

Skill:

- 3: a general officer of the Regular Army; a rear admiral who commanded ships at sea.
- 2: a Guard officer who commanded a brigade or division, was Adjutant General as a brigadier, or was a captain or
  higher in federal service in 1916 to 1920; a Regular officer on the General Staff eligible list or of field grade; a
  Canadian officer who commanded a district or brigade, or a regiment as colonel; any other naval officer.
- 1: everyone else, including regimental commanders whose service lines were not legible.

Each of attack, defense, planning and logistics equals the skill, with one point added for the arm and, from skill 2,
one point taken away.

| Arm | Trait | Added | Taken away |
|---|---|---|---|
| Infantry | `infantry_officer` | defense | logistics |
| Cavalry | `cavalry_officer` | attack | defense |
| Engineers | `trait_engineer` | logistics | attack |
| Field artillery | `bearer_of_artillery` | planning | logistics |
| Coast artillery | `bearer_of_artillery` | defense | attack |
| Staff, supply and Adjutants General | `organizer` | logistics | attack |
| Regular officer of no recorded arm | `career_officer` | planning | attack |

Further traits: `career_officer` for Regular officers; `politically_connected` for state staff officers appointed by a
governor; `war_hero` for the Distinguished Service Cross, Silver Star, D.S.O., M.C. or M.M.; `old_guard` for officers
born before 1878 (`old_guard_navy` for naval officers born before 1876).

Six officers are also in the base game (Patch, Brooks, Griswold, Keyes, Fredendall and Montague). They use the base game's portrait.
Their traits follow the game or the register, and their skill is no higher than the game's.

Ten more have public-domain photographs from Wikimedia Commons, listed in `assets/portraits/SOURCES.md`. Some were taken
earlier or later than 1936. Everyone else has one of the game's generic officer pictures.

## Placeholders replaced

The breakaway countries of Northern Ontario, Toronto and Windsor had an unnamed "Commandant". The Canadian list names
the commanders, so these are now L. S. Dear (Lake Superior Regiment), J. E. L. Streight (1st Mounted Brigade) and
W. Griesinger (Essex Scottish). Dear keeps the `winter_specialist` trait the placeholder had.

## Still thin

- Navajo: no general. There was no Navajo army or Guard unit, and no officer is invented.
- Cape Breton: one. The name of the Cape Breton Highlanders' commander is not legible in either list.
- Acadia, Halifax, Columbia, Vancouver Island, Toronto and Windsor: two each. They are single cities or districts.
- Newfoundland: three. It had no army in 1936 and is not in the Canadian list.
- Alaska: five, but none was stationed there on the evidence found. It had no Guard in 1936. The three new officers
  were appointed to the service from Alaska. No flag officer or captain from Alaska was found.

## Doubtful cases

- James E. Edmonds (Louisiana) and Earl C. Webster (Rhode Island) reached the posts named only in 1936. The entries
  give the dates. J. C. Stewart took command at London, Ontario, on 26 January 1936.
- Manitoba's district commander was an airman, Air Commodore J. L. Gordon. He is not added as a general.
- John Downes, born in Massachusetts, commanded at Great Lakes in Illinois in 1935.

## Decided by the user

- Alaska keeps Taylor, Leehey and Houser, though their ranks and 1936 posts are not legible in the scan.
- Rodney (Delaware) and Fassett (New Hampshire) were on the retired list. They stay, as men who came out of retirement.
- The Adjutants General named in the Register of July 1936 were added where the mod did not have them: Coleman
  (Alabama), Morehead (California), O'Keefe (Mississippi), Brown (Missouri), Kerr (Pennsylvania), Ballew (Tennessee) and
  Ash (West Virginia). Nobody was removed for them. O'Keefe took office on 22 January 1936.
