"""Check the stock assembly with local supplier STEPs and a 20260411 Waveshare STEP or BREP."""

import argparse
from pathlib import Path

import cadquery as q
from lead import lead, plug
from pig import Y, box, mounts

parser = argparse.ArgumentParser(description=__doc__)
for name in ("gf0668", "adafruit3968", "adafruit3006", "waveshare"):
    parser.add_argument(name, type=Path)
args = parser.parse_args()
Path(".vendor/One").mkdir(parents=True, exist_ok=True)


def step(f):
    return q.importers.importStep(str(f)).val()


a = step("One/Piggy.step")
assert a.isValid() and len(a.Solids()) == 6
rear, face, plate, key, strap, cradle = sorted(a.Solids(), key=lambda s: -s.Volume())
gf = step(args.gf0668).rotate((0, 0, 0), (1, 0, 0), 180).translate((0, 49.5, 0))
sm = step(args.adafruit3968).rotate((0, 0, 0), (1, 0, 0), 90).translate((0, 44.5, 0))
amp = (
    step(args.adafruit3006).rotate((0, 0, 0), (1, 0, 0), 90).translate((43.61, 9, -25))
)
# The studio uses the same assembly coordinates as the clearance checks.
for name, driver in [("GF0668", gf), ("3968", sm)]:
    driver.exportStl(
        f".vendor/One/{name}.stl", tolerance=0.03, angularTolerance=0.1, relative=False
    )
amp.exportStl(".vendor/One/Amplifier.stl", tolerance=0.025, angularTolerance=0.10)


def check(a, b, n):
    v = a.intersect(b).Volume()
    print(n, round(v, 4), flush=True)
    assert abs(v) < 0.001


for fit, object_, name in [
    (rear, gf, "66"),
    (rear, sm, "40"),
    (plate, strap, "adapter strap"),
    (plate, sm, "adapter 40"),
    (strap, sm, "strap 40"),
    (rear, plate, "rear adapter"),
    (rear, strap, "rear strap"),
    (amp, rear, "amp"),
    (cradle, face, "cradle"),
    (key, face, "key"),
    (key, cradle, "holder"),
]:
    check(fit, object_, name)
for name, s in [("66", gf), ("40", sm), ("adapter", plate), ("strap", strap)]:
    radius = max((p.x * p.x + p.z * p.z) ** 0.5 for p in s.tessellate(0.05)[0])
    print(name, "radial extent", radius)
    assert radius < 42
    check(amp, s, name + " amp")
for x in [-26.1, 26.1]:
    for z in [-26.1, 26.1]:
        axis = Y(x, -14, z, 59.99, 3.15).val()
        check(plate, Y(x, -14, z, 66, 1.5).val(), "plate shaft")
        for obj, n in [
            (plate, "plate"),
            (rear, "housing"),
            (sm, "40"),
            (strap, "strap"),
            (amp, "amp"),
        ]:
            check(obj, axis, n + " driver")
        check(gf, Y(x, -14, z, 62, 3.1).val(), "66 driver")
        check(gf, Y(x, -1, z, 50.5, 1.5).val(), "66 shank")
        check(rear, Y(x, 51.01, z, 7.1, 1.29).val(), "GF pilot")
for x in (-28, 28):
    axis = Y(x, -14, 0, 29.49, 3.2).val()
    for obj, n in [(rear, "rear"), (sm, "40"), (amp, "amp"), (strap, "strap")]:
        check(obj, axis, n + " strap driver")
    check(strap, Y(x, 15.49, 0, 30.52, 1.5).val(), "strap screw")
for x in (-35, 35):
    for z in (-37, 37):
        check(rear, Y(x, 40.001, z, 30, 4.999).val(), "shell access")
        check(rear, Y(x, -0.1, z, 38.475, 2.374).val(), "shell passage")
        check(face, Y(x, -6, z, 6, 2.899).val(), "insert pocket")
        check(face, Y(x, -20, z, 14, 2.249).val(), "tip relief")
        shaft = Y(x, -10, z, 48, 2).val()
        head = q.Solid.makeCone(2, 4, 2, (x, 38, z), (0, 1, 0))
        check(rear, head, "90 degree seat")
        for part in (face, rear, amp, gf, sm, plate, strap, key):
            check(part, shaft, "M4 x 50 shaft")
        # Probe both sides of each wall, including the 1 mm flat ledge.
        for part, y, radius in [
            (face, -0.01, 2.9),
            (face, -5.99, 2.9),
            (face, -6.01, 2.25),
            (face, -19.99, 2.25),
            (rear, 0.01, 2.375),
            (rear, 38.37, 2.375),
            (rear, 39, 3),
            (rear, 39.99, 3.99),
            (rear, 40.01, 5),
        ]:
            assert part.isInside((x + radius + 0.005, y, z))
            assert not part.isInside((x + radius - 0.005, y, z))
for x in (46.15, 58.85):
    check(rear, Y(x, -14, -8.49, 19, 2.4).val(), "amp driver")
    check(amp, Y(x, -10, -8.49, 24, 1).val(), "amp screw")
check(face, box(-86.8, -31.395, 4.5, 4.4, 15, 13).val(), "current coupler")
# Bound the 3.5-inch reference head and lens. See camera_reference.py for
# the exact supplier shape and check_eye.py for the assembly sweeps.
check(face, box(-88.785, -31.395, 28.397, 2.07, 8.5, 8.5).val(), "sensor")
check(
    face,
    q.Solid.makeCylinder(3.6, 2.45, (-92.27, -31.395, 28.397), (1, 0, 0)),
    "barrel",
)

# Idealised closed sleeve. Preserve the tube wall area in an ellipse around the
# jacket to check space for sideways bulging. This cannot predict holding force.
jaw_radius = 3.8
side_radius = (4**2 - 2**2 + 2.1**2) / jaw_radius
sleeve = (
    q.Workplane("YZ", origin=(87.6, 0, 8.598))
    .ellipse(jaw_radius, side_radius)
    .extrude(8)
    .val()
)
for shell in (rear, face):
    check(shell, sleeve, "compressed sleeve envelope")
    assert shell.intersect(sleeve.translate((1, 0, 0))).Volume() > 8
    check(shell, lead(3, -46.68).val(), "tail")
check(face, plug(3, -46.68, 7).val(), "elbow travel")
for x, z in mounts(3):
    check(face, Y(x, -39.69, z, 41, 3).val(), "display driver shaft")
    check(face, Y(x, -41.01, z, 1.4, 1.8).val(), "PH1 tip envelope")
    for radius in (2.2, 2.35):
        # 6 mm measured from the head face, with a 90 degree included angle.
        seat = -40.85 + radius - 2.35
        screw = q.Solid.makeCone(radius, 1.25, radius - 1.25, (x, seat, z), (0, -1, 0))
        check(face, screw, "display head")
        check(face, Y(x, seat - 6, z, 6, 1.25).val(), "display thread")
        assert face.intersect(screw.translate((0, -0.10, 0))).Volume() > 0.1
w = (
    q.Shape.importBrep(str(args.waveshare))
    if args.waveshare.suffix == ".brep"
    else step(args.waveshare)
).Solids()
assert len(w) == 1220
for i in (0, 1216, 1217, 1218, 1219):
    solid = w[i].rotate((0, 0, 0), (0, 1, 0), 90).rotate((0, 0, 0), (0, 0, 1), -90)
    check(face, solid.translate((3, -55, 0)), f"Waveshare {i}")
