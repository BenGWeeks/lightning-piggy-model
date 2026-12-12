"""Ray checks at the blind end of the connector cavity, +X out through rump."""

import json
from pathlib import Path

import numpy as np
import trimesh as t

root = Path(__file__).resolve().parents[1]
for folder in sorted((root / "P4").glob("?-*")):
    mesh = t.load(folder / "Display.stl")
    v = json.loads((folder / "design.json").read_text())
    C = v["C"]
    P = -v["portY"]
    origins = np.array(
        [(C + 77.001, z, P + u) for z in (4.2, 8.6, 13.0) for u in (0.1, 3.0, 5.49)]
    )
    hits, i, j = mesh.ray.intersects_location(
        origins, np.tile([1.0, 0.0, 0.0], (len(origins), 1)), multiple_hits=True
    )
    print(
        folder.name,
        "end wall mm",
        len(hits),
        np.round(hits[:, 0] - origins[i, 0], 2),
        flush=True,
    )
    assert len(hits) == len(origins) and min(hits[:, 0] - origins[i, 0]) > 1
    # Vertical section above the connector slot. The outer shell should be continuous.
    origins = np.array(
        [
            (C + u, z, P + 5.601)
            for u in (59.0, 66.0, 75.0, 76.98)
            for z in (4.2, 8.6, 13.0)
        ]
    )
    hits, i, j = mesh.ray.intersects_location(
        origins, np.tile([0.0, 0.0, 1.0], (len(origins), 1)), multiple_hits=True
    )
    print(
        folder.name,
        "roof mm",
        len(hits),
        np.round(hits[:, 2] - origins[i, 2], 2),
        flush=True,
    )
    assert len(hits) == len(origins) and min(hits[:, 2] - origins[i, 2]) > 1
