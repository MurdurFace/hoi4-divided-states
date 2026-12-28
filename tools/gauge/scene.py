"""Build the brass gauge, or the bars, buttons and lamps that go with it, and render them. Runs in Blender (tools/make_gauge.py, make_bars.py, make_keys.py).

Arguments: the work folder, pixels per unit, samples, "body", "body_columbus", "bars", "keys" or the needle's readings with commas, and optionally a .blend file.
The dial's radius is one unit and its pin is at the origin; the camera looks straight down, so the game can turn a value into
a needle picture without any perspective."""
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

ARGS = sys.argv[sys.argv.index("--") + 1:]
WORK, SCALE, SAMPLES, WHAT = Path(ARGS[0]), int(ARGS[1]), int(ARGS[2]), ARGS[3]
WIDTH, TOP, FOOT = 2.48, 1.24, -.30             # what the camera sees, in units
# The bars: a dial laid out flat. One unit is 40 pixels of the panel, the scale runs from -1.25 to 1.25.
BAR_VIEW, BAR_HALF = (2.8, .5), (1.34, .215)
BAR_COLOURS = {"democratic": "2F62C4", "neutrality": "66665F", "fascism": "A85A20", "communism": "B0241C"}
BANDS = [(0, 40, "8E3B2C"), (40, 80, "C08A2E"), (80, 100, "4E7A46")]


