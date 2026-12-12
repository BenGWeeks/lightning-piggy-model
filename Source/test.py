"""STEP round-trip and interference tests. Pass path to Waveshare 20260411 STEP."""

import json
import sys
from pathlib import Path

import cadquery as q
import trimesh as tm
from lead import lead, plug
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from pig import STANDOFF_DEPTH, WEB, X, Y, mounts, root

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
posts = []
for i, s in enumerate(solids):
    bb = Bnd_Box()
    BRepBndLib.Add_s(s.wrapped, bb, False)
    a, b, c, d, e, f = bb.Get()
    # Coordinates in the mounted frame are (v,-w,-u). Include every solid
    # that could touch an added rib, even if it fits the original opening.
    near_rib = -c >= STANDOFF_DEPTH - 0.01 and any(
        e >= x - 5.25 and b <= x + 5.25 and -a >= z - 8 and -d <= z + 8
        for x, z in mounts(0)
    )
    if near_rib:
        t = s.BoundingBox()
        if abs(-t.zmin - STANDOFF_DEPTH) < 0.002 and abs(t.xlen - 5.5) < 0.05:
            posts.append((t.center.y, -t.center.x, -t.zmin))
    if not near_rib and (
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
print("Solids for Boolean check", len(outside))
for x, z in mounts(0):
    err = min(((a - x) ** 2 + (b - z) ** 2) ** 0.5 for a, b, _ in posts)
    print("Nominal X,Z", x, z, "axis error mm", round(err, 4))
    assert err < 0.02
print("Standoff faces from cover glass", [round(t[2], 4) for t in posts], flush=True)
assert len(posts) == 4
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
        tests = [("speaker max Ø28.2 x 5.7", X(front + 11.9, 0, 0, 5.7, 14.1).val())]
        tests.append(("lead", lead(C, port).val()))
        tests.append(("speaker-wire", X(front + 19, 0, 0, -front - 50, 2.5).val()))
        if name == "Display":
            tests.append(("plug with insertion travel", plug(C, port, 7).val()))
            y = port - 8.32 + STANDOFF_DEPTH
            # Four bolt envelopes with 6 mm shaft access from the open seam.
            for n, (x, z) in enumerate(mounts(C), 1):
                tests.append(
                    (
                        f"M2.5 screw {n}",
                        Y(x, y + WEB - 6, z, 6, 1.25)
                        .union(Y(x, y + WEB, z, 2.4, 2.5))
                        .val(),
                    )
                )
                tests.append(
                    (f"driver access {n}", Y(x, y + WEB + 0.01, z, -y, 3).val())
                )
                pilot = Y(x, y + 0.05, z, WEB - 0.1, 1.53).val()
                assert obj.intersect(pilot).Volume() < 0.001
                # Check for material beneath the head, not just an empty space.
                washer = (
                    Y(x, y + 0.05, z, WEB - 0.1, 2.5)
                    .cut(Y(x, y - 0.5, z, WEB + 1, 1.6))
                    .val()
                )
                assert abs(obj.intersect(washer).Volume() - washer.Volume()) < 0.001
            # Bound sub-parts entirely in the known void and boolean-test the remainder.
            inside = len(solids) - len(outside)
            for i, s in outside:
                tests.append(
                    ("vendor-" + str(i), s.translate((C, -D + 2 + m["inset"], 0)))
                )
            print("inside opening and clear of ribs", inside, flush=True)
        for label, tool in tests:
            volume = obj.intersect(tool).Volume()
            print(label, round(volume, 6), flush=True)
            assert volume < 0.001
