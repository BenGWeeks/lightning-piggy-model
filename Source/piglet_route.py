"""Gauge two possible free lengths of the Piglet's USB jacket against exported parts."""

from pathlib import Path

import numpy as np
import trimesh as tm

assets = Path(__file__).resolve().parents[1] / ".vendor/Piglet"


def route(x):
    # right-angle male, relaxed turn towards the snout
    t = np.linspace(0, 1, 151)[:, None]
    a = (
        (1 - t) ** 3 * [34.5, -28.13, 0]
        + 3 * t * (1 - t) ** 2 * [34.5, -14, 0]
        + 3 * t**2 * (1 - t) * [24, -5, -9.5]
        + t**3 * [9, -5, -9.5]
    )
    # tangent 180 degree loop
    b = t * np.pi
    h = np.column_stack(
        (x - 15 * np.sin(b), -17 + 12 * np.cos(b), -0.5 - 9 * np.cos(b))
    )
    # return up to the socket
    rise = np.hypot(29, 8.598 - 8.5)
    r = (44**2 + rise**2) / (4 * rise)
    angle = 2 * np.arctan(rise / 44)

    def arc(i):
        theta = (t if i == 1 else 1 - t) * angle
        d = r * (1 - np.cos(theta)) / rise
        return np.column_stack(
            (
                -2 + 44 * (i < 0) + i * r * np.sin(theta),
                -29 * (i > 0) + i * 29 * d,
                8.5 + 0.098 * (i < 0) + i * 0.098 * d,
            )
        )

    return np.vstack(
        [
            a,
            np.linspace(a[-1], h[0], 111)[1:-1],
            h,
            np.linspace(h[-1], arc(1)[0], 111)[1:-1],
            arc(1),
            arc(-1)[1:],
        ]
    )


if __name__ == "__main__":
    for turn in [-22.465, -30.965]:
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
