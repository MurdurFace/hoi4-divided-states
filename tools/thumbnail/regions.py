"""Render one region of the wooden map up close: its states alone, each with a name plate. Runs in Blender
(tools/make_region_images.py).

Arguments: the work folder, the picture to write, its width, the samples, and a JSON file with the title, the states' names, where the
name plates go, and the pieces that are not where the map has them.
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
from brass import box, holder, metal, slab  # noqa: E402

WORK, OUT, WIDTH, SAMPLES, PLAN = sys.argv[sys.argv.index("--") + 1:]
JOB = json.loads(Path(PLAN).read_text())
SEEN = 12.6                                     # how much of the desk the picture shows, from side to side
LETTER, FOOT, GAP = .86, -3.72, .2              # the title's height, where it stands, and the board above it
FIELD, FIELD_AT = (11.7, 5.1), (0, .33)         # the room for the pieces, and its middle
WORDS = JOB.get("words", .2)                    # the names' size


def corners(o) -> list:
    return [o.matrix_world @ Vector(c) for c in o.bound_box]


def lay_region() -> dict:
    """The region's pieces, moved to the middle of the desk and enlarged to fill it."""
    cover = json.loads((desk.WORK / "prints.json").read_text())
    rings = json.loads((desk.WORK / "outlines.json").read_text())
    desk.INSETS = {tag: tuple(at) for tag, at in JOB["insets"].items()}
    for tag in JOB["names"]:
        desk.lay_piece(tag, rings[tag], cover[tag])
        for tags, dx, dy in JOB.get("nudge", []):       # pieces that would lie on a neighbour, moved together
            if tag in tags:
                bpy.data.objects[tag].location.x += dx
                bpy.data.objects[tag].location.y += dy
    bpy.context.view_layer.update()
    out = {tag: bpy.data.objects[tag] for tag in JOB["names"]}
    group = [o for tag, o in out.items() if tag not in desk.INSETS]
    xs, ys = [c.x for o in group for c in corners(o)], [c.y for o in group for c in corners(o)]
    grow = min(FIELD[0] / (max(xs) - min(xs)), FIELD[1] / (max(ys) - min(ys)))
    middle, tall = ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2), min(grow, 1.5)
    for o in group:
        o.location = ((o.location.x - middle[0]) * grow + FIELD_AT[0], (o.location.y - middle[1]) * grow + FIELD_AT[1] + JOB.get("lift", 0), o.location.z * tall)
        o.scale = grow, grow, tall
    bpy.context.view_layer.update()
    return out


def wire(start, end, top: float, brass) -> None:
    """A brass wire from a plate on the desk up to a pin in the piece."""
    c = bpy.data.curves.new("wire", "CURVE")
    c.dimensions, c.bevel_depth, c.bevel_resolution = "3D", .014, 3
    line = c.splines.new("POLY")
    line.points.add(1)
    line.points[0].co, line.points[1].co = (*start, top, 1), (*end, top + .02, 1)
    c.materials.append(brass)
    desk.link("wire", c)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.045, location=(*end, top + .02))
    bpy.context.object.data.materials.append(brass)


def name_plate(tag: str, o, typeface, black, brass, letters) -> None:
    at = corners(o)
    left, right, low, high = min(c.x for c in at), max(c.x for c in at), min(c.y for c in at), max(c.y for c in at)
    beside = JOB["beside"].get(tag)             # on the desk, in its units, with a wire to the piece
    dx, dy = JOB["plates"].get(tag, (.5, .2))   # or on it: shares of the piece's width and height, from its lower left
    t = bpy.data.curves.new("words", "FONT")
    t.body, t.font, t.size, t.align_x, t.align_y, t.extrude, t.bevel_depth = JOB["names"][tag], typeface, WORDS, "CENTER", "CENTER", .006, .0015
    t.materials.append(letters)
    words = desk.link("words", t)
    w, h = words.dimensions.x / 2 + .07, WORDS * .62
    where = beside or (left + (right - left) * dx, low + (high - low) * dy)
    top = max(c.z for c in at) + .004
    plate = holder(f"plate {tag}", where, random.uniform(-1.2, 1.2))
    plate.location.z = top
    if beside and tag not in desk.INSETS:
        px, py = JOB["pins"].get(tag, (.5, .5))
        wire(beside, (left + (right - left) * px, low + (high - low) * py), top, brass)
    slab("name", [box(w, h, .035)], .014, .01, .004, black, plate)
    slab("rim", [box(w - .018, h - .018, .03), box(w - .028, h - .028, .024)], .028, .002, .002, brass, plate)
    words.parent, words.location = plate, (0, 0, .032)


def main() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    here = bpy.context.scene
    random.seed(7)
    pieces = lay_region()
    typeface = bpy.data.fonts.load(str(desk.WORK / "title.ttf"))
    brass, black, letters = metal("brass", "C49A4C", "6B4A20", .2), metal("black", "26241F", "14120F", .38), metal("letters", "F0CF8A", "D0A050", .34)
    for tag, o in pieces.items():
        name_plate(tag, o, typeface, black, brass, letters)
    desk.lay_word(JOB["title"], FOOT, typeface, desk.plywood("title", paint=desk.colour("E8D7AC")), size=LETTER, width=SEEN - 1.5, natural=True)
    desk.lay_board(FOOT + LETTER + GAP)
    desk.lay_cloth()

    desk.lamp((-8, 7, 8), (0, 0, 0), 4000, 1.5, (1, .86, .68))
    desk.lamp((9, -4, 9), (0, 0, 0), 460, 7, (.62, .78, 1))
    desk.lamp((3, 9, 5), (2, 0, 0), 260, 5, (1, .9, .75))               # for the brass to mirror
    here.world = bpy.data.worlds.new("room")
    here.world.use_nodes = True
    room = next(n for n in here.world.node_tree.nodes if n.type == "BACKGROUND")
    room.inputs[0].default_value, room.inputs[1].default_value = (.5, .6, .7, 1), .15

    lens = bpy.data.cameras.new("camera")
    here.camera = desk.link("camera", lens)
    target, tilt, away = Vector((0, -.42, 0)), math.radians(9), 26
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
