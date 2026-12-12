"""Blender 4.5 bpy studio. Arguments B hero 1920 20 or B cable 1440 16."""

import json
import math
import os
import sys
from pathlib import Path

import bpy as b
from mathutils import Matrix, Vector

root = Path(__file__).resolve().parents[1]
key, view, width, samples = sys.argv[-4:]
music = view in ("night66", "reverse66")
one = view in ("front", "back", "assembly", "beds", "inside", "speakers")
native = one or view in ("sunrise66", "coral66", "parts66", "plates66")
diagram = view in ("assembly66", "parts66", "assembly")
audio_parts = view == "speaker66"
large = native or music or diagram or audio_parts or view == "grille66"
grille = large or view == "grille"
back_folder = root / ("Rear-66" if large else "Rear-40")
if native:
    back_folder = root / ".vendor" / ("One" if one else "Classic-66")
if grille and key != "B":
    raise ValueError("The optional rear grille fits Classic only")
rear = view == "mounts"
exploded = view in ("exploded", "mounts")
folder = root / "One" if one else next((root / "P4").glob(key + "-*"))
M = json.loads((folder / "design.json").read_text())
C, D, E, H, L, inset, front, eye, portY = (
    M[k] for k in ("C", "D", "E", "H", "L", "inset", "front", "eye", "portY")
)
b.ops.wm.read_factory_settings(use_empty=True)
s = b.context.scene
s.render.engine = "CYCLES"
s.render.threads_mode = "FIXED"
s.render.threads = 7
s.cycles.samples = int(samples)
s.cycles.max_bounces = 5
s.cycles.diffuse_bounces = 2
s.cycles.use_denoising = True
s.cycles.sample_clamp_indirect = 3
s.render.resolution_x = int(width)
s.render.resolution_y = int(int(width) * (0.57 if exploded or audio_parts else 0.72))
if diagram or music:
    s.render.resolution_y = round(int(width) * (0.49 if diagram else 0.625))
s.render.resolution_percentage = 100
s.render.image_settings.file_format = "PNG"
s.render.filepath = str(
    root / "Renders" / (("One" if one else key) + "-" + view + ".png")
)
s.view_settings.view_transform = "Khronos PBR Neutral"
s.world = b.data.worlds.new("Sky")
s.world.use_nodes = True
s.world.node_tree.nodes["Background"].inputs[0].default_value = (0.26, 0.31, 0.41, 1)


def mat(name, c, rough=0.43, emit=0, metal=0):
    m = b.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes.get("Principled BSDF")
    for n, v in [
        ("Base Color", (*c, 1)),
        ("Roughness", rough),
        ("Metallic", metal),
        ("Emission Color", (*c, 1)),
        ("Emission Strength", emit),
    ]:
        p.inputs[n].default_value = v
    return m


pink = mat(
    "Satin PLA",
    {"A": (0.86, 0.27, 0.44), "B": (0.96, 0.26, 0.37), "C": (0.48, 0.20, 0.84)}[key],
    0.41,
)
ink = mat("Carbon", (0.009, 0.012, 0.024), 0.36)
glass = mat("Black glass", (0.004, 0.008, 0.014), 0.18)
lcd = mat("Indigo", (0.012, 0.009, 0.037), 0.26, 0.36)
amber = mat("Sun", (0.99, 0.43, 0.018), 0.36, 0.65)
white = mat("White", (0.79, 0.88, 1), 0.34, 0.85)
green = mat("Mint", (0.12, 0.96, 0.57), 0.32, 0.6)
plum = mat("Lavender", (0.48, 0.43, 0.95), 0.4, 0.48)
rubber = mat("USB lead", (0.93, 0.115, 0.29), 0.32)
metal = mat("Shell", (0.31, 0.34, 0.39), 0.27, 0, 0.75)
floor = mat("Backdrop", (0.095, 0.128, 0.21), 0.57)


def put(m):
    o = b.context.object
    o.data.materials.append(m)
    return o


