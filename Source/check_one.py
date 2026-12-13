"""Validate the shared SolidCraft document, print orientation and clearances in mm."""

import argparse
import json
import subprocess
from pathlib import Path

import numpy as np
import trimesh as tm

root = Path(__file__).resolve().parents[1]
dest = root / "One"
assets = root / ".vendor/One"


def check(report, wide=False):
    b = {i["name"]: i for i in report["bodies"]}
    expected = (
        {"CradleWide"}
        if wide
        else {"Display", "Back", "Adapter", "Strap", "Cradle", "Key", "Lower", "Upper"}
    )
    assert set(b) == expected
    assert not any(
        f.get("warning")
        or f.get("error")
        or f["rolled_back"]
        or f["suppressed"]
        or f["type"] == "BaseFeature"
        for f in report["timeline"]
    )
    assert not any(p["error"] for p in report["params"])
    for item in b.values():
        assert item["closed"] and item["kernel"]["shells"] == 1
    return b


def inspect(cli):
    parts = {}
    for file in ("Piggy.sc", "CradleWide.sc"):
        report = json.loads(subprocess.check_output([cli, "eval", str(dest / file)]))
        parts.update(check(report, wide=file == "CradleWide.sc"))
    return parts


def samples(m, origins, direction):
    origins = np.array(origins)
    pts, i, _ = m.ray.intersects_location(
        origins, np.tile(direction, (len(origins), 1)), multiple_hits=False
    )
    assert len(i) == len(origins)
    return pts[np.argsort(i)]


def check_parts(b):
    for name, body in b.items():
        if name in ("Lower", "Upper"):
            continue  # checked as a pair by check_panel.py
        part = tm.load(dest / "Print" / (name + ".stl"))
        assert (
            part.is_volume and part.body_count == 1 and abs(part.bounds[0, 2]) < 0.001
        )
        assert abs(part.volume / body["volume_mm3"] - 1) < 0.002
        print(name, part.extents.round(3), flush=True)
    for name in ("Display", "Back"):
        part = tm.load(assets / (name + ".stl"))
        ys = [0.001, 0.5, 1, 2, 3, 5, 7, 9, 12, 15, 20]
        for x in [0, -40, -60, -75]:
            pts = samples(
                part,
                [(x, y * (1 if name == "Back" else -1), 95) for y in ys],
                [0, 0, -1],
            )
            print(name, "forehead", x, pts[:, 2].round(3))
            assert max(np.diff(pts[:, 2])) < 0.1
    panel = tm.load(assets / "Display.stl")
    envelope = np.ptp(
        np.vstack([panel.bounds, tm.load(assets / "Back.stl").bounds]), axis=0
    )
    print("Assembled shell dimensions in mm", envelope.round(3))
    roof = samples(
        panel,
        [(x, -52.281, z) for x in [63, 69, 76, 79.98] for z in [4.2, 8.6, 13]],
        [0, -1, 0],
    )
    end = samples(
        panel,
        [(80.001, y, z) for y in [-46.78, -49.68, -52.17] for z in [4.2, 8.6, 13]],
        [1, 0, 0],
    )
    print(
        "Min samples at elbow roof and end",
        -roof[:, 1].max() - 52.281,
        end[:, 0].min() - 80.001,
    )
    assert -roof[:, 1].max() > 53.28 and end[:, 0].min() > 81
    # Physical rim points outside each glass corner, ~2 mm from the opening.
    rim = samples(
        panel,
        [(3 + sx * 59, -80, sz * 35) for sx in [-1, 1] for sz in [-1, 1]],
        [0, 1, 0],
    )
    print("Corner samples", rim)
    assert rim[:, 1].max() < -55
    return panel


def ribbon(panel):
    # J1 to the eye coupler. Keep the original waypoints at 0.001 mm
    # resolution before applying the display and coupler offsets.
    y = -31.395
    start = np.array([-23.51, -51.35, 0])
    curve = np.array([start, [-41, -51.35, 0], [-50, y, -12], [-70, y, -12]])
    t = np.linspace(0, 1, 101)[:, None]
    path = (
        (1 - t) ** 3 * curve[0]
        + 3 * t * (1 - t) ** 2 * curve[1]
        + 3 * t * t * (1 - t) * curve[2]
        + t**3 * curve[3]
    )
    arc = np.array(
        [
            [-78.2 - 10 * np.sin(a), y, -2 - 10 * np.cos(a)]
            for a in np.linspace(0, np.pi / 2, 51)
        ]
    )
    path = np.vstack([path, np.linspace(path[-1], arc[0], 20)[1:-1], arc])
    path = np.char.mod("%.3f", path).astype(float)
    # Follow the glass offset at J1, tapering to zero before the bend.
    t = np.linspace(0, 1, 101)
    path[:101, 1] += 4.5 * (1 - 3 * t**2 + 2 * t**3)
    # Shift the trial coupler 1.4 mm towards the PCB to clear the cheek.
    # Shorten the straight segment before the 10 mm bend by the same amount.
    path[101:, 0] += 1.4 * np.clip((np.arange(101, len(path)) - 100) / 20, 0, 1)
    wave = np.sin(np.pi * np.clip((-path[:, 0] - 30) / 48, 0, 1)) ** 2

    def loop(a):
        route = path.copy()
        route[:, 1] += a * wave
        return route

    def length(points):
        return np.linalg.norm(np.diff(points, axis=0), axis=1).sum()

    lo, hi = 0, 28
    for _ in range(35):
        a = (lo + hi) / 2
        if length(loop(a)) < 94:
            lo = a
        else:
            hi = a
    for name, curve in [("Route", path), ("Loop", loop(hi))]:
        clearance = tm.proximity.closest_point(panel, curve)[1].min()
        print(
            name, "length", length(curve), "min radial clearance", clearance, flush=True
        )
        assert clearance > 4 and not panel.contains(curve).any()
        np.savetxt(
            dest / (name + ".csv"),
            curve,
            header="x_mm,y_mm,z_mm",
            delimiter=",",
            fmt="%.3f",
            comments="",
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", default="solidcraft-cli")
    args = parser.parse_args()
    ribbon(check_parts(inspect(args.cli)))
