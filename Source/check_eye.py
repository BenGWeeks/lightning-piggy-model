"""Check the optional camera installation path against the current STEP export."""

from pathlib import Path

import cadquery as q

model = Path(__file__).resolve().parents[1] / "One" / "Piggy.step"
parts = q.importers.importStep(str(model)).val().Solids()
back, display, _, key, _, cradle = sorted(parts, key=lambda part: -part.Volume())
y, z = -31.395, 28.397


def clear(name, tool, *solids):
    for solid in solids:
        assert abs(solid.intersect(tool).Volume()) < 0.001, name
    print(name, "clear")


def block(x0, x1, y0, y1, z0, z1):
    return q.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, (x0, y0, z0))


# The cradle envelope includes the sensor. The stub is checked independently.
for name, x0, x1, half_width, bottom, top in [
    ("cradle", -94.55, -86.55, 6.5, z - 6.45, z + 6.45),
    ("flex", -90.3, -87.75, 4, 11, z - 3.9),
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
clear("sensor", block(-92.95, -87.75, y - 4, y + 4, z - 4, z + 4), display, cradle, key)
clear("flex", block(-90.3, -87.75, y - 4, y + 4, 11, z - 3.9), display, cradle, key)
clear(
    "lens aperture",
    q.Solid.makeCylinder(3.39, 14, (-107, y, z), (1, 0, 0)),
    display,
    cradle,
)
# 0.3 mm nominal play before the key contacts the back. A rigid pad at full
# installed thickness cannot pass through the key channel while attached to it.
assert back.intersect(key.translate((0, 1, 0))).Volume() > 100
assert display.intersect(block(-87.75, -84.9, y - 4, 1, z - 4, z + 4)).Volume() > 0
