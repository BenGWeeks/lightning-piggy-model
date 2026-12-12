"""Check the manufacturer's unmodified speaker STEP, then a flexible lead path."""

import hashlib
import json
import sys
from math import pi, sqrt
from pathlib import Path

import cadquery as cq
from pig import W, root

file = Path(sys.argv[1])
digest = hashlib.sha256(file.read_bytes()).hexdigest()
print("Same Sky CMS-28588N-L152 STEP SHA256", digest, flush=True)
if digest != "bb654672ff923909695fef8c01d62419cc2a088b728e7e2b8fc1805d7311fb2e":
    raise ValueError(
        "Recheck reference, revision, units and axes before using another CAD file"
    )
driver = cq.importers.importStep(str(file)).val()
assert driver.isValid() and len(driver.Solids()) == 1
# Supplier coordinates (u,v,w) become (-w,u,-v). Sound faces the nose.
oriented = driver.rotate((0, 0, 0), (1, 0, 0), -90).rotate((0, 0, 0), (0, 0, 1), 90)
bb = oriented.BoundingBox()
print(
    "Extents including straight wire stubs, mm",
    *[round(c, 3) for c in (bb.xlen, bb.ylen, bb.zlen)],
    flush=True,
)
assert (
    abs(bb.zlen - 38.535) < 0.01
    and abs(bb.ylen - 28) < 0.001
    and abs(bb.xlen - 5.5) < 0.001
)
local = root / ".vendor"
local.mkdir(exist_ok=True)
oriented.exportStl(
    str(local / "speaker.stl"), tolerance=0.025, angularTolerance=0.12, relative=False
)


def bent_pair(front):
    # Alternative to the straight lead ends. Keep the pair at Y = +/-1.
    # Tangent semicircle below the speaker returns each lead towards the seam.
    path = (
        W("XZ", origin=(front, 0, 0))
        .moveTo(16.4, -16.31)
        .lineTo(16.4, -19)
        .threePointArc((19.95, -22.55), (23.5, -19))
        .lineTo(23.5, -4)
        .threePointArc((27.5 - 4 / sqrt(2), -4 + 4 / sqrt(2)), (27.5, 0))
        .lineTo(-front - 31, 0)
    )
    lead = W("XY", origin=(front + 16.4, 0, -16.31)).circle(0.5).sweep(path).val()
    assert lead.isValid()
    print(
        "Lead length from Y split to cavity, mm", round(lead.Volume() / (0.25 * pi), 2)
    )
    return cq.Compound.makeCompound([lead.translate((0, y, 0)) for y in (-1, 1)])


for folder in sorted((root / "P4").glob("?-*")):
    if len(sys.argv) > 2 and folder.name[0] not in sys.argv[2:]:
        continue
    front = json.loads((folder / "design.json").read_text())["front"]
    model = oriented.translate((front + 17.5, 0, 0))
    wires = bent_pair(front)
    paths = [folder / "Display.step", folder / "Back.step"]
    if folder.name.startswith("B"):
        paths.append(root / "Camera/Eye.step")
    for path in paths:
        shell = cq.importers.importStep(str(path)).val()
        for tool, label in [(model, "supplier STEP"), (wires, "routed pair")]:
            result = shell.intersect(tool)
            v = result.Volume()
            print(path.relative_to(root), label, "overlap mm3", round(v, 6), flush=True)
            assert abs(v) < 1e-4
