"""Build and render one Workshop image on the thumbnail's desk. Runs in Blender (tools/make_promo.py).

Arguments: the thumbnail's work folder, the picture to write, its width, the samples, and a JSON file with the title, the lines for the brass
plate, the piece of the map, and the shot's height over its width. The shot itself is laid in afterwards, untouched by the lamp, so the
render leaves black glass and writes down where its corners are."""
import json
import math
import random
import sys
from pathlib import Path

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "thumbnail"))
import scene as desk  # noqa: E402

JOB = json.loads(Path(desk.ARGS[4]).read_text())
VIEW = 10.12                                    # units the picture is wide, at the desk
PANEL, TALLEST, PANEL_AT, TURN = 5.2, 3.1, (-1.88, .72), 1.2       # the shot's width and most height, its middle, and its turn in degrees
PIECE_AT, PLATE_AT, PLATE = (3.02, 1.4), (3.02, -.84), (3.1, .86)
BOARD_TOP, TITLE_FOOT = -1.56, -2.62


def metal(name: str, code: str, dark: str, rough: float):
    m = desk.Material(name)
    m.put(m.mix(m.ramp(m.noise(2.6, 9), .42, .8), desk.colour(code), desk.colour(dark)), m.surface.inputs["Base Color"])
    m.surface.inputs["Metallic"].default_value = 1
    m.put(m.maths("ADD", rough, m.maths("MULTIPLY", m.noise(7, 6), .22)), m.surface.inputs["Roughness"])
    m.bump(m.noise(90, 3), .05, .004)
    return m.made


def box(w: float, h: float, r: float = 0) -> list:
    if not r:
        return [(-w, -h), (w, -h), (w, h), (-w, h)]
    return [(sx * (w - r) + r * math.cos(math.radians(turn + a)), sy * (h - r) + r * math.sin(math.radians(turn + a)))
            for sx, sy, turn in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for a in range(0, 91, 10)]


def slab(name: str, rings: list, z: float, thick: float, bevel: float, material, parent):
    c = bpy.data.curves.new(name, "CURVE")
    c.dimensions, c.fill_mode = "2D", "BOTH"
    c.extrude, c.bevel_depth, c.bevel_resolution = thick, bevel, 4
    for ring in rings:
        line = c.splines.new("POLY")
        line.points.add(len(ring) - 1)
        line.use_cyclic_u = True
        for p, (x, y) in zip(line.points, ring):
            p.co = x, y, 0, 1
    c.materials.append(material)
    o = desk.link(name, c)
    o.parent, o.location.z = parent, z
    return o


def screw(x: float, y: float, z: float, size: float, brass, ink, parent) -> None:
    for name, ring, up, mat in (("head", [(size * math.cos(a / 24 * math.pi), size * math.sin(a / 24 * math.pi)) for a in range(48)], 0, brass),
                                ("slot", box(size * .8, size * .13), size * .34, ink)):
        o = slab(name, [ring], z + up, .004, size * .25 if name == "head" else 0, mat, parent)
        o.location.xy, o.rotation_euler.z = (x, y), math.radians(random.uniform(0, 180)) if name == "head" else turn_of(x, y)


def turn_of(x: float, y: float) -> float:
    return math.radians((x * 71 + y * 37) % 180)


def holder(name: str, at, turn: float):
    o = desk.link(name, None)
    o.location, o.rotation_euler.z = (*at, 0), math.radians(turn)
    return o


