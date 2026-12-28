"""Render the wooden map with each state painted in its league's colour, and a plate that names them. Runs in Blender
(tools/make_leagues_image.py).

Arguments: the work folder, the picture to write, its width, the samples, and a JSON file with the title and the leagues.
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
from brass import box, holder, metal, screw, slab  # noqa: E402

WORK, OUT, WIDTH, SAMPLES, PLAN = sys.argv[sys.argv.index("--") + 1:]
JOB = json.loads(Path(PLAN).read_text())
SEEN, MIDDLE = 14.5, 1.55                       # how much of the desk the picture shows, and where its middle is
LETTER, FOOT, GAP = .92, -4.22, .2              # the title's height, where it stands, and the board above it
PLATE, PLATE_AT, ROW = (3.3, 5.35), (6.95, .73), .312


def main() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    here = bpy.context.scene
    random.seed(7)
    cover = json.loads((desk.WORK / "prints.json").read_text())
    for tag, rings in json.loads((desk.WORK / "outlines.json").read_text()).items():
        if tag not in desk.INSETS:
            desk.lay_piece(tag, rings, cover[tag])
            for node in bpy.data.objects[tag].data.materials[0].node_tree.nodes:
                if node.type == "TEX_IMAGE" and not node.image.name.startswith(f"{tag}_edge"):
                    node.image = bpy.data.images.load(str(desk.WORK / "painted" / f"{tag}.png"))

    brass, black, ink = metal("brass", "C49A4C", "6B4A20", .2), metal("black", "26241F", "14120F", .38), desk.Material("ink")
    ink.surface.inputs["Base Color"].default_value = desk.colour("17110A")
    letters = metal("letters", "F0CF8A", "D0A050", .34)
    typeface = bpy.data.fonts.load(str(desk.WORK / "title.ttf"))
    plate = holder("plate", PLATE_AT, -.6)
    plate.location.z = .2                       # it lies on the pieces under it
    w, h = PLATE[0] / 2, PLATE[1] / 2
    slab("plate", [box(w, h, .1)], .05, .035, .014, black, plate)
    slab("line", [box(w - .06, h - .06, .07), box(w - .078, h - .078, .06)], .1, .006, .004, brass, plate)
    for sx in (-1, 1):
        for sy in (-1, 1):
            screw(sx * (w - .17), sy * (h - .17), .102, .04, brass, ink.made, plate)
    for i, league in enumerate(JOB["leagues"]):
        y = ((len(JOB["leagues"]) - 1) / 2 - i) * ROW
        paint = desk.Material(league["name"])
        paint.surface.inputs["Base Color"].default_value = desk.colour(league["colour"])
        slab("chip", [box(.12, .09, .015)], .115, .015, .006, paint.made, plate).location.xy = -w + .33, y
        t = bpy.data.curves.new("words", "FONT")
        t.body, t.font, t.size, t.align_y, t.extrude, t.bevel_depth = league["name"], typeface, .25, "CENTER", .01, .002
        t.materials.append(letters)
        o = desk.link("words", t)
        o.parent, o.location = plate, (-w + .55, y, .102)

    before = set(bpy.data.objects)
    desk.lay_word(JOB["title"], FOOT, typeface, desk.plywood("title", paint=desk.colour("E8D7AC")), size=LETTER, width=SEEN - 1.6, natural=True)
    for letter in set(bpy.data.objects) - before:
        letter.location.x += MIDDLE
    desk.lay_board(FOOT + LETTER + GAP)
    desk.lay_cloth()

    desk.lamp((-7, 7.5, 8.5), (MIDDLE, 0, 0), 4500, 1.5, (1, .86, .68))
    desk.lamp((11, -4, 9), (MIDDLE, 0, 0), 560, 7, (.62, .78, 1))
    desk.lamp((6, 10, 5), (6, 0, 0), 280, 5, (1, .9, .75))              # for the brass to mirror
    here.world = bpy.data.worlds.new("room")
    here.world.use_nodes = True
    room = next(n for n in here.world.node_tree.nodes if n.type == "BACKGROUND")
    room.inputs[0].default_value, room.inputs[1].default_value = (.5, .6, .7, 1), .16

    lens = bpy.data.cameras.new("camera")
    here.camera = desk.link("camera", lens)
    target, tilt, away = Vector((MIDDLE, -.42, 0)), math.radians(9), 28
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
