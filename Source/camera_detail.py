"""Enlarged optional eye assembly. Only the carrier and key come from CAD."""

import math
from pathlib import Path

import bpy as b
from mathutils import Vector


def detail(camera, pos, write, mat, cube, light, ink):
    scene = b.context.scene
    scene.render.resolution_y = round(scene.render.resolution_x * 0.68)
    rotation = camera.rotation_euler.to_quaternion()
    root = Path(__file__).resolve().parents[1] / ".vendor" / "One"
    navy = mat("Carrier", (0.055, 0.11, 0.21))
    lock = mat("Sliding key", (0.06, 0.36, 0.72))
    glass = mat("Lens glass", (0.03, 0.28, 0.39), 0.12, 0, 0.5)
    flex = mat("Flex", (0.89, 0.31, 0.04))
    contact = mat("Contacts", (1.0, 0.67, 0.14), 0.24, 0, 0.45)
    board = mat("Coupler", (0.05, 0.42, 0.31))
    pale = mat("Cable", (0.82, 0.87, 0.98))
    blue = mat("Stiffener", (0.06, 0.23, 0.96))
    line = mat("Divider", (0.06, 0.14, 0.3), 0.6, 0.7)
    cube(pos(0, -183, 530), (800, 1, 1), line).rotation_euler = camera.rotation_euler
    write(0, -205, "Optional eye camera   /   enlarged detail")
    scale = 4
    for name, x, centre, material in (
        ("Key", -314, (-79.65, -19.1975, 28.397), lock),
        ("Cradle", -34, (-90.55, -31.395, 28.397), navy),
    ):
        b.ops.wm.stl_import(filepath=str(root / (name + ".stl")))
        obj = b.context.object
        obj.scale = (scale,) * 3
        obj.location = pos(x, -272, 1300) - scale * Vector(centre)
        obj.data.materials.append(material)

    # Sensor trial envelope with the optic facing the snout and the short flex down.
    origin = pos(-153, -248, 1300)

    def block(centre, size, material):
        cube(origin + Vector(centre) * scale, Vector(size) * scale, material, 0.24)

    block((1.6, 0, 0), (2, 8, 8), ink)
    for x, radius, depth, material in [
        (-0.9, 3.1, 3, ink),
        (-2.5, 2.15, 0.2, glass),
    ]:
        b.ops.mesh.primitive_cylinder_add(
            vertices=64,
            radius=scale * radius,
            depth=scale * depth,
            location=origin + Vector((scale * x, 0, 0)),
            rotation=(0, math.pi / 2, 0),
        )
        b.context.object.data.materials.append(material)
    block((2.4, 0, -9), (0.16, 8, 12), flex)
    for i in range(15):
        block((2.3, (i - 7) * 0.5, -13.5), (0.05, 0.3, 3), contact)

    origin = pos(112, -270, 1300)
    block((1.7, 0, 0), (1, 15, 13), board)
    for sign in (-1, 1):
        block((-0.5, 0, sign * 3.7), (3.4, 13, 4), pale)
        block((-1.9, 0, sign * 4.7), (0.8, 10, 1.1), ink)

    # Show the extension laid out separately, with illustrative stiffeners.
    def strip(x, y, z, w, h, material):
        cube(
            pos(x, y, 1250 - z), (w, h, 0.3), material
        ).rotation_euler = camera.rotation_euler

    strip(289, -270, 0, 180, 14.4, pale)
    for sign in (-1, 1):
        strip(289 + sign * 83, -270, 0.4, 14, 14.4, blue)
        for i in range(15):
            strip(289 + sign * 86.5, -270 + (i - 7) * 0.9, 0.8, 7, 0.58, contact)
    for x, name, sub in [
        (-314, "Sliding key", "Printed retainer"),
        (-153, "OV5647", "Illustrative sensor"),
        (-34, "Cradle", "Printed eye mount"),
        (112, "Flex coupler", "Trial size"),
        (289, "100 mm extension", "15 contacts · trial length"),
    ]:
        write(x, -333, name)
        write(x, -349, sub, True)
    light(pos(-20, -220, 980), 175, 320, (0.88, 0.93, 1), pos(0, -270, 1300))
    camera.location += rotation @ Vector((0, -88, 0))
