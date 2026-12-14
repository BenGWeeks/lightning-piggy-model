"""Print layouts and PrusaSlicer thumbnails for the MK3S plates."""

import math
import os
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import bpy as b
from mathutils import Matrix, Vector


def project_parts(path, offset, paint):
    """Render the saved 3MF meshes and placements, including rotated small parts."""
    with ZipFile(path) as archive:
        model = ET.fromstring(archive.read("3D/3dmodel.model"))
    meshes = {o.get("id"): o.find("{*}mesh") for o in model.findall(".//{*}object")}
    for item in model.find("{*}build"):
        mesh = meshes[item.attrib["objectid"]]
        data = b.data.meshes.new(path.stem)
        data.from_pydata(
            [
                tuple(float(v.attrib[k]) for k in "xyz")
                for v in mesh.find("{*}vertices")
            ],
            [],
            [
                tuple(int(t.attrib[k]) for k in ("v1", "v2", "v3"))
                for t in mesh.find("{*}triangles")
            ],
        )
        obj = b.data.objects.new(path.stem, data)
        b.context.scene.collection.objects.link(obj)
        transform = list(map(float, item.attrib["transform"].split()))
        obj.matrix_world = Matrix([transform[i::3] for i in range(3)] + [[0, 0, 0, 1]])
        obj.location += Vector((offset - 125, -105, 0))
        data.materials.append(paint)
        data.shade_smooth()
        data.set_sharp_from_angle(angle=math.radians(32))


