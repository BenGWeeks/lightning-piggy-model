"""Crop the shared seat from the back. Put the grille-side cut plane on the bed."""

from pathlib import Path

import cadquery as cq
import trimesh as tm

dest = Path(__file__).resolve().parents[1] / "One"
assembly = cq.importers.importStep(str(dest / "Piggy.step")).val()
back = max(assembly.Solids(), key=lambda s: s.Volume())
# Retain 1.4 mm below the 9 mm blind inserts and remove the whole grille.
gauge = back.intersect(cq.Solid.makeCylinder(45.7, 16.4, (0, 45, 0), (0, 1, 0)))
gauge = gauge.cut(cq.Solid.makeCylinder(30.1, 18, (0, 44, 0), (0, 1, 0))).clean()
gauge = gauge.translate((0, -61.4, 0)).rotate((0, 0, 0), (1, 0, 0), -90)
assert gauge.isValid() and len(gauge.Solids()) == 1
out = dest / "Print/Seat.stl"
if not gauge.exportStl(str(out), tolerance=0.02, angularTolerance=0.1, relative=False):
    raise RuntimeError(out)
m = tm.load(out)
assert m.is_volume and m.body_count == 1 and abs(m.bounds[0, 2]) < 0.001
