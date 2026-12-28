"""Build and render the thumbnail's scene. Runs in Blender (tools/make_thumbnail.py).

Arguments: the work folder, the picture to write, its size, the samples, and optionally a .blend file to keep. One
Blender unit is 100 pixels of the game's map.
"""
import json
import math
import random
import sys
from pathlib import Path

import bpy
from mathutils import Euler, Vector

ARGS = sys.argv[sys.argv.index("--") + 1:]
WORK = Path(ARGS[0])
CENTRE = 1312, 548                              # the map pixel at the origin
UNIT = 100
SPREAD = .08                                    # how far the pieces are pulled apart
THICK, BEVEL = .075, .014
PROVINCES = "BCL ABA SKW MNB ONT QUE NBR NVS PEI NFL".split()
NUDGE = {t: (.04, .1) for t in ("MNE", "NHA", "VMT", "MAS", "CNT", "RIS")}   # up, or Connecticut lies on Long Island
INSETS = {"ALK": (-4.52, -1.42, .205), "HAW": (-3.72, -2.4, 1.05)}      # x, y, scale
TITLE = ("DIVIDED", "STATES")
TITLE_WIDTH, LETTER, LINE_GAP, TITLE_FOOT, BOARD = 9.15, 1.56, .24, -6.45, .30
BLACK, WHITE = (0, 0, 0, 1), (1, 1, 1, 1)


