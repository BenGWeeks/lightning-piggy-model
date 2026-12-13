"""Export the two identical 106 trays and check socket capture in both shells."""

from itertools import product

import cadquery as cq
import trimesh as tm
from panel_route import Z
from panel_trial import export, root


def block(x, depth, width, height, radius=0):
    # x is the outward face. The tail axis points along positive X.
    obj = cq.Workplane().box(depth, width, height).translate((x - depth / 2, 0, Z))
    return (obj.edges("|X").fillet(radius) if radius else obj).val()


def overlap(a, b):
    return sum(p.Volume() for p in a.intersect(b).Solids())


def socket(face):
    # Listing dimensions for the flange and overall length. The shoulder,
    # stem, strain relief and corner radii are trial envelopes.
    flange = block(face, 5, 25, 10.2, 4.0)
    stem = block(face - 5, 2, 17, 10.2, 1).fuse(
        block(face - 7, 18, 15, 10.2, 1.4), block(face - 25, 10, 8, 8, 2.5)
    )
    return flange, stem


def check(lower, mini):
    path = root.parent / "Piglet/Piglet.step" if mini else root / "Piggy.step"
    parts = cq.importers.importStep(str(path)).val().Solids()
    bodies = [s for s in parts if s.BoundingBox().xlen > 100]
    assert len(bodies) == 2
    shift = -31 if mini else 0
    lower = lower.translate((shift, 0, 0))
    upper = lower.rotate((0, 0, Z), (1, 0, Z), 180)
    face = 92.3 + shift
    flange, stem = socket(face)
    assert overlap(lower, upper) < 0.001
    for tray in (lower, upper):
        for dx in (-0.3, 0.3):
            assert overlap(tray, flange.translate((dx, 0, 0))) < 0.001
            assert overlap(tray, stem.translate((dx, 0, 0))) < 0.001
        for sign in (-1, 1):
            # Each tray must catch both ears, even if the socket shifts sideways.
            for side in (-1, 1):
                ear = flange.translate((sign, side * 0.3, 0)).intersect(
                    block(face + 1, 8, 5, 12).translate((0, -side * 11, 0))
                )
                assert overlap(tray, ear) > 1
            assert sum(overlap(tray.translate((sign, 0, 0)), s) for s in bodies) > 1
    for s in bodies:
        assert overlap(s, block(94.8 + shift, 14.1, 34, 17)) < 0.001
        for item in (lower, upper, flange, stem):
            assert overlap(s, item) < 0.001
    # Sample plug access down to 2 mm beyond the mating face without the socket.
    for w, h, r in [(11.2, 6.5, 0), (14, 8, 2)]:
        gauge = block(face + 28, 30, w, h, r)
        for y, z in product((-0.8, 0.8), (-0.6, 0.6)):
            for body in bodies + [lower, upper]:
                assert overlap(body, gauge.translate((0, y, z))) < 0.001
    print(path.name, "tray, stops, stem and plug access OK", flush=True)
    if mini:
        strap = next(s for s in parts if 50 < s.BoundingBox().xlen < 70)
        # The 35 mm boot touches the corner of Piglet's optional 40 mm strap.
        # Leave 3.4 mm from the M3 axis for the 3.1 mm head radius.
        assert overlap(stem, strap) > 0.1
        relief = cq.Solid.makeBox(12, 33, 4, (23, -2, 3.4))
        trimmed = strap.cut(relief)
        assert trimmed.isValid() and len(trimmed.Solids()) == 1
        for spacer in (0, 1.8):
            placed = trimmed.translate((0, -spacer, 0))
            for offset in [(0, 0, 0), (-0.5, 0, -0.55)]:
                gap = stem.translate(offset).distance(placed)
                print("Piglet boot to relieved strap", round(gap, 3))
                assert gap > 0.6
        trimmed.exportStep(str(root / "Strap106.step"))
        printable = trimmed.translate((0, -0.5, 0)).rotate((0, 0, 0), (1, 0, 0), 90)
        path = root / "Print/Strap106.stl"
        printable.exportStl(
            str(path), tolerance=0.02, angularTolerance=0.1, relative=False
        )
        mesh = tm.load(path)
        assert (
            mesh.is_volume and mesh.body_count == 1 and abs(mesh.bounds[0, 2]) < 0.001
        )


if __name__ == "__main__":
    lower = cq.importers.importStep(str(root / "Tray106.step")).val()
    assert lower.isValid() and len(lower.Solids()) == 1
    for mini in (False, True):
        check(lower, mini)
    tray = lower.translate((0, 0, -lower.BoundingBox().zmin))
    export([tray, tray.translate((21, 0, 0))], "Tray106")
    scratch = root.parent / ".vendor/Tray106"
    scratch.mkdir(parents=True, exist_ok=True)
    for name, part in [
        ("Lower", lower),
        ("Upper", lower.rotate((0, 0, Z), (1, 0, Z), 180)),
    ]:
        part.exportStl(str(scratch / (name + ".stl")))
    flange, stem = socket(92.3)
    for side in (-1, 1):  # Illustrative holes only. No fasteners in the mount.
        flange = flange.cut(
            cq.Solid.makeCylinder(1.6, 7, (86.5, 8.5 * side, Z), (1, 0, 0))
        )
    flange.fuse(stem).exportStl(str(scratch / "Socket.stl"))
