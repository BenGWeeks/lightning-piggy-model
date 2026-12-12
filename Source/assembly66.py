"""Full Classic 66 mm assembly plate for the Blender studio. Coordinates in mm."""

import math

import bpy as b
from mathutils import Vector


def arrange(
    camera, shells, eyes, screen, lead, driver, grille, hardware, fonts, metal, ink
):
    inside = grille is None
    scene = b.context.scene
    camera.location = (-980, 840, 223)
    camera.rotation_euler = (-camera.location).to_track_quat("-Z", "Y").to_euler()
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 870
    # Keep each part in its assembly orientation. Offset along the seam normal.
    for shell, eye, dy in zip(shells, eyes, [-211, 242 if inside else 89]):
        shell.location.y = dy
        eye.location.y += dy
    for obj in screen:
        obj.location.y -= 400
    for obj in lead:
        obj.location += Vector((0, -106, 78))
    driver.location.y = 44 if inside else 279
    if not inside:
        grille.location.y += 353
    for obj in hardware:
        obj.location.y += 439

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
            screw(x, -67, z, 1.25, 6)
    for x in (-35, 35):
        if inside:
            for z in (-37, 37):
                screw(x, 456, z, 1.5, 16)
        else:
            screw(x, 251, -45, 1.5, 16)
    if inside:
        for x in (-26.1, 26.1):
            for z in (-26.1, 26.1):
                screw(x, 4, z, 1.5, 10, -1)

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
        data.size = 11.7 if small else 14.5
        obj = b.data.objects.new(t, data)
        scene.collection.objects.link(obj)
        obj.rotation_euler = camera.rotation_euler
        obj.location = pos(x, y)
        data.materials.append(pearl if small else white)

    def link(x, y, end):
        v = rotation.inverted() @ Vector(end)
        line = b.data.curves.new("Callout", "CURVE")
        line.dimensions = "3D"
        line.bevel_depth = 0.45
        line.bevel_resolution = 2
        pts = line.splines.new("POLY")
        pts.points.add(2)
        bend = y + (12 if v.y > y else -12)
        for p, xy in zip(pts.points, [(x, y), (x, bend), (v.x, v.y)]):
            p.co = (*pos(*xy), 1)
        obj = b.data.objects.new("Callout", line)
        scene.collection.objects.link(obj)
        line.materials.append(rule)
        b.ops.mesh.primitive_uv_sphere_add(radius=2.25, location=pos(v.x, v.y, 499))
        b.context.object.data.materials.append(gold)

    def label(x, y, title, sub, point):
        write(x, y + 7, title)
        write(x, y - 7, sub, True)
        link(x, y - math.copysign(19, y), point)

    if inside:
        label(-354, 111, "Shell screws", "4 × 3 × 16 mm", (-35, 456, 37))
        label(-201, 159, "Back half", "Integral grille", (0, 304, 24))
        label(-64, 104, "66 mm speaker", "Same Sky GF0668", (0, 105, 29))
        label(67, 163, "USB-C tail", "Right-angle plug", (65, -154, 87))
        label(203, 163, "Display half", "Camera-ready eye", (-78, -241, 32))
        label(344, 163, "Waveshare ESP32-P4", "4.3-inch touchscreen", (1, -449, 23))
        label(-12, -135, "Speaker screws", "4 × 3 × 10 mm", (26.1, 4, -26.1))
        label(108, -150, "Display screws", "4 × M2.5 × 6 mm", (-40.75, -67, -25))
        label(283, -96, "Onboard microphones", "MIC1 and MIC2", (45.296, -447, -27.342))
        link(283, -77, (45.292, -447, 27.508))
        return
    label(-371, 106, "Grille screws", "4 × 3 × 16 mm", (-26.1, 507, 26.1))
    label(-253, 106, "66 mm driver", "Same Sky GF0668", (0, 339, 26))
    label(-105, 163, "Back half", "Speaker recess", (0, 154, 39))
    label(67, 163, "USB-C tail", "Right-angle plug", (65, -154, 87))
    label(203, 163, "Display half", "Four internal mounts", (-32, -211, 50))
    label(344, 163, "Waveshare ESP32-P4", "4.3-inch touchscreen", (1, -449, 23))
    label(-326, -169, "Bolt grille", "88 mm diameter", (0, 422, -34))
    label(-186, -169, "Shell screws", "2 × 3 × 16 mm", (-35, 251, -45))
    label(49, -132, "Display screws", "4 × M2.5 × 6 mm", (-40.75, -67, -25))
    # MIC1 and MIC2 centres in the 20260411 STEP, board solids 604 and 605.
    label(283, -96, "Onboard microphones", "MIC1 and MIC2", (45.296, -451.86, -27.342))
    link(283, -77, (45.292, -451.86, 27.508))
