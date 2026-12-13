"""Render the two assembled undersides to scale with the Blender Python used for studio.py."""

from math import pi
from pathlib import Path

import bpy
from mathutils import Vector

root = Path(__file__).resolve().parents[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 8
scene.cycles.use_denoising = True
scene.render.threads_mode = "FIXED"
scene.render.threads = 4
scene.render.resolution_x = 2160
scene.render.resolution_y = 828
scene.render.resolution_percentage = 100
scene.render.filepath = str(root / "Renders/One-soles.png")
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
scene.world = bpy.data.worlds.new("Ink")
scene.world.color = (0.024, 0.04, 0.076)

bpy.ops.object.camera_add(location=(0, 0, -360), rotation=(pi, 0, 0))
scene.camera = bpy.context.object
scene.camera.data.type = "ORTHO"
scene.camera.data.ortho_scale = 396
scene.camera.data.clip_end = 1000

pink = bpy.data.materials.new("PLA")
pink.diffuse_color = (1, 0.20, 0.34, 1)
pink.roughness = 0.48
# Boost the contact shadow on the cavity floors so the cuts read at README size.
shade = pink.copy()
shade.name = "Recess shading"
shade.diffuse_color = (0.36, 0.028, 0.065, 1)
for folder, x, height in (("One", -74, 71), ("Piglet", 112, 55)):
    for part in ("Display", "Back"):
        path = root / ".vendor" / folder / (part + ".stl")
        bpy.ops.wm.stl_import(filepath=str(path))
        obj = bpy.context.object
        obj.location = (x, 0, height)
        obj.data.materials.append(pink)
        obj.data.materials.append(shade)
        for face in obj.data.polygons:
            if abs(face.center.z + height - 0.6) < 0.001 and face.normal.z < -0.999:
                face.material_index = 1
        bpy.ops.object.shade_smooth_by_angle(angle=pi / 6)

for position, size, power in [
    ((-110, -230, -112), 98, 1450000),
    ((235, -160, -95), 130, 820000),
    ((5, 210, -64), 145, 480000),
]:
    bpy.ops.object.light_add(type="AREA", location=position)
    lamp = bpy.context.object
    lamp.rotation_euler = (-Vector(position)).to_track_quat("-Z", "Y").to_euler()
    lamp.data.energy = power
    lamp.data.size = size

bpy.ops.render.render(write_still=True)
