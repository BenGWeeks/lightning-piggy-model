"""Classic speaker backs. Supply either GF0668 STEP or 3968 and 3006 STEPs."""

import hashlib
import sys
from math import pi, sqrt
from pathlib import Path

import cadquery as cq
import trimesh as tm
from pig import W, Y, box, root, slab

src = Path(sys.argv[1])
digest = hashlib.sha256(src.read_bytes()).hexdigest()
large = digest == "8e3ecab48eb5f395cacc9eb5bb6bc01e597ae8ed61ab24ac3174364118edb170"
if (
    not large
    and digest != "171b0f00f335666e2da564579751df88a5433335fbae7fd2364da591588d4370"
):
    raise ValueError("Unknown speaker STEP. Recheck the revision and axes.")
if len(sys.argv) != (2 if large else 3):
    raise ValueError("Supply GF0668 alone or 3968 followed by 3006.")
model = "GF0668" if large else "3968"
out = root / ("Rear-66" if large else "Rear-40")
out.mkdir(exist_ok=True)
base = root / "P4/B-Classic"
s = cq.importers.importStep(str(src)).val()
assert s.isValid() and len(s.Solids()) == 5
# Rear-facing cone. The GF0668 mounting ears rest on the Y59 shoulder.
front = 60.5 if large else 62
driver = s.rotate((0, 0, 0), (1, 0, 0), 180 if large else 90).translate((0, front, 0))
b = driver.BoundingBox()
print(
    model + " STEP extent X Y Z",
    *[round(a, 3) for a in [b.xlen, b.ylen, b.zlen]],
    flush=True,
)
assert abs(b.ylen - (29 if large else 25)) < 0.01 and abs(b.ymax - front) < 0.01
vendor = root / ".vendor"
vendor.mkdir(exist_ok=True)
driver.exportStl(
    str(vendor / (model + ".stl")), tolerance=0.03, angularTolerance=0.1, relative=False
)
# An outside-loading well keeps the whole rear half printable from the seam.
back = cq.importers.importStep(str(base / "Back.step"))
if large:
    # Counterbore for the ears, then an open basket well with a side
    # relief for the solder terminals. No undercuts when printed seam down.
    screws = [(x, z) for x in (-26.1, 26.1) for z in (-26.1, 26.1)]
    wire = 30
    back = back.cut(Y(0, 64.6, 0, 10, 44.35)).cut(Y(0, 59, 0, 12, 42.3))
    back = back.cut(Y(0, 12, 0, 51, 33.3)).cut(slab(31, 37, 0, 19, 50, 35, 4))
    back = back.cut(Y(wire, -1, 0, 25, 3.5))
    cap = Y(0, 64.6, 0, 4.4, 44).edges(">Y").fillet(1.4)
    cap = cap.union(Y(0, 62.5, 0, 2.3, 32.4).cut(Y(0, 62, 0, 4, 30.2)))
    for x, z in screws:
        back = back.cut(Y(x, 47.6, z, 13, 1.3))
        cap = cap.union(Y(x, 60.5, z, 4.3, 3.75))
        cap = cap.cut(Y(x, 60, z, 10, 1.8)).cut(Y(x, 66.2, z, 4, 3.45))
    throat, radius, rows, pitch, scale = 30.2, 29.6, 7, 3.8, 1.65
else:
    screws = [(-25.2, 0), (25.2, 0)]
    wire = 17
    throat, radius, rows, pitch, scale = 17.5, 17, 4, 3.7, 1
    back = back.cut(Y(0, 64.6, 0, 10, 29.8))
    # The 40 mm magnet pad sits on a pedestal behind the grille.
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
outline = [(-7, 14), (1, 14), (7, -2), (1.3, -2), (5, -15), (-7, 2), (-1, 2)]
bolt = (
    W("XZ", origin=(0, 71, 0))
    .polyline([(x * scale, z * scale) for x, z in outline])
    .close()
    .extrude(10)
)
cuts = []
for row in range(-rows, rows + 1):
    z = row * pitch
    width = 2 * sqrt((radius - 1.1) ** 2 - z * z) + 2.2
    slot = W("XZ", origin=(0, 70, z)).slot2D(width, 2.2).extrude(7)
    cuts.extend(slot.cut(bolt).solids().vals())