def cube(loc, dims, m, r=0):
    b.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = put(m)
    o.dimensions = dims
    b.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if r:
        mod = o.modifiers.new("Round", "BEVEL")
        mod.width = r
        mod.segments = 6
        o.modifiers.new("Surface", "WEIGHTED_NORMAL")
    return o


shells = []
for name, rot in [("Display", 90), ("Back", -90)]:
    source = back_folder if native or (grille and name == "Back") else folder
    b.ops.wm.stl_import(filepath=str(source / (name + ".stl")))
    o = put(pink)
    if native and view != "plates66":
        # Paint only the inside of the recessed eye. No extra printed insert.
        o.data.materials.append(ink)
        for face in o.data.polygons:
            x, y, z = face.center
            if (
                x < eye[0] - E + 7.1
                and math.hypot(abs(y) - abs(eye[1]), z - eye[2]) < 5.01
            ):
                face.material_index = 1
    shells.append(o)
    o.rotation_euler.x = 0 if native else math.radians(rot)
    o.location.y = -0.072 if rot > 0 else 0.072
    b.ops.object.shade_smooth_by_angle(angle=math.radians(32))
    # Subtle layer texture in actual print coordinates.
nt = pink.node_tree
tex = nt.nodes.new("ShaderNodeTexCoord")
wave = nt.nodes.new("ShaderNodeTexWave")
wave.bands_direction = "Y" if native else "Z"
wave.inputs["Scale"].default_value = 9
nt.links.new(tex.outputs["Object"], wave.inputs["Vector"])
bump = nt.nodes.new("ShaderNodeBump")
bump.inputs["Strength"].default_value = 0.13
bump.inputs["Distance"].default_value = 0.035
nt.links.new(wave.outputs["Fac"], bump.inputs["Height"])
nt.links.new(bump.outputs["Normal"], nt.nodes["Principled BSDF"].inputs["Normal"])


def cylinder(x, y, z, r, l, m):
    b.ops.mesh.primitive_cylinder_add(
        vertices=64, radius=r, depth=l, location=(x, y, z), rotation=(0, math.pi / 2, 0)
    )
    put(m)
    b.ops.object.shade_smooth_by_angle(angle=0.6)


def speaker(location):
    b.ops.wm.stl_import(filepath=str(root / ".vendor/speaker.stl"))
    driver = put(mat("PET driver", (0.13, 0.14, 0.18), 0.32, 0, 0.48))
    driver.location = location
    b.ops.object.shade_smooth_by_angle(angle=0.6)


if one:
    b.ops.wm.stl_import(filepath=str(root / ".vendor" / "GF0668.stl"))
    basket = put(ink)
    basket.location.y = -11
    cover = None
    hardware = set()
    if not diagram:
        # A dark backing behind the open camera eye when no optic is fitted.
        cylinder(eye[0] - E + 5.5, eye[1], eye[2], 5.6, 0.2, ink)
        from assembly66 import shell_hardware

        shell_hardware(False, ink)
elif grille:
    b.ops.wm.stl_import(filepath=str(back_folder / "Grille.stl"))
    cover = put(mat("Coral grille", (0.84, 0.135, 0.23), 0.42))
    cover.rotation_euler.x = 0 if native else math.pi / 2
    cover.location.y = 0.072 if native else 69.072
    if large:
        # The GF0668 grille has its outer fillet in the CAD already.
        b.ops.object.shade_smooth_by_angle(angle=0.5)
    else:
        bevel = cover.modifiers.new("Print edge", "BEVEL")
        bevel.width = 0.18
        bevel.segments = 3
    b.ops.wm.stl_import(
        filepath=str(root / ".vendor" / ("GF0668.stl" if large else "3968.stl"))
    )
    basket = put(ink)
    if audio_parts:
        basket.location.y = 151
        cover.location.y += 234
    screws = (
        [(x, z) for x in (-26.1, 26.1) for z in (-26.1, 26.1)]
        if large
        else [(-25.2, 0), (25.2, 0)]
    )
    before_fasteners = set(s.objects)
    offset = 315 if audio_parts else 0
    for px, pz in screws:
        if audio_parts or diagram:
            b.ops.mesh.primitive_cylinder_add(
                vertices=32,
                radius=1.5,
                depth=16,
                location=(px, 58.2 + offset, pz),
                rotation=(math.pi / 2, 0, 0),
            )
            put(metal)
        b.ops.mesh.primitive_cylinder_add(
            vertices=40,
            radius=3,
            depth=2.5,
            location=(px, 67.52 + offset, pz),
            rotation=(math.pi / 2, 0, 0),
        )
        put(metal)
        for angle in [0, 1.571]:
            cube((px, 68.8 + offset, pz), (3.6, 0.1, 0.82), ink, 0.04)
            b.context.object.rotation_euler.y = angle + 0.2
    hardware = set(s.objects) - before_fasteners
