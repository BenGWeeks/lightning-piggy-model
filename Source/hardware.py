"""Simplified purchased parts in the enclosure's coordinate system for layout only."""

import json

from lead import lead, plug
from pig import STANDOFF_DEPTH, WEB, X, Y, box, mounts, q, root, slab

for folder in sorted((root / "P4").glob("?-*")):
    v = json.loads((folder / "design.json").read_text())
    P = v["portY"]
    C = v["C"]
    f = P - 8.32
    asm = q.Assembly(name=folder.name + "-hardware")

    def add(name, part, color, asm=asm):
        assert part.val().isValid()
        asm.add(part.val(), name=name, color=q.Color(*color))

    add(
        "Cover-glass", slab(C, f + 0.275, 0, 114.4, 0.55, 66.8, 2.5), (0.04, 0.06, 0.12)
    )
    add("Active-area", box(C, f - 0.01, 0, 94.4, 0.02, 56.96), (0.22, 0.31, 0.47))
    add("Display-stack", box(C + 2, f + 3.05, 0, 102, 5, 61.66), (0.26, 0.29, 0.33))
    add("PCB", box(C + 2.244, f + 6.35, 0, 102.51, 1.6, 60), (0.08, 0.34, 0.29))
    add("Header", box(C - 5.17, f + 9.75, -25.77, 51.3, 5.2, 6.6), (0.12, 0.14, 0.16))
    for name, z in [("UART", 8.598), ("OTG", -8.602)]:
        add(
            name,
            box(C + 51.225, P + 0.6, z, 7.45, 3.54, 9.58).edges("|X").fillet(1),
            (0.62, 0.65, 0.68),
        )
    add("Pink-elbow", plug(C, P), (0.97, 0.31, 0.57))
    add("Tail-lead", lead(C, P), (0.97, 0.31, 0.57))
    add(
        "CMS-28588N-L152-envelope",
        X(v["front"] + 12, 0, 0, 5.5, 14),
        (0.31, 0.29, 0.35),
    )
    for n, (x, z) in enumerate(mounts(C), 1):
        y = f + STANDOFF_DEPTH
        post = Y(x, y - 4, z, 4, 2.75).cut(Y(x, y - 5, z, 6, 1.25))
        screw = Y(x, y + WEB - 6, z, 6, 1.25).union(Y(x, y + WEB, z, 2.4, 2.5))
        add(f"Board-standoff-{n}", post, (0.76, 0.62, 0.29))
        add(f"Display-M2_5x6-{n}", screw, (0.43, 0.47, 0.53))
    for x in [-35, 35]:
        add(
            "Screw-" + str(x),
            Y(x, -10, -45, 16, 1.5).union(Y(x, 6, -45, 3, 2.8)),
            (0.54, 0.57, 0.61),
        )
    path = folder / "Hardware.step"
    asm.export(str(path))
    obj = q.importers.importStep(str(path)).val()
    print(folder.name, len(obj.Solids()), obj.isValid(), flush=True)
    assert obj.isValid() and len(obj.Solids()) == 20
