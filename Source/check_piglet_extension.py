"""Build the optional Piglet 8° insert and check camera and harness clearances (mm)."""

import argparse
from pathlib import Path

import cadquery as cq
import numpy as np
import trimesh as tm
from led_parts import read, root
from OCP.IFSelect import IFSelect_RetDone
from piglet_board import eye_camera
from piglet_route import route
from route106 import jacket, obstacles

OUT = root / "Piglet/Camera"
CENTRE = (-68.05, -23, 22)
ANGLE = 8
# Installed Waveshare flex tip, before rolling the camera around the optical axis.
TIP = np.array([-59.47, -23, 5.55])


def roll(part):
    return part.rotate(CENTRE, (0, -23, 22), ANGLE)


def cradle(stock):
    # Preserve the stock lens bore and outside. Fill the original open slot
    # behind the optical shoulder before cutting the rotated 9.3 mm channel.
    filler = cq.Solid.makeBox(3.27, 9.30, 11.10, (-63.32, -27.65, 15.55))
    cutter = roll(cq.Solid.makeBox(6, 9.30, 14.65, (-63.32, -27.65, 12)))
    solid = stock.fuse(filler).cut(cutter).clean()
    assert solid.isValid() and len(solid.Solids()) == 1
    return solid.Solids()[0]


def gauge(width, length, thickness, insertion):
    size = np.array([thickness, width, length])
    corner = TIP - size / 2 + [0, 0, insertion - length / 2]
    return cq.Solid.makeBox(*size, pnt=tuple(corner))


def bounds(part):
    b = part.BoundingBox()
    return np.array([b.xmin, b.ymin, b.zmin]), np.array([b.xmax, b.ymax, b.zmax])


def cable_gap(solid, points):
    lo, hi = bounds(solid)
    distance = np.linalg.norm(points - np.clip(points, lo, hi), axis=1).min()
    # Bound distances between samples by half the largest sample interval.
    step = np.linalg.norm(np.diff(points, axis=0), axis=1).max()
    return distance - step / 2 - 2.5


def insertion_sweep(part, display, name):
    lo, hi = bounds(part)
    # Enter from the seam, then slide 9 mm towards the snout before locking.
    for offset, end in [(9, 0), (0, hi[1])]:
        a = lo + [offset, 0, 0]
        b = [hi[0] + 9, end, hi[2]]
        box = cq.Solid.makeBox(*(b - a), pnt=tuple(a))
        overlap = display.intersect(box).Volume()
        print(name, "entry" if offset else "slide", round(overlap, 4))
        assert overlap < 0.001


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--camera", type=Path, help="local Waveshare Camera.step")
    parser.add_argument(
        "--hardware",
        action="store_true",
        help="check harness against local route106 meshes",
    )
    parser.add_argument("--export", action="store_true")
    args = parser.parse_args()
    parts = read(root / "Piglet/Piglet.step").Solids()
    assert len(parts) == 8
    display = min(
        (p for p in parts if p.BoundingBox().xlen > 100), key=lambda p: p.Center().y
    )
    stock, key = sorted(
        (p for p in parts if p.Center().x < -45), key=lambda p: p.Center().x
    )
    insert = cradle(stock)
    parts[parts.index(stock)] = insert
    if args.camera:
        sensor = eye_camera(args.camera)
        # Check the rigid tongue before rolling it into the cradle.
        tip = min(sensor.Faces(), key=lambda f: f.Center().z).BoundingBox()
        print("Camera flex tip width and thickness (mm)", tip.ylen, tip.xlen)
        assert np.allclose([tip.ylen, tip.xlen], [12.5, 0.30], atol=0.001)
        camera = roll(sensor)
        for part in [insert, key, display]:
            assert camera.intersect(part).Volume() < 0.001
        for z, h in [(0, 15.3), (15.3, 17)]:
            section = camera.intersect(cq.Solid.makeBox(50, 40, h, (-80, -43, z)))
            insertion_sweep(section, display, "camera")
    # 20 x 24 board is a comparison only. ADA4524 drawing, maximum
    # closed dimensions and a separate conservative 13.2 mm latch envelope.
    for dims in [(20, 24, 3.5, 3), (24, 20, 3.5, 3), (18.3, 10.3, 2, 3.35)]:
        overlap = display.intersect(gauge(*dims)).Volume()
        print(dims, "straight envelope overlap (mm³)", round(overlap, 2))
        assert overlap > 0.001
    # Bound tip engagement between 3.0 and 3.35 for this trial.
    closed = roll(gauge(18.45, 10.85, 2.16, 3.35))
    opened = roll(gauge(18.45, 13.55, 2.16, 3.35))
    # First 2 mm straight and space for a trial R4 turn. No full cable simulation.
    exit_box = roll(
        cq.Solid.makeBox(4.5, 12.5, 6.85, (-59.72, -29.25, 5.55 + 3 - 10.5 - 6.5))
    )
    paths = [
        ("CAB short", route(-25.313)),
        ("CAB long", route(-28.313)),
        ("106", jacket(True)),
    ]
    # Alternative sound build. Reserve a loose inline connector on the display
    # side of the seam. This gauge excludes the wire bends and board joints.
    connector = cq.Solid.makeBox(30, 11, 20, (-27, -14.5, -2))
    clearance = min(p.distance(connector) for p in parts)
    print("Audio plug gauge to printed parts (mm)", round(clearance, 2))
    assert clearance > 3
    if args.hardware:
        lo, hi = bounds(connector)
        # The display shell wraps the box and is checked as a solid above.
        for label, mesh in obstacles(True):
            if label == "Display":
                continue
            a, b = mesh.bounds
            gap = np.linalg.norm(np.maximum(0, np.maximum(a - hi, lo - b)))
            print("Audio plug gauge", label, "box gap (mm)", round(gap, 2))
            assert gap > 2
    for label, path in paths:
        gap = cable_gap(connector, path)
        print("Audio plug gauge", label, "USB gap lower bound (mm)", round(gap, 2))
        assert gap > 4
    for name, solid in [("closed", closed), ("open", opened), ("exit", exit_box)]:
        gap = min(part.distance(solid) for part in parts)
        print(name, "minimum printed part gap", round(gap, 3))
        assert gap >= 0.3
        if name == "closed":
            insertion_sweep(solid, display, name)
        for label, path in paths:
            gap = cable_gap(solid, path)
            print(name, label, "USB clearance lower bound (mm)", round(gap, 2))
            assert gap >= 0.3
    if args.export:
        OUT.mkdir(exist_ok=True)
        step = OUT / "Cradle8.step"
        if insert.exportStep(str(step)) != IFSelect_RetDone:
            raise RuntimeError(f"Failed to export {step}")
        restored = read(step)
        if not restored.isValid() or abs(restored.Volume() - insert.Volume()) >= 0.001:
            raise ValueError(f"Invalid STEP round trip for {step}")
        bed = insert.translate(tuple(-v for v in CENTRE)).rotate(
            (0, 0, 0), (0, 1, 0), -90
        )
        stl = OUT / "Cradle8.stl"
        if not bed.exportStl(
            str(stl), tolerance=0.015, angularTolerance=0.06, relative=False
        ):
            raise RuntimeError(f"Failed to export {stl}")
        mesh = tm.load(stl)
        print("Print", mesh.bounds, mesh.volume)
        if not (
            mesh.is_volume and mesh.body_count == 1 and abs(mesh.bounds[0, 2]) < 0.001
        ):
            raise ValueError(f"Expected a single solid on the print bed in {stl}")


if __name__ == "__main__":
    main()