elif not exploded:
    speaker((front + 17.5, 0, 0))
eyes = []
for side in [-1, 1]:
    cylinder(eye[0] - E + 4.5, side * abs(eye[1]), eye[2], 4.8, 0.14, ink)
    eyes.append(b.context.object)
    eyes[-1].hide_render = native
before_screen = set(s.objects)
cy = -D + 2 + inset
# Use the manufacturer's full board for all new renders.
palette = {
    "glass": glass,
    "silver": metal,
    "pcb": mat("Solder mask", (0.016, 0.108, 0.12), 0.38),
    "posts": mat("Insert", (0.86, 0.57, 0.23), 0.24, 0, 0.68),
    "pins": mat("Contacts", (0.84, 0.58, 0.21), 0.31, 0, 0.65),
    "chip": mat("Components", (0.04, 0.052, 0.07), 0.37),
    "nylon": mat("Connector", (0.81, 0.84, 0.79), 0.35),
}
for group, material in palette.items():
    path = root / ".vendor" / (group + ".stl")
    if not path.exists():
        raise FileNotFoundError("Run Source/board.py on the Waveshare STEP first.")
    b.ops.wm.stl_import(filepath=str(path))
    device = put(material)
    if one and group == "chip":
        # Colour the SPK housing separately from the surrounding ICs.
        device.data.materials.append(palette["nylon"])
        for face in device.data.polygons:
            x, y, z = face.center
            if -28.95 < x < -24.13 and 28.35 < y < 34.13 and -11.51 < z < -7.14:
                face.material_index = 1
    device.matrix_world = Matrix(
        ((0, 1, 0, C), (0, 0, -1, cy), (-1, 0, 0, 0), (0, 0, 0, 1))
    )
    b.ops.object.shade_smooth_by_angle(angle=0.5)
cube((C, cy - 0.05, 0), (94.4, 0.10, 56.96), lcd)


def text(t, x, z, size, m, bold=True, center=False):
    f = b.data.curves.new(t, "FONT")
    f.font = bpyFont[bold]
    f.body = t
    f.size = size
    f.align_x = "CENTER" if center else "LEFT"
    f.align_y = "CENTER"
    o = b.data.objects.new(t, f)
    s.collection.objects.link(o)
    o.location = (C + x, cy - 0.18, z)
    o.rotation_euler.x = math.pi / 2
    o.data.materials.append(m)


bpyFont = [
    b.data.fonts.load(
        "/usr/share/fonts/truetype/space-grotesk/SpaceGrotesk-" + w + ".ttf"
    )
    for w in ["Medium", "Bold"]
]


def poly(pts, m):
    a = b.data.meshes.new("UI")
    a.from_pydata([(C + x, cy - 0.2, z) for x, z in pts], [], [list(range(len(pts)))])
    o = b.data.objects.new("UI", a)
    s.collection.objects.link(o)
    o.data.materials.append(m)


poly(
    [
        (-40, 23),
        (-35, 23),
        (-38.5, 18.3),
        (-35, 18.3),
        (-42, 11.6),
        (-40, 16.6),
        (-43, 16.6),
    ],
    amber,
)
text("Lightning Piggy", -31, 18, 7.4, white)
for i in range(4):
    x = 33 + 2.55 * i
    poly(
        [(x, 15.2), (x + 1.65, 15.2), (x + 1.65, 17 + i * 1.4), (x, 17 + i * 1.4)],
        green,
    )
