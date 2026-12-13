"""Check insertion, seating and retention of the open pupil with a wired LED."""

import cadquery as cq
import numpy as np
import trimesh as tm
from check_led import path, rod, y, z
from led_parts import out, read


def xform(s, x, cy):
    return s.rotate((0, 0, 0), (0, 1, 0), -90).translate((x, cy, z))


def make(n, x, cy):
    a = read(out / (n + ".step"))
    assert a.isValid() and len(a.Solids()) == 1
    return xform(a, x, cy)


k = make("LEDKey", -55.3, 0.4)
c = make("LEDKeeper", -83, y)
d = make("OpenEye", -85, y)
back = read(out / "BackBolt.step")
display = sorted(read(out.parent / "Piggy.step").Solids(), key=lambda j: -j.Volume())[1]
led = rod(-96.35, -90.85, 1.6).fuse(rod(-92.05, -90.85, 2.5))
leads = cq.Compound.makeCompound([rod(-90.85, -76.5, 0.80, p) for p in (-1.27, 1.27)])


def clear(a, b, label):
    vol = a.intersect(b).Volume()
    print(label, round(vol, 6), flush=True)
    assert vol < 0.0001


def stop(a, b, label):
    v = a.intersect(b).Volume()
    print(label, round(v, 5), flush=True)
    assert v > 0.001


box = cq.Solid.makeBox
# Whole travel of the fork from the centre seam, including final position.
sweep = box(4.2, 38.2, 13, (-59.5, 0, z - 6.5))
for dz in [-6.5, 3.4]:
    sweep = sweep.fuse(box(23.2, 38.2, 3.1, (-82.7, 0, z + dz)))
for o, label in [
    (back, "shell"),
    (c, "cap"),
    (d, "holder"),
    (leads, "insulation"),
    (led, "LED"),
]:
    clear(sweep, o, "full slide vs " + label)
clear(k, display, "seam vs front")
clear(c, led, "stem against flange")
clear(c, leads, "slot and leads")
clear(c, d, "stem bore")
clear(d, led, "lens and flange")
clear(d, back, "pupil and socket")
print("LED to holder gap", d.distance(led))
stop(rod(-98, -93, 1.4), d, "smallest lens stopped by open throat")
stop(d.translate((-0.1, 0, 0)), back, "flange retained")

clear(c, back, "cap and shell")
print(
    "axial cap to diode",
    c.distance(led),
    "lead clearance",
    c.distance(leads),
    "key to keeper",
    k.distance(c),
)
# Initial seam insertion 13 mm further aft then slide 13 towards snout.
for a in [
    box(16, 37.795, 12.8, (-86.5, 0, z - 6.4)),
    box(8.9, 34, 4.8, (-70.5, 0, z - 2.4)),
    rod(-99, -72, 4.8),
    rod(-87, -70, 6.3),
    rod(-85, -63.4, 2.3),
]:
    clear(a, back, "insertion")
# The cap slides from below over the straight leads and then towards the snout.
for dz in np.linspace(-9, 0, 19):
    cc = c.translate((5.9, 0, float(dz)))
    assert cc.intersect(leads).Volume() < 0.0001
for dx in np.linspace(5.9, 0, 13):
    cc = c.translate((float(dx), 0, 0))
    assert cc.intersect(leads).Volume() + cc.intersect(d).Volume() < 0.0001
stop(c.translate((-0.35, 0, 0)), led, "cap captures package")
stop(c.translate((0.4, 0, 0)), k, "key arrests cap")
stop(d.translate((0.1, 0, 0)), c, "cap bears on holder")
stop(k.translate((0.4, 0, 0)), back, "rear stop")
stop(k.translate((0, -0.55, 0)), display, "closed shell arrests key")
stop(k.translate((0, 0.95, 0)), back, "roof arrests key")
# Keep the wire pair straight through the key until fully inserted.
clear(sweep, box(3.2, 32, 5, (-65.6, 0, z - 2.5)), "wire space during insertion")
m = tm.load(out / "Print/LEDKey.stl")
m.apply_transform(tm.transformations.rotation_matrix(-np.pi / 2, [0, 1, 0]))
m.apply_translation([-55.3, 0.4, z])
p = path()
for j in (-1.27, 1.27):
    pts = p[p[:, 0] < -54] + [0, 0, j]
    r = tm.proximity.closest_point(m, pts)[1]
    print("routed pair min centre to key", r.min(), pts[r.argmin()])
    assert r.min() > 1.0
