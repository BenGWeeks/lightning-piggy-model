"""Gauge two possible free lengths of the Piglet's USB jacket against exported parts."""

from pathlib import Path

import numpy as np
import trimesh as tm

assets = Path(__file__).resolve().parents[1] / ".vendor/Piglet"


def route(x):
    # Turn the jacket out of the elbow on two tangent circular arcs.
    # The first is tilted downwards. The next levels the run towards the snout.
    angle = 0.72
    c, s = np.cos(angle), np.sin(angle)
    r = 16.63
    a = np.linspace(0, np.pi / 2, 101)
    elbow = np.column_stack(
        (
            34.5 - r * c * (1 - np.cos(a)),
            -20.13 + r * np.sin(a),
            -r * s * (1 - np.cos(a)),
        )
    )
    b = np.linspace(angle, 0, 61)
    level = elbow[-1] + np.column_stack(
        (r * (np.sin(b) - s), np.zeros_like(b), r * (c - np.cos(b)))
    )
    # U-turn in an inclined plane to clear the display ribs and return
    # towards the socket. The cable enters the neck at (30, 0, 8.598).
    radius = 15.6
    dz = np.sqrt(radius**2 - 9.5**2)
    h = np.linspace(0, np.pi, 151)
    bend = np.column_stack(
        (
            x - radius * np.sin(h),
            -13 + 9.5 * np.cos(h),
            level[-1, 2] + dz * (1 - np.cos(h)),
        )
    )
    gap = 8.598 - bend[-1, 2]
    rise = np.hypot(22.5, gap)
    run = 30
    radius = (run**2 + rise**2) / (4 * rise)
    turn = 2 * np.arctan(rise / run)

    def arc(i):
        theta = np.linspace(0, turn, 91) if i == 1 else np.linspace(turn, 0, 91)
        d = radius * (1 - np.cos(theta)) / rise
        return np.column_stack(
            (
                run * (i < 0) + i * radius * np.sin(theta),
                -22.5 * (i > 0) + i * 22.5 * d,
                8.598 - gap * ((i > 0) - i * d),
            )
        )

    return np.vstack(
        [
            elbow,
            level[1:],
            np.linspace(level[-1], bend[0], 111)[1:-1],
            bend,
            np.linspace(bend[-1], arc(1)[0], 111)[1:-1],
            arc(1),
            arc(-1)[1:],
        ]
    )


if __name__ == "__main__":
    for turn in [-25.313, -28.313]:
        pts = route(turn)
        d = np.diff(pts, axis=0)
        dr = np.linalg.norm(d, axis=1)
        radii = (dr[1:] + dr[:-1]) / (
            2 * np.linalg.norm(np.diff(d / dr[:, None], axis=0), axis=1) + 1e-16
        )
        print("Jacket", round(dr.sum(), 1), "minimum radius", round(min(radii), 2))
        assert min(radii) >= 14.999 and dr.max() < 0.5
        for name in ["Display", "Back", "Key", "Strap", "Lower", "Upper"]:
            mesh = tm.load(assets / (name + ".stl"), process=False)
            # Check a 5 mm jacket with half the sampling interval as margin.
            distances = np.concatenate(
                [
                    tm.proximity.closest_point(mesh, p)[1]
                    for p in np.array_split(pts, 32)
                ]
            )
            print(name, round(min(distances), 3), pts[np.argmin(distances)], flush=True)
            assert min(distances) > 2.75
