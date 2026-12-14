"""Piglet display half, insertion sweeps and nominal camera ribbon study in mm."""

import argparse
from pathlib import Path

import cadquery as cq
import numpy as np
import trimesh as tm
from check_piglet_extension import ANGLE, bounds, cable_gap, gauge, roll
from check_prints import mesh_signatures
from led_parts import read, root
from piglet_board import eye_camera
from piglet_pcb import OUT, PIG
from piglet_route import route
from route106 import clearance, jacket, obstacles
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.spatial import ConvexHull, cKDTree

BOARDS = [(21, 20, 3), (20, 24, 3.5), (24, 20, 3.5), (18.3, 10.3, 2)]


def sweep(shell, part):
    lo, hi = bounds(part)
    outline = np.array([(v.Y, v.Z) for v in part.Vertices()] + [(1, lo[2]), (1, hi[2])])
    for x, depth, polygon in [
        (9, hi[0] - lo[0], outline),
        (0, hi[0] - lo[0] + 9, outline[:-2]),
    ]:
        shape = (
            cq.Workplane("YZ", origin=(lo[0] + x, 0, 0))
            .polyline(polygon[ConvexHull(polygon).vertices].tolist())
            .close()
            .extrude(depth)
            .val()
        )
        overlap = shell.intersect(shape).Volume()
        print("entry" if x else "slide", round(overlap, 4))
        assert overlap < 0.001


