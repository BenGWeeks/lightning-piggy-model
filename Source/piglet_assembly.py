"""Exploded Piglet and enlarged OV5640 eye, in assembly coordinates (mm)."""

import math

import bpy as b
from amp_studio import terminal
from amplifier import CENTRES, X
from assembly66 import callouts, shell_hardware, speaker_inserts
from mathutils import Matrix, Vector
from speaker_mount import HALF


def arrange(root, camera, fonts, mesh, mat, cube, ink, glass, pink, rubber):
    scene = b.context.scene
    scene.render.resolution_y = round(scene.render.resolution_x * 0.61)
    camera.location = (-980, 840, 223)
    camera.rotation_euler = (-camera.location).to_track_quat("-Z", "Y").to_euler()
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 820
    camera.data.shift_y = -0.077
    pos, write, _, label = callouts(camera, fonts)
    base = root / ".vendor/Piglet"
    yellow = mat("Lemon", (0.88, 0.70, 0.001))
    steel = mat("Steel", (0.54, 0.62, 0.76), 0.27, 0, 0.48)
    graphite = mat("Driver", (0.066, 0.077, 0.105), 0.37, 0, 0.35)
    copper = mat("Flex", (0.92, 0.35, 0.04))
    blue = mat("Key", (0.06, 0.44, 0.87))
    slate = mat("Socket tray", (0.125, 0.24, 0.45))
    for side, offset in (("Back", 289), ("Display", -234)):
        for name, paint in (("Pink", pink), ("Yellow", yellow)):
            mesh(base / "Bolt" / (side + name + ".stl"), paint).location.y = offset
    pupil = mesh(root / "One/Print/Pupil.stl", ink)
    pupil.rotation_euler.y = -math.pi / 2
    pupil.location = (-116, 312, 22)
    shell_hardware(True, ink, half_pitch=35.5)
    speaker_inserts()
    for name, paint in (
        ("glass", glass),
        ("board", mat("S3 board", (0.024, 0.25, 0.21))),
        ("headers", steel),
        ("bits", graphite),
    ):
        obj = mesh(base / (name + ".stl"), paint)
        obj.matrix_world = Matrix(
            ((0, -1, 0, -1.49), (0, 0, -1, -440.4), (1, 0, 0, 0), (0, 0, 0, 1))
        )
    mesh(root / ".vendor/One/GF0668.stl", graphite).location.y = 63
    mesh(
        root / ".vendor/One/Amplifier.stl", mat("Amplifier", (0.5, 0.10, 0.69))
    ).location = (0, 68, -48)
    terminal((0, 68, -48), mat, cube, steel, ink)

    def cone(x, y, z, bottom, top, length):
        b.ops.mesh.primitive_cone_add(
            vertices=32,
            radius1=bottom,
            radius2=top,
            depth=length,
            location=(x, y, z),
            rotation=(-math.pi / 2, 0, 0),
        )
        b.context.object.data.materials.append(steel)

    for z in CENTRES:
        mesh(root / ".vendor/One/M2.stl", b.data.materials["Brass"]).location = (
            X,
            112,
            z - 48,
        )
        cone(X, 55, z - 48, 1, 1, 6)
        cone(X, 51.2, z - 48, 1.9, 1.9, 1.6)
    for x in (-20.89, 21.31):
        for z in (-14.5, 14.5):
            cone(x, -80.5, z, 1, 1, 3)
            cone(x, -78.5, z, 1, 2, 1)
    for x in (-26.1, 26.1):
        for z in (-26.1, 26.1):
            cone(x, 14, z, 1.5, 1.5, 10)
            cone(x, 8, z, 2.9, 2.9, 2)

    # Diagram only. Leave slack for the exploded offsets between the tabs and amplifier.
    red = mat("Speaker positive", (0.98, 0.04, 0.025), 0.4, 0.3)
    for sign, paint in ((1, red), (-1, graphite)):
        lead = b.data.curves.new("Speaker pair", "CURVE")
        lead.dimensions = "3D"
        lead.bevel_depth = 0.86
        line = lead.splines.new("BEZIER")
        points = [
            (32, 97, sign * 8),
            (41, 95, sign * 6 - 6),
            (44 + sign, 79, -25),
            (46 + sign, 73, -45),
            (42, 79, -63 + sign * 1.75),
        ]
        line.bezier_points.add(len(points) - 1)
        for point, xyz in zip(line.bezier_points, points, strict=True):
            point.co = xyz
            point.handle_left_type = point.handle_right_type = "AUTO"
        lead.materials.append(paint)
        scene.collection.objects.link(b.data.objects.new(lead.name, lead))
    start = set(scene.objects)
    # Separate the two tray halves around the nominal CAB0909 flange.
    for name, offset in (("Lower", -14), ("Upper", 14)):
        mesh(base / (name + ".stl"), slate).location = (0, -85, 78 + offset)
    cube((58.6, -85, 86.598), (6, 24.6, 8.6), ink, 1.7)
    cube((45, -85, 86.598), (22, 13, 9), ink, 1.9)
    cube((78, -85, 86.598), (27, 14, 8), rubber, 2.2)
    cube((60, -85, 86.598), (10, 8.4, 3), steel, 1.1)
    cube((12, -164, 85), (14, 13.4, 11.6), ink, 1.6)
    cube((3, -164, 85), (7, 8.4, 2.8), steel, 1)
    cord = b.data.curves.new("Illustrative extension", "CURVE")
    cord.dimensions = "3D"
    cord.bevel_depth = 2.5
    cord.bevel_resolution = 5
    points = [
        (35, -85, 86.6),
        (5, -85, 86.6),
        (-7, -104, 83),
        (8, -127, 80),
        (13, -146, 82),
        (13, -158, 85),
    ]
    spline = cord.splines.new("BEZIER")
    spline.bezier_points.add(len(points) - 1)
    for pt, p in zip(spline.bezier_points, points, strict=True):
        pt.co = p
        pt.handle_left_type = pt.handle_right_type = "AUTO"
    cord.materials.append(ink)
    scene.collection.objects.link(b.data.objects.new(cord.name, cord))
    for part in set(scene.objects) - start:
        part.location.z -= 29
    write(0, 158, "P1 ROBOTECHY — Piglet    /    2-inch ESP32-S3")
    label(-345, 89, "Shell screws", "4 × M4 × 50 mm", (-35, 484, 35.5))
    label(-257, 107, "Back half", "Integral grille", (0, 338, 20))
    label(-159, 111, "Speaker inserts", "4 × M3 × 5.7 mm", (HALF, 166, HALF))
    label(-66, 99, "66 mm speaker", "Same Sky GF0668", (0, 111, 22))
    label(21, 122, "Socket trays", "Two printed halves", (57, -85, 75))
    label(124, 127, "USB-C extension", "CAB0909", (12, -164, 56))
    label(224, 135, "Display half", "Camera eye", (-64, -257, 22))
    label(340, 127, "Waveshare 2-C", "2-inch touchscreen", (0, -440, 10))
    label(-198, -120, "Amp inserts", "2 × M2 × 4 mm", (X, 113, -69.35))
    label(-105, -130, "MAX98357A", "2 × M2 × 6 screws", (X, 52, -69.35))
    label(-196, 59, "Black pupil", "Grille side", (-116, 312, 22))
    label(-20, -109, "Speaker screws", "4 × M3 × 10 mm", (26.1, 8, -26.1))
    label(88, -123, "Display screws", "4 × M2 × 4 mm", (-20.89, -78, -14.5))
    label(186, -101, "Shell inserts", "4 × M4 · Ø6 × 6 mm", (-35, -150, -35.5))

    # Use the supplier camera and the actual short key in an enlarged detail.
    cube(pos(0, -157, 525), (755, 1, 1), slate).rotation_euler = camera.rotation_euler
    write(0, -179, "Optional OV5640 eye    /    4× detail")
    for part, paint, centre, x, title, sub in (
        ("Key", blue, (-53, -15, 22), -244, "Sliding key", "Install last"),
        ("Camera", graphite, (-63, -23, 17), -10, "Waveshare OV5640", "2-C kit camera"),
        ("Cradle", slate, (-64, -23, 22), 229, "Cradle", "Lens towards snout"),
    ):
        obj = mesh(base / (part + ".stl"), paint)
        obj.scale = (4, 4, 4)
        obj.location = pos(x, -232, 1300) - 4 * Vector(centre)
        if part == "Camera":
            obj.data.materials.append(copper)
            obj.data.materials.append(glass)
            for f in obj.data.polygons:
                if f.center.z < 16:
                    f.material_index = 1
                elif f.center.x < -66.3:
                    f.material_index = 2
        write(x + 104, -227, title)
        write(x + 104, -244, sub, True)
