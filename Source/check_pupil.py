"""Verify the printed pupil and its insertion path in each stock eye."""

import json
from math import isclose, sqrt
from pathlib import Path

import cadquery as cq
import trimesh

root = Path(__file__).resolve().parents[1] / "One"
design = json.loads((root / "design.json").read_text())
x, y, z = design["eye"]
lip = x - sqrt(design["E"] ** 2 - 5**2)
blank = cq.importers.importStep(str(root / "Pupil.step")).val()
mesh = trimesh.load(root / "Print/Pupil.stl")
assert blank.isValid() and len(blank.Solids()) == 1
assert mesh.is_volume and mesh.body_count == 1 and abs(mesh.bounds[0, 2]) < 0.001
assert isclose(mesh.volume, blank.Volume(), rel_tol=0.002)
assert all(abs(a - b) < 0.001 for a, b in zip(mesh.extents, (9.6, 9.6, 4), strict=True))
depth = blank.BoundingBox().zlen
assert isclose(depth, 4, abs_tol=0.001)
assert lip + depth < -94.8  # Keep the insert within the straight camera bore.
for path in (root / "Piggy.step", root / "Panel/Piggy.step"):
    parts = cq.importers.importStep(str(path)).val().Solids()
    back, display = sorted(parts, key=lambda s: -s.Volume())[:2]
    for shell, centre in ((display, y), (back, -y)):
        pupil = blank.rotate((0, 0, 0), (0, 1, 0), -90).translate(
            (lip + depth, centre, z)
        )
        sweep = cq.Solid.makeCylinder(4.8, depth + 3, (lip - 3, centre, z), (1, 0, 0))
        assert abs(shell.intersect(sweep).Volume()) < 0.001
        gap = shell.distance(pupil)
        assert isclose(gap, 0.2, abs_tol=0.001)
        print(path, "eye Y", centre, "gap", round(gap, 3), "mm")