slots = cq.Compound.makeCompound(cuts)
area = slots.Volume() / 7
print(
    "Open area mm2",
    round(area, 1),
    f"fraction of {2 * throat:g} mm throat",
    round(area / (pi * throat**2), 3),
)
cap = cap.cut(W(obj=slots))
print("Constructed well and cap", flush=True)


def check(a, b, label):
    volume = a.intersect(b).Volume()
    print(label, "mm3", round(volume, 5), flush=True)
    assert abs(volume) < 0.0001


face = cq.importers.importStep(str(base / "Display.step")).val()
if large:
    # Use a full outer flange sweep. Check the basket and terminals
    # through their entire straight insertion, including drawing depth.
    sweep = (
        Y(0, 59, 0, 50, 41.6)
        .union(Y(0, 30, 0, 75, 33.0))
        .union(slab(30, 65, 0, 17, 70, 32, 3))
        .val()
    )
    maxbody = Y(0, 30, 0, 29, 33.0).union(slab(30, 44.5, 0, 17, 29, 32, 3)).val()
    check(face, Y(wire, -1, 0, 25, 2.5).val(), "display vs wire route")
    for x, z in screws:
        check(driver, Y(x, 48, z, 20, 1.5).val(), f"STEP ear vs screw {(x, z)}")
        check(back.val(), Y(x, 48, z, 12, 1.29).val(), f"pilot {(x, z)}")
    for x in (-35, 35):
        check(back.val(), Y(x, 6.1, -45, 76, 3.9).val(), f"shell screw access {x}")
else:
    # The 2024 drawing differs from the 2022 Adafruit STEP.
    check(face, amp, "display shell vs Adafruit 3006")
    check(back.val(), amp, "back shell vs Adafruit 3006")
    check(
        face, box(0, -10, 0, 23, 20, 24).val(), "display shell vs amp clearance block"
    )
    for x in (-6.35, 6.35):
        check(amp, Y(x, -6, 6.51, 6, 1.0).val(), f"M2 shank vs amp {x}")
        check(back.val(), Y(x, 0, 6.51, 6.9, 0.84).val(), f"amp pilot {x}")
    sweep = Y(0, 40.5, 0, 58, 20.1).val()
    maxbody = Y(0, 40.5, 0, 21.5, 20.1).val()
for obj, name in [(cap.val(), "grille"), (back.val(), "back")]:
    assert obj.isValid() and len(obj.Solids()) == 1
    check(obj, driver, name + " vs " + model + " STEP")
    check(obj, maxbody, name + (" vs basket allowance" if large else " vs drawing max"))
    for x, z in screws:
        # Only the head and unthreaded passage, pilots are intentionally smaller.
        start = 59.01 if large else 64.61
        screw = Y(x, 66.2, z, 2.6, 3.1).union(Y(x, start, z, 66.21 - start, 1.5))
        check(obj, screw.val(), f"{name} vs screw head {(x, z)}")
check(back.val(), sweep, "outside insertion before fitting grille")
check(back.val(), cap.val(), "grille vs back")
check(back.val(), Y(wire, -1, 0, 29, 2.5).val(), "5 mm harness passage to well")
assembly = cq.Assembly(name=out.name)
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
        span, bottom = (96, 9) if large else (68, 24)
        crop = tm.creation.box(extents=(span, span, 69 - bottom))
        crop.apply_translation([0, 0, (69 + bottom) / 2])
        sample = tm.boolean.intersection([mesh, crop], engine="manifold")
        sample.apply_translation([0, 0, -bottom])
        assert sample.is_volume
        sample.export(str(out / "Well-test.stl"))
assembly.export(str(out / "Rear.step"))
check_step = cq.importers.importStep(str(out / "Rear.step")).val()
assert check_step.isValid() and len(check_step.Solids()) == 2
print("STEP import, two valid solids")
if large:
    assembly.add(driver, name=model, color=cq.Color(0.1, 0.12, 0.15))
    local = vendor / "Rear-66-reference.step"
    assembly.export(str(local))
    ref = cq.importers.importStep(str(local)).val()
    assert ref.isValid() and len(ref.Solids()) == 7
    print("Local assembly with supplier speaker, seven valid solids")