text("124,680", -41, -0.8, 19.6, white)
text("sats", 19, -3, 10.3, amber)
if music or native:
    poly([(-41, -14), (-41, -22), (-34.6, -18)], amber)
    rose = mat("Rose", (1, 0.06, 0.28), 0.5, 1.1)
    for i in range(39):
        h = 0.65 + (0.8 + 3.9 * math.sin(0.24 * i) ** 2) * (
            0.64 + 0.36 * math.sin(2.6 * i)
        )
        x = -30 + 1.88 * i
        poly(
            [(x, -18 - h), (x + 1.13, -18 - h), (x + 1.13, -18 + h), (x, -18 + h)],
            rose if i < 17 else plum,
        )
else:
    poly([(-41, -12), (41, -12), (41, -12.3), (-41, -12.3)], plum)
    text("+ 2,500 sats", -41, -19.7, 6.6, green)
    text("just now", 15, -19.7, 6.2, plum, False)
screen_parts = set(s.objects) - before_screen
before_cable = set(s.objects)
z = 8.598
# Low-profile 90 degree overmould and pink coiled lead.
cube((C + 62, portY + 3, z), (14, 13.4, 11.6), rubber, 1.6)
cube((C + 64, portY + 12, z), (7, 7, 7), rubber, 2)
curve = b.data.curves.new("USB C", "CURVE")
curve.dimensions = "3D"
curve.bevel_depth = 2.1
curve.bevel_resolution = 6
curve.resolution_u = 32
sp = curve.splines.new("BEZIER")
base = -H - 3
pts = [
    (C + 64, portY + 13, z),
    (C + 64, -20, z),
    (C + 69.86, -5.86, z),
    (C + 84, 0, z),
    (L + 6, 0, z),
    (L + 24, 0, z + 5),
    (L + 44, 1, z + 28),
    (L + 63, 3, z + 34),
    (L + 82, 5, z + 15),
    (L + 63, 8, z - 6),
    (L + 42, 11, z + 14),
    (L + 62, 14, z + 34),
    (L + 88, 16, z + 25),
    (L + 109, 15, z - 13),
    (L + 132, 12, base + 13),
    (L + 170, -1, base + 2.14),
    (L + 247, -11, base + 2.14),
    (L + 360, 18, base + 2.14),
]
if diagram:
    pts = pts[:5] + [(L + 28, 1, z + 5), (L + 45, 3, z + 15)]
if exploded:
    pts = pts[:5] + [(L + 36, 0, z), (L + 59, 5, z - 8), (L + 74, 12, z - 30)]
sp.bezier_points.add(len(pts) - 1)
for p, xyz in zip(sp.bezier_points, pts):
    p.co = xyz
    p.handle_right_type = p.handle_left_type = "AUTO"
sp.bezier_points[0].handle_right_type = "VECTOR"
obj = b.data.objects.new("Permanent lead", curve)
s.collection.objects.link(obj)
obj.data.materials.append(rubber)
if one:
    # The sleeve sits on the straight tangent of the tail. Keep the jacket
    # centred between the end of the bend and the outside face.
    sp.bezier_points[3].handle_right_type = "VECTOR"
    sp.bezier_points[4].handle_left_type = "VECTOR"
    b.ops.mesh.primitive_cylinder_add(
        vertices=64, radius=1, depth=8, location=(C + 88.6, 0, z),
        rotation=(0, math.pi / 2, 0),
    )
    sleeve = put(mat("Silicone sleeve", (0.12, 0.72, 0.66), 0.5))
    sleeve.scale = (4.32, 3.8, 1)
cable_group = set(s.objects) - before_cable
if audio_parts:
    for part in cable_group:
        part.hide_render = True