def main() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    random.seed(4)
    brass, black, ink = metal("brass", "C49A4C", "6B4A20", .2), metal("black", "26241F", "14120F", .38), desk.Material("ink")
    ink.surface.inputs["Base Color"].default_value, ink.surface.inputs["Roughness"].default_value = desk.colour("17110A"), .7
    letters = metal("letters", "F0CF8A", "D0A050", .34)
    glass = desk.Material("glass")
    glass.surface.inputs["Base Color"].default_value = desk.colour("050505")

    # the frame: black steel with a brass line at its outer and its inner edge
    w = min(PANEL, TALLEST / JOB["shape"]) / 2
    h = w * JOB["shape"]
    panel = holder("panel", PANEL_AT, TURN)
    slab("glass", [box(w + .02, h + .02)], .10, .005, 0, glass.made, panel)
    slab("steel", [box(w + .2, h + .2, .07), box(w + .02, h + .02)], .11, .09, .018, black, panel)
    slab("outer", [box(w + .215, h + .215, .08), box(w + .185, h + .185, .06)], .2, .012, .008, brass, panel)
    slab("inner", [box(w + .05, h + .05), box(w + .012, h + .012)], .2, .012, .008, brass, panel)
    for sx in (-1, 1):
        for sy in (-1, 1):
            screw(sx * (w + .117), sy * (h + .117), .225, .038, brass, ink.made, panel)

    # the state's piece from the map, larger
    tag, rings = JOB["piece"], json.loads((desk.WORK / "outlines.json").read_text())[JOB["piece"]]
    desk.lay_piece(tag, rings, json.loads((desk.WORK / "prints.json").read_text())[tag])
    piece = bpy.data.objects[tag]
    grow = min(3.3 / piece.dimensions.x, 2.55 / piece.dimensions.y)
    piece.scale, piece.location = (grow, grow, 1.5), (*PIECE_AT, .14)
    piece.rotation_euler = 0, 0, math.radians(-3)

    # the brass plate
    plate = holder("plate", PLATE_AT, -.8)
    slab("plate", [box(PLATE[0] / 2, PLATE[1] / 2, .09)], .05, .035, .014, black, plate)
    slab("line", [box(PLATE[0] / 2 - .06, PLATE[1] / 2 - .06, .06), box(PLATE[0] / 2 - .075, PLATE[1] / 2 - .075, .05)], .1, .006, .004, brass, plate)
    for sx in (-1, 1):
        screw(sx * (PLATE[0] / 2 - .16), 0, .102, .04, brass, ink.made, plate)
    typeface = bpy.data.fonts.load(str(desk.WORK / "title.ttf"))
    for i, words in enumerate(JOB["lines"]):
        t = bpy.data.curves.new("words", "FONT")
        t.body, t.font, t.size, t.align_x, t.align_y, t.extrude = words, typeface, .28, "CENTER", "CENTER", .012
        t.bevel_depth = .003
        t.materials.append(letters)
        o = desk.link("words", t)
        o.parent, o.location = plate, (0, ((len(JOB["lines"]) - 1) / 2 - i) * .31, .102)

    desk.lay_word(JOB["title"], TITLE_FOOT, typeface, desk.plywood("title", paint=desk.colour("E8D7AC")), size=.74, width=9.2, thick=.1, natural=True)
    desk.lay_board(BOARD_TOP)
    desk.lay_cloth()

    desk.lamp((-7.5, 6.5, 7.5), (0, 0, 0), 2900, 1.5, (1, .86, .68))
    desk.lamp((9, -4, 9), (0, 0, 0), 420, 7, (.62, .78, 1))
    desk.lamp((3, 9, 5), (2, 0, 0), 260, 5, (1, .9, .75))               # for the brass to mirror
    s.world = bpy.data.worlds.new("room")
    s.world.use_nodes = True
    room = next(n for n in s.world.node_tree.nodes if n.type == "BACKGROUND")
    room.inputs[0].default_value, room.inputs[1].default_value = (.5, .6, .7, 1), .16

    lens = bpy.data.cameras.new("camera")
    s.camera = desk.link("camera", lens)
    tilt, away = math.radians(9), 26
    desk.aim(s.camera, (0, -math.sin(tilt) * away, math.cos(tilt) * away), (0, 0, 0))
    lens.lens = 36 * away / VIEW

    s.render.engine = "CYCLES"
    s.cycles.samples, s.cycles.use_denoising = int(desk.ARGS[3]), True
    s.render.resolution_x, s.render.resolution_y = int(desk.ARGS[2]), int(desk.ARGS[2]) * 9 // 16
    s.view_settings.view_transform, s.view_settings.look, s.view_settings.exposure = "AgX", "AgX - Medium High Contrast", .27
    s.render.filepath = desk.ARGS[1]
    bpy.context.view_layer.update()
    corners = [world_to_camera_view(s, s.camera, panel.matrix_world @ Vector((x, y, .105))) for x, y in ((-w, h), (w, h), (w, -h), (-w, -h))]
    Path(desk.ARGS[1]).with_suffix(".json").write_text(json.dumps([[c.x, 1 - c.y] for c in corners]))
    bpy.ops.render.render(write_still=True)


main()
