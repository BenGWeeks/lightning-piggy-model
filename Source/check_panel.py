"""Check the STEP with trial gauges, then sample two jacket lengths."""

import argparse

import cadquery as cq
import numpy as np
import trimesh as tm
from lead import plug
from panel_route import Z, route
from panel_trial import parts, root
from pig import box
from scipy.spatial import cKDTree

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--hardware", action="store_true")
parser.add_argument(
    "--raised", action="store_true", help="Check the raised grille and LED back"
)
args = parser.parse_args()
shells, trays = parts()
if args.raised:
    shells[1] = cq.importers.importStep(str(root / "LED/BackBolt.step")).val()
vendor = root.parent / ".vendor"


def overlap(gauge, body):
    return sum(s.Volume() for s in body.intersect(gauge.val()).Solids())


for name, body in zip(("Display", "Back"), shells, strict=True):
    mesh = tm.load(
        root / "LED/Print/BackBolt.stl"
        if args.raised and name == "Back"
        else root / "Print" / (name + ".stl")
    )
    assert mesh.is_volume and mesh.body_count == 1 and abs(mesh.bounds[0, 2]) < 0.001
    assert abs(mesh.volume / body.Volume() - 1) < 0.002
    print(name, mesh.extents)
    for gauge in [plug(3, -46.68, 7), box(70.5, -29, Z, 14, 6, 7)]:
        assert overlap(gauge, body) < 0.001
    # Check the entire rectangular assembly envelope through closure.
    assert overlap(box(87.75, 0, Z, 14.1, 34, 17), body) < 0.001
    sign = 1 if name == "Back" else -1
    assert body.isInside((97, sign * 16.9, Z + 8.4))
    # Probe the straight sides and 45 degree points on the R4 corners
    # of the 18 x 11 opening, on a plane through the outer lip.
    for delta in (-0.05, 0.05):
        offset = (4 + delta) / np.sqrt(2)
        for y, z in [(9 + delta, 0), (1, 5.5 + delta), (5 + offset, 1.5 + offset)]:
            for direction in (-1, 1):
                assert body.isInside((96, sign * y, Z + direction * z)) == (delta > 0)
    for dx in (-1, 1):
        assert (
            sum(
                sum(
                    s.Volume()
                    for s in tray.translate((dx, 0, 0)).intersect(body).Solids()
                )
                for tray in trays
            )
            > 1
        )

single = cq.importers.importStep(str(root / "Tray.step")).val()
assert single.isValid() and abs(single.Volume() - trays[0].Volume()) < 0.001
flipped = trays[0].rotate((0, 0, Z), (1, 0, Z), 180)
assert sum(s.Volume() for s in flipped.cut(trays[1]).Solids()) < 0.001
assert abs(trays[0].Volume() - trays[1].Volume()) < 0.001
flange = box(89.6, 0, Z, 6, 24.6, 8.6).edges("|X").fillet(4)
stem = (
    box(85.6, 0, Z, 2, 18, 8.6)
    .union(box(78.3, 0, Z, 16.6, 13, 9))
    .union(box(65.5, 0, Z, 9, 8, 8))
)
for name, body in zip(
    ("Display", "Back", "Lower", "Upper"), shells + trays, strict=True
):
    # Sweep to 2 mm beyond the mating face. Use a square-cornered box
    # for AVOLT C1CCI1002OP, assuming 17.3 mm along the cable axis.
    for width, height, radius, dx, dz in [
        (11.2, 6.5, 0, 1, 0.7),
        (14, 8, 2, 1, 0.7),
        (16, 9, 2, 0.35, 0.35),
    ]:
        gauge = box(105.6, 0, Z, 30, width, height)
        if radius:
            gauge = gauge.edges("|X").fillet(radius)
        for side in (-dx, dx):
            for rise in (-dz, dz):
                assert overlap(gauge.translate((0, side, rise)), body) < 0.001
    for gauge in [flange, stem]:
        assert overlap(gauge, body) < 0.001
    if name in ("Lower", "Upper"):
        for dx in (1, -1):
            volume = overlap(flange.translate((dx, 0, 0)), body)
            print(name, "stop", dx, round(volume, 2))
            assert volume > 1


# Two sensitivity cases, not supplier tolerances. Test the wings in
# isolation at the nominal face and against the inner stop.
for width, height, depth in [(23.6, 8.2, 5), (25.2, 9, 6.4)]:
    gauge = box(92.6 - depth / 2, 0, Z, depth, width, height).edges("|X").fillet(4)
    for tray in trays:
        for dx, direction in [(0, 1), (depth - 6.6, -1)]:
            seated = gauge.translate((dx, 0, 0))
            assert overlap(seated, tray) < 0.001
            assert overlap(seated.translate((direction, 0, 0)), tray) > 1
    print("Captured trial flange", width, height, depth)


def samples(length):
    pts = np.array(list(route(length)))
    d = np.linalg.norm(np.diff(pts, axis=0), axis=1)
    assert abs(sum(d) - length) < 0.01
    return np.vstack(
        [
            np.linspace(a, b, max(2, int(np.ceil(gap / 0.5)) + 1))[:-1]
            for a, b, gap in zip(pts, pts[1:], d, strict=False)
        ]
        + [pts[-1:]]
    )


pts = np.vstack([samples(n) for n in (195, 250)])
for name in ("Route", "Loop", "Loop102"):
    ribbon = np.loadtxt(root / (name + ".csv"), delimiter=",", skiprows=1)
    gap = min(cKDTree(pts).query(ribbon)[0])
    print(name, "centre spacing", round(gap, 2))
    assert gap > 2.5 + 4 + 1

checks = [("One", name) for name in ("Display", "Back")]
if args.hardware:
    checks += [
        ("One", name)
        for name in (
            "Adapter",
            "Strap",
            "GF0668",
            "3968",
            "Amplifier",
            "CradleWide",
            "Key",
        )
    ]
    checks += [
        ("", name)
        for name in ("glass", "pcb", "posts", "pins", "silver", "nylon", "chip")
    ]
for folder, name in checks:
    if name == "Back" and args.raised:
        mesh = tm.load(root / "LED/Print/BackBolt.stl")
        mesh.apply_transform(tm.transformations.rotation_matrix(-np.pi / 2, [1, 0, 0]))
    else:
        mesh = tm.load(vendor / folder / (name + ".stl"), process=False)
    if not folder:
        mesh.apply_transform(
            [[0, 1, 0, 3], [0, 0, -1, -55], [-1, 0, 0, 0], [0, 0, 0, 1]]
        )
    # Restrict proximity searches to faces near the jacket.
    lo, hi = pts.min(axis=0) - 5, pts.max(axis=0) + 5
    faces = mesh.triangles
    mask = ((faces.max(axis=1) >= lo) & (faces.min(axis=1) <= hi)).all(axis=1)
    if not mask.any():
        print(name, ">5")
        continue
    near = mesh.submesh([mask], append=True, repair=False)
    distances = np.concatenate(
        [tm.proximity.closest_point(near, p)[1] for p in np.array_split(pts, 32)]
    )
    print(name, round(min(distances), 3), pts[np.argmin(distances)])
    assert distances.min() > 2.5 + 0.25
