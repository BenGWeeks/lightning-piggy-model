"""Fuse the two-colour back and raise the grille flash by three 0.2 mm layers."""

import cadquery as cq
from check_bolts import area, plane_at, vents
from flash import FLASH
from forehead import DEPTH
from led_parts import bed, mesh, out, read

HEIGHT = 0.6
FACE = 64.0
BASE = FACE - DEPTH
orig = read(out.parent / "Bolt/BackLED.step")
pink, bolt, forehead = sorted(orig.Solids(), key=lambda s: -s.Volume())
print("Bolt height", bolt.BoundingBox().ymin, bolt.BoundingBox().ymax, flush=True)
flat = plane_at(bolt, BASE)
assert {(-round(v.X, 2), round(v.Z, 2)) for v in flat.Vertices()} == set(FLASH)
merged = pink.fuse(bolt, forehead).clean()
print(
    "merged valid",
    merged.isValid(),
    len(merged.Solids()),
    merged.Volume() - orig.Volume(),
    flush=True,
)
assert (
    merged.isValid()
    and len(merged.Solids()) == 1
    and abs(merged.Volume() - orig.Volume()) < 1
)
print("Combined", merged.Volume(), flush=True)
pl = cq.Plane(origin=(0, BASE, 0), xDir=(-1, 0, 0), normal=(0, 1, 0))
new = merged.fuse(
    cq.Workplane(pl).polyline(FLASH).close().extrude(DEPTH + HEIGHT).val()
).clean()
assert new.isValid() and len(new.Solids()) == 1
assert abs(new.BoundingBox().ymax - (FACE + HEIGHT)) < 0.001
assert {
    (-round(v.X, 2), round(v.Z, 2)) for v in plane_at(new, FACE + HEIGHT).Vertices()
} == set(FLASH)
slots = vents(new)
assert len(slots) == 22 and abs(area(slots) - 1276.75) < 0.1
gap = min(flat.outerWire().translate((0, -3.1, 0)).distance(slot) for slot in slots)
assert gap > 0.649
print("slots", len(slots), area(slots), "gap", gap, flush=True)
new.exportStep(str(out / "BackBolt.step"))
assert read(out / "BackBolt.step").isValid()
mesh(bed(new), out / "Print/BackBolt.stl")
