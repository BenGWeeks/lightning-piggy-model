"""Optional rear speaker trial for Classic. Use the public Adafruit 3968 STEP."""

import hashlib
import sys
from math import pi, sqrt
from pathlib import Path

import cadquery as cq
import trimesh as tm
from pig import W, Y, box, root

src = Path(sys.argv[1])
if (
    hashlib.sha256(src.read_bytes()).hexdigest()
    != "171b0f00f335666e2da564579751df88a5433335fbae7fd2364da591588d4370"
):
    raise ValueError(
        "Recheck speaker revision and axes. This fixture uses the May 2022 Adafruit STEP."
    )
out = root / "Rear-40"
out.mkdir(exist_ok=True)
base = root / "P4/B-Classic"
s = cq.importers.importStep(str(src)).val()
assert s.isValid() and len(s.Solids()) == 5
# Speaker front at Y62, axis towards the rear flank. Magnet faces the seam.
driver = s.rotate((0, 0, 0), (1, 0, 0), 90).translate((0, 62, 0))
b = driver.BoundingBox()
print(
    "Adafruit 3968 STEP extent X Y Z",
    *[round(a, 3) for a in [b.xlen, b.ylen, b.zlen]],
    flush=True,
)
assert abs(b.ylen - 25) < 0.01 and abs(b.ymax - 62) < 0.01
vendor = root / ".vendor"
vendor.mkdir(exist_ok=True)
driver.exportStl(
    str(vendor / "3968.stl"), tolerance=0.03, angularTolerance=0.1, relative=False
)
# An outside-loading well keeps the whole rear half printable from the seam.
# The magnet pad sits on a central pedestal, 27 mm behind the grille gasket.
back = cq.importers.importStep(str(base / "Back.step"))
back = back.cut(Y(0, 64.6, 0, 10, 29.8))
pocket = Y(0, 26, 0, 42, 21.6).cut(Y(0, 25, 0, 10, 8.5))
back = back.cut(pocket).cut(Y(17, -1, 0, 41, 3.5))
for x in (-25.2, 25.2):
    back = back.cut(Y(x, 47.6, 0, 18, 1.3))
# The optional MAX98357A breakout faces the display cavity. Mount on
# insulating 3 mm spacers so underside solder joints clear the plastic.
amp_path = Path(sys.argv[2])
if (
    hashlib.sha256(amp_path.read_bytes()).hexdigest()
    != "bdc3c4c3dcbb7402eb73427a87efb1fe99a8b674fa7217ac56fc2315b027ec93"
):
    raise ValueError(
        "Recheck board mounting and terminal block before changing revision"
    )
amp = (
    cq.importers.importStep(str(amp_path))
    .val()
    .rotate((0, 0, 0), (1, 0, 0), 90)
    .translate((-8.89, -3, -10))
)
assert amp.isValid() and len(amp.Solids()) == 17
for x in (-6.35, 6.35):
    back = back.cut(Y(x, -1, 6.51, 8, 0.85))
# Grille prints outside face down. Ring holds a separate soft gasket on rim.
cap = Y(0, 64.6, 0, 4.4, 29.45)
lip = Y(0, 62.6, 0, 2.2, 20.4).cut(Y(0, 62, 0, 3.5, 17.5))
cap = cap.union(lip)
for x in (-25.2, 25.2):
    cap = cap.cut(Y(x, 64, 0, 6, 1.8)).cut(Y(x, 66.2, 0, 4, 3.45))
# Looking at the back, X runs to the left. Leave a solid bolt in the slots.
bolt = (
    W("XZ", origin=(0, 71, 0))
    .polyline([(-7, 14), (1, 14), (7, -2), (1.3, -2), (5, -15), (-7, 2), (-1, 2)])
    .close()
    .extrude(10)
)
cuts = []
for row in range(-4, 5):
    z = row * 3.7
    width = 2 * sqrt((17 - 1.1) ** 2 - z * z) + 2.2
    slot = W("XZ", origin=(0, 70, z)).slot2D(width, 2.2).extrude(7)
    cuts.extend(slot.cut(bolt).solids().vals())
slots = cq.Compound.makeCompound(cuts)
area = slots.Volume() / 7
print(
    "Open area mm2",
    round(area, 1),
    "fraction of 35 mm throat",
    round(area / (pi * 17.5**2), 3),
)
cap = cap.cut(W(obj=slots))
print("Constructed well and cap", flush=True)


def check(a, b, label):
    volume = a.intersect(b).Volume()
    print(label, "mm3", round(volume, 5), flush=True)
    assert abs(volume) < 0.0001


# The 2024 datasheet differs from the older STEP. Also test an enclosing
# cylinder for the maximum rim and depth, including its insertion stroke.
face = cq.importers.importStep(str(base / "Display.step")).val()
check(face, amp, "display shell vs Adafruit 3006")
check(back.val(), amp, "back shell vs Adafruit 3006")
check(face, box(0, -10, 0, 23, 20, 24).val(), "display shell vs amp clearance block")
for x in (-6.35, 6.35):
    check(amp, Y(x, -6, 6.51, 6, 1.0).val(), f"M2 shank vs amp {x}")
    check(back.val(), Y(x, 0, 6.51, 6.9, 0.84).val(), f"amp pilot {x}")
sweep = Y(0, 40.5, 0, 58, 20.1).val()
maxbody = Y(0, 40.5, 0, 21.5, 20.1).val()
for obj, name in [(cap.val(), "grille"), (back.val(), "back")]:
    assert obj.isValid() and len(obj.Solids()) == 1
    check(obj, driver, name + " vs 3968 STEP")
    check(obj, maxbody, name + " vs drawing max")
    for x in [-25.2, 25.2]:
        # Only the head and unthreaded passage, pilots are intentionally smaller.
        screw = Y(x, 66.2, 0, 2.6, 3.1).union(Y(x, 64.61, 0, 1.6, 1.5))
        check(obj, screw.val(), f"{name} vs screw head {x}")
check(back.val(), sweep, "outside insertion before fitting grille")
check(back.val(), cap.val(), "grille vs back")
check(back.val(), Y(17, -1, 0, 29, 2.5).val(), "5 mm harness passage to well")
assembly = cq.Assembly(name="Rear-40")
for name, part, rot in [("Back", back.val(), 90), ("Grille", cap.val(), -90)]:
    assembly.add(part, name=name, color=cq.Color(0.98, 0.37, 0.54))
    printpart = part.rotate((0, 0, 0), (1, 0, 0), rot)
    if name == "Grille":
        printpart = printpart.translate((0, 0, 69))
    fn = out / (name + ".stl")
    printpart.exportStl(str(fn), tolerance=0.035, angularTolerance=0.08, relative=False)
    mesh = tm.load(fn)
    if not mesh.is_volume:
        mesh.update_faces(mesh.nondegenerate_faces(height=1e-10))
        mesh.export(str(fn))
        mesh = tm.load(fn)
    print(name, mesh.extents.round(2), "watertight", mesh.is_volume, flush=True)
    assert mesh.is_volume and abs(mesh.bounds[0, 2]) < 0.001
    if name == "Back":
        crop = tm.creation.box(extents=(68, 68, 45))
        crop.apply_translation([0, 0, 46.5])
        sample = tm.boolean.intersection([mesh, crop], engine="manifold")
        sample.apply_translation([0, 0, -24])
        assert sample.is_volume
        sample.export(str(out / "Well-test.stl"))
assembly.export(str(out / "Rear.step"))
check_step = cq.importers.importStep(str(out / "Rear.step")).val()
assert check_step.isValid() and len(check_step.Solids()) == 2
print("STEP import, two valid solids")