def ribbon(length):
    # A smooth trial surface, not a developable strip or a material model.
    a = np.deg2rad(ANGLE)
    tangent = np.array([0, np.sin(a), -np.cos(a)])
    width = np.array([0, np.cos(a), np.sin(a)])
    ex = np.array([1.0, 0.0, 0.0])
    start = np.array([-59.47, -23, 22]) + tangent * (22 - 5.55 + length - 3.2)
    t = np.linspace(0, np.pi / 2, 80)[1:, None]
    bend = np.vstack(
        (
            start + np.linspace(0, 2, 26)[:, None] * tangent,
            start + 2 * tangent + 4 * (np.sin(t) * tangent + (1 - np.cos(t)) * ex),
        )
    )
    # Pair of tangent R4 arcs beside J1. Match the stock 3.901 mm tongue.
    t = np.linspace(0, np.arccos(1 - 2.8 / 8), 100)
    arc = np.column_stack((-4 * np.sin(t), 4 * (1 - np.cos(t)), np.zeros_like(t)))
    end = np.vstack((arc, 2 * arc[-1] - arc[-2::-1])) + [7.859, -35.65, 0]
    y = {20: -9.575691777, 24: -10.335899362}[length]
    ctrl = [
        bend[-1],
        [-48, -19, -17],
        [-37, -17, -14],
        [-28, y, -8],
        [-21, y - 2, -8],
        [-16, -21, -3],
        [-11, -31, -2.8],
        [-5, -33.35, -2.1],
        [-1, -33.1, -0.55],
        end[-1],
    ]
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(ctrl, axis=0), axis=1))]
    curve = CubicSpline(s, ctrl, bc_type=((1, ex), (1, ex)))
    u = np.linspace(0, s[-1], 850)[1:]

    def normalize(v):
        return v / np.linalg.norm(v, axis=1)[:, None]

    axis = normalize(curve(u, 1))
    angle = np.deg2rad(
        PchipInterpolator([-66, -54, -30, -23, 10], [8, 8, 70, 90, 90])(curve(u)[:, 0])
    )
    across = np.column_stack((np.zeros_like(angle), np.cos(angle), np.sin(angle)))
    across = normalize(across - axis * np.sum(axis * across, axis=1)[:, None])
    centre = np.vstack((bend, curve(u), end[-2::-1]))
    widths = np.vstack(
        (np.tile(width, (len(bend), 1)), across, np.tile([0, 0, 1], (len(end) - 1, 1)))
    )
    return (
        centre[:, None] + widths[:, None] * np.linspace(-6.25, 6.25, 49)[None, :, None]
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--assembly", type=Path, help="STEP re-exported from Piglet-PCB.sc"
    )
    parser.add_argument(
        "--hardware", action="store_true", help="also check local supplier models"
    )
    args = parser.parse_args()
    for tail in ("", "-106"):
        title = "Piglet-PLA" + tail
        expected = mesh_signatures(PIG / "PrusaSlicer" / (title + ".3mf"))
        expected[0] = mesh_signatures(OUT / "Display-PCB.3mf")[0]
        expected[-1] = mesh_signatures(OUT.parent / "Piglet-Cradle8.3mf")[0]
        assert mesh_signatures(OUT / (title + "-PCB.3mf")) == expected
    shell = read(OUT / "Display-PCB.step")
    assert shell.isValid() and len(shell.Solids()) == 1
    for f in ["Display-PCB", "Eye-test"]:
        mesh = tm.load(OUT / (f + ".stl"))
        print(f, mesh.extents, mesh.is_volume, mesh.body_count)
        assert mesh.is_volume and mesh.body_count == 1
        if f == "Display-PCB":
            assert abs(mesh.volume - shell.Volume()) < 0.002 * shell.Volume()
            display = mesh
    stock = read(PIG / "Piglet.step").Solids()
    old = min(stock, key=lambda p: p.Center().y if p.BoundingBox().xlen > 100 else 100)
    cradle = read(OUT.parent / "Cradle8.step")
    key = max((p for p in stock if p.Center().x < -45), key=lambda p: p.Center().x)
    if args.assembly:
        solids = read(args.assembly).Solids()
        print("assembly", [(round(p.Volume()), round(p.Center().x, 2)) for p in solids])
        assert len(solids) == 8
        for part in [shell, cradle] + [
            p for p in stock if p != old and p.Center().x >= key.Center().x
        ]:
            match = min(solids, key=lambda p: (p.Center() - part.Center()).Length)
            solids.remove(match)
            assert (match.Center() - part.Center()).Length < 0.001
            print("roundtrip", part.Volume(), match.Volume())
            assert abs(match.Volume() - part.Volume()) < 0.1
    if args.hardware:
        camera = roll(eye_camera(root / ".vendor/Piglet/Camera.step"))
        for part in [shell, cradle, key]:
            assert camera.intersect(part).Volume() < 0.001
    paths = [route(-25.313), route(-28.313), jacket(True)]
    for w, l, h in BOARDS:
        nominal = roll(gauge(w, l, h, 3.35))
        print(
            "w,l,h",
            w,
            l,
            h,
            "stock overlap",
            old.intersect(nominal).Volume(),
            "new gap",
            shell.distance(nominal),
        )
        board = roll(
            cq.Solid.makeBox(
                5.6, w + 0.5, l + 2, (-62.27, -23 - (w + 0.5) / 2, 5.55 + 2.5 - l - 0.5)
            )
        )
        turn = roll(
            cq.Solid.makeBox(6, 12.5, 7, (-59.72, -29.25, 5.55 + 2.5 - l - 0.5 - 7))
        )
        for part in [board, turn]:
            gap = min(part.distance(p) for p in (shell, cradle, key))
            usb = min(cable_gap(part, path) for path in paths)
            print("gauge gap", gap, "USB", usb)
            assert gap > 0 and usb > 0
            sweep(shell, part)
    display.apply_translation(
        (68 - display.bounds[1, 0], -55 - display.bounds[0, 1], 0)
    )
    display.apply_transform([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1]])
    models = {"Display": display}
    if args.hardware:
        for name, model in obstacles(True):
            if name in ("bits", "headers", "board", "Key", "Back", "glass"):
                # Only components on the approach side of the closed J1 model.
                if name == "bits":
                    model.update_faces(model.triangles[:, :, 0].max(1) < 8.143)
                models[name] = model
    for length in [20, 24]:
        surface = ribbon(length)
        distances = np.linalg.norm(np.diff(surface, axis=0), axis=2).sum(0) + 7.101
        print("edge / centre / edge", distances[::24])
        assert abs(distances[24] - 100) < 0.05
        points = surface[::2, ::2].reshape(-1, 3)
        gaps = [cKDTree(path).query(points)[0].min() - 2.65 for path in paths]
        print("sampled USB gaps", gaps)
        assert min(gaps) > 0
        for name, model in models.items():
            gap = clearance(model, points).min() - 0.15
            print(name, gap)
            assert gap > 0


if __name__ == "__main__":
    main()
