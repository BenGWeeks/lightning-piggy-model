"""Render the current enclosure with Blender 4.5 bpy. See One/README.md."""

import json
import math
import os
import sys
from pathlib import Path

import bpy as b
from flash import FLASH
from mathutils import Matrix, Vector

panel_views = ("panel", "socket", "capture", "connected", "trays", "trays106")
root = Path(__file__).resolve().parents[1]
view, width, samples = sys.argv[-3:]
output_view = view
piglet_inside = view in ("piglet-inside", "piglet-speakers")
if piglet_inside:
    view = view.removeprefix("piglet-")
forehead = view in ("bolt", "plain")
bolt = view in ("bolt", "grille", "both", "feature", "social", "family", "assembly")
if view in ("grille", "both"):
    view = "back"
if forehead:
    view = "front"
if (
    view
    not in (
        "front",
        "feature",
        "back",
        "pupils",
        "optic",
        "led",
        "led-camera",
        "assembly",
        "beds",
        "led-beds",
        "inside",
        "amp",
        "adapter",
        "speakers",
        "social",
        "family",
        "piglet",
        "piglet-back",
        "piglet-assembly",
        "piglet-plate",
        "piglet-plate106",
        "route106",
        "piglet-route106",
    )
    and view not in panel_views
):
    raise ValueError(f"Unknown view {view}")
back_folder = root / (".vendor/Piglet" if piglet_inside else ".vendor/One")
lit_eye = view in ("led", "led-camera", "feature")
if lit_eye:
    back_folder = root / ".vendor/LED"
diagram = view in ("assembly", "piglet-assembly")
folder = root / "One"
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
s.render.resolution_y = round(int(width) * 0.49) if diagram else int(int(width) * 0.72)
s.render.resolution_percentage = 100
s.render.image_settings.file_format = "PNG"
s.render.filepath = str(root / "Renders" / f"One-{output_view}.png")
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
    (0.96, 0.26, 0.37),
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
inlays = []
for name, rot in [("Display", 90), ("Back", -90)]:
    if bolt:
        path = root / (
            ".vendor/Piglet/Bolt" if os.getenv("PIGGY_PIGLET") else ".vendor/Bolt"
        )
        b.ops.wm.stl_import(filepath=str(path / (name + "Yellow.stl")))
        inset_part = put(mat("Golden yellow PLA", (0.88, 0.70, 0.001), 0.5))
        inlays.append(inset_part)
        inset_part.location.y = -0.072 if rot > 0 else 0.072
        b.ops.object.shade_smooth_by_angle(angle=math.radians(32))
        pink_name = "BackLEDPink" if lit_eye and name == "Back" else name + "Pink"
        b.ops.wm.stl_import(filepath=str(path / (pink_name + ".stl")))
    elif view in ("led", "inside") and not piglet_inside and name == "Back":
        # Undo led_parts.bed() so the raised grille sits in assembly coordinates.
        b.ops.wm.stl_import(filepath=str(folder / "LED/Print/BackBolt.stl"))
        b.context.object.rotation_euler.x = -math.pi / 2
        b.ops.object.transform_apply(location=False, rotation=True, scale=False)
    else:
        b.ops.wm.stl_import(filepath=str(back_folder / (name + ".stl")))
    o = put(pink)
    shells.append(o)
    o.location.y = -0.072 if rot > 0 else 0.072
    b.ops.object.shade_smooth_by_angle(angle=math.radians(32))
    # Subtle layer texture in actual print coordinates.
nt = pink.node_tree
tex = nt.nodes.new("ShaderNodeTexCoord")
wave = nt.nodes.new("ShaderNodeTexWave")
wave.bands_direction = "Y"
wave.inputs["Scale"].default_value = 9
nt.links.new(tex.outputs["Object"], wave.inputs["Vector"])
bump = nt.nodes.new("ShaderNodeBump")
bump.inputs["Strength"].default_value = 0.13
bump.inputs["Distance"].default_value = 0.035
nt.links.new(wave.outputs["Fac"], bump.inputs["Height"])
nt.links.new(bump.outputs["Normal"], nt.nodes["Principled BSDF"].inputs["Normal"])


