"""Check candidate camera leads against the printed parts, in millimetres.

Run after exporting the assembly meshes. This checks centreline clearance,
coupler space and optionally the ribbon mid-surface near J1.
Ribbon torsion, latch motion, signals and component
heights require measurement on real parts.
"""

import argparse
from pathlib import Path

import cadquery as cq
import numpy as np
import trimesh as tm
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[1]
ONE = ROOT / "One"
Y = -31.395


def check_couplers():
    parts = cq.importers.importStep(str(ONE / "Piggy.step")).val().Solids()
    display = sorted(parts, key=lambda p: -p.Volume())[1]
    # Top edge at Z=11 for the same assumed camera insertion. Reject an
    # oversize bare PCB even before adding its two latch assemblies.
    for width, height, depth in [(15, 13, 4.4), (19.8, 21.2, 1), (21.2, 19.8, 1)]:
        pcb = cq.Solid.makeBox(
            depth, width, height, (-86.8 - depth / 2, Y - width / 2, 11 - height)
        )
        vol = abs(display.intersect(pcb).Volume())
        print("Coupler", width, height, depth, "overlap mm³", round(vol, 3), flush=True)
        if width == 15:
            assert vol < 0.001


def loop(peak):
    # Allow 5 mm of straight cable outside both sockets for a stiffener
    # up to 8 mm long, with 3 mm of insertion at each end.
    start = np.linspace([-23.51, -46.85, 0], [-28.51, -46.85, 0], 21)
    knots = [start[-1], [-53, peak, -6], [-77, Y, -13.5]]
    spline = CubicSpline([0, 1, 2], knots, bc_type=((1, [-32, 0, 0]), (1, [-25, 0, 0])))
    main = spline(np.linspace(0, 2, 301))
    # Turn towards the coupler at the bottom of the eye pocket.
    a = np.linspace(0, np.pi / 2, 61)
    arc = np.array(
        [-80.3 - 6.5 * np.sin(a), np.full_like(a, Y), -7 - 6.5 * np.cos(a)]
    ).T
    link = np.linspace(main[-1], arc[0], 15)
    end = np.linspace(arc[-1], [-86.8, Y, -2], 21)
    return np.vstack([start[:-1], main, link[1:-1], arc, end[1:]])


def length(curve):
    return np.linalg.norm(np.diff(curve, axis=0), axis=1).sum()


def check_board(curves):
    """Sample an 8.2 mm wide strip over the PCB, starting just beyond J1."""
    samples = []
    for curve in curves:
        # Keep the width near the board aligned to the connector, projecting
        # its Z axis onto the plane normal to the local cable tangent.
        local = curve[curve[:, 0] >= -58]
        tangent = np.gradient(local, axis=0)
        width = np.cross(tangent, np.cross([0, 0, 1], tangent))
        width /= np.linalg.norm(width, axis=1)[:, None]
        strip = (
            local[:, None, :]
            + width[:, None, :] * np.linspace(-4.1, 4.1, 31)[None, :, None]
        )
        samples.append(strip[1:].reshape(-1, 3))
    points = np.vstack(samples)
    # Cut down the search to triangles within 1 mm of the sample bounds.
    low, high = points.min(axis=0) - 1, points.max(axis=0) + 1
    nearby = []
    for name in ("pcb", "nylon", "pins", "posts", "silver", "chip", "glass"):
        local_mesh = tm.load(ROOT / ".vendor" / (name + ".stl"), process=False)
        triangles = local_mesh.triangles[:, :, [1, 2, 0]] * [1, -1, -1] + [3, -55, 0]
        mask = ((triangles.min(axis=1) < high) & (triangles.max(axis=1) > low)).all(
            axis=1
        )
        nearby.append(triangles[mask])
    vertices = np.concatenate(nearby).reshape(-1, 3)
    board = tm.Trimesh(vertices, np.arange(len(vertices)).reshape(-1, 3))
    # Points outside the inflated mesh bounds cannot be the closest here.
    points = points[
        ((points > board.bounds[0] - 1) & (points < board.bounds[1] + 1)).all(axis=1)
    ]
    gap = tm.proximity.closest_point(board, points)[1].min()
    print("Sampled board surface gap mm", round(gap, 3))
    # Half the nominal 0.30 mm stiffener thickness, before tolerances.
    assert gap > 0.15


def check_loops(include_board):
    parts = [
        tm.load(ROOT / ".vendor" / "One" / (name + ".stl"))
        for name in (
            "Display",
            "Back",
            "Key",
            "Cradle",
            "CradleWide",
            "Adapter",
            "Strap",
        )
    ]
    curves = []
    for nominal in (99, 102, 105):
        target = nominal - 6
        peak = brentq(lambda p, goal=target: length(loop(p)) - goal, -30, -3)
        curve = loop(peak)
        curves.append(curve)
        assert abs(length(curve) - target) < 0.001
        minimum = min(
            tm.proximity.closest_point(mesh, curve)[1].min() for mesh in parts
        )
        print(
            nominal,
            "mm cable, free length",
            target,
            "min sampled gap",
            round(minimum, 3),
            flush=True,
        )
        assert minimum > 4.1 and all(not mesh.contains(curve).any() for mesh in parts)
        if nominal == 102:
            np.savetxt(
                ONE / "Loop102.csv",
                curve,
                header="x_mm,y_mm,z_mm",
                delimiter=",",
                fmt="%.3f",
                comments="",
            )

    if include_board:
        check_board(curves)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--board", action="store_true", help="Include local Source/board.py meshes"
    )
    args = parser.parse_args()
    check_couplers()
    check_loops(args.board)
