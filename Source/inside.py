"""View the two possible assemblies through the open seam of the same back."""

import math
from pathlib import Path

import bpy as b


def arrange(root, camera, shell, pink, ink, metal, fonts, mat, cube, light, aim):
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

    for x in (-110, 116):
        obj = shell.copy()
        obj.hide_render = False
        obj.location = (x, 0, 0)
        scene.collection.objects.link(obj)
        direct = x < 0
        mesh(
            "GF0668.stl" if direct else "3968.stl",
            (x, -11 if direct else -17.5, 0),
            driver,
        )
        for dx in (-26.1, 26.1):
            for z in (-26.1, 26.1):
                screw(x + dx, 48 if direct else 46, z)
        if not direct:
            mesh("One/Adapter.stl", (x, 0, 0), baffle)
            mesh("One/Strap.stl", (x, 0, 0), accent)
            mesh("One/Amplifier.stl", (x, 0, 0), copper)
            for dx in (-28, 28):
                screw(x + dx, 15.5, 0)
            for dx in (46.15, 58.85):
                screw(x + dx, 7.43, -8.49, 1.85)
            cube((x, 19.5, 0), (13, 2, 8), rubber, 0.6)
        label(
            x - 3,
            92,
            11,
            "66 mm   /   Same Sky GF0668" if direct else "40 mm   /   Adafruit 3968",
            white,
        )
        label(
            x - 3,
            -94,
            7.7,
            "Four screws through the mounting ears"
            if direct
            else "Adapter, padded strap and amplifier",
            mint,
        )
        light((x - 52, -255, 120), 108, 145, (1, 0.84, 0.74), (x, 40, 0))
        light((x + 63, -150, -42), 36, 127, (0.66, 0.81, 1), (x, 42, 0))