def arrange(
    root,
    camera,
    pink,
    coral,
    mat,
    cube,
    light,
    aim,
    fonts,
    thumb_dir=None,
    led=False,
    combined=False,
    raised_plate=False,
):
    scene = b.context.scene
    for obj in list(scene.objects):
        if obj != camera:
            obj.hide_render = True
    scene.world.node_tree.nodes["Background"].inputs[0].default_value = (
        0.24,
        0.31,
        0.42,
        1,
    )
    bed = mat("Spring steel", (0.035, 0.063, 0.11), 0.58)
    grid = mat("10 mm lines", (0.095, 0.15, 0.21), 0.6)
    lettering = mat("Text", (0.80, 0.89, 0.99), 0.5, 0.44)
    ground = mat("Desk", (0.012, 0.022, 0.052), 0.58)
    cube((0, 0, -6), (2200, 1000, 2), ground)
    pink.node_tree.nodes["Principled BSDF"].inputs["Normal"].links[0].from_node.inputs[
        "Strength"
    ].default_value = 0
    if combined:
        from piglet_plate import layout

        cube((0, 0, -2.5), (250, 210, 5), bed, 2)
        for k in range(-12, 13):
            cube((k * 10, 0, 0), (0.22, 202, 0.03), grid)
        for k in range(-10, 11):
            cube((0, k * 10, 0), (242, 0.22, 0.03), grid)
        for name, x, y, rotate in layout(combined == "piglet-plate106"):
            folder = "One" if name in ("Tray", "Tray106", "Pupil") else "Piglet"
            b.ops.wm.stl_import(filepath=str(root / folder / "Print" / (name + ".stl")))
            part = b.context.object
            centre = sum((Vector(v) for v in part.bound_box), Vector()) / 8
            part.rotation_euler.z = math.pi / 2 if rotate else 0
            centre = part.rotation_euler.to_matrix() @ centre
            part.location = (x - 125 - centre.x, y - 105 - centre.y, 0)
            part.data.materials.append(pink)
            b.ops.object.shade_smooth_by_angle(angle=0.55)
        light((-125, -140, 300), 170, 220, (1, 0.85, 0.78), (0, 0, 0))
        light((120, 180, 210), 110, 190, (0.68, 0.8, 1), (0, 0, 0))
        camera.data.type = "ORTHO"
        camera.data.ortho_scale = 276
        camera.location = (0, -220, 720)
        aim(camera, (0, 0, 5))
        scene.render.resolution_y = round(scene.render.resolution_x * 0.81)
        return
    pieces = []
    names = (
        (
            "Display",
            "Back",
            "Adapter",
            "Strap",
            "Cradle",
            "Key",
            "Trial",
            "Tray",
            "Seat",
            "Joint",
            "Eye",
            "CradleWide",
            "Pupil",
            "Amp",
            "Tray106",
            "Strap106",
        )
        if thumb_dir
        else ("Display", "Back")
    )
    model = root / "One"
    if thumb_dir and os.getenv("PIGGY_PIGLET"):
        model = root / "Piglet"
        names = ("Display", "Back", "Cradle", "Key")
    if led and thumb_dir:
        model = model / "LED"
        names = ("RedEye", "Trial", "Back")
        coral = mat("Red PLA", (0.66, 0.008, 0.016), 0.55)
    for i, name in enumerate(names):
        x = (i - 0.5) * 268
        cube((x, 0, -2.5), (250, 210, 5), bed, 2)
        for k in range(-12, 13):
            cube((x + k * 10, 0, 0), (0.22, 202, 0.03), grid)
        for k in range(-10, 11):
            cube((x, k * 10, 0), (242, 0.22, 0.03), grid)
        if raised_plate:
            if name == "Back":
                name = "LED BACK + SIX PARTS"
                path = model / "LED/PrusaSlicer/Piggy-USB-Back-LED-Camera-Bolt.3mf"
            else:
                path = model / "PrusaSlicer/Piggy-Display.3mf"
            project_parts(path, x, pink)
        else:
            b.ops.wm.stl_import(filepath=str(model / "Print" / (name + ".stl")))
            part = b.context.object
            centre = sum((Vector(v) for v in part.bound_box), Vector()) / 8
            part.location = (x - centre.x, -centre.y, 0)
            part.data.materials.append(
                coral if (i == 2 and not led) or name in ("Pupil", "RedEye") else pink
            )
            b.ops.object.shade_smooth_by_angle(angle=math.radians(32))
            pieces.append((part, name, x))
        label = b.data.curves.new(name, "FONT")
        label.body = f"0{i + 1}    {name.upper()}"
        label.align_x = "CENTER"
        label.font = fonts[1]
        label.size = 13
        obj = b.data.objects.new(name, label)
        obj.location = (x, -128, -4.9)
        scene.collection.objects.link(obj)
        obj.data.materials.append(lettering)
        light((x - 123, -135, 345), 215, 210, (1, 0.82, 0.74), (x, 0, 0))
        light((x + 50, 180, 185), 114, 170, (0.74, 0.86, 1), (x, 0, 0))
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 568
    camera.location = (0, -445, 875)
    aim(camera, (0, -4, 0))
    scene.render.resolution_y = round(scene.render.resolution_x * 0.49)
    if thumb_dir:
        scene.render.resolution_x = scene.render.resolution_y = 256
        scene.render.film_transparent = True
        for obj in scene.objects:
            if obj.type not in ("LIGHT", "CAMERA"):
                obj.hide_render = True
        for part, name, x in pieces:
            part.hide_render = False
            camera.location = (x - 140, -360, 690)
            aim(camera, (x, 0, part.dimensions.z * 0.33))
            # Fit the projected geometry, including tall or angled test pieces.
            b.context.view_layer.update()
            into_view = camera.matrix_world.inverted() @ part.matrix_world
            points = [into_view @ v.co for v in part.data.vertices]
            lo = [min(p[i] for p in points) for i in range(2)]
            hi = [max(p[i] for p in points) for i in range(2)]
            offset = Vector(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, 0))
            camera.location += camera.rotation_euler.to_quaternion() @ offset
            camera.data.ortho_scale = 1.16 * max(hi[i] - lo[i] for i in range(2))
            scene.render.filepath = str(Path(thumb_dir) / (name + ".png"))
            b.ops.render.render(write_still=True)
            part.hide_render = True
