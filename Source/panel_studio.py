"""Blender views of the actual rear openings and a nominal CAB0909 envelope."""

import bpy as b
from panel_route import Z, route


def extension(root, view, cube, mat, ink):
    if view in ("trays", "trays106"):
        for ob in b.context.scene.objects:
            if ob.type not in ("LIGHT", "CAMERA") and ob.name != "Plane":
                ob.hide_render = True
    y106 = view == "trays106"
    folder = root / (".vendor/Tray106" if y106 else ".vendor/One")
    carrier = mat("Slate PLA", (0.085, 0.135, 0.23), 0.4)
    for tray, sign in [("Lower", -1), ("Upper", 1)]:
        b.ops.wm.stl_import(filepath=str(folder / (tray + ".stl")))
        part = b.context.object
        part.data.materials.append(carrier)
        if view in ("trays", "trays106"):
            part.location.z = 12 * sign
        edge = part.modifiers.new("Edge highlight", "BEVEL")
        edge.width = 0.09
        edge.segments = 3
        part.modifiers.new("Normals", "WEIGHTED_NORMAL")
    # The supplier photograph shows a recessed tongue and a slim metal rim.
    # These layers represent the mouth only, not a connector STEP.
    chrome = mat("Socket rim", (0.64, 0.7, 0.78), 0.25, 0.14, 0.6)
    cavity = mat("Cavity", (0.002, 0.003, 0.006))
    if y106:
        b.ops.wm.stl_import(filepath=str(folder / "Socket.stl"))
        part = b.context.object
        part.data.materials.append(ink)
        edge = part.modifiers.new("Moulded edges", "BEVEL")
        edge.width = 0.22
        edge.segments = 3
        part.modifiers.new("Normals", "WEIGHTED_NORMAL")
    else:
        cube((89.6, 0, Z), (6, 24.6, 8.6), ink, 1.7)
        cube((85.6, 0, Z), (2, 18, 8.6), ink, 0.9)
        cube((78.3, 0, Z), (16.6, 13, 9), ink, 2)
        cube((65.5, 0, Z), (10, 8, 8), ink, 2.7)
    for x, w, h, m in [
        (92.63, 8.6, 3.25, chrome),
        (92.69, 8.1, 2.75, cavity),
        (92.74, 6.5, 0.7, chrome),
    ]:
        cube(
            (x - 0.06 - (0.3 if y106 else 0), 0, Z), (4, w, h), m, h * 0.48
        ).scale.x = 0.03
    coords = (
        [(24, 0, Z), (58 if y106 else 61, 0, Z)]
        if view in ("trays", "trays106")
        else list(route())
    )
    path = b.data.curves.new("Internal extension", "CURVE")
    path.dimensions = "3D"
    path.bevel_depth = 2.5
    path.bevel_resolution = 6
    spline = path.splines.new("POLY")
    spline.points.add(len(coords) - 1)
    for p, xyz in zip(spline.points, coords, strict=True):
        p.co = (*xyz, 1)
    lead = b.data.objects.new("Jacket", path)
    b.context.scene.collection.objects.link(lead)
    lead.data.materials.append(ink)
    if view not in ("trays", "trays106"):
        cube((65, -43.68, Z), (14, 13.4, 11.6), ink, 1.6)
        cube((67, -32, Z), (7, 13, 7), ink, 1.9)


def arrange(view, camera, shells, light, aim):
    light((300, -80, 150), 122, 180, (1, 0.86, 0.82), (98, 0, Z))
    camera.location = (405, -370, 128)
    camera.data.lens = 62
    aim(camera, (36, 0, 0))
    if view == "socket":
        camera.location = (216, -22, 21)
        camera.data.lens = 83
        aim(camera, (96, 0, Z))
    if view in ("trays", "trays106"):
        camera.location = (200, -96, 60)
        camera.data.lens = 53
        aim(camera, (83, 0, Z))
        light((140, 90, 70), 57, 90, (0.75, 0.9, 1), (80, 0, 0))
    if view == "capture":
        shells[1].hide_render = True
        camera.location = (125, 320, 122)
        camera.data.lens = 74
        aim(camera, (31, 0, 0))
        light((95, 255, 110), 165, 200, (0.78, 0.92, 1))
    if view == "connected":
        camera.location = (295, -250, 129)
        camera.data.lens = 41
        aim(camera, (55, 0, -3))


def routing(root, mini, camera, aim, light, cube, mat, ink, pink):
    """Inside of the open display half, with the checked flexible path highlighted."""
    import csv

    from mathutils import Matrix

    for ob in b.context.scene.objects:
        if ob.type not in ("LIGHT", "CAMERA"):
            ob.hide_render = True
    assets = root / ".vendor"
    folder = assets / ("Piglet" if mini else "One")
    reference = assets / "Tray106"

    def mesh(path, paint):
        b.ops.wm.stl_import(filepath=str(path.with_suffix(".stl")))
        ob = b.context.object
        ob.data.materials.append(paint)
        b.ops.object.shade_smooth_by_angle(angle=0.55)
        return ob

    mesh(folder / "Display", pink)
    green = mat("Circuit board", (0.016, 0.125, 0.123))
    silver = mat("Connector metal", (0.54, 0.64, 0.74), 0.32, 0.04, 0.55)
    slate = mat("Tray PLA", (0.08, 0.15, 0.26))
    line = mat("Route marker", (1, 0.47, 0.018), 0.31, 0.15)
    for part in (
        ["glass", "board", "headers", "bits"]
        if mini
        else ["glass", "pcb", "posts", "silver", "nylon", "pins", "chip"]
    ):
        obj = mesh(
            (folder if mini else assets) / part,
            green
            if part in ("board", "pcb")
            else silver
            if part in ("silver", "headers", "posts", "bits")
            else ink,
        )
        obj.matrix_world = Matrix(
            ((0, -1, 0, -1.49), (0, 0, -1, -40.4), (1, 0, 0, 0), (0, 0, 0, 1))
            if mini
            else ((0, 1, 0, 3), (0, 0, -1, -55), (-1, 0, 0, 0), (0, 0, 0, 1))
        )
    for name in ("Lower", "Upper", "Socket"):
        mesh(reference / name, ink if name == "Socket" else slate).location.x = (
            -31 if mini else 0
        )
    with (reference / ("Piglet.csv" if mini else "Daddy.csv")).open() as f:
        coords = [tuple(map(float, row)) for row in csv.reader(f)]
    path = b.data.curves.new("Trial cable", "CURVE")
    path.dimensions = "3D"
    path.bevel_depth = 2.5
    path.bevel_resolution = 5
    spline = path.splines.new("POLY")
    spline.points.add(len(coords) - 1)
    for point, xyz in zip(spline.points, coords, strict=True):
        point.co = (*xyz, 1)
    jacket = b.data.objects.new("238 mm jacket", path)
    b.context.scene.collection.objects.link(jacket)
    jacket.data.materials.append(line)
    x, y, z = coords[0]
    cube((x, y - 6, z), (7, 13, 7), ink, 1.7)
    cube((x - 2, y - 15.5, z), (14, 11, 11.6), ink, 1.7)
    cube((0, -85, 0), (2000, 2, 2000), mat("Backdrop 106", (0.12, 0.36, 0.40)))
    light((30, 200, 50), 110, 140, (0.81, 0.95, 1))
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 205 if mini else 259
    camera.location = (32, 520, 64)
    aim(camera, (-4, 0, 2))
