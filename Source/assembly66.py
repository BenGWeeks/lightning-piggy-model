"""Exploded view of the shared shell with the 66 mm speaker, in mm."""

import math
from pathlib import Path

import bpy as b
from mathutils import Vector
from speaker_mount import HALF


def shell_hardware(exploded, ink, half_pitch=37):
    """Show the nominal M4 x 50 profile and the four hollow knurled inserts."""

    def finish(name, colour, metallic):
        material = b.data.materials.new(name)
        material.use_nodes = True
        shader = material.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Base Color"].default_value = (*colour, 1)
        shader.inputs["Metallic"].default_value = metallic
        shader.inputs["Roughness"].default_value = 0.32
        return material

    black = finish("Black oxide", (0.062, 0.073, 0.092), 0.6)
    brass = finish("Brass", (0.95, 0.48, 0.075), 0.58)
    y = 484 if exploded else 40
    for x in (-35, 35):
        for z in (-half_pitch, half_pitch):
            for top, bottom, depth, dy, sides, material in (
                (2, 2, 48, -26, 48, black),
                (4, 2, 2, -1, 64, black),
                (2.5 / math.sqrt(3), 2.5 / math.sqrt(3), 0.04, 0, 6, ink),
            ):
                b.ops.mesh.primitive_cone_add(
                    vertices=sides,
                    radius1=bottom,
                    radius2=top,
                    depth=depth,
                    location=(x, y + dy, z),
                    rotation=(-math.pi / 2, 0, 0),
                )
                b.context.object.data.materials.append(material)
            if not exploded:
                continue
            brass_insert(x, -150, z, brass)


def brass_insert(x, y, z, brass):
    # Two ridged bands and a through hole, in line with the display pocket.
    rings = [
        (-3, 1.75),
        (-3, 2.75),
        (-2.75, 3),
        (-0.55, 3),
        (-0.45, 2.65),
        (0.45, 2.65),
        (0.55, 3),
        (2.75, 3),
        (3, 2.75),
        (3, 1.75),
    ]
    vertices, faces = [], []
    count = 64
    for i, (offset, radius) in enumerate(rings):
        for j in range(count):
            angle = 2 * math.pi * j / count + (abs(offset) * 0.06 if radius == 3 else 0)
            r = radius - (0.2 if radius == 3 and j % 2 else 0)
            vertices.append(
                (
                    x + r * math.cos(angle),
                    y + offset,
                    z + r * math.sin(angle),
                )
            )
            row, nxt = i * count, (i + 1) % len(rings) * count
            k = (j + 1) % count
            faces.append((row + j, nxt + j, nxt + k, row + k))
    mesh = b.data.meshes.new("M4 brass insert")
    mesh.from_pydata(vertices, [], faces)
    mesh.materials.append(brass)
    b.context.scene.collection.objects.link(b.data.objects.new(mesh.name, mesh))


def speaker_inserts():
    """Show the same four M3 inserts in both 66 mm exploded views."""
    src = Path(__file__).resolve().parents[1] / ".vendor/One/M3.stl"
    b.ops.wm.stl_import(filepath=str(src))
    insert = b.context.object
    insert.data.materials.append(b.data.materials["Brass"])
    for i, (x, z) in enumerate((x, z) for x in (-HALF, HALF) for z in (-HALF, HALF)):
        obj = insert if i == 0 else insert.copy()
        if i:
            b.context.scene.collection.objects.link(obj)
        obj.location = (x, 164, z)


