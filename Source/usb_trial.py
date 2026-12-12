"""Clip a two-part USB gauge from the stock STEP in assembly coordinates."""

import sys
from pathlib import Path

import cadquery as cq
import trimesh as tm

one = "--one" in sys.argv
root = Path(__file__).resolve().parents[1] / ("One" if one else "SolidCraft")
bodies = sorted(
    cq.importers.importStep(str(root / ("Piggy.step" if one else "Classic-66.step")))
    .val()
    .Solids(),
    key=lambda s: -s.Volume(),
)
bodies = sorted(bodies[:2], key=lambda s: s.Center().y)
# Include the elbow roof, bend and final tangent exit. The back only needs
# the first 10 mm above the bed. Leave the cropped board side open for the plug.
parts = []
for body, lower, depth, angle, dy in [
    (bodies[0], -60, 60, -90, 10),
    (bodies[1], 0, 10, 90, -10),
]:
    clip = cq.Solid.makeBox(50, depth, 24, (58, lower, -3.402))
    shape = (
        body.intersect(clip).rotate((0, 0, 0), (1, 0, 0), angle).translate((0, dy, 0))
    )
    assert shape.isValid() and len(shape.Solids()) == 1
    parts.append(shape)
path = root / "Print" / "Trial.stl"
cq.Compound.makeCompound(parts).exportStl(
    str(path), tolerance=0.02, angularTolerance=0.1, relative=False
)
mesh = tm.load(path)
assert mesh.body_count == 2 and mesh.is_volume
assert all(abs(p.bounds[0, 2]) < 0.001 for p in mesh.split())
