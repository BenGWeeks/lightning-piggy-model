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
    scene.render.resolution_y = round(scene.render.resolution_x * 0.99)
    camera.location = (-980, 840, 223)
    camera.rotation_euler = (-camera.location).to_track_quat("-Z", "Y").to_euler()
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 820
    camera.data.shift_y = -0.267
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
    label(-221, -127, "Amp inserts", "2 × M2 × 4 mm", (X, 113, -69.35))
    label(-115, -130, "MAX98357A", "2 × M2 × 6 screws", (X, 52, -69.35))
    label(-196, 59, "Black pupil", "Grille side", (-116, 312, 22))
    label(-20, -109, "Speaker screws", "4 × M3 × 10 mm", (26.1, 8, -26.1))
    label(88, -123, "Display screws", "4 × M2 × 4 mm", (-20.89, -78, -14.5))
    label(186, -101, "Shell inserts", "4 × M4 · Ø6 × 6 mm", (-35, -150, -35.5))

    # Use the supplier camera and the actual short key in an enlarged detail.
    cube(pos(0, -157, 525), (755, 1, 1), slate).rotation_euler = camera.rotation_euler
    write(
        0,
        -179,
        "Camera only    /    OV5640 eye at 4×    ·    Leave amplifier unplugged",
    )
    for part, paint, centre, x, title, sub in (
        ("Key", blue, (-53, -15, 22), -244, "Sliding key", "Install last"),
        ("Camera", graphite, (-63, -23, 17), -10, "Waveshare OV5640", "2-C kit camera"),
        ("Cradle8", slate, (-64, -23, 22), 229, "8° cradle", "Trial insert"),
    ):
        file = (
            root / "Piglet/Camera/Cradle8.stl"
            if part == "Cradle8"
            else base / (part + ".stl")
        )
        obj = mesh(file, paint)
        obj.scale = (4, 4, 4)
        obj.location = pos(x, -232, 1300) - 4 * Vector(centre)
        pivot = Vector((-68.05, -23, 22))
        if part == "Cradle8":
            obj.rotation_euler.y = math.pi / 2
            obj.location += 4 * pivot
        if part == "Camera":
            obj.rotation_euler.x = math.radians(8)
            obj.location += 4 * (pivot - obj.rotation_euler.to_matrix() @ pivot)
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

    # Keep the seal and isolators visibly separate from the speaker and inserts.
    def ring(x, z, outer, inner, thick):
        verts, faces = [], []
        for i in range(80):
            a = math.tau * i / 80
            for r, dy in [(outer, -1), (outer, 1), (inner, 1), (inner, -1)]:
                verts.append(
                    (x + r * math.cos(a), 139 + dy * thick / 2, z + r * math.sin(a))
                )
            for j in range(4):
                k, n = (j + 1) % 4, (i + 1) % 80
                faces.append((4 * i + j, 4 * i + k, 4 * n + k, 4 * n + j))
        data = b.data.meshes.new("Rim seal" if x == 0 else "Ear washer")
        data.from_pydata(verts, [], faces)
        data.materials.append(graphite)
        scene.collection.objects.link(b.data.objects.new(data.name, data))

    ring(0, 0, 32, 30.1, 2)
    for x in (-HALF, HALF):
        for z in (-HALF, HALF):
            ring(x, z, 4, 1.5, 3)
    label(-128, 59, "Rim seal", "4 washers", (-HALF, 139, HALF))

    def block(x, y, w, h, paint, depth=1000):
        o = cube(pos(x, y, depth), (w, h, 1), paint, min(w, h, 1) * 0.35)
        o.rotation_euler = camera.rotation_euler

    # Face-on schematic, deliberately separate from the four-times camera detail.
    cream = mat("Ribbon", (0.82, 0.85, 0.94), 0.4, 0.2)
    gold = mat("Finger", (1, 0.55, 0.07), 0.4, 0.3)
    block(-337, -321, 32, 52, slate)
    for x in (-350, -324):
        block(x, -321, 9, 52, cream, 997)
        block(x, -321, 6, 36, graphite, 994)
    block(-224, -321, 130, 32, cream)
    for side in (-1, 1):
        for pin in range(24):
            block(-224 + side * 57, -321 + (pin - 11.5) * 1.28, 15, 0.8, gold, 997)
    write(94, -304, "Adafruit 4524 + 24-way Type A ribbon    /    Trial parts")
    write(
        94,
        -322,
        "Use the 8° insert for clearance. The standard cradle holds the camera upright.",
        True,
    )
    write(
        94,
        -338,
        "Check fit, contact faces and pin order before powering the camera.",
        True,
    )

    block(0, -361, 755, 1, slate)
    write(0, -382, "Sound only    /    Disconnect the camera from J1")
    # Diagram of the two removable plugs. Wire colours are illustrative.
    block(-167, -437, 63, 65, b.data.materials["Amplifier"])
    block(-147, -437, 18, 35, blue, 997)
    for y in (-444, -430):
        block(-147, y, 9, 9, steel, 994)
        block(-147, y, 6, 1, graphite, 991)
    for i, paint in enumerate((red, steel, yellow, blue, cream)):
        y = -413 - 12 * i
        block(-340, y, 38, 11, slate)
        block(-258, y, 134, 4, paint, 996)
        block(-191, y, 6, 6, steel, 993)
    write(123, -414, "P1   ·   14 / 13     →     VIN / GND")
    write(123, -436, "P2   ·   7 / 8 / 9     →     BCLK / LRC / DIN")
    write(
        123,
        -458,
        "2.54 mm female sockets at the S3    ·    Solder at the amplifier",
        True,
    )

    block(0, -484, 755, 1, slate)
    write(0, -506, "USB-C tail    /    Choose one extension and its matching trays")
    for folder, x, centre, title, detail in (
        (base, -326, 58.6, "Pimoroni CAB0909", "250 mm   ·   Standard trays"),
        (root / ".vendor/Tray106", 55, 85.8, "YINGAYOU-106", "300 mm   ·   106 trays"),
    ):
        origin = pos(x, -550, 1300) - 1.8 * Vector((centre, 0, 8.598))
        parts = set(scene.objects)
        for name, dz in (("Lower", -9), ("Upper", 9)):
            mesh(folder / (name + ".stl"), slate).location.z = dz
        if folder == base:
            cube((58.6, 0, 8.598), (6, 24.6, 8.6), ink, 1.7)
            cube((45, 0, 8.598), (22, 13, 9), ink, 1.9)
            cube((60, 0, 8.598), (10, 8.4, 3), steel, 1.1)
        else:
            mesh(folder / "Socket.stl", ink)
        for part in set(scene.objects) - parts:
            part.scale *= 1.8
            part.location = origin + 1.8 * part.location
        write(x + 166, -541, title)
        write(x + 166, -560, detail, True)
