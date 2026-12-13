"""Mating shell faces and separate internal speaker installation views."""

import math
from pathlib import Path

import bpy as b
from amp_studio import terminal
from amplifier import CENTRES, PCB, SEAT, X


def arrange(
    root, camera, shells, view, ink, metal, fonts, mat, cube, light, aim, piglet=False
):
    scene = b.context.scene
    for obj in list(scene.objects):
        if obj != camera:
            obj.hide_render = True
    scene.render.resolution_y = round(scene.render.resolution_x * 0.488)
    scene.world.node_tree.nodes["Background"].inputs[0].default_value = (
        0.35,
        0.42,
        0.52,
        1,
    )
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 472
    camera.location = (0, -700, 52)
    aim(camera, (0, 18, 0))
    rubber = mat("Magnet pad", (0.10, 0.18, 0.20))
    accent = mat("Strap", (0.07, 0.34, 0.39))
    baffle = mat("Baffle", (0.14, 0.19, 0.28))
    copper = mat("Breakout", (0.25, 0.06, 0.35))
    cabinet = mat("Background", (0.009, 0.018, 0.046))
    driver = mat("Basket", (0.048, 0.060, 0.083), 0.35, 0, 0.38)
    cube((0, 90, 0), (800, 1, 440), cabinet)
    white = mat("White text", (0.92, 0.94, 1), 0.6, 0.8)
    mint = mat("Caption text", (0.35, 0.95, 0.88), 0.6, 0.8)

    def mesh(file, loc, material):
        b.ops.wm.stl_import(filepath=str(root / ".vendor" / Path(file)))
        obj = b.context.object
        obj.location = loc
        obj.data.materials.append(material)
        b.ops.object.shade_smooth_by_angle(angle=0.52)

    def label(x, z, size, words, material):
        font = b.data.curves.new(words, "FONT")
        font.font = fonts[1 if size > 8 else 0]
        font.body = words
        font.align_x = font.align_y = "CENTER"
        font.size = size
        obj = b.data.objects.new(words, font)
        scene.collection.objects.link(obj)
        obj.rotation_euler = camera.rotation_euler
        obj.location = (x, -10, z)
        obj.data.materials.append(material)

    def screw(x, y, z, r=3):
        b.ops.mesh.primitive_cylinder_add(
            vertices=40,
            radius=r,
            depth=2.4,
            location=(x, y - 1.2, z),
            rotation=(math.pi / 2, 0, 0),
        )
        b.context.object.data.materials.append(metal)
        for angle in (0.24, 1.81):
            cube((x, y - 2.44, z), (r * 1.3, 0.12, 0.72), ink).rotation_euler.y = angle

    if view == "amp":
        from amp_studio import demo

        return demo(
            root,
            camera,
            aim,
            mesh,
            label,
            mat,
            cube,
            screw,
            metal,
            ink,
            white,
            mint,
            light,
        )
    if view == "inside":
        from assembly66 import brass_insert

        # Face the two real seam planes towards the viewer, with tails together.
        camera.location = (0, -700, 0)
        aim(camera, (0, 0, 0))
        brass = mat("Brass", (0.98, 0.48, 0.035), 0.31, 0.15, 0.48)
        gold = mat("Gold lettering", (1, 0.61, 0.11), 0.6, 0.9)
        ring = mat("Registration rings", (0.018, 0.04, 0.10), 0.7)
        for body, x, heading, caption, colour in (
            (shells[1], -110, "Back half", "4 × Ø4.75 mm screw passages", mint),
            (
                shells[0],
                110,
                "Display half",
                "4 × M4 brass inserts installed flush",
                gold,
            ),
        ):
            body.hide_render = False
            body.location = (x, 0, 0)
            if x > 0:
                body.rotation_euler.z = math.pi
            centre = x + (4.5 if x > 0 else -4.5)
            label(centre, 98, 12, heading, white)
            label(centre, 84, 7.7, caption, colour)
            label(
                centre,
                -93,
                7.2,
                "2 × M2 brass inserts for the amplifier"
                if x < 0
                else "Ø5.8 × 6 mm pockets before insertion",
                white,
            )
            if x < 0:
                for z in CENTRES:
                    mesh("One/M2.stl", (x + X, SEAT, z), brass)
            for dx in (-35, 35):
                for z in (-35.5, 35.5) if piglet else (-37, 37):
                    if x > 0:
                        brass_insert(x + dx, 3, z, brass)
                    # Thin outlines float in front of the seam without filling holes.
                    for radius, width, material in [
                        (5.65, 0.55, ring),
                        (5.65, 0.32, colour),
                    ]:
                        b.ops.mesh.primitive_torus_add(
                            major_radius=radius,
                            minor_radius=width,
                            location=(x + dx, -2 if material == ring else -3, z),
                            rotation=(math.pi / 2, 0, 0),
                        )
                        b.context.object.data.materials.append(material)
            light((x - 60, -260, 85), 98, 155, (1, 0.87, 0.8), (x, 0, 0))
            light((x + 63, -155, -40), 30, 118, (0.66, 0.81, 1), (x, 42, 0))
        # The cradle enters from the seam at this slot. The pupil is around
        # the corner, so it cannot be seen from the direction of this view.
        arrow = 163 if piglet else 190
        label(arrow + 2, 63, 7.3, "OV5640 entry" if piglet else "Camera entry", white)
        for a, end in [
            ((arrow, 56), (arrow, 37)),
            ((arrow - 4, 41), (arrow, 37)),
            ((arrow + 4, 41), (arrow, 37)),
        ]:
            dx, dz = end[0] - a[0], end[1] - a[1]
            for y, width, colour in [(-4, 1.7, ring), (-6, 0.9, mint)]:
                bar = cube(
                    (a[0] + dx / 2, y, a[1] + dz / 2),
                    (width, 0.5, math.hypot(dx, dz)),
                    colour,
                )
                bar.rotation_euler.y = math.atan2(dx, dz)
        return

    shell = shells[1]
    offset = -15 if piglet else 0
    if piglet:
        camera.data.ortho_scale = 368
    for x in (-85, 92) if piglet else (-110, 116):
        obj = shell.copy()
        obj.hide_render = False
        obj.location = (x, 0, 0)
        scene.collection.objects.link(obj)
        direct = x < 0
        mesh(
            "One/GF0668.stl" if direct else "One/3968.stl",
            (x, offset, 0),
            driver,
        )
        for dx in (-26.1, 26.1):
            for z in (-26.1, 26.1):
                screw(x + dx, offset + (48 if direct else 46), z)
        if not direct:
            mesh("One/Adapter.stl", (x, offset, 0), baffle)
            mesh("One/Strap.stl", (x, offset, 0), accent)
            for dx in (-28, 28):
                screw(x + dx, offset + 15.5, 0)
            if not piglet:
                cube((x, 19.5, 0), (13, 2, 8), rubber, 0.6)
        if piglet or not direct:
            mesh("One/Amplifier.stl", (x, 0, 0), copper)
            terminal((x, 0, 0), mat, cube, metal, ink)
            for z in CENTRES:
                screw(x + X, SEAT - PCB, z, 1.85)
        label(
            x - 3,
            74 if piglet else 92,
            10 if piglet else 11,
            "Back half   /   66 mm GF0668"
            if direct
            else "Back half   /   40 mm Adafruit 3968",
            white,
        )
        label(
            x - 3,
            -74 if piglet else -94,
            7.7,
            (
                "Direct mount and amplifier"
                if piglet
                else "Four screws through the mounting ears"
            )
            if direct
            else (
                "Adapter, strap and amplifier"
                if piglet
                else "Adapter, padded strap and amplifier"
            ),
            mint,
        )
        light((x - 52, -255, 120), 108, 145, (1, 0.84, 0.74), (x, 40, 0))
        light((x + 63, -150, -42), 36, 127, (0.66, 0.81, 1), (x, 42, 0))
