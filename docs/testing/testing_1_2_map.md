# Trying the Canadian start

**Passed on 22 December 2026,** on a run as Ontario to February 1937. Kept for any later change to the start.

One short run, about ten minutes. The question is whether a subject of a
subject works: nine provinces under Ottawa, and Ottawa under Britain.

1. Start a new game on 1 January 1936 as **Ontario**, picked on the map. A crash while loading or on the first day matters most.
2. Look at Canada. There should be ten provinces in their own colours, and a small red Canada at Ottawa with the Yukon and the Northwest Territories.
3. Open Ontario's diplomacy screen, then Canada's. Ontario should be a **Province** of Canada, and Canada a dominion of Britain. All should be in the Allies.
4. Let it run to July 1936 on top speed, then save and quit.

The log says how the start went. After the run:

```bash
grep -a "DSA-LOG.*canada" ~/.local/share/"Paradox Interactive/Hearts of Iron IV"/logs/game.log
```

| The log says | What it means |
| --- | --- |
| Every line "is a subject of", at the start and after repair | It works |
| Some "NOT" at the start, none after repair | Works through the repair. The history file needs another look |
| "NOT" after repair | The game does not allow it. Fallback: independent provinces in a league led by Ottawa |

**Known and expected:** the provinces have the base game's generic focus tree, generic portraits, plain flags (Quebec has the base game's) and
no events. Canada's own focus tree still assumes a whole country, so many of its focuses will not work.

**For the province content:** the shared dispute texts speak of a governor and the Guard ("Humiliation at the Border"). A province has a premier and
militia, so it needs its own wording.