def speaker_harness(ink):
    """Diagram route across the exploded offsets. Dimensions are not cut lengths."""
    # H4 is solid 11 on the 20260411 board. Its mouth faces down at Z=24.142.
    # Keep the housing and cable in the diagram only, outside the printable CAD.
    red = b.data.materials.new("Speaker lead")
    red.use_nodes = True
    shader = red.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = (1, 0.028, 0.012, 1)
    shader.inputs["Emission Color"].default_value = (0.66, 0.015, 0.004, 1)
    shader.inputs["Emission Strength"].default_value = 0.47
    plug = b.data.materials.new("Two-pin plug")
    plug.diffuse_color = (0.98, 0.92, 0.78, 1)
    b.ops.mesh.primitive_cube_add(size=1, location=(34.246, -445.67, 23.12))
    obj = b.context.object
    obj.dimensions = (4.25, 3.2, 3.2)
    b.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(plug)
    obj.modifiers.new("Moulding", "BEVEL").width = 0.28
    for side, material in [(-1, ink), (1, red)]:
        points = [
            (31, 89.2, side * 8),
            (33, 77, side * 6),
            (30, 50, side * 1.4 - 3),
            (23, 10, side * 1.2 - 7),
            (10, -72, side * 1.2 - 14),
            (3, -142, side * 1.2 - 8),
            (6, -216, side * 1.2 + 1),
            (9, -292, side * 1.2 + 3),
            (16, -380, side * 1.2 - 3),
            (31 + side, -437, side * 1.2 + 4),
            (34.246 + side * 0.625, -445.67, 14),
            (34.246 + side * 0.625, -445.67, 21.7),
        ]
        cable = b.data.curves.new("GF0668 to H4", "CURVE")
        cable.dimensions = "3D"
        cable.bevel_depth = 0.89
        cable.bevel_resolution = 4
        cable.resolution_u = 18
        curve = cable.splines.new("BEZIER")
        curve.bezier_points.add(len(points) - 1)
        for bp, xyz in zip(curve.bezier_points, points):
            bp.co = xyz
            bp.handle_left_type = bp.handle_right_type = "AUTO"
        cable.materials.append(material)
        b.context.scene.collection.objects.link(b.data.objects.new(cable.name, cable))


def arrange(camera, shells, screen, lead, driver, fonts, metal, ink):
    camera.location = (-980, 840, 223)
    camera.rotation_euler = (-camera.location).to_track_quat("-Z", "Y").to_euler()
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 870
    # Keep each part in its assembly orientation. Offset along the seam normal.
    for shell, dy in zip(shells, [-211, 298]):
        shell.location.y = dy
    for obj in screen:
        obj.location.y -= 400
    for obj in lead:
        obj.location += Vector((0, -106, 78))
    driver.location.y = 55

    def screw(x, y, z, r, length, direction=1):
        for dy, radius, depth, finish in (
            (-length / 2, r, length, metal),
            (1, r * 1.94, 2.2, metal),
            (2.12, r, 0.12, ink),
        ):
            b.ops.mesh.primitive_cylinder_add(
                vertices=32,
                radius=radius,
                depth=depth,
                location=(x, y + direction * dy, z),
                rotation=(math.pi / 2, 0, 0),
            )
            b.context.object.data.materials.append(finish)

    for x in [-40.75, 51.25]:
        for z in (-25, 25):
            # DIN 965, 6 mm overall including the 90 degree head.
            for a, b_radius, start, end in [
                (1.25, 1.25, -73, -68.1),
                (1.25, 2.35, -68.1, -67),
            ]:
                b.ops.mesh.primitive_cone_add(
                    vertices=48,
                    radius1=a,
                    radius2=b_radius,
                    depth=end - start,
                    location=(x, (start + end) / 2, z),
                    rotation=(-math.pi / 2, 0, 0),
                )
                b.context.object.data.materials.append(metal)
            for angle in (0, math.pi / 2):
                b.ops.mesh.primitive_cube_add(size=1, location=(x, -66.99, z))
                slot = b.context.object
                slot.dimensions = (2.65, 0.05, 0.52)
                slot.rotation_euler.y = angle
                slot.data.materials.append(ink)
    shell_hardware(True, ink)
    speaker_harness(ink)
    speaker_inserts()
    for x in (-26.1, 26.1):
        for z in (-26.1, 26.1):
            screw(x, 4, z, 1.5, 10, -1)

    pos, write, link, label = callouts(camera, fonts)
    write(0, 196, "P3 ROBOTECHY — Daddy    /    4.3-inch ESP32-P4")
    label(33, -78, "Speaker lead", "Two wires to SPK", (10, -72, -14))
    label(276, 111, "SPK  /  H4", "2-pin · 1.25 mm", (34.246, -445.67, 23.1))
    label(-354, 111, "Shell screws", "4 × M4 × 50 mm", (-35, 484, 37))
    label(172, -126, "Shell inserts", "4 × M4 · Ø6 × 6 mm", (-35, -150, -37))
    label(-258, 159, "Back half", "Integral grille", (0, 360, 24))
    label(-178, -132, "Black pupil", "One per unused eye", (-154, 329.395, 28.397))
    label(-161, 106, "Speaker inserts", "4 × M3 × 5.7 mm", (HALF, 166, HALF))
    label(-56, 104, "66 mm speaker", "Same Sky GF0668", (0, 105, 29))
    label(-36, 163, "Socket trays", "Two printed halves", (91.6, -106, 86.598))
    label(67, 163, "CAB0909", "USB-C extension", (65, -154, 87))
    label(203, 163, "Display half", "Camera-ready eye", (-78, -241, 32))
    label(344, 163, "Waveshare ESP32-P4", "4.3-inch touchscreen", (1, -449, 23))
    label(-12, -135, "Speaker screws", "4 × M3 × 10 mm", (26.1, 4, -26.1))
    label(108, -150, "Display · PH1", "4 × M2.5 × 6 CSK", (-40.75, -67, -25))
    label(283, -96, "Onboard microphones", "MIC1 and MIC2", (45.296, -447, -27.342))
    link(283, -77, (45.292, -447, 27.508))
    label(359, -51, "LED  /  J3", "Pins 39 and 40", (21.96, -442.65, -25.77))
    return pos, write


