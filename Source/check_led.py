"""Check the LED seat, insertion and an indicative wire path. Dimensions in mm."""

import argparse

import cadquery as cq
import numpy as np
import trimesh as tm
from led import y, z
from led_parts import out, read, root
from panel_route import route
from scipy.interpolate import PchipInterpolator
from scipy.spatial.distance import cdist


def rod(x, end, radius, offset=0):
    return cq.Solid.makeCylinder(radius, end - x, (x, y, z + offset), (1, 0, 0))


def check_seat(bolt=False):
    diffuser = (
        read(out / "RedEye.step")
        .rotate((0, 0, 0), (0, 1, 0), -90)
        .translate((-85, y, z))
    )
    # FD-3AR40-1, Adafruit 4202. Include +0.2 tolerance, bound the dome
    # by a cylinder and allow 0.5 mm radial flash on the flange. Keep the flange rear at -90.85, 5.85 into the part.
    led = rod(-96.35, -90.85, 1.6).fuse(rod(-92.05, -90.85, 2.5))
    for pitch in (-1.27, 1.27):
        led = led.fuse(rod(-90.85, -78, 0.8, pitch))
    print("Package envelope clearance", round(led.distance(diffuser), 3))
    assert diffuser.isValid() and led.distance(diffuser) > 0.15
    # Start 13 mm behind the seat. Feed from the open seam, then slide
    # towards the nose. The second box includes both insulated joints.
    across = cq.Solid.makeBox(14, y + 6.4, 12.8, (-86.5, 0, z - 6.4))
    joints = cq.Solid.makeBox(10, y + 2.3, 4.6, (-73, 0, z - 2.3))
    variants = (
        ("Bolt/BackLED", "Bolt/Panel/BackLED")
        if bolt
        else ("LED/Back", "LED/PanelBack")
    )
    for name in variants:
        model = read(out.parent / (name + ".step"))
        assert model.isValid() and len(model.Solids()) == (3 if bolt else 1)
        back = max(model.Solids(), key=lambda b: b.Volume())
        for shape in (
            diffuser,
            across,
            joints,
            rod(-99, -72, 4.8),
            rod(-87, -72, 6.3),
            rod(-85, -65, 2.3),
        ):
            assert abs(back.intersect(shape).Volume()) < 0.001, name
        print(name, "insertion OK", flush=True)


def path():
    knots = np.array(
        [
            [-78, y, z],
            [-69, y, z],
            [-64, 27, z],
            [-64, 6, z],
            [-64, 2.3, 24.75],
            [-64, 2.3, 20],
            [-60, 2.3, 16.2],
            [-40, 2.3, 16.2],
            [-35, -2, 16.2],
            [-32, -20, 16.2],
            [-20, -26, 16.2],
            [-12, -26, 11],
            [7, -25, -10],
            [18, -25, -22],
            [21.96, -29, -25.77],
            [21.96, -35, -25.77],
        ]
    )
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(knots, axis=0), axis=1))]
    return PchipInterpolator(d, knots)(np.linspace(0, d[-1], 850))


def check_route(bolt=False):
    p = path()
    print(
        "Nominal wire run", round(np.linalg.norm(np.diff(p, axis=0), axis=1).sum(), 1)
    )
    for name in (
        "Bolt/BackLEDPink" if bolt else "LED/Back",
        "Bolt/Panel/BackLEDPink" if bolt else "LED/PanelBack",
        "One/Display",
        "Panel/Display",
        "One/Key",
        "One/Cradle",
        "One/CradleWide",
        "One/GF0668",
        "One/Adapter",
        "One/Strap",
        "One/3968",
        "One/Amplifier",
        "pcb",
        "nylon",
        "pins",
        "posts",
        "silver",
        "chip",
        "glass",
    ):
        m = tm.load(root / ".vendor" / (name + ".stl"))
        if "/" not in name:
            m.vertices = m.vertices[:, [1, 2, 0]] * [1, -1, -1] + [3, -55, 0]
        # Cull long-range queries while keeping a known exterior start.
        close = p[((p >= m.bounds[0] - 4) & (p <= m.bounds[1] + 4)).all(axis=1)]
        if len(close):
            gap = tm.proximity.closest_point(m, close)[1]
            print(name, round(gap.min(), 3), close[gap.argmin()].round(2), flush=True)
            assert gap.min() > 1.05 and not m.contains(close[:1]).any(), name
    for file in ("Loop.csv", "Loop102.csv"):
        loop = np.loadtxt(root / "One" / file, skiprows=1, delimiter=",")
        assert cdist(p, loop).min() > 5.6, file
    for length in (195, 250):
        usb = np.vstack(
            [
                np.linspace(a, b, 30)
                for a, b in zip(list(route(length)), list(route(length))[1:])
            ]
        )
        assert cdist(p, usb).min() > 3.5, length


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--route", action="store_true", help="Requires local board and assembly meshes"
    )
    parser.add_argument(
        "--bolt", action="store_true", help="Check both MMU3 backs with LED pocket"
    )
    args = parser.parse_args()
    check_seat(args.bolt)
    if args.route:
        check_route(args.bolt)
