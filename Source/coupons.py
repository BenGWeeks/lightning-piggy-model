"""Trim actual print STL meshes for fast bench checks. No rescaling."""

import json
from pathlib import Path

import numpy as np
import trimesh as t

root = Path(__file__).resolve().parents[1]
dest = root / "Fit-tests"
dest.mkdir(exist_ok=True)


def clip(m, lo, hi, name):
    lo = np.array(lo)
    hi = np.array(hi)
    b = t.creation.box(extents=hi - lo)
    b.apply_translation((hi + lo) / 2)
    cut = t.boolean.intersection([m, b], engine="manifold")
    cut.apply_translation([-cut.centroid[0], -cut.centroid[1], -cut.bounds[0, 2]])
    fn = dest / (name + ".stl")
    cut.export(fn)
    check = t.load(fn)
    print(fn.name, check.extents.round(2), check.is_volume, flush=True)
    assert check.is_volume


for p in sorted((root / "P4").glob("?-*")):
    data = json.loads((p / "design.json").read_text())
    m = t.load(p / "Display.stl")
    c, y = data["C"], -data["portY"]
    clip(m, [c + 41, -19, -1], [130, 23, 100], p.name + "-TailDisplay")
    back = t.load(p / "Back.stl")
    clip(back, [c + 41, -23, -1], [130, 19, 7], p.name + "-TailBack")
    if p.name[0] == "B":
        clip(m, [-120, -31, -2], [data["front"] + 31, 22, 23], "Speaker-display")
        clip(back, [-120, -22, -2], [data["front"] + 31, 31, 23], "Speaker-back")
        # A thin section of the actual display seat includes all four lands.
        # Start one millimetre behind the head bearing surface.
        depth = data["D"] - 2 - data["inset"]
        clip(
            m, [c - 62, -37, depth - 15.15], [c + 62, 37, depth + 1.3], "Display-mounts"
        )