if view == "led-camera":
    view = "optic"

# Seat each black insert level with the lip of its Ø10 recess. The two
# shell offsets make the seam visible in the assembled views.
black = mat("Black PLA", (0.004, 0.005, 0.009), 0.52)
black.node_tree.nodes["Principled BSDF"].inputs[
    "Specular IOR Level"
].default_value = 0.16
for i, shell in enumerate(shells):
    if i == 0 and (diagram or view in ("optic", "feature")):
        continue
    if i == 1 and lit_eye:
        b.ops.wm.stl_import(filepath=str(folder / "LED/Print/RedEye.stl"))
        # Illustrative falloff from the diode behind the closed face.
        resin = mat("Translucent red PLA", (0.28, 0.001, 0.003), 0.48)
        graph = resin.node_tree
        shader = graph.nodes["Principled BSDF"]
        shader.inputs["Specular IOR Level"].default_value = 0.12
        shader.inputs["Emission Color"].default_value = (1, 0.008, 0.002, 1)
        radius = graph.nodes.new("ShaderNodeVectorMath")
        radius.operation = "DISTANCE"
        radius.inputs[1].default_value = (0, 0, 12.3)
        graph.links.new(
            graph.nodes.new("ShaderNodeTexCoord").outputs["Object"], radius.inputs[0]
        )
        power = graph.nodes.new("ShaderNodeMapRange")
        power.interpolation_type = "SMOOTHSTEP"
        for pin, value in zip(list(power.inputs)[1:5], (1.7, 4.3, 3.5, 0.02)):
            pin.default_value = value
        graph.links.new(radius.outputs["Value"], power.inputs[0])
        graph.links.new(power.outputs[0], shader.inputs["Emission Strength"])
        diffuser = put(resin)
        diffuser.parent = shell
        diffuser.rotation_euler.y = -math.pi / 2
        diffuser.location = (-85, -eye[1], eye[2])
        b.ops.object.shade_smooth_by_angle(angle=0.6)
        continue
    b.ops.wm.stl_import(filepath=str(folder / "Print/Pupil.stl"))
    pupil = put(black)
    thickness = pupil.dimensions.z
    pupil.parent = shell
    pupil.rotation_euler.y = -math.pi / 2
    lip = eye[0] - math.sqrt(E**2 - 5**2)
    pupil.location = (lip + thickness, eye[1] * (1 if i == 0 else -1), eye[2])
    if diagram:
        pupil.location.x = -154
    b.ops.object.shade_smooth_by_angle(angle=0.6)

if view in ("optic", "feature"):
    # Same 3.5-inch kit reference and alignment as camera_reference.py.
    b.ops.wm.stl_import(filepath=str(root / ".vendor/One/Cradle.stl"))
    put(ink).parent = shells[0]
    b.ops.wm.stl_import(filepath=str(root / ".vendor/Camera/Camera.stl"))
    module = put(ink)
    module.parent = shells[0]
    module.location = (-87.75, eye[1], eye[2])
    module.data.materials.append(mat("Lens", (0.025, 0.082, 0.11), 0.12, 0, 0.5))
    for face in module.data.polygons:
        if face.center.x < -4.02:
            face.material_index = 1

b.ops.wm.stl_import(filepath=str(root / ".vendor/One/GF0668.stl"))
basket = put(ink)
if not diagram:
    from assembly66 import shell_hardware

    if view != "capture":
        shell_hardware(False, ink)
    else:
        basket.hide_render = True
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
    if group == "chip":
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


