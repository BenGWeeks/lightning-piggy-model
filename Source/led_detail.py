"""Enlarged diffuser and schematic two-wire J3 harness for the exploded view."""

import math
from pathlib import Path

import bpy as b
from mathutils import Quaternion


def detail(camera, pos, write, mat, cube, light, ink, metal):
    orientation = camera.rotation_euler.to_quaternion()
    divider = mat("Divider LED", (0.06, 0.14, 0.30), 0.6, 0.7)
    cube(pos(0, -375, 530), (800, 1, 1), divider).rotation_euler = camera.rotation_euler
    write(0, -397, "Optional red eye   /   grille side   /   enlarged detail")
    red = mat("Red lens", (0.87, 0.006, 0.008), 0.33, 0.28)
    yellow = mat("Signal", (1, 0.61, 0.012), 0.43, 0.28)
    jacket = mat("Ground insulation", (0.07, 0.087, 0.12), 0.46)
    gold = mat("Header pins", (1, 0.61, 0.10), 0.32, 0.14, 0.54)
    body = mat("Resistor", (0.83, 0.58, 0.30))
    brown = mat("Brown band", (0.21, 0.04, 0.008))
    # Load the actual printed part. Orient the open flange towards the LED.
    path = Path(__file__).resolve().parents[1] / "One/LED/Print/RedEye.stl"
    b.ops.wm.stl_import(filepath=str(path))
    part = b.context.object
    part.rotation_mode = "QUATERNION"
    part.rotation_quaternion = orientation @ Quaternion((0, 1, 0), math.radians(-116))
    part.scale = (5.5,) * 3
    part.location = pos(-278, -456, 1280)
    part.data.materials.append(red)
    b.ops.object.shade_smooth_by_angle(angle=0.56)

    # The rest is illustrative. Separate the joints so the two paths are visible.
    def rod(start, stop, y, radius, material):
        b.ops.mesh.primitive_cylinder_add(
            vertices=48,
            radius=radius,
            depth=stop - start,
            location=pos((start + stop) / 2, y, 1280),
        )
        obj = b.context.object
        obj.rotation_mode = "QUATERNION"
        obj.rotation_quaternion = orientation @ Quaternion((0, 1, 0), math.pi / 2)
        obj.data.materials.append(material)
        obj.modifiers.new("Edges", "BEVEL").width = min(0.45, radius / 4)

    b.ops.mesh.primitive_uv_sphere_add(radius=16, location=pos(-218, -456, 1280))
    b.context.object.data.materials.append(red)
    rod(-218, -185, -456, 16, red)
    rod(-187, -178, -456, 20, red)
    rod(-178, -132, -443, 2.5, metal)
    rod(-178, -125, -469, 2.5, metal)
    rod(-140, 55, -443, 4.1, yellow)
    rod(-133, 259, -469, 4.1, jacket)
    rod(48, 181, -443, 2.1, metal)
    rod(79, 148, -443, 10, body)
    for x, band in [(85, brown), (96, ink), (107, red), (137, gold)]:
        rod(x, x + 5, -443, 10.3, band)
    rod(172, 259, -443, 4.1, yellow)
    for y in [-443, -469]:
        rod(255, 288, y, 3, metal)
        rod(305, 366, y, 3, gold)
        plug = cube(pos(296, y, 1280), (24, 26, 23), jacket, 2)
        plug.rotation_euler = camera.rotation_euler
    for x, name, sub in [
        (-314, "Diffuser", "RedEye · print separately"),
        (-201, "3 mm LED", "Red · Adafruit 4202"),
        (-45, "Insulated pair", "Yellow +  /  black return"),
        (113, "1 kΩ resistor", "In series with anode"),
        (304, "J3 plug", "39 · GPIO48   /   40 · GND"),
    ]:
        write(x, -516, name)
        write(x, -532, sub, True)
    light(pos(-210, -440, 1010), 130, 300, (1, 0.88, 0.80), pos(-180, -456, 1280))
    light(pos(215, -400, 1000), 125, 310, (0.82, 0.92, 1), pos(150, -456, 1280))
