"""Blender 4.5 bpy studio. Arguments B hero 1920 20 or B cable 1440 16."""

import json
import math
import sys
from pathlib import Path

import bpy as b
from mathutils import Vector

root = Path(__file__).resolve().parents[1]
key, view, width, samples = sys.argv[-4:]
folder = next((root / "P4").glob(key + "-*"))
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
s.render.resolution_y = int(int(width) * (0.57 if view == "exploded" else 0.72))
s.render.resolution_percentage = 100
s.render.image_settings.file_format = "PNG"
s.render.filepath = str(root / "Renders" / (key + "-" + view + ".png"))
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
    b.ops.wm.stl_import(filepath=str(folder / (name + ".stl")))
    o = put(pink)
    shells.append(o)
    o.rotation_euler.x = math.radians(rot)
    o.location.y = -0.072 if rot > 0 else 0.072
    b.ops.object.shade_smooth_by_angle(angle=math.radians(32))
    # Subtle layer texture in actual print coordinates.
nt = pink.node_tree
tex = nt.nodes.new("ShaderNodeTexCoord")
wave = nt.nodes.new("ShaderNodeTexWave")
wave.bands_direction = "Z"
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


if view != "exploded":
    cylinder(front + 8.5, 0, 0, 18, 10, ink)
for side in [-1, 1]:
    cylinder(eye[0] - E + 4.5, side * abs(eye[1]), eye[2], 4.8, 0.14, ink)
before_screen = set(s.objects)
cy = -D + 2 + inset
cube((C, cy + 3.75, 0), (108, 6, 62), ink, 0.7)
cube((C, cy + 0.52, 0), (114.4, 1.04, 66.8), glass, 0.5)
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
poly([(-41, -12), (41, -12), (41, -12.3), (-41, -12.3)], plum)
text("+ 2,500 sats", -41, -19.7, 6.6, green)
text("just now", 15, -19.7, 6.2, plum, False)
for z in (8.598, -8.602):
    cube((C + 51, portY, z), (7.8, 4.1, 9.6), metal, 1.65)
    cube((C + 54.95, portY, z), (0.2, 3.1, 8.5), ink, 0.08)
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
if view == "exploded":
    pts = pts[:5] + [(L + 36, 0, z), (L + 59, 5, z - 8), (L + 74, 12, z - 30)]
sp.bezier_points.add(len(pts) - 1)
for p, xyz in zip(sp.bezier_points, pts):
    p.co = xyz
    p.handle_right_type = p.handle_left_type = "AUTO"
sp.bezier_points[0].handle_right_type = "VECTOR"
obj = b.data.objects.new("Permanent lead", curve)
s.collection.objects.link(obj)
obj.data.materials.append(rubber)
if view == "exploded":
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
    # Turned rim, basket and diaphragm of the sample driver.
    cylinder(-174, 10, -42, 17, 9, ink)
    cylinder(-178, 10, -42, 18, 1.4, metal)
    cylinder(-179, 10, -42, 15.8, 1, ink)
    cylinder(-180, 10, -42, 6, 1.2, metal)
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


light((-185, -220, 350), 235, 270, (1, 0.82, 0.73))
light((230, -105, 220), 113, 230, (0.73, 0.86, 1))
light((35, 195, 235), 295, 210, (0.95, 0.69, 1))
light((-280, 120, 45), 96, 140, (1, 0.47, 0.33))
light((-30, -170, 45), 14, 130, (1, 0.84, 0.94))
b.ops.object.camera_add()
o = b.context.object
s.camera = o
o.data.lens = 66
o.data.clip_end = 5000
if view == "exploded":
    o.location = (-810, -585, 450)
    aim(o, (0, 0, 0))
    o.data.type = "ORTHO"
    o.data.ortho_scale = 690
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
        f.size = 13.4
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

    annotate(-267, 95, "2 × M3 screws", -244, 17)
    annotate(-152, 158, "Back half", -128, 95)
    annotate(-155, -157, "36 mm speaker", -113, -94)
    annotate(18, 84, "Right-angle USB-C", 76, 112)
    annotate(63, -165, "Display half", 73, -84)
    annotate(244, 37, "4.3 inch touchscreen", 252, -42)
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
b.ops.render.render(write_still=True)
