"""Check the eye assembly, including a pre-connected coupler, in the STEP."""

import json
from pathlib import Path

import cadquery as q

root = Path(__file__).resolve().parents[1] / "One"
parts = q.importers.importStep(str(root / "Piggy.step")).val().Solids()
back, display, _, key, *_, cradle = sorted(parts, key=lambda part: -part.Volume())
_, y, z = json.loads((root / "design.json").read_text())["eye"]


def clear(name, tool, *solids):
    for solid in solids:
        assert abs(solid.intersect(tool).Volume()) < 0.001, name
    print(name, "clear", flush=True)


def block(x0, x1, y0, y1, z0, z1):
    return q.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, (x0, y0, z0))


# Swept boxes include 0.1 mm for tape on each rail and an unloaded pad
# up to 2.5 mm thick plus tape. The free end of the extension stays loose.
for name, x0, x1, half_width, bottom, top in [
    ("cradle", -94.55, -86.55, 6.6, z - 6.45, z + 6.45),
    ("pad", -87.75, -85.15, 2.5, z - 2.5, z + 2.5),
    ("populated flex", -89.05, -87.75, 4.25, z - 21.25, z - 4.25),
    ("coupler", -89, -84.6, 7.5, -2, 11),
    ("extension start", -89, -84.6, 4.25, -6, -2),
]:
    clear(
        name + " insertion",
        block(x0 + 9, x1 + 9, y - half_width, 1, bottom, top),
        display,
    )
    clear(
        name + " slide",
        block(x0, x1 + 9, y - half_width, y + half_width, bottom, top),
        display,
    )
clear(
    "key insertion", block(-86, -73.3, y - 6.7, 1, z - 6.45, z + 6.45), display, cradle
)
clear(
    "head",
    block(-89.82, -87.75, y - 4.25, y + 4.25, z - 4.25, z + 4.25),
    display,
    cradle,
    key,
)
clear(
    "flex",
    block(-89.05, -87.75, y - 4.25, y + 4.25, z - 21.25, z - 4.25),
    display,
    cradle,
    key,
)
clear(
    "loaded pad",
    block(-87.75, -86, y - 2.5, y + 2.5, z - 2.5, z + 2.5),
    display,
    cradle,
    key,
)
clear("tape", block(-87.75, -87.65, y - 6.5, y + 6.5, z - 2.5, z + 2.5), cradle, key)
clear(
    "barrel clearance", q.Solid.makeCylinder(3.99, 5, (-94.8, y, z), (1, 0, 0)), cradle
)
clear(
    "sight line",
    q.Solid.makeCylinder(3.39, 15, (-107, y, z), (1, 0, 0)),
    display,
    cradle,
)
# A lip must seat the corners of the head. The shell traps the key.
assert cradle.isInside((-89.9, y + 3.7, z + 3.7))
assert back.intersect(key.translate((0, 1, 0))).Volume() > 100
# Attaching the pad to the key would hit the channel during insertion.
assert display.intersect(block(-87.75, -86, y - 2.5, 1, z - 2.5, z + 2.5)).Volume() > 0

# The second cradle is an alternative in the same position. Check the full
# outside envelope against the insertion path above, including the shim stack.
wide = q.importers.importStep(str(root / "CradleWide.step")).val()
assert wide.isValid() and len(wide.Solids()) == 1
bounds = wide.BoundingBox()
assert all(
    abs(a - b) < 0.001
    for a, b in zip(
        (bounds.xmin, bounds.xmax, bounds.ymin, bounds.ymax, bounds.zmin, bounds.zmax),
        (-94.55, -86.55, y - 6.5, y + 6.5, z - 6.45, z + 6.45),
    )
)
clear("wide key sweep", block(-86, -73.3, y - 6.7, 1, z - 6.45, z + 6.45), wide)
clear("wide slot", block(-89.82, -86.54, y - 5.20, y + 5.20, z - 6.46, z + 5.20), wide)
clear("wide tape", block(-87.75, -87.65, y - 6.5, y + 6.5, z - 2.5, z + 2.5), wide)
clear(
    "wide barrel clearance",
    q.Solid.makeCylinder(4.19, 5, (-94.8, y, z), (1, 0, 0)),
    wide,
)
assert wide.isInside((-89.9, y + 3.7, z + 3.7))

# Square, centred trial heads only. The front shoulder and rear datum are
# unchanged. The open bottom of the U stays clear for the original flex.
for width in (8.5, 9.2, 9.8):
    head = block(
        -89.82, -87.75, y - width / 2, y + width / 2, z - width / 2, z + width / 2
    )
    shim = (10.4 - width) / 2 - 0.15
    pads = [
        block(-89.78, -87.78, y - 5.2, y - 5.2 + shim, z - 2.5, z + 2.5),
        block(-89.78, -87.78, y + 5.2 - shim, y + 5.2, z - 2.5, z + 2.5),
        block(-89.78, -87.78, y - 2.5, y + 2.5, z + 5.2 - shim, z + 5.2),
    ]
    clear(f"{width} mm head", head, wide, key)
    assert head.distance(wide) < 0.001
    for pad in pads:
        assert abs(pad.intersect(wide).Volume()) < 0.001
        assert pad.distance(wide) < 0.001 and abs(pad.distance(head) - 0.15) < 0.001
    print("Three shim thicknesses in mm", round(shim, 2), flush=True)
