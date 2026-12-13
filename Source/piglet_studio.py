"""Place the Piglet STEP exports, 2-inch glass, two real pupils and USB tail in Blender."""

import json
import math

import bpy as b
from mathutils import Matrix, Vector


def build(
    root,
    daddy,
    cable_group,
    camera,
    view,
    aim,
    mat,
    cube,
    pink,
    glass,
    lcd,
    white,
    amber,
    rubber,
    ink,
    fonts,
):
    scene = b.context.scene
    data = json.loads((root / "Piglet/design.json").read_text())
    X, Y, Z = data["eye"]
    two = view in ("family", "social")
    right = Vector((0.8, -0.6, 0))
    # Use a common orthographic scale and ground plane for an honest size comparison.
    for obj in daddy:
        if not two:
            obj.hide_render = True
        elif obj.parent is None:
            obj.location -= right * 110
    if two:
        # Run the big pig's lead up into the gap, then away behind both models.
        cable = next(i for i in cable_group if i.name.startswith("Removable lead"))
        points = cable.data.splines[0].bezier_points
        coils = [
            (119, 0, 8.598),
            (125, 0, 8.598),
            (147, 5, 29),
            (160, 25, 38),
            (157, 52, 22),
            (145, 46, 2),
            (143, 18, 12),
            (155, 17, 34),
            (172, 43, 31),
            (178, 79, 4),
            (190, 114, -46),
            (170, 147, -68),
            (154, 162, -68),
            (142, 174, -68),
        ]
        for pt, where in zip(points, coils, strict=True):
            pt.co = where
    prior = set(scene.objects)
    folder = root / ".vendor/Piglet"

    def mesh(file, paint):
        b.ops.wm.stl_import(filepath=str(file))
        part = b.context.object
        part.data.materials.append(paint)
        b.ops.object.shade_smooth_by_angle(angle=0.55)
        return part

    if view == "piglet-assembly":
        from piglet_assembly import arrange

        arrange(root, camera, fonts, mesh, mat, cube, ink, glass, pink, rubber)
        return
    yellow = mat("Piglet • lemon", (0.88, 0.70, 0.001), 0.5)
    for side, direction in (("Display", -1), ("Back", 1)):
        for tone, surface in (("Pink", pink), ("Yellow", yellow)):
            obj = mesh(folder / "Bolt" / (side + tone + ".stl"), surface)
            obj.location.y = direction * 0.062
        pupil = mesh(root / "One/Print/Pupil.stl", ink)
        pupil.rotation_euler.y = -math.pi / 2
        pupil.location = (
            X - math.sqrt(data["E"] ** 2 - 25) + 4,
            direction * (abs(Y) + 0.062),
            Z,
        )
    if view == "piglet-back":
        from assembly66 import shell_hardware

        mesh(root / ".vendor/One/GF0668.stl", ink).location.y = -15
        shell_hardware(False, ink, half_pitch=35.5)
    cy = -data["D"] + data["inset"]
    for name, paint in (
        ("glass", glass),
        ("board", ink),
        ("headers", ink),
        ("bits", ink),
    ):
        obj = mesh(folder / (name + ".stl"), paint)
        obj.matrix_world = Matrix(
            ((0, -1, 0, -1.49), (0, 0, -1, cy + 3.6), (1, 0, 0, 0), (0, 0, 0, 1))
        )
    # Active window is offset within the cover lens. The demo interface is illustrative.
    cube((-1.49, cy - 0.03, 0), (41.2, 0.1, 30.99), lcd)

    def label(t, x, z, size, paint):
        curve = b.data.curves.new(t, "FONT")
        curve.body = t
        curve.align_x = curve.align_y = "CENTER"
        curve.font = fonts[1]
        curve.size = size
        curve.materials.append(paint)
        ob = b.data.objects.new(t, curve)
        ob.rotation_euler.x = math.pi / 2
        ob.location = (x - 1.49, cy - 0.17, z)
        scene.collection.objects.link(ob)

    label("Piglet", 0, 9, 5.2, white)
    label("21,000", 0, 0.25, 9.8, white)
    label("sats", 0, -9, 5.0, amber)
    x = data["L"] - 6.4
    cube((x + 11, 0, 8.598), (22, 14, 8), rubber, 2)
    cube((x + 25, 0, 8.598), (10, 8, 7), rubber, 2.5)
    curve = b.data.curves.new("Piglet cable", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 2.1
    curve.bevel_resolution = 6
    curve.resolution_u = 24
    sp = curve.splines.new("BEZIER")
    coords = [
        (101, 0, 8.598),
        (106, 0, 8.598),
        (126, 0, 27),
        (144, 1, 33),
        (159, 3, 15),
        (143, 6, -3),
        (127, 10, 13),
        (143, 12, 32),
        (163, 13, 22),
        (183, 13, -20),
        (214, 16, -59),
        (270, 22, -60.88),
        (600, 50, -60.88),
    ]
    sp.bezier_points.add(len(coords) - 1)
    for pt, pos in zip(sp.bezier_points, coords, strict=True):
        pt.co = (pos[0] - 12, pos[1], pos[2] + (8 if pos[2] < -50 else 0))
        pt.handle_right_type = pt.handle_left_type = "AUTO"
    curve.materials.append(rubber)
    scene.collection.objects.link(b.data.objects.new("Piglet USB tail", curve))
    for ob in set(scene.objects) - prior:
        ob.location.z -= 16
        if two:
            ob.location += right * 91
    if two:
        camera.data.type = "ORTHO"
        camera.data.ortho_scale = 504
        camera.location = (-450, -600, 276)
        aim(camera, (0, 0, -5))
    elif view == "piglet-back":
        camera.location = (-269, 416, 135)
        camera.data.lens = 68
        aim(camera, (23, 0, -15))
    else:
        camera.location = (-332, -353, 155)
        camera.data.lens = 66
        aim(camera, (18, 0, -17))