# The screen icon, title artwork and printable inlays share the mascot outline.
poly([(-39 + x * 0.302, 17.3 + z * 0.302) for x, z in FLASH], amber)
text("Lightning Piggy", -31, 18, 7.4, white)
for i in range(4):
    x = 33 + 2.55 * i
    poly(
        [(x, 15.2), (x + 1.65, 15.2), (x + 1.65, 17 + i * 1.4), (x, 17 + i * 1.4)],
        green,
    )
text("124,680", -41, -0.8, 19.6, white)
text("sats", 19, -3, 10.3, amber)
poly([(-41, -14), (-41, -22), (-34.6, -18)], amber)
rose = mat("Rose", (1, 0.06, 0.28), 0.5, 1.1)
for i in range(39):
    h = 0.65 + (0.8 + 3.9 * math.sin(0.24 * i) ** 2) * (0.64 + 0.36 * math.sin(2.6 * i))
    x = -30 + 1.88 * i
    poly(
        [(x, -18 - h), (x + 1.13, -18 - h), (x + 1.13, -18 + h), (x, -18 + h)],
        rose if i < 17 else plum,
    )
screen_parts = set(s.objects) - before_screen
before_cable = set(s.objects)
z = 8.598
from panel_studio import extension

extension(root, view, cube, mat, ink)
external = set(s.objects)
cube((103.6, 0, z), (22, 14, 8), rubber, 2)
cube((117.6, 0, z), (10, 8, 7), rubber, 2.5)
curve = b.data.curves.new("USB C", "CURVE")
curve.dimensions = "3D"
curve.bevel_depth = 2.1
curve.bevel_resolution = 6
curve.resolution_u = 32
sp = curve.splines.new("BEZIER")
base = -H - 3
pts = [
    (119, 0, z),
    (125, 0, z),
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
if view == "feature":
    # Let the flexible tail curl clear of the rump and run off the left edge.
    pts[2:] = [
        (L + 28, 16, z + 6),
        (L + 39, 40, z + 29),
        (L + 49, 61, z + 37),
        (L + 65, 78, z + 19),
        (L + 61, 58, z - 5),
        (L + 44, 37, z + 14),
        (L + 54, 57, z + 37),
        (L + 68, 81, z + 27),
        (L + 86, 96, z - 13),
        (L + 113, 101, base + 10),
        (L + 173, 110, base + 2.14),
        (L + 299, 144, base + 2.14),
    ]
if diagram:
    pts = pts[:2] + [(L + 45, 3, z + 15)]
sp.bezier_points.add(len(pts) - 1)
for p, xyz in zip(sp.bezier_points, pts):
    p.co = xyz
    p.handle_right_type = p.handle_left_type = "AUTO"
sp.bezier_points[0].handle_right_type = "VECTOR"
obj = b.data.objects.new("Removable lead", curve)
s.collection.objects.link(obj)
obj.data.materials.append(rubber)
if view in panel_views and view != "connected":
    for part in set(s.objects) - external:
        part.hide_render = True
cable_group = set(s.objects) - before_cable
product_objects = set(s.objects)
if diagram:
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


if not diagram:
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
    side = 1 if view in ("back", "led", "feature", "piglet-back") else -1
    light((-250, side * 210, 360), 305, 240, (1, 0.84, 0.76))
    light((205, side * 215, 145), 115, 285, (0.72, 0.86, 1))
    light((60, -side * 270, 245), 430, 220, (1, 0.79, 0.69))
    light((-305, -side * 45, 40), 45, 160, (1, 0.48, 0.39))
    light((105, -side * 400, 180), 185, 290, (0.74, 1, 0.94), (120, -side * 345, base))
else:
    light((-340, 90, 440), 295, 310, (1, 0.8, 0.69))
    light((190, -160, 200), 135, 190, (0.58, 0.72, 1))
    light((-150, 480, 180), 245, 230, (1, 0.94, 0.96), (0, 240, 0))
    light((-120, 404, -25), 38, 115, (0.69, 0.78, 1.0), (0, 320, 0))
    light((-92, -256, 140), 130, 190, (0.91, 0.88, 1), (0, -385, 0))
b.ops.object.camera_add()
o = b.context.object
s.camera = o
o.data.lens = 66
o.data.clip_end = 5000
if view == "assembly":
    from assembly66 import arrange

    assembly_coords = arrange(
        o,
        shells,
        screen_parts,
        cable_group,
        basket,
        bpyFont,
        metal,
        ink,
    )
    for inlay, shell in zip(inlays, shells, strict=True):
        inlay.location.y = shell.location.y
elif view == "feature":
    o.location = (-548, 325, 219)
    aim(o, (9, 0, -7))
    o.data.lens = 70
elif view == "led":
    o.location = (-483, 373, 145)
    aim(o, (18, 0, -9))
    o.data.lens = 65
else:
    o.location = (-315, 555, 171) if view == "back" else (-325, -545, 143)
    aim(o, (31, 0, -10))
    o.data.lens = 65
    if forehead:
        o.location = (-427, -300, 239)
        aim(o, (6, 0, 0))
        o.data.lens = 60
    elif output_view == "both":
        o.location = (-383, 406, 218)
        aim(o, (8, 0, -10))
        o.data.lens = 60
if view in ("pupils", "optic"):
    o.data.type = "ORTHO"
    o.data.ortho_scale = 123
    o.location = (-465, -19, 36)
    aim(o, (-94, 0, 16))
if view == "assembly":
    from camera_detail import detail

    detail(o, *assembly_coords, mat, cube, light, ink)
if view in ("inside", "speakers", "amp", "adapter"):
    from inside import arrange

    arrange(
        root,
        o,
        shells,
        view,
        ink,
        metal,
        bpyFont,
        mat,
        cube,
        light,
        aim,
        piglet=piglet_inside,
    )
if view in panel_views:
    from panel_studio import arrange

    arrange(view, o, shells, light, aim)
if view in ("route106", "piglet-route106"):
    from panel_studio import routing

    routing(root, view == "piglet-route106", o, aim, light, cube, mat, ink, pink)
if view in ("beds", "led-beds", "piglet-plate", "piglet-plate106"):
    from plates import arrange

    thumbnails = None if view == "led-beds" else os.getenv("PIGGY_THUMBNAILS")
    arrange(
        root,
        o,
        pink,
        ink,
        mat,
        cube,
        light,
        aim,
        bpyFont,
        thumbnails,
        led=bool(os.getenv("PIGGY_LED")),
        raised_plate=view == "led-beds",
        combined=view if view.startswith("piglet-plate") else False,
    )
    if thumbnails:
        sys.exit(0)
if view in ("family", "social", "piglet", "piglet-back", "piglet-assembly"):
    from piglet_studio import build

    build(
        root,
        product_objects,
        cable_group,
        o,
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
        bpyFont,
    )
    if view in ("family", "social"):
        from social import arrange

        arrange(o, floor, bpyFont)
if bolt and os.getenv("PIGGY_THUMBNAILS"):
    s.render.resolution_x = s.render.resolution_y = 256
    s.render.film_transparent = True
    o.data.type = "ORTHO"
    o.data.ortho_scale = 240
    for name, side, shell, inlay in zip(
        ("Display", "Back"), (-1, 1), shells, inlays, strict=True
    ):
        for part in s.objects:
            part.hide_render = part.type not in ("LIGHT", "CAMERA") and part not in (
                shell,
                inlay,
            )
        o.location = (-270, side * 460, 215)
        aim(o, (-6, side * 22, 0))
        if lit_eye:
            if name == "Display":
                continue
            name = "BackLED"
        s.render.filepath = str(Path(os.environ["PIGGY_THUMBNAILS"]) / (name + ".png"))
        b.ops.render.render(write_still=True)
else:
    b.ops.render.render(write_still=True)
