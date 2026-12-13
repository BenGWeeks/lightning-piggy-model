"""Check the common seat with a conservative trial shape, not supplier CAD."""

import argparse
from itertools import product
from math import hypot
from pathlib import Path

import cadquery as cq
import speaker_mount as mount

root = Path(__file__).resolve().parents[1] / "One"


def swept_frame():
    # A full-depth gauge deliberately fills the basket and magnet space too.
    # The listing gives Ø66, 33 depth, Ø37.5 magnet and 52 pitch. The ear
    # outline is unknown. Test Ø67 plus 64 square R5, from seam to gasket.
    corners = cq.Workplane().box(64, 50.5, 64).edges("|Y").fillet(5).val()
    rim = cq.Solid.makeCylinder(33.5, 50.5, (0, -1, 0), (0, 1, 0))
    return corners.translate((0, 24.25, 0)).fuse(rim)


def insert_mesh(path):
    part = cq.importers.importStep(str(path)).val()
    b = part.BoundingBox()
    assert all(
        abs(d - ref) < 0.01
        for d, ref in zip(
            (b.xlen, b.ylen, b.zlen, b.zmax),
            (mount.INSERT_OD, mount.INSERT_OD, mount.INSERT_LENGTH, 0),
            strict=True,
        )
    )
    dest = root.parent / ".vendor/One/M3.stl"
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not part.rotate((0, 0, 0), (1, 0, 0), 90).exportStl(
        str(dest), tolerance=0.022, angularTolerance=0.15
    ):
        raise RuntimeError(dest)


def check_mount(rear, adapter, strap, seat):
    # Heat-set knurls intentionally displace plastic. Check the pilot and
    # the wall around the insert instead of subtracting the brass envelope.
    for x, z in product((-mount.HALF, mount.HALF), repeat=2):
        for h in (0.1, mount.INSERT_LENGTH, mount.DEPTH - 0.1):
            assert not rear.isInside((x + mount.BORE / 2 - 0.02, seat + h, z))
            assert rear.isInside((x + mount.BORE / 2 + 0.02, seat + h, z))
        assert rear.isInside((x, seat + mount.DEPTH + 0.1, z))
        tip = cq.Solid.makeCylinder(3.2, seat + 1, (x, -1, z), (0, 1, 0))
        assert not rear.intersect(tip).Solids()
    for x in (-28, 28):
        face = seat - 5 - mount.ADAPTER_BOSS
        for y in (face + 0.05, seat - 0.05):
            assert not adapter.isInside((x + mount.BORE / 2 - 0.02, y, 0))
            assert adapter.isInside((x + mount.BORE / 2 + 0.02, y, 0))
        assert strap.isInside((x + 3, face - 0.01, 0))
        assert not strap.isInside((x + 3, face + 0.01, 0))
        tip = cq.Solid.makeCylinder(3.2, 10, (x, face - 10, 0), (0, 1, 0))
        assert not adapter.intersect(tip).Solids()
        start = face - mount.STRAP_LENGTH
        shaft = cq.Solid.makeCylinder(1.5, 35, (x, start, 0), (0, 1, 0))
        for part in (strap, adapter, rear):
            assert not part.intersect(shaft).Solids()
    assert not adapter.intersect(strap).Solids()
    # Both mount options reach 7 mm into the shell. Strap screws enter
    # the through bosses by 7.5 mm without additional spacers.
    for reach in (10 - 3, 12 - 5):
        assert mount.INSERT_LENGTH < reach <= mount.DEPTH - 1
    assert mount.INSERT_LENGTH < 35 - mount.STRAP_LENGTH < 5 + mount.ADAPTER_BOSS


def check(path, back=None):
    model = cq.importers.importStep(str(path)).val()
    assert model.isValid()
    parts = sorted(model.Solids(), key=lambda s: -s.Volume())
    rear, _, adapter = parts[:3]
    if back:
        rear = cq.importers.importStep(str(back)).val()
        assert rear.isValid()
    assert abs(adapter.BoundingBox().xlen - 82) < 0.01
    check_mount(
        rear, adapter, next(s for s in parts if 60 < s.BoundingBox().xlen < 70), 51
    )
    for tool in (swept_frame(), adapter):
        assert abs(rear.intersect(tool).Volume()) < 0.001
    # Probe each land, pilot and remaining web up to the Ø10 access.
    for i, j in product((-1, 1), repeat=2):

        def inside(x, y, z, i=i, j=j):
            return rear.isInside((x * i, y, z * j))

        assert not inside(30.4, 50.99, 30.4) and inside(30.4, 51.01, 30.4)
        assert not inside(26.1, 59.99, 26.1) and inside(26.1, 60.01, 26.1)
        for r in (5.02, 6, 7.02):
            assert inside(
                27.5 + r * 7.5 / hypot(7.5, 9.5), 45, 27.5 + r * 9.5 / hypot(7.5, 9.5)
            )
    print(path, "frame sweep, adapter, 4 M3 bores and 2 mm webs clear")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--insert", type=Path)
    args = parser.parse_args()
    if args.insert:
        insert_mesh(args.insert)
    check(root / "Piggy.step")
    check(root / "Piggy.step", root / "LED/BackBolt.step")