if exploded:
    cable_parts = set(s.objects) - before_cable
    shells[0].location.y = -75
    shells[1].location.y = 115
    for i, side in enumerate([-1, 1]):
        eye_part = min(
            (piece for piece in before_screen if piece not in shells),
            key=lambda piece: abs(piece.location.y - side * abs(eye[1])),
        )
        eye_part.location.y += shells[i].location.y
    for part in screen_parts:
        part.location.y -= 250
    for part in cable_parts:
        part.location.z += 107
    speaker((-174, 10, -42))
    for x in (-35, 35):
        for y, r, l, m in [
            (280, 1.5, 16, metal),
            (289.5, 2.85, 3, metal),
            (291, 1.6, 0.2, ink),
        ]:
            b.ops.mesh.primitive_cylinder_add(
                vertices=48,
                radius=r,
                depth=l,
                location=(x, y, -45),
                rotation=(math.pi / 2, 0, 0),
            )
            put(m)
        for j in range(12):
            b.ops.mesh.primitive_torus_add(
                major_radius=1.49,
                minor_radius=0.18,
                location=(x, 273 + j, -45),
                rotation=(math.pi / 2, 0, 0),
            )
            put(ink)
    if rear:
        # Rear detail shows only the components used in the first assembly step.
        for piece in s.objects:
            piece.hide_render = piece not in screen_parts and piece != shells[0]
        shells[0].location.y = 0
    # Both views show the four rear-loaded machine screws.
    for dx in (-43.75, 48.25):
        for z in (-25, 25):
            y = 259 if rear else 2
            if rear:
                # Dotted centre lines show the insertion axes in the rear view.
                for start, stop in [(7, 253), (-285, -62)]:
                    line = b.data.curves.new("Screw axis", "CURVE")
                    line.dimensions = "3D"
                    line.bevel_depth = 0.24
                    line.bevel_resolution = 1
                    for u in range(start, stop - 4, 10):
                        segment = line.splines.new("POLY")
                        segment.points.add(1)
                        for j, point in enumerate(segment.points):
                            point.co = (C + dx, u + 4 * j, z, 1)
                    obj = b.data.objects.new("Guide", line)
                    s.collection.objects.link(obj)
                    obj.data.materials.append(plum)
            for offset, radius, length, finish in [
                (0, 1.25, 6, metal),
                (4.2, 2.5, 2.4, metal),
                (5.42, 1.3, 0.08, ink),
            ]:
                b.ops.mesh.primitive_cylinder_add(
                    vertices=40,
                    radius=radius,
                    depth=length,
                    location=(C + dx, y + offset, z),
                    rotation=(math.pi / 2, 0, 0),
                )
                put(finish)
            for t in range(10):
                b.ops.mesh.primitive_torus_add(
                    major_radius=1.25,
                    minor_radius=0.11,
                    location=(C + dx, y - 2.7 + t * 0.55, z),
                    rotation=(math.pi / 2, 0, 0),
                )
                put(ink)
if exploded or audio_parts or diagram:
    # A level backdrop keeps the exploded view legible.
    nt = s.world.node_tree
    bg = nt.nodes["Background"]
    lp = nt.nodes.new("ShaderNodeLightPath")
    mix = nt.nodes.new("ShaderNodeMixRGB")
    mix.inputs[1].default_value = (0.2, 0.24, 0.32, 1)
    mix.inputs[2].default_value = (0.015, 0.024, 0.061, 1)
    nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs[0])
    nt.links.new(mix.outputs[0], bg.inputs[0])
else:
    b.ops.mesh.primitive_plane_add(size=20000, location=(0, 0, base - 0.025))
    put(floor)


def aim(o, p):
    o.rotation_euler = (Vector(p) - o.location).to_track_quat("-Z", "Y").to_euler()


def light(pos, w, size, c, target=(0, 0, 0)):
    b.ops.object.light_add(type="AREA", location=pos)
    o = b.context.object
    o.data.shape = "DISK"
    o.data.size = size
    o.data.energy = w * 10000
    o.data.color = c
    aim(o, target)


if native and not diagram:
    s.render.resolution_y = round(int(width) * 0.62)
    s.world.node_tree.nodes["Background"].inputs[0].default_value = (
        0.35,
        0.32,
        0.34,
        1,
    )
    floor.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (
        0.15,
        0.40,
        0.44,
        1,
    )
    side = 1 if view in ("coral66", "back") else -1
    light((-250, side * 210, 360), 305, 240, (1, 0.84, 0.76))
    light((205, side * 215, 145), 115, 285, (0.72, 0.86, 1))
    light((60, -side * 270, 245), 430, 220, (1, 0.79, 0.69))
    light((-305, -side * 45, 40), 45, 160, (1, 0.48, 0.39))
    light((105, -side * 400, 180), 185, 290, (0.74, 1, 0.94), (120, -side * 345, base))
