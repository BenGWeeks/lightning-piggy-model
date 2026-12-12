"""Export a pair of seam-down full-depth test pieces from the production STEP."""

from pathlib import Path

import cadquery as q
import trimesh

folder = Path(__file__).resolve().parents[1] / "One"
shells = q.importers.importStep(str(folder / "Piggy.step")).val().Solids()
back, display = sorted(shells, key=lambda s: -s.Volume())[:2]
parts = []
# Upper front fastener. Preserve the curved entrance, all steps and the blind tip.
for shell, start, length, angle, offset in [
    (display, -25, 25, -90, -15),
    (back, 0, 70, 90, 15),
]:
    crop = q.Solid.makeBox(18, length, 18, (-44, start, 28))
    part = shell.intersect(crop).translate((35, 0, -37))
    assert part.isValid() and len(part.Solids()) == 1
    parts.append(part.rotate((0, 0, 0), (1, 0, 0), angle).translate((offset, 0, 0)))
target = folder / "Print" / "Joint.stl"
q.Compound.makeCompound(parts).exportStl(
    str(target), tolerance=0.01, angularTolerance=0.08, relative=False
)
mesh = trimesh.load(target)
# The STEP mesher can emit a collapsed triangle at the drill tip.
mesh.update_faces(mesh.nondegenerate_faces())
mesh.remove_unreferenced_vertices()
mesh.export(target)
assert mesh.is_volume and mesh.body_count == 2
for part in mesh.split():
    assert abs(part.bounds[0, 2]) < 0.001
    print(part.bounds)
