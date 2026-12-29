# Releasing to the Steam Workshop

Workshop item: <https://steamcommunity.com/sharedfiles/filedetails/?id=3860129801> (ID 3860129801, recorded as
`workshop_id` in `data/nations.toml`).

The upload is done from the Paradox Launcher, under your own Steam account. Everything before and after it is
scripted. Launcher menu names change between versions, so the wording below may differ slightly on screen.

## Before each upload

What to test first, and when to look at other mods again, is in [maintenance.md](../maintenance.md).

1. Raise `mod_version` in `data/nations.toml` (for example 0.2.0 to 0.3.0).
2. Add an entry for that version at the top of `docs/workshop/changelog.md`.
3. Commit everything.
4. Run `python tools/release.py`. It regenerates the mod, runs every check, and says **Ready** or lists what to fix.

## First upload (creates the Workshop item)

1. Close Hearts of Iron IV and open the Paradox Launcher.
2. Go to the mods section and choose the option to upload a mod (in launcher version 2 it is under the mod
   tools, labelled "Upload mod" or similar).
3. Select **Divided States** and choose **Steam Workshop** as the destination. Its tags and thumbnail come from
   `mod/descriptor.mod` and `mod/thumbnail.png`; paste `docs/workshop/description.txt` into the description box
   (the bracket codes show as plain text there and are formatted by Steam).
   **Leave the launcher's "mod version" field empty.** In launcher version 2026.15 that field is written into the
   descriptor as the Workshop item ID (`remote_file_id`), so a version number there makes the launcher try to
   update a Workshop item that does not exist, and Steam answers "File was not found" (k_EResultFileNotFound).
   The mod's version comes from the descriptor anyway.
4. Paste the top entry of `docs/workshop/changelog.md` as the change notes, and start the upload.
5. The first time you publish to the Workshop, Steam asks you to accept the Workshop legal agreement on its
   website. Until you do, the item stays hidden.
6. Open the new item on Steam (Workshop, Your Files) and:
   - set **Visibility** to **Unlisted** (only people with the link can see it) or **Friends only**;
   - paste the contents of `docs/workshop/description.txt` as the description (it is written in Steam's own
     formatting);
   - copy the item's ID from its address: the number after `?id=`.
7. Put that ID in `data/nations.toml` as `workshop_id = "<the number>"` and commit. Without it, the next upload
   would create a second Workshop item. (The generator also picks the ID up from the launcher if you forget,
   and prints a reminder.)
8. Tag the release: `git tag v0.2.0` then `git push origin v0.2.0`.

## Images on the Workshop page

`python tools/make_workshop_images.py` renders promotional images from the mod's own data into
`assets/workshop/` (a map of the states, a map of the blocs, and a gallery of the starting governors). Upload
them on the item's Steam page with **Add/edit images & videos**. In-game screenshots (a state's focus tree, the
map at game start, a bloc forming) are worth adding too; Steam lets you upload screenshots taken in game
directly from your Steam screenshot library.

`python tools/make_promo.py NAME SHOT.png OUT.jpg` frames a shot of a decision panel on the thumbnail's desk. The title, the text on the
plate and the state's piece are in `data/promo.toml`. The shot is a real one from the game.

## Later uploads (updates the same item)

Same steps. The launcher's ID field now comes prefilled with the Workshop ID (3860129801) from the descriptor:
**leave it as it is**, which makes the upload update the existing item. Do not type the version number into that
field or any other launcher field. Subscribers get the update automatically the next time Steam updates mods.

**Credit players' ideas.** When something in a release began as a comment on the Steam page, its change notes say so and name the
commenter by the name shown on Steam. Until then the name stays beside the idea in the [roadmap](../roadmap.md).

**Do not update in the middle of a multiplayer campaign.** An update can break saves, and players on different
versions cannot join the same game until everyone has restarted Steam and the launcher.

## For your group

Share the item's link. Each player subscribes, then in the launcher creates a playset with the same mods in the
same order, for example:
1. Divided States
2. State Transfer Tool MP Updated
3. (UPDATED) 50 Building Slots

None of these mods replace each other's files, so the order between them does not matter, but every player
should use the same list. Each player must also be on the same game version (1.20.x).

Unsubscribe from other mods that change the United States or the map, such as North America Divided, or leave
them out of the playset.

## Local development copy

Your launcher also lists the local development copy (from `tools/install_dev.py`) under the same name. When
playing with the group, use the subscribed Workshop copy so your files match everyone else's; disable or delete
`dsa_dev.mod` in the game's mod folder if the launcher shows two entries.
