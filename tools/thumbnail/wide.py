"""Render the thumbnail's map in widescreen, for the Workshop and the guide. Runs in Blender (tools/make_states_image.py).

Arguments: the work folder, the picture to write, its width, the samples, the title.
"""
import json
import math
import random
import sys
from pathlib import Path

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scene as desk  # noqa: E402

WORK, OUT, WIDTH, SAMPLES, TITLE = sys.argv[sys.argv.index("--") + 1:]
SEEN = 12.6                                     # how much of the desk the picture shows, from side to side
LETTER, FOOT, GAP = .86, -3.72, .2              # the title's height, where it stands, and the board above it
LEFT = .42                                      # the picture is taken this far left, so that Quebec runs off its edge
desk.INSETS = {"ALK": (-5.3, -.95, .23), "HAW": (-4.45, -2.0, 1.05)}


def main() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    here = bpy.context.scene
    random.seed(7)
    cover = json.loads((desk.WORK / "prints.json").read_text())
    for tag, rings in json.loads((desk.WORK / "outlines.json").read_text()).items():
        desk.lay_piece(tag, rings, cover[tag])
    pieces = set(bpy.data.objects)
    typeface = bpy.data.fonts.load(str(desk.WORK / "title.ttf"))
    desk.lay_word(TITLE, FOOT, typeface, desk.plywood("title", paint=desk.colour("E8D7AC")), size=LETTER, width=SEEN - 1.5)
    for letter in set(bpy.data.objects) - pieces:
        letter.location.x -= LEFT
    desk.lay_board(FOOT + LETTER + GAP)
    desk.lay_cloth()

    desk.lamp((-8, 7, 8), (0, 0, 0), 4000, 1.5, (1, .86, .68))
    desk.lamp((9, -4, 9), (0, 0, 0), 460, 7, (.62, .78, 1))
    here.world = bpy.data.worlds.new("room")
    here.world.use_nodes = True
    room = next(n for n in here.world.node_tree.nodes if n.type == "BACKGROUND")
    room.inputs[0].default_value, room.inputs[1].default_value = (.5, .6, .7, 1), .14

    lens = bpy.data.cameras.new("camera")
    here.camera = desk.link("camera", lens)
    target, tilt, away = Vector((-LEFT, -.42, 0)), math.radians(12), 26
    desk.aim(here.camera, target + Vector((0, -math.sin(tilt) * away, math.cos(tilt) * away)), target)
    lens.lens = 36 * away / SEEN

    here.render.engine = "CYCLES"
    here.cycles.samples, here.cycles.use_denoising = int(SAMPLES), True
    here.render.resolution_x, here.render.resolution_y = int(WIDTH), int(WIDTH) * 9 // 16
    here.view_settings.view_transform, here.view_settings.look = "AgX", "AgX - Medium High Contrast"
    here.view_settings.exposure = .27
    here.render.filepath = OUT
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()
