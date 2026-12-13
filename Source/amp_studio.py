"""Show the supplier PCB and an illustrative two-position screw terminal."""

import math

import bpy as b
from amplifier import PCB, SEAT, X, Z


def terminal(offset, mat, cube, metal, ink):
    dx, dy, dz = offset
    x, y, z = X + 1 + dx, SEAT - PCB + dy, Z + dz
    green = mat("Speaker terminal", (0.05, 0.55, 0.25))
    cube((x, y - 4.5, z), (7.5, 9, 7.4), green, 0.32)
    for sign in (-1, 1):
        level = z + 1.75 * sign
        cube((x - 3.76, y - 2.6, level), (0.05, 3.25, 2.85), ink, 0.02)
        for radius, depth, material in ((1.47, 9.02, ink), (1.27, 9.08, metal)):
            b.ops.mesh.primitive_cylinder_add(
                vertices=40,
                radius=radius,
                depth=0.12,
                location=(x, y - depth, level),
                rotation=(math.pi / 2, 0, 0),
            )
            b.context.object.data.materials.append(material)
        cube((x, y - 9.16, level), (2.15, 0.08, 0.38), ink).rotation_euler.y = (
            0.7 * sign
        )


def demo(
    root, camera, aim, mesh, label, mat, cube, screw, metal, ink, white, mint, light
):
    """Use the same pocket crop as the test print in all three steps."""
    from amplifier import CENTRES

    scene = b.context.scene
    scene.render.resolution_y = round(scene.render.resolution_x * 0.46)
    camera.data.ortho_scale = 119
    camera.location = (-85, -680, 122)
    aim(camera, (0, 10, 0))
    pink = mat("Shell pink", (0.96, 0.26, 0.37))
    brass = mat("M2 brass", (0.97, 0.54, 0.075), 0.28, 0.08, 0.55)
    pcb = mat("Board", (0.04, 0.15, 0.42))
    red = mat("Speaker lead", (0.88, 0.03, 0.05))
    for i, (x, title, caption) in enumerate(
        (
            (-38, "1   |   Heat-set inserts", "2 × Ruthex RX-M2x4"),
            (0, "2   |   Mount the PCB", "2 × M2 × 6 mm pan heads"),
            (38, "3   |   Route the leads", "Terminal faces the speaker"),
        )
    ):
        dx = x - 52.25
        b.ops.wm.stl_import(filepath=str(root / "One/Print/Amp.stl"))
        sample = b.context.object
        sample.rotation_euler.x = math.pi / 2
        sample.location = (x, 23, 0)
        sample.data.materials.append(pink)
        label(x, 22, 2.95, title, white)
        label(x, -20.2, 2.24, caption, mint)
        for z in CENTRES:
            if i == 0:
                mesh("One/M2.stl", (dx + X, SEAT - 14, z + 15), brass)
            else:
                screw(dx + X, SEAT - PCB if i == 2 else -4, z + 15, 1.9)
                if i == 1:
                    b.ops.mesh.primitive_cylinder_add(
                        vertices=36,
                        radius=1,
                        depth=6,
                        location=(dx + X, -1, z + 15),
                        rotation=(math.pi / 2, 0, 0),
                    )
                    b.context.object.data.materials.append(metal)
        if i:
            shift = (dx, 0 if i == 2 else -5, 15)
            mesh("One/Amplifier.stl", shift, pcb)
            terminal(shift, mat, cube, metal, ink)
        if i == 2:
            for sign, paint in ((1, red), (-1, ink)):
                wire = b.data.curves.new("Speaker exit", "CURVE")
                wire.dimensions = "3D"
                wire.bevel_depth = 0.68
                wire.bevel_resolution = 4
                spline = wire.splines.new("BEZIER")
                spline.bezier_points.add(3)
                for pt, xyz in zip(
                    spline.bezier_points,
                    [
                        (28, 11, 1.75 * sign),
                        (23, 11, 1.75 * sign),
                        (20 + sign, 6, 1.75 * sign),
                        (20 + sign, -3, 1.75 * sign),
                    ],
                    strict=True,
                ):
                    pt.co = xyz
                    pt.handle_left_type = pt.handle_right_type = "AUTO"
                wire.materials.append(paint)
                scene.collection.objects.link(b.data.objects.new(wire.name, wire))
    light((-45, -100, 65), 17, 65, (1, 0.9, 0.8))
    light((54, -115, 22), 22, 64, (0.76, 0.88, 1))
