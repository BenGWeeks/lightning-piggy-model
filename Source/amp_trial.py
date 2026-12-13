"""Crop the common M2 amplifier mount for a small, open-side-up fit trial."""

import cadquery as cq
from led_parts import mesh, read, root

# Preserve both screw seats, the full pocket depth and the original seam as a
# straightedge datum. Remove the driver-side wall to inspect the wire exit.
back = max(read(root / "One/Piggy.step").Solids(), key=lambda part: part.Volume())
sample = back.intersect(cq.Solid.makeBox(23.5, 24, 25, (40.5, -1, -27.5)))
assert sample.isValid() and len(sample.Solids()) == 1
assert abs(sample.BoundingBox().ylen - 23) < 0.001
mesh(
    sample.translate((-52.25, -23, 15)).rotate((0, 0, 0), (1, 0, 0), -90),
    root / "One/Print/Amp.stl",
)