def colour(code: str) -> list[float]:
    parts = [int(code[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4 for c in parts] + [1]


def grey(v: float):
    return v, v, v, 1


class Material:
    """A material and the few node recipes the scene uses. Values may be numbers, colours or other nodes' outputs."""

    def __init__(self, name: str):
        self.made = bpy.data.materials.new(name)
        self.made.use_nodes = True
        self.tree = self.made.node_tree
        self.surface = next(n for n in self.tree.nodes if n.type == "BSDF_PRINCIPLED")
        self.where = self.node("ShaderNodeTexCoord").outputs["Object"]
        self.normal = None

    def node(self, kind: str):
        return self.tree.nodes.new(kind)

    def put(self, value, socket) -> None:
        if hasattr(value, "is_output"):
            self.tree.links.new(value, socket)
        else:
            socket.default_value = value

    def noise(self, scale, detail=6, rough=.6, where=None):
        n = self.node("ShaderNodeTexNoise")
        for name, value in (("Scale", scale), ("Detail", detail), ("Roughness", rough), ("Vector", where or self.where)):
            self.put(value, n.inputs[name])
        return n.outputs[0]

    def ramp(self, value, start, end, first=BLACK, last=WHITE):
        n = self.node("ShaderNodeValToRGB")
        for stop, at, col in zip(n.color_ramp.elements, (start, end), (first, last)):
            stop.position, stop.color = at, col
        self.put(value, n.inputs[0])
        return n.outputs[0]

    def mix(self, share, a, b, mode="MIX"):
        n = self.node("ShaderNodeMix")
        n.data_type, n.blend_type = "RGBA", mode
        first, second = [i for i in n.inputs if i.type == "RGBA"]
        for value, socket in ((share, n.inputs[0]), (a, first), (b, second)):
            self.put(value, socket)
        return next(o for o in n.outputs if o.type == "RGBA")

    def maths(self, operation, a, b=0):
        n = self.node("ShaderNodeMath")
        n.operation = operation
        self.put(a, n.inputs[0])
        self.put(b, n.inputs[1])
        return n.outputs[0]

    def bump(self, height, strength, distance) -> None:
        n = self.node("ShaderNodeBump")
        n.inputs["Strength"].default_value, n.inputs["Distance"].default_value = strength, distance
        self.put(height, n.inputs["Height"])
        if self.normal:
            self.put(self.normal, n.inputs["Normal"])
        self.normal = n.outputs[0]
        self.put(self.normal, self.surface.inputs["Normal"])

    def picture(self, path: Path, space: str):
        n, uv = self.node("ShaderNodeTexImage"), self.node("ShaderNodeUVMap")
        n.image = bpy.data.images.load(str(path))
        n.image.colorspace_settings.name = space
        n.interpolation, n.extension, uv.uv_map = "Cubic", "EXTEND", "map"
        self.put(uv.outputs[0], n.inputs[0])
        return n.outputs[0]


def plywood(name: str, piece: str | None = None, paint=None):
    """A piece of plywood: a printed map piece, or a painted letter. Worn at the edges, with bare wood on its sides."""
    m = Material(name)
    height = m.node("ShaderNodeSeparateXYZ")
    m.put(m.where, height.inputs[0])
    shape = m.node("ShaderNodeNewGeometry")
    if piece:
        edge = m.node("ShaderNodeSeparateColor")
        m.put(m.picture(WORK / "prints" / f"{piece}_edge.png", "Non-Color"), edge.inputs[0])
        face = m.mix(m.ramp(m.noise(2.2), .35, .85, BLACK, grey(.22)),
                     m.picture(WORK / "prints" / f"{piece}.png", "sRGB"), colour("CDB88A"))
        worn = m.ramp(m.maths("MULTIPLY", edge.outputs[0], m.maths("MULTIPLY", m.noise(8, 8, .75), 1.35)),
                      .46, .66, BLACK, grey(.85))
    else:                                       # each letter takes another part of the pattern
        own, far, moved = (m.node(k) for k in ("ShaderNodeObjectInfo", "ShaderNodeVectorMath", "ShaderNodeVectorMath"))
        far.operation, moved.operation = "SCALE", "ADD"
        far.inputs[0].default_value = (31, 17, 0)
        m.put(own.outputs["Random"], far.inputs["Scale"])
        m.put(m.where, moved.inputs[0])
        m.put(far.outputs[0], moved.inputs[1])
        m.where = moved.outputs[0]
        face = m.mix(m.ramp(m.noise(2.2), .35, .75, BLACK, grey(.45)), paint, colour("D9C391"))
        rough = m.maths("MULTIPLY", m.maths("SUBTRACT", m.noise(14, 8), .5), .12)
        worn = m.ramp(m.maths("ADD", shape.outputs["Pointiness"], rough), .515, .55)
    face = m.mix(1., face, m.ramp(m.noise(70, 3), .3, .7, (.86, .85, .82, 1), WHITE), "MULTIPLY")
    face = m.mix(worn, face, colour("CDB184"))
    if not piece:
        chips = m.ramp(m.noise(2.3, 10, .74), .645, .66)
        face = m.mix(chips, face, colour("A87B4C"))
    layers = m.maths("MULTIPLY", m.maths("SINE", m.maths("MULTIPLY", height.outputs[2], 95)), .25)
    wood = m.mix(m.ramp(m.maths("ADD", layers, m.noise(9, 8)), .3, .8), colour("7A5230"), colour("C49A68"))
    up = m.node("ShaderNodeSeparateXYZ")
    m.put(shape.outputs["True Normal"], up.inputs[0])
    m.put(m.mix(m.maths("LESS_THAN", up.outputs[2], .55), face, wood), m.surface.inputs["Base Color"])
    m.put(m.maths("ADD", .48, m.maths("MULTIPLY", m.noise(5), .3)), m.surface.inputs["Roughness"])
    m.bump(m.noise(60, 4), .12, .01)
    m.bump(m.noise(3, 2), .25, .02)
    if not piece:
        m.bump(m.maths("SUBTRACT", 1, chips), .6, .012)
    return m.made


def link(name: str, data):
    o = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.update()
    return o


def solid(o, material):
    """The curve or text as a mesh, so that its points can be moved and mapped."""
    mesh = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    name = o.name
    bpy.data.objects.remove(o)
    mesh.materials.clear()
    mesh.materials.append(material)
    return link(name, mesh)


def lay_piece(tag: str, rings: list, cover: list) -> None:
    xs, ys = [p[0] for r in rings for p in r], [p[1] for r in rings for p in r]
    mx, my = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    inset = INSETS.get(tag)
    scale, thick = (inset[2], THICK * .6) if inset else (1, THICK)
    curve = bpy.data.curves.new(tag, "CURVE")
    curve.dimensions, curve.fill_mode = "2D", "BOTH"
    curve.extrude, curve.bevel_depth, curve.bevel_resolution = thick, BEVEL, 2
    for ring in rings:
        line = curve.splines.new("POLY")
        line.points.add(len(ring) - 1)
        line.use_cyclic_u = True
        for point, (x, y) in zip(line.points, ring):
            point.co = (x - mx) / UNIT * scale, -(y - my) / UNIT * scale, 0, 1
    o = solid(link(tag, curve), plywood(tag, piece=tag))
    uv = o.data.uv_layers.new(name="map")
    for corner in o.data.loops:
        v = o.data.vertices[corner.vertex_index].co
        uv.data[corner.index].uv = ((v.x * UNIT / scale + mx - cover[0]) / cover[2],
                                    1 - (-v.y * UNIT / scale + my - cover[1]) / cover[3])

    # laid by hand: a little out of place, and pulled away from the middle of the map
    big = tag in PROVINCES or tag == "MEX"
    around = sum(math.dist(p, q) for p, q in zip(rings[0], rings[0][1:]))
    slip = .05 * (.45 if around < 230 else .5 if big else 1)
    from_x, from_y = (1160, 640) if tag == "MEX" else (mx, max(ys)) if tag in PROVINCES else (mx, my)
    o.location = ((mx - CENTRE[0] + (from_x - CENTRE[0]) * SPREAD) / UNIT + random.uniform(-slip, slip),
                  -(my - CENTRE[1] + (from_y - CENTRE[1]) * SPREAD) / UNIT + random.uniform(-slip, slip),
                  thick + BEVEL)
    o.location.y += .08 if tag in PROVINCES else -.1 if tag == "MEX" else 0
    o.rotation_euler = 0, 0, math.radians(random.uniform(-2, 2) * (.3 if big else .7))
    o.location.x, o.location.y = (a + b for a, b in zip(o.location.xy, NUDGE.get(tag, (0, 0))))
    if inset:
        o.location.xy, o.rotation_euler = inset[:2], (0, 0, 0)
    if tag == "TEX":                            # propped on its neighbours
        o.location.z += .09
        o.rotation_euler = Euler(map(math.radians, (3, -2, -3)))


def lay_word(text: str, foot: float, typeface, material, size: float = LETTER, width: float = TITLE_WIDTH, thick: float = .16, natural: bool = False) -> None:
    """As wide as `width`; with `natural`, no wider than the letters are drawn."""
    def letter(char: str, thick: float = 0):
        t = bpy.data.curves.new(char, "FONT")
        t.body, t.font, t.size, t.extrude = char, typeface, 1, thick
        if thick:
            t.bevel_depth, t.bevel_resolution = .007, 2
        return link(char, t)

    def bounds(char: str) -> tuple[float, float, float]:
        if char == " ":
            return 0, .3, 0
        o = letter(char)
        out = min(p[0] for p in o.bound_box), max(p[0] for p in o.bound_box), max(p[1] for p in o.bound_box)
        bpy.data.objects.remove(o)
        return out

    capital, gap = bounds("I")[2], .045
    sides = [bounds(c)[:2] for c in text]
    stretch = width / (sum(b - a + gap for a, b in sides) - gap)
    if natural and stretch > size / capital:
        width, stretch = width * size / capital / stretch, size / capital
    x = -width / 2
    for char, (a, b) in zip(text, sides):
        if char == " ":
            x += (b - a + gap) * stretch
            continue
        o = solid(letter(char, thick), material)
        for v in o.data.vertices:
            v.co.x, v.co.y = (v.co.x - (a + b) / 2) * stretch, (v.co.y - capital / 2) * size / capital
        o.location = (x + (b - a) / 2 * stretch + random.uniform(-.012, .012),
                      foot + size / 2 + random.uniform(-.02, .02), thick + .007 + BOARD)
        o.rotation_euler = 0, 0, math.radians(random.uniform(-.8, .8))
        x += (b - a + gap) * stretch


def lay_board(top: float) -> None:
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.object
    o.scale, o.location = (30, 14, BOARD), (0, top - 7, BOARD / 2)
    bpy.ops.object.transform_apply(scale=True)
    edge = o.modifiers.new("edge", "BEVEL")
    edge.width, edge.segments = .03, 3
    m = Material("board")
    along = m.node("ShaderNodeMapping")
    along.inputs["Scale"].default_value = (.35, 5, 5)
    m.put(m.where, along.inputs[0])
    grain = m.noise(1.6, 10, .65, along.outputs[0])
    m.put(m.mix(m.ramp(grain, .3, .72), colour("130E0B"), colour("3A261A")), m.surface.inputs["Base Color"])
    m.surface.inputs["Roughness"].default_value = .5
    m.bump(grain, .35, .03)
    o.data.materials.append(m.made)


def lay_cloth() -> None:
    bpy.ops.mesh.primitive_plane_add(size=60)
    m = Material("cloth")
    cloth = m.mix(m.ramp(m.noise(.35, 2), .1, .95), colour("1F3A41"), colour("305459"))
    cloth = m.mix(1., cloth, m.ramp(m.noise(30, 8, .85), .3, .72, grey(.45), grey(1.4)), "MULTIPLY")
    m.put(cloth, m.surface.inputs["Base Color"])
    m.surface.inputs["Roughness"].default_value, m.surface.inputs["Sheen Weight"].default_value = .95, .25
    m.bump(m.noise(55, 8, .85), 1., .035)
    bpy.context.object.data.materials.append(m.made)


def aim(o, at, target) -> None:
    o.location = at
    o.rotation_euler = (Vector(target) - Vector(at)).to_track_quat("-Z", "Y").to_euler()


def lamp(at, target, energy: float, size: float, tint) -> None:
    light = bpy.data.lights.new("lamp", "AREA")
    light.energy, light.size, light.color = energy, size, tint
    aim(link("lamp", light), at, target)


def main() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    random.seed(7)
    cover = json.loads((WORK / "prints.json").read_text())
    for tag, rings in json.loads((WORK / "outlines.json").read_text()).items():
        lay_piece(tag, rings, cover[tag])
    typeface, paint = bpy.data.fonts.load(str(WORK / "title.ttf")), plywood("title", paint=colour("E8D7AC"))
    lay_word(TITLE[0], TITLE_FOOT + LETTER + LINE_GAP, typeface, paint)
    lay_word(TITLE[1], TITLE_FOOT, typeface, paint)
    lay_board(TITLE_FOOT + 2 * LETTER + 2 * LINE_GAP)
    lay_cloth()

    lamp((-7.5, 6.5, 7.5), (0, -1.2, 0), 3100, 1.5, (1, .86, .68))      # a warm desk lamp, upper left
    lamp((9, -4, 9), (0, -2, 0), 340, 7, (.62, .78, 1))                 # and a cool window behind the reader
    scene.world = bpy.data.worlds.new("room")
    scene.world.use_nodes = True
    room = next(n for n in scene.world.node_tree.nodes if n.type == "BACKGROUND")
    room.inputs[0].default_value, room.inputs[1].default_value = (.5, .6, .7, 1), .12

    lens = bpy.data.cameras.new("camera")
    scene.camera = link("camera", lens)
    target, tilt, away = Vector((0, -1.63, 0)), math.radians(14), 26
    aim(scene.camera, target + Vector((0, -math.sin(tilt) * away, math.cos(tilt) * away)), target)
    lens.lens, lens.dof.use_dof, lens.dof.focus_distance, lens.dof.aperture_fstop = 92.5, True, away, .6

    scene.render.engine = "CYCLES"
    scene.cycles.samples, scene.cycles.use_denoising = int(ARGS[3]), True
    scene.render.resolution_x = scene.render.resolution_y = int(ARGS[2])
    scene.view_settings.view_transform, scene.view_settings.look = "AgX", "AgX - Medium High Contrast"
    scene.view_settings.exposure = .27
    scene.render.filepath = ARGS[1]
    if len(ARGS) > 4:
        bpy.ops.file.pack_all()
        bpy.ops.wm.save_as_mainfile(filepath=ARGS[4], compress=True)
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()