elif music:
    # A low soft box for the cheek, two coloured edge lights and a satin floor.
    s.world.node_tree.nodes["Background"].inputs[0].default_value = (
        0.052,
        0.032,
        0.11,
        1,
    )
    floor_node = floor.node_tree.nodes["Principled BSDF"]
    floor_node.inputs["Base Color"].default_value = (0.038, 0.022, 0.098, 1)
    floor_node.inputs["Roughness"].default_value = 0.32
    floor_node.inputs["Metallic"].default_value = 0.23
    pink.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.34
    light((-240, -166, 237), 165, 205, (1.0, 0.64, 0.48))
    light((127, -208, 110), 76, 235, (0.72, 0.52, 1.0))
    if view == "reverse66":
        light((-65, 202, 150), 112, 195, (1, 0.52, 0.47))
        light((-70, -174, 111), 106, 130, (1, 0.18, 0.095))
        light((114, -397, 145), 330, 320, (0.52, 0.17, 1), (110, -430, base))
    else:
        light((-70, 164, 108), 165, 130, (1.0, 0.18, 0.095))
    light((219, 88, 112), 185, 125, (0.31, 0.28, 1.0), (105, 0, -22))
    light((-145, -78, -28), 8, 102, (0.95, 0.13, 0.26))
    light((80, 470, 130), 330, 320, (0.52, 0.17, 1), (110, 430, base))
elif diagram:
    light((-340, 90, 440), 295, 310, (1, 0.8, 0.69))
    light((190, -160, 200), 135, 190, (0.58, 0.72, 1))
    light((-150, 480, 180), 245, 230, (1, 0.94, 0.96), (0, 240, 0))
    light((-120, 404, -25), 38, 115, (0.69, 0.78, 1.0), (0, 320, 0))
    light((-92, -256, 140), 130, 190, (0.91, 0.88, 1), (0, -385, 0))
else:
    light((-185, -220, 350), 235, 270, (1, 0.82, 0.73))
    light((230, -105, 220), 113, 230, (0.73, 0.86, 1))
    light((35, 195, 235), 295, 210, (0.95, 0.69, 1))
    light((-280, 120, 45), 96, 140, (1, 0.47, 0.33))
    light((-30, -170, 45), 14, 130, (1, 0.84, 0.94))
    if rear:
        light((20, 140, 230), 145, 215, (1, 0.91, 0.83), (0, -215, 0))
    if audio_parts:
        light((-150, 440, 165), 250, 190, (1, 0.94, 0.96), (0, 240, 0))