def colour(code: str) -> list[float]:
    parts = [int(code[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4 for c in parts] + [1]


def link(name: str, data):
    o = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(o)
    return o


def material(name: str, code: str, metal: float, rough: float, wear: float = 0, dark: str = "3A2814"):
    """`wear`: how much of the darker colour lies in the grain."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    tree = m.node_tree
    s = next(n for n in tree.nodes if n.type == "BSDF_PRINCIPLED")
    s.inputs["Base Color"].default_value = colour(code)
    s.inputs["Metallic"].default_value, s.inputs["Roughness"].default_value = metal, rough
    if wear:
        where, noise, ramp, mix = (tree.nodes.new(k) for k in ("ShaderNodeTexCoord", "ShaderNodeTexNoise", "ShaderNodeValToRGB", "ShaderNodeMix"))
        noise.inputs["Scale"].default_value, noise.inputs["Detail"].default_value = 5, 9
        ramp.color_ramp.elements[0].position, ramp.color_ramp.elements[1].position = .42, .75
        ramp.color_ramp.elements[0].color, ramp.color_ramp.elements[1].color = (0, 0, 0, 1), (wear, wear, wear, 1)
        mix.data_type = "RGBA"
        first, second = [i for i in mix.inputs if i.type == "RGBA"]
        first.default_value, second.default_value = colour(code), colour(dark)
        tree.links.new(where.outputs["Object"], noise.inputs["Vector"])
        tree.links.new(noise.outputs[0], ramp.inputs[0])
        tree.links.new(ramp.outputs[0], mix.inputs[0])
        tree.links.new(next(o for o in mix.outputs if o.type == "RGBA"), s.inputs["Base Color"])
    return m


def arc(radius: float, start: float, end: float, steps: int = 96) -> list[tuple[float, float]]:
    return [(radius * math.cos(math.radians(start + (end - start) * i / steps)),
             radius * math.sin(math.radians(start + (end - start) * i / steps))) for i in range(steps + 1)]


def dome_shape(radius: float, foot: float, corner: float) -> list[tuple[float, float]]:
    """A half circle standing on a low box with round corners."""
    right = [(radius - corner + corner * math.cos(a), foot + corner + corner * math.sin(a)) for a in (math.radians(d) for d in range(-90, 1, 9))]
    return arc(radius, 0, 180) + [(-x, y) for x, y in reversed(right)] + right


def plate(name: str, rings: list, z: float, thick: float, bevel: float, mat):
    c = bpy.data.curves.new(name, "CURVE")
    c.dimensions, c.fill_mode = "2D", "BOTH"
    c.extrude, c.bevel_depth, c.bevel_resolution = thick, bevel, 4
    for ring in rings:
        line = c.splines.new("POLY")
        line.points.add(len(ring) - 1)
        line.use_cyclic_u = True
        for p, (x, y) in zip(line.points, ring):
            p.co = x, y, 0, 1
    o = link(name, c)
    o.location.z = z
    c.materials.append(mat)
    return o


def at(value: float) -> float:
    return math.pi * (1 - value / 100)


def tick(value: float, inner: float, outer: float, half: float, z: float, mat) -> None:
    a = at(value)
    along, across = Vector((math.cos(a), math.sin(a))), Vector((-math.sin(a), math.cos(a)))
    plate("tick", [[tuple(along * r + across * h) for r, h in ((inner, -half), (outer, -half), (outer, half), (inner, half))]], z, .002, 0, mat)


def numeral(text: str, x: float, y: float, size: float, z: float, mat) -> None:
    t = bpy.data.curves.new(text, "FONT")
    t.body, t.font, t.size, t.align_x, t.align_y, t.extrude = text, bpy.data.fonts["gauge"], size, "CENTER", "CENTER", .002
    t.materials.append(mat)
    link(text, t).location = x, y, z


def capitol(z: float, mat) -> None:
    """The dome of the Capitol, printed on the face above the pin."""
    k = .86                                                       # its width

    def bar(y0, y1, w0, w1=None):
        plate("dome", [[(-w0 * k, y0), (w0 * k, y0), ((w1 or w0) * k, y1), (-(w1 or w0) * k, y1)]], z, .001, 0, mat)
    foot = .19
    bar(foot, foot + .035, .30)
    bar(foot + .05, foot + .075, .25)
    for i in range(-4, 5):                                        # the columns of the drum
        plate("dome", [[((i * .052 - .013) * k, foot + .085), ((i * .052 + .013) * k, foot + .085), ((i * .052 + .013) * k, foot + .185), ((i * .052 - .013) * k, foot + .185)]], z, .001, 0, mat)
    bar(foot + .195, foot + .215, .245)
    plate("dome", [[(x * .205 * k, foot + .228 + y * .205) for x, y in arc(1, 0, 180, 40)]], z, .001, 0, mat)
    bar(foot + .425, foot + .50, .038)
    bar(foot + .50, foot + .575, .022, .006)


def statehouse(z: float, mat) -> None:
    """The Ohio Statehouse at Columbus: columns across the front and, above them, a drum with windows under a low cone. It has no dome."""
    def block(x0, x1, y0, y1):
        plate("house", [[(x0, y0), (x1, y0), (x1, y1), (x0, y1)]], z, .001, 0, mat)
    foot = .19
    block(-.34, .34, foot, foot + .032)
    for i in range(8):                                            # the columns of the west front
        x = -.2625 + i * .075
        block(x - .017, x + .017, foot + .045, foot + .175)
    block(-.32, .32, foot + .188, foot + .235)
    block(-.145, .145, foot + .248, foot + .272)
    for i in range(6):                                            # the piers of the drum, with windows between them
        x = -.1125 + i * .045
        block(x - .014, x + .014, foot + .272, foot + .385)
    block(-.145, .145, foot + .385, foot + .415)
    plate("house", [[(-.158, foot + .428), (.158, foot + .428), (.035, foot + .505), (-.035, foot + .505)]], z, .001, 0, mat)
    block(-.012, .012, foot + .505, foot + .56)


def needle(value: float, steel, brass) -> None:
    a = at(value)
    along, across = Vector((math.cos(a), math.sin(a))), Vector((-math.sin(a), math.cos(a)))
    shape = [(-.10, .044), (.10, .040), (.80, .012), (.90, 0), (.80, -.012), (.10, -.040), (-.10, -.044)]
    plate("needle", [[tuple(along * r + across * h) for r, h in shape]], .16, .008, .008, steel)
    for radius, z, mat in ((.105, .175, brass), (.045, .20, steel)):
        plate("pin", [arc(radius, 0, 360, 64)[:-1]], z, .012, .014, mat)


def oblong(w: float, h: float, r: float) -> list[tuple[float, float]]:
    return [(sx * (w - r) + r * math.cos(math.radians(turn + a)), sy * (h - r) + r * math.sin(math.radians(turn + a)))
            for sx, sy, turn in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for a in range(0, 91, 9)]


def strip(x0: float, x1: float, y0: float, y1: float, z: float, mat) -> None:
    plate("strip", [[(x0, y0), (x1, y0), (x1, y1), (x0, y1)]], z, .001, 0, mat)


def along_bar(value: float) -> float:
    return -1.25 + value / 40


def bars(brass, face, ink, steel) -> None:
    """The empty bar, a full one in each colour, the needle at 50 and the mark at 50. tools/make_bars.py puts the readings together."""
    w, h = BAR_HALF
    plate("face", [oblong(w - .01, h - .01, .05)], 0, .004, 0, face)
    plate("bezel", [oblong(w, h, .06), oblong(w - .035, h - .035, .035)], .05, .035, .016, brass)
    for v in range(0, 101, 5):
        strip(along_bar(v) - .007, along_bar(v) + .007, .06 if v % 25 == 0 else .095 if v % 10 == 0 else .125, .17, .010, ink)
    strip(-1.28, 1.28, -.012, -.002, .010, ink)
    render("bar_empty.png")
    for name, code in BAR_COLOURS.items():
        strip(-1.28, 1.28, -.165, -.02, .006, material("band", code, 0, .55, .15))
        render(f"bar_{name}.png")
        bpy.data.objects.remove(bpy.context.scene.collection.objects[-1])
    for o in list(bpy.context.scene.collection.objects):
        if o.type == "CURVE":
            bpy.data.objects.remove(o)
    plate("needle", [[(-.026, -.17), (.026, -.17), (.010, .17), (-.010, .17)]], .10, .008, .006, steel)
    render("bar_needle.png")
    bpy.data.objects.remove(bpy.context.scene.collection.objects[-1])
    strip(-.022, .022, -.165, .17, .013, material("mark", "8E2B20", 0, .5))
    render("bar_mark.png")


KEYS = {"key": "2C2B26", "key_run": "5A4012"}                 # the ground of a button, ready and running
LAMPS = {"lamp_on": ("D07A08", .10), "lamp_off": ("2A2A28", 0)}


def keys(brass) -> None:
    """The buttons and lamps of the panel Affairs of State, in panel pixels: 114 x 24 and 16 x 16 (drawn at 24 x 24)."""
    def shot(name: str, w: int, h: int) -> None:
        bpy.context.scene.camera.data.ortho_scale = w / 40
        bpy.context.scene.render.resolution_x, bpy.context.scene.render.resolution_y = round(w / 40 * SCALE), round(h / 40 * SCALE)
        render(f"{name}.png")
        for o in list(bpy.context.scene.collection.objects):
            if o.type in ("CURVE", "MESH"):
                bpy.data.objects.remove(o)
    for (name, code), wide in [(x, y) for x in KEYS.items() for y in (114, 84)]:
        name, w, h = name if wide == 114 else name.replace("key", "key_small"), wide / 80 - .02, .28
        plate("ground", [oblong(w - .02, h - .02, .05)], .02, .01, .008, material(name, code, 0, .5, .2, "0A0A0A"))
        plate("rim", [oblong(w, h, .06), oblong(w - .022, h - .022, .045)], .04, .015, .008, brass)
        shot(name, wide, 24)
    for name, (code, glow) in LAMPS.items():
        glass = material(name, code, 0, .08)
        s = next(n for n in glass.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        s.inputs["Coat Weight"].default_value, s.inputs["Emission Strength"].default_value = 1, glow
        s.inputs["Emission Color"].default_value = colour(code)
        plate("ring", [arc(.26, 0, 360, 64)[:-1], arc(.185, 0, 360, 64)[:-1]], .05, .04, .018, brass)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.2, location=(0, 0, .02))
        bpy.context.object.scale = 1, 1, .55
        bpy.context.object.data.materials.append(glass)
        bpy.ops.object.shade_smooth()
        shot(name, 24, 24)


def lamp(at_, energy: float, size: float, tint) -> None:
    light = bpy.data.lights.new("lamp", "AREA")
    light.energy, light.size, light.color = energy, size, tint
    o = link("lamp", light)
    o.location = at_
    o.rotation_euler = (-Vector(at_)).to_track_quat("-Z", "Y").to_euler()


def render(name: str) -> None:
    bpy.context.scene.render.filepath = str(WORK / name)
    bpy.ops.render.render(write_still=True)


EMBLEMS = {"body": capitol, "body_columbus": statehouse}              # the faces of the gauge: Washington's and Columbus's


def main() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    if WHAT not in ("bars", "keys"):
        bpy.data.fonts.load(str(WORK / "gauge.ttf")).name = "gauge"
    brass = material("brass", "C2A468", 1, .33, .6, "4B3A22")
    trim = material("trim", "DCC48C", 1, .2, .2, "5A4628")
    face = material("face", "F0E2B8", 0, .55, .28, "B0925A")
    ink, faint = material("ink", "2A2119", 0, .7), material("faint", "A08A62", 0, .8)
    steel = material("steel", "20242B", .85, .3)

    if WHAT in EMBLEMS:
        plate("face", [dome_shape(1.09, -.15, .03)], 0, .004, 0, face)
        plate("bezel", [dome_shape(1.18, -.235, .07), dome_shape(1.07, -.135, .03)], .06, .05, .028, brass)
        plate("lip", [dome_shape(1.085, -.150, .035), dome_shape(1.055, -.120, .03)], .13, .008, .012, trim)
        for start, end, code in BANDS:
            band = material("band", code, 0, .6, .25, "5A4630")
            plate("band", [arc(.985, 180 - 1.8 * start, 180 - 1.8 * end) + arc(.915, 180 - 1.8 * end, 180 - 1.8 * start)], .006, .001, 0, band)
        for v in range(0, 101, 5):
            tick(v, .85 if v % 10 == 0 else .88, .985, .008 if v % 10 == 0 else .005, .010, ink)
        for v in (40, 80):
            tick(v, .80, 1.0, .017, .013, ink)
            numeral(str(v), .655 * math.cos(at(v)), .655 * math.sin(at(v)), .235, .010, ink)
        numeral("0", -.73, .07, .19, .010, ink)
        numeral("100", .64, .07, .19, .010, ink)
        EMBLEMS[WHAT](.008, faint)
        for x in (-1.09, 1.09):
            plate("screw", [[(x + px, -.165 + py) for px, py in arc(.036, 0, 360, 32)[:-1]]], .15, .006, .008, trim)

    lamp((-2.5, 3.2, 4.0), 230, 1.6, (1, .90, .74))
    lamp((3.4, 1.0, 3.2), 45, 2.5, (.72, .84, 1))
    lamp((0, -3.5, 2.4), 28, 3, (1, .85, .65))
    scene.world = bpy.data.worlds.new("room")
    scene.world.use_nodes = True
    room = next(n for n in scene.world.node_tree.nodes if n.type == "BACKGROUND")
    room.inputs[0].default_value, room.inputs[1].default_value = (.62, .60, .55, 1), .75

    lens = bpy.data.cameras.new("camera")
    scene.camera = link("camera", lens)
    view = BAR_VIEW if WHAT == "bars" else (WIDTH, TOP - FOOT)
    lens.type, lens.ortho_scale = "ORTHO", view[0]
    scene.camera.location = 0, 0 if WHAT in ("bars", "keys") else (TOP + FOOT) / 2, 6
    scene.render.engine = "CYCLES"
    scene.cycles.samples, scene.cycles.use_denoising = SAMPLES, True
    scene.render.film_transparent = True
    scene.render.resolution_x, scene.render.resolution_y = round(view[0] * SCALE), round(view[1] * SCALE)
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.threads_mode, scene.render.threads = "FIXED", 6            # leave room for a game that is running
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
    if WHAT == "keys":
        keys(brass)
        return
    if WHAT == "bars":
        bars(brass, face, ink, steel)
        return
    if WHAT in EMBLEMS:
        if len(ARGS) > 4:
            needle(34, steel, trim)
            bpy.ops.file.pack_all()
            bpy.ops.wm.save_as_mainfile(filepath=ARGS[4], compress=True)
            for o in [o for o in scene.collection.objects if o.name.startswith(("needle", "pin"))]:
                bpy.data.objects.remove(o)
        render(f"{WHAT}.png")
        return
    for value in map(float, WHAT.split(",")):
        needle(value, steel, trim)
        render(f"needle_{value:05.1f}.png")
        for o in [o for o in scene.collection.objects if o.name.startswith(("needle", "pin"))]:
            bpy.data.objects.remove(o)


main()