def callouts(camera, fonts, scale=1):
    scene = b.context.scene

    def pigment(name, rgb):
        m = b.data.materials.new(name)
        m.use_nodes = True
        nodes = m.node_tree.nodes
        emission = nodes.new("ShaderNodeEmission")
        emission.inputs[0].default_value = (*rgb, 1)
        m.node_tree.links.new(emission.outputs[0], nodes["Material Output"].inputs[0])
        return m

    white = pigment("Porcelain", (0.92, 0.96, 1))
    pearl = pigment("Caption", (0.52, 0.65, 0.92))
    gold = pigment("Leader pin", (1, 0.61, 0.12))
    rule = pigment("Leader", (0.43, 0.6, 0.83))
    rotation = camera.rotation_euler.to_quaternion()

    def pos(x, y, depth=500):
        return camera.location + rotation @ Vector((x, y, -depth))

    def write(x, y, t, small=False):
        data = b.data.curves.new(t, "FONT")
        data.font = fonts[0 if small else 1]
        data.body = t
        data.align_x = data.align_y = "CENTER"
        data.size = scale * (11.7 if small else 14.5)
        obj = b.data.objects.new(t, data)
        scene.collection.objects.link(obj)
        obj.rotation_euler = camera.rotation_euler
        obj.location = pos(x, y)
        data.materials.append(pearl if small else white)

    def link(x, y, end):
        v = rotation.inverted() @ Vector(end)
        line = b.data.curves.new("Callout", "CURVE")
        line.dimensions = "3D"
        line.bevel_depth = 0.45 * scale
        line.bevel_resolution = 2
        pts = line.splines.new("POLY")
        pts.points.add(2)
        bend = y + scale * (12 if v.y > y else -12)
        for p, xy in zip(pts.points, [(x, y), (x, bend), (v.x, v.y)]):
            p.co = (*pos(*xy), 1)
        obj = b.data.objects.new("Callout", line)
        scene.collection.objects.link(obj)
        line.materials.append(rule)
        b.ops.mesh.primitive_uv_sphere_add(
            radius=2.25 * scale, location=pos(v.x, v.y, 499)
        )
        b.context.object.data.materials.append(gold)

    def label(x, y, title, sub, point):
        write(x, y + 7 * scale, title)
        write(x, y - 7 * scale, sub, True)
        link(x, y - math.copysign(19 * scale, y), point)

    return pos, write, link, label
