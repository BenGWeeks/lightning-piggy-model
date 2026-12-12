"""Tessellate a local Waveshare 20260411 STEP into material groups for Blender.
These derived meshes are local working files. No board geometry is bundled.
"""

import sys
from collections import defaultdict
from pathlib import Path

import cadquery as cq
from OCP.BRepMesh import BRepMesh_IncrementalMesh

path = Path(sys.argv[1])
shape = (
    cq.Shape.importBrep(str(path))
    if path.suffix == ".brep"
    else cq.importers.importStep(str(path)).val()
)
dest = Path(__file__).resolve().parents[1] / ".vendor"
dest.mkdir(exist_ok=True)
parts = shape.Solids()
if len(parts) != 1220:
    raise ValueError("The colour grouping is for Waveshare's 20260411 revision")
groups = defaultdict(list)
for i, solid in enumerate(parts):
    if i == 0:
        group = "glass"
    elif i == 4:
        group = "pcb"
    elif i >= 1216:
        group = "posts"
    elif i in (1, 2, 3, 556, 578, 953, 1059):
        group = "silver"
    elif 535 <= i <= 578 or (580 < i < 601):
        group = "pins"
    elif i in (579, 601, 606, 1192, 1193):
        group = "nylon"
    else:
        group = "chip"
    groups[group].append(solid)
print("Tessellating", len(parts), "solids", flush=True)
mesh = BRepMesh_IncrementalMesh(shape.wrapped, 0.035, False, 0.22, True)
assert mesh.IsDone()
for name, solids in groups.items():
    print(name, len(solids), flush=True)
    compound = cq.Compound.makeCompound(solids)
    compound.exportStl(
        str(dest / (name + ".stl")),
        tolerance=0.035,
        angularTolerance=0.22,
        relative=False,
    )
