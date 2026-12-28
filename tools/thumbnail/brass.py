"""Black steel, brass lines and screws for the scenes on the thumbnail's desk (tools/promo/scene.py, leagues.py)."""
import math
import random

import bpy

import scene as desk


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
