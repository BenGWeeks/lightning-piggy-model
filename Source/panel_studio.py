"""Blender views of the actual rear openings and a nominal CAB0909 envelope."""

import bpy as b
from panel_route import Z, route


def arrange(root, view, camera, old_lead, shells, cube, mat, light, aim, ink, rubber):
    if view != "fixed":
        for item in old_lead:
            item.hide_render = True
        if view == "trays":
            for ob in b.context.scene.objects:
                if ob.type not in ("LIGHT", "CAMERA") and ob.name != "Plane":
                    ob.hide_render = True
        carrier = mat("Slate PLA", (0.085, 0.135, 0.23), 0.4)
        for tray, sign in [("Lower", -1), ("Upper", 1)]:
            b.ops.wm.stl_import(filepath=str(root / ".vendor/Panel" / (tray + ".stl")))
            part = b.context.object
            part.data.materials.append(carrier)
            if view == "trays":
                part.location.z = 12 * sign
            edge = part.modifiers.new("Edge highlight", "BEVEL")
            edge.width = 0.09
            edge.segments = 3
            part.modifiers.new("Normals", "WEIGHTED_NORMAL")
        # The supplier photograph shows a recessed tongue and a slim metal rim.
        # These layers represent the mouth only, not a connector STEP.
        chrome = mat("Socket rim", (0.64, 0.7, 0.78), 0.25, 0.14, 0.6)
        cavity = mat("Cavity", (0.002, 0.003, 0.006))
        cube((89.6, 0, Z), (6, 24.6, 8.6), ink, 1.7)
        cube((85.6, 0, Z), (2, 18, 8.6), ink, 0.9)
        cube((78.3, 0, Z), (16.6, 13, 9), ink, 2)
        cube((65.5, 0, Z), (10, 8, 8), ink, 2.7)
        for x, w, h, m in [
            (92.63, 8.6, 3.25, chrome),
            (92.69, 8.1, 2.75, cavity),
            (92.74, 6.5, 0.7, chrome),
        ]:
            cube((x - 0.06, 0, Z), (4, w, h), m, h * 0.48).scale.x = 0.03
        coords = [(24, 0, Z), (61, 0, Z)] if view == "trays" else list(route())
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
        if view != "trays":
            cube((65, -43.68, Z), (14, 13.4, 11.6), ink, 1.6)
            cube((67, -32, Z), (7, 13, 7), ink, 1.9)
    light((300, -80, 150), 122, 180, (1, 0.86, 0.82), (98, 0, Z))
    camera.location = (405, -370, 128)
    camera.data.lens = 62
    aim(camera, (36, 0, 0))
    if view == "socket":
        camera.location = (216, -22, 21)
        camera.data.lens = 83
        aim(camera, (96, 0, Z))
    if view == "trays":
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
        cube((103.6, 0, Z), (22, 14, 8), rubber, 2)
        cube((117.6, 0, Z), (10, 8, 7), rubber, 2.5)
        obj = next(p for p in old_lead if p.type == "CURVE")
        obj.hide_render = False
        obj.location.x = 20
        pts = obj.data.splines[0].bezier_points
        for i in range(4):
            pts[i].co = (97 + i * 0.5, 0, Z)
        camera.location = (295, -250, 129)
        camera.data.lens = 41
        aim(camera, (55, 0, -3))
