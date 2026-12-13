"""Check the common seat with a conservative trial shape, not supplier CAD."""

from itertools import product
from math import hypot
from pathlib import Path

import cadquery as cq

root = Path(__file__).resolve().parents[1] / "One"


def swept_frame():
    # A full-depth gauge deliberately fills the basket and magnet space too.
    # The listing gives Ø66, 33 depth, Ø37.5 magnet and 52 pitch. The ear
    # outline is unknown. Test Ø67 plus 64 square R5, from seam to gasket.
    corners = cq.Workplane().box(64, 50.5, 64).edges("|Y").fillet(5).val()
    rim = cq.Solid.makeCylinder(33.5, 50.5, (0, -1, 0), (0, 1, 0))
    return corners.translate((0, 24.25, 0)).fuse(rim)


def check(path, back=None):
    model = cq.importers.importStep(str(path)).val()
    assert model.isValid()
    parts = sorted(model.Solids(), key=lambda s: -s.Volume())
    rear, _, adapter = parts[:3]
    if back:
        rear = cq.importers.importStep(str(back)).val()
        assert rear.isValid()
    assert abs(adapter.BoundingBox().xlen - 82) < 0.01
    for tool in (swept_frame(), adapter):
        assert abs(rear.intersect(tool).Volume()) < 0.001
    # Probe each land, pilot and remaining web up to the Ø10 access.
    for i, j in product((-1, 1), repeat=2):

        def inside(x, y, z, i=i, j=j):
            return rear.isInside((x * i, y, z * j))

        assert not inside(30.4, 50.99, 30.4) and inside(30.4, 51.01, 30.4)
        assert not inside(26.1, 59.99, 26.1) and inside(26.1, 60.01, 26.1)
        assert not inside(27.39, 52, 26.1) and inside(27.41, 52, 26.1)
        for r in (5.02, 6, 7.02):
            assert inside(
                27.5 + r * 7.5 / hypot(7.5, 9.5), 45, 27.5 + r * 9.5 / hypot(7.5, 9.5)
            )
    print(path, "frame sweep, adapter, 4 pilots and 2 mm webs clear")


if __name__ == "__main__":
    check(root / "Piggy.step")
    check(root / "Piggy.step", root / "LED/BackBolt.step")
