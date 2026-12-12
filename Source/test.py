"""STEP round-trip and interference tests. Pass path to Waveshare 20260411 STEP."""

import json
import sys
from pathlib import Path

import cadquery as q
import trimesh as tm
from lead import lead, plug
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from pig import X, root

model = Path(sys.argv[1])
vendor = (
    q.Shape.importBrep(str(model))
    if model.suffix == ".brep"
    else q.importers.importStep(str(model)).val()
)
# Orient by two quarter turns: (u,v,w) -> (v,-w,-u).

solids = vendor.Solids()
print("vendor", len(solids))
outside = []
for i, s in enumerate(solids):
    bb = Bnd_Box()
    BRepBndLib.Add_s(s.wrapped, bb, False)
    a, b, c, d, e, f = bb.Get()
    if (
        b >= -53.5
        and e <= 56
        and a >= -31.7
        and d <= 31.7
        and (max(-b - 53.5, e - 56) < -1.2 or max(-a, d) < 30.5)
    ):
        continue
    outside.append(
        (i, s.rotate((0, 0, 0), (0, 1, 0), 90).rotate((0, 0, 0), (0, 0, 1), -90))
    )
print("Outside core opening", len(outside), flush=True)
for path in sorted((root / "P4").glob("?-*")):
    if len(sys.argv) > 2 and path.name[0] not in sys.argv[2:]:
        continue
    m = json.loads((path / "design.json").read_text())
    C, D, port, front = [m[x] for x in ["C", "D", "portY", "front"]]
    ass = q.importers.importStep(str(path / "Piggy.step")).val()
    assert ass.isValid() and len(ass.Solids()) == 2
    print(path.name, flush=True)
    for name in ["Display", "Back"]:
        obj = q.importers.importStep(str(path / (name + ".step"))).val()
        assert obj.isValid() and len(obj.Solids()) == 1
        mesh = tm.load(path / (name + ".stl"))
        assert mesh.is_volume and abs(mesh.volume / obj.Volume() - 1) < 0.002
        print(
            name, mesh.extents.round(3), round(mesh.volume / 1000, 1), "cm3", flush=True
        )
        tests = [("driver", X(front + 3.5, 0, 0, 10, 18).val())]
        tests.append(("lead", lead(C, port).val()))
        tests.append(("speaker-wire", X(front + 14, 0, 0, -front - 45, 2.5).val()))
        if name == "Display":
            tests.append(("plug with insertion travel", plug(C, port, 7).val()))
            # Interior of this tool is already cut through the entire display shell.
            # Bound sub-parts entirely in the known void and boolean-test the remainder.
            inside = len(solids) - len(outside)
            for i, s in outside:
                tests.append(
                    ("vendor-" + str(i), s.translate((C, -D + 2 + m["inset"], 0)))
                )
            print("within through cut", inside, flush=True)
        for label, tool in tests:
            volume = obj.intersect(tool).Volume()
            print(label, round(volume, 6), flush=True)
            assert volume < 0.001