b.ops.object.camera_add()
o = b.context.object
s.camera = o
o.data.lens = 66
o.data.clip_end = 5000
if exploded or audio_parts:
    o.location = (620, 855, 295) if rear else (-810, -585, 450)
    aim(o, (0, 0, 0))
    o.data.type = "ORTHO"
    o.data.ortho_scale = 506 if rear else 690
    if audio_parts:
        target = Vector((0, 128, 0))
        o.location = target + Vector((-780, 640, 220))
        aim(o, target)
        o.data.ortho_scale = 467
    b.context.view_layer.update()
    R = o.rotation_euler.to_quaternion()
    labelmat = mat("Labels", (0.8, 0.9, 1), 0.5, 1)

    def annotate(x, y, t, ax, ay):
        # Camera-plane leader and caption in the actual render.
        def pt(x, y):
            return o.location + R @ Vector((x, y, -500))

        f = b.data.curves.new(t, "FONT")
        f.font = bpyFont[True]
        f.body = t
        f.size = 10 if rear or audio_parts else 13.4
        f.align_x = "CENTER"
        f.align_y = "CENTER"
        obj = b.data.objects.new(t, f)
        s.collection.objects.link(obj)
        obj.location = pt(x, y)
        obj.rotation_euler = o.rotation_euler
        obj.data.materials.append(labelmat)
        v = pt(x, y + (10 if ay > y else -10))
        w = pt(ax, ay)
        b.ops.mesh.primitive_cylinder_add(
            vertices=12, radius=0.45, depth=(w - v).length, location=(w + v) / 2
        )
        put(labelmat).rotation_euler = (w - v).to_track_quat("Z", "Y").to_euler()
        b.ops.mesh.primitive_uv_sphere_add(radius=1.7, location=w)
        put(amber)

    if audio_parts:

        def label(x, y, title, point):
            v = R.inverted() @ (Vector(point) - target)
            annotate(x, y, title, v.x, v.y)

        label(-184, 69, "4 screws · 3 × 16 mm", (-26.1, 382, 26.1))
        label(-138, -106, "Grille", (0, 303, -37))
        label(-52, 92, "Same Sky GF0668", (0, 210, 29))
        label(62, -107, "Speaker seat", (0, 60, -38))
    elif rear:

        def mark(x, y, t, point):
            v = R.inverted() @ Vector(point)
            annotate(x, y, t, v.x, v.y)

        mark(-188, 120, "Waveshare ESP32-P4", (0, cy - 242, 26))
        mark(-182, -34, "M2.5 standoff", (C - 43.75, cy - 250 + 11.15, -25))
        mark(8, 117, "Display half", (-10, -10, 66))
        mark(-33, -113, "7 mm driver access", (C + 48.25, 0, -25))
        mark(165, -119, "4 × M2.5 × 6 mm", (C - 43.75, 263, -25))
        mark(153, 60, "3.1 mm hole at base", (C - 43.75, 0, 25))
    else:
        annotate(-267, 95, "2 × M3 screws", -244, 17)
        annotate(-152, 158, "Back half", -128, 95)
        annotate(-155, -157, "Same Sky 28 mm", -113, -94)
        annotate(18, 84, "Right-angle USB-C", 76, 112)
        annotate(63, -165, "Display half", 73, -84)
        annotate(244, 37, "4.3 inch touchscreen", 252, -42)
        annotate(-25, -109, "4 × M2.5 screws", -25, -36)
elif music:
    o.data.clip_end = 18000
    o.location = (-287, 586, 148) if view == "reverse66" else (-363, -534, 137)
    aim(o, (29, 0, -10))
    o.data.lens = 66
elif diagram:
    from assembly66 import arrange

    assembly_coords = arrange(
        o,
        shells,
        eyes,
        screen_parts,
        cable_group,
        basket,
        cover,
        hardware,
        bpyFont,
        metal,
        ink,
    )
elif native:
    o.location = (-315, 555, 171) if view in ("coral66", "back") else (-325, -545, 143)
    aim(o, (31, 0, -10))
    o.data.lens = 65
elif grille:
    o.location = (-225, 595, 182)
    aim(o, (32, 0, -8))
    o.data.lens = 65
elif view == "cable":
    o.location = (375, -347, 136)
    aim(o, (70, -6, -2))
    o.data.lens = 68
elif view == "side":
    o.location = (28, -640, 47)
    aim(o, (34, 0, 0))
    o.data.lens = 61
else:
    f = L / 104
    o.location = (-350 * f, -568 * f, 174 * f)
    aim(o, (30, -6, -6))
    o.data.lens = 66
if view == "assembly":
    from camera_detail import detail

    detail(o, *assembly_coords, mat, cube, light, ink)
if view in ("inside", "speakers"):
    from inside import arrange

    arrange(root, o, shells, view, ink, metal, bpyFont, mat, cube, light, aim)
if view in ("plates66", "beds"):
    from plates import arrange

    thumbnails = os.getenv("PIGGY_THUMBNAILS")
    arrange(
        root,
        o,
        pink,
        ink if one else cover.data.materials[0],
        mat,
        cube,
        light,
        aim,
        bpyFont,
        thumbnails,
        one,
    )
    if thumbnails:
        sys.exit(0)
b.ops.render.render(write_still=True)
