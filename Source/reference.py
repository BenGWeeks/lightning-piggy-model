"""Assemble locally supplied vendor CAD and printed parts for SolidWorks review."""

import json
import sys
from pathlib import Path

import cadquery as cq
from pig import root

if len(sys.argv) != 4 or sys.argv[1] not in ("A", "B", "C"):
    sys.exit("Usage: python Source/reference.py B display.stp speaker.step")
folder = next((root / "P4").glob(sys.argv[1] + "-*"))
data = json.loads((folder / "design.json").read_text())
board_path = Path(sys.argv[2])
board = (
    cq.Shape.importBrep(str(board_path))
    if board_path.suffix == ".brep"
    else cq.importers.importStep(str(board_path)).val()
)
speaker = cq.importers.importStep(sys.argv[3]).val()
assert len(board.Solids()) == 1220 and len(speaker.Solids()) == 1
print("Loaded vendor models", flush=True)
ref = cq.Assembly(name=folder.name + "-reference")
for name in ["Display", "Back"]:
    shell = cq.importers.importStep(str(folder / (name + ".step"))).val()
    ref.add(shell, name=name, color=cq.Color(0.94, 0.37, 0.54))


# Compose locations to preserve the native surfaces and original scale.
def about(axis, angle):
    return cq.Location((0, 0, 0), axis, angle)


display_loc = (
    cq.Location((data["C"], -data["D"] + 2 + data["inset"], 0))
    * about((0, 0, 1), -90)
    * about((0, 1, 0), 90)
)
speaker_loc = (
    cq.Location((data["front"] + 17.5, 0, 0))
    * about((0, 0, 1), 90)
    * about((1, 0, 0), -90)
)
# An undivided compound duplicates many connector pins and passives on
# export. Reuse the shape at its origin for each placed component.
components = cq.Assembly(name="Waveshare-4.3")
unique = {}
for i, part in enumerate(board.Solids()):
    base = part.located(cq.Location())
    geom = unique.setdefault(base, base)
    components.add(geom, name=f"Part-{i:04d}", loc=part.location())
print("Unique board solids", len(unique), flush=True)
ref.add(components, name="Waveshare-4.3", loc=display_loc)
ref.add(
    speaker,
    name="Same-Sky-CMS-28588N-L152",
    loc=speaker_loc,
    color=cq.Color(0.21, 0.21, 0.24),
)
output = root / ".vendor" / (folder.name + "-components.step")
output.parent.mkdir(exist_ok=True)
ref.export(str(output), write_pcurves=False)
print("STEP bytes", output.stat().st_size, flush=True)
check = cq.importers.importStep(str(output)).val()
assert len(check.Solids()) == 1223
print(output.name, "round trip", len(check.Solids()), "solids")
