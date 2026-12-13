"""Piglet STEP clearances. Optional arguments use the Waveshare S3 2-C assembly and its detached camera."""

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

import amplifier
import cadquery as cq
import numpy as np
import trimesh as tm
from check_speakers import check_mount, swept_frame
from led_parts import read, root
from pig import Y, box
from vtkmodules.util.numpy_support import numpy_to_vtk, numpy_to_vtkIdTypeArray
from vtkmodules.vtkCommonCore import vtkPoints
from vtkmodules.vtkCommonDataModel import vtkCellArray, vtkPolyData
from vtkmodules.vtkFiltersModeling import vtkHausdorffDistancePointSetFilter

folder = root / "Piglet"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--board", type=Path)
parser.add_argument("--camera", type=Path)
args = parser.parse_args()
failures = []


def clear(a, b, label):
    overlap = sum(t.Volume() for t in a.intersect(b).Solids())
    print(label, round(overlap, 5), flush=True)
    if overlap > 0.001:
        failures.append(label)


# SolidCraft rotates each selected print face onto the bed and recentres XY.
# Keep the orientation fixed. Fitting a scale here could hide a distorted part.
def compare_surface(name, solid, mesh):
    axes, signs = {
        "Display": ((0, 2, 1), (1, 1, -1)),
        "Back": ((0, 2, 1), (1, -1, 1)),
        "Cradle": ((2, 1, 0), (-1, 1, 1)),
        "Key": ((2, 1, 0), (1, 1, -1)),
    }[name]
    with TemporaryDirectory() as temp:
        stl = str(Path(temp) / "reference.stl")
        if not solid.exportStl(
            stl, tolerance=0.025, angularTolerance=0.12, relative=False, parallel=False
        ):
            raise RuntimeError("Cannot mesh " + name)
        ref = tm.load(stl)
    ref.vertices = np.asarray(ref.vertices)[:, axes] * signs
    ref.apply_translation(mesh.bounds.mean(axis=0) - ref.bounds.mean(axis=0))
    assert np.max(abs(ref.extents - mesh.extents)) < 0.12, (
        name,
        ref.extents,
        mesh.extents,
    )
    distance = vtkHausdorffDistancePointSetFilter()
    distance.SetTargetDistanceMethodToPointToCell()
    for index, model in enumerate((ref, mesh)):
        pts = vtkPoints()
        pts.SetData(numpy_to_vtk(np.ascontiguousarray(model.vertices), deep=True))
        faces = vtkCellArray()
        faces.SetData(
            3,
            numpy_to_vtkIdTypeArray(
                np.ascontiguousarray(model.faces, dtype=np.int64).ravel(), deep=True
            ),
        )
        data = vtkPolyData()
        data.SetPoints(pts)
        data.SetPolys(faces)
        distance.SetInputData(index, data)
    distance.Update()
    deviation = distance.GetHausdorffDistance()
    print(
        name,
        "bidirectional vertex-to-surface deviation (mm)",
        round(deviation, 4),
        flush=True,
    )
    assert deviation < 0.12, (name, deviation)


def swept_camera(camera, shell):
    # Bound head and flex separately so the lens cannot mask a flex clash.
    # Each bounding prism includes the full 9 mm translation, plus the
    # approach from the split at the retracted end of the travel.
    extent = camera.BoundingBox()
    assert -80 < extent.xmin < extent.xmax < -30
    assert -43 < extent.ymin < extent.ymax < -3
    assert 0 < extent.zmin < extent.zmax < 32
    for low, high in [(0, 15.3), (15.3, 32)]:
        section = camera.intersect(
            box(-55, -23, (low + high) / 2, 50, 40, high - low).val()
        )
        b = section.BoundingBox()
        for label, x0, x1, y1 in [
            ("seat", b.xmin, b.xmax + 9, b.ymax),
            ("entry", b.xmin + 9, b.xmax + 9, 0),
        ]:
            envelope = box(
                (x0 + x1) / 2,
                (b.ymin + y1) / 2,
                (b.zmin + b.zmax) / 2,
                x1 - x0,
                y1 - b.ymin,
                b.zlen,
            )
            clear(shell, envelope.val(), f"camera sweep {low} {label}")


parts = read(folder / "Piglet.step").Solids()
assert len(parts) == 8
shells = [part for part in parts if part.BoundingBox().xlen > 100]
display, back = sorted(shells, key=lambda part: part.Center().y)
carrier, key = sorted(
    [part for part in parts if part.Center().x < -45], key=lambda part: part.Center().x
)
lower, upper = sorted(
    [part for part in parts if part.Center().x > 45], key=lambda part: part.Center().z
)
adapter, strap = sorted(
    [part for part in parts if 50 < part.BoundingBox().xlen < 100],
    key=lambda part: -part.BoundingBox().xlen,
)
# The detachable lead is removed. Lay the grille down in the box.
bounds = cq.Compound.makeCompound(parts).BoundingBox()
packed = np.array([bounds.zlen, bounds.xlen, bounds.ylen])
print("Box clearance (mm)", [120, 150, 100] - packed, flush=True)
assert np.all(packed <= [115, 146, 98])
assert all(s.isValid() for s in parts)
print(
    "Solids",
    [(round(s.Volume()), s.Center().toTuple()) for s in (back, display, carrier)],
    flush=True,
)
for name, part in [
    ("Back", back),
    ("Display", display),
    ("Cradle", carrier),
    ("Key", key),
]:
    m = tm.load(folder / "Print" / f"{name}.stl")
    print(name, m.extents, m.body_count, m.is_volume, flush=True)
    assert (
        m.is_volume
        and m.body_count == 1
        and abs(m.bounds[0, 2]) < 0.001
        and abs(m.volume / part.Volume() - 1) < 0.002
    )
    compare_surface(name, part, m)
# Match the shared prints by geometry. The two shells change volume order.
classic = sorted(read(root / "One/Piggy.step").Solids(), key=lambda p: -p.Volume())
classic[5:7] = sorted(classic[5:7], key=lambda part: part.Center().z)
for i, part in [(2, adapter), (4, strap), (5, lower), (6, upper)]:
    shift = (0, -15, 0) if i in (2, 4) else (-31, 0, 0)
    reference = classic[i].translate(shift)
    error = reference.Volume() + part.Volume() - 2 * reference.intersect(part).Volume()
    print("Shared part", i, "difference", error, flush=True)
    assert abs(error) < 0.01
for tray in (lower, upper):
    clear(display, tray, "display tray")
    clear(back, tray, "back tray")
for shell in (back, display):
    clear(shell, box(56.75, 0, 8.598, 14.1, 34, 17).val(), "closed trays")
    clear(shell, box(73, 0, 8.598, 20, 14, 8).edges("|X").fillet(2).val(), "plug")
    clear(shell, box(34.5, 0, 8.598, 9, 8, 8).val(), "socket neck")
    clear(shell, box(47.3, 0, 8.598, 16.6, 13, 9).val(), "socket stem")
for x in [-35, 35]:
    for z in [-35.5, 35.5]:
        clear(display, Y(x, -11, z, 11, 2).val(), "M4 tip")
        clear(back, Y(x, 0, z, 38, 2).val(), "M4 shank")
        assert back.isInside((x + 4.5, 39.95, z))
# Same 66 mm gauge and same 40 mm adapter as Daddy, 15 mm further in.
check_mount(back, adapter, strap, 36)
# Worst observed trial shift within the trays. Check the solid neck as
# well as the flexible jacket sampled in piglet_route.py.
neck = box(34.5, 0, 8.598, 9, 8, 8).val()
assert neck.distance(strap) > 1
assert neck.translate((-0.73, 0, -0.4)).distance(strap) > 0.35
# A 1.8 mm spacer still leaves 5.7 mm of engagement. Check the
# shifted strap and the full sweep of a 2.5 mm tall screw head.
shifted = strap.translate((0, -1.8, 0))
for obstacle in (display, back, lower, upper):
    clear(obstacle, shifted, "spaced strap")
assert neck.translate((-0.73, 0, -0.4)).distance(shifted) > 0.35
for x in (-28, 28):
    clear(display, Y(x, -3.8, 0, 4.3, 3.1).val(), "strap head")
clear(back, swept_frame().translate((0, -15, 0)), "66 mm speaker envelope")
for part in (adapter, strap):
    clear(back, part, "40 mm hardware")
for x in (-26.1, 26.1):
    for z in (-26.1, 26.1):
        assert back.isInside((x, 45.1, z)) and not back.isInside((x, 44.9, z))
        clear(back, Y(x, -1, z, 36.9, 3.1).val(), "speaker driver")
# The amplifier must clear both the back and the speaker. The tightest
# corner of its pocket still needs a closed outer wall at the centre seam.
for name, gauge in amplifier.gauges().items():
    for component in (back, display, adapter, strap, lower, upper):
        clear(component, gauge, "amplifier " + name)
for y in (0.1, 6, 12):
    assert back.isInside((62.3, y, -27.6))
for x in (-20.89, 21.31):
    for z in (-14.5, 14.5):
        clear(display, Y(x, -36, z, 5, 1).val(), "M2 shank")
        clear(display, Y(x, -31.5, z, 32, 2.3).val(), "M2 driver")
        clear(display, cq.Solid.makeCone(2, 1, 1, (x, -32, z), (0, -1, 0)), "M2 head")
# Bound a 14 mm overmould and 7 mm insertion stroke into the S3.
clear(display, box(36, -32.63, 0, 21, 13.4, 11.6).val(), "USB elbow")
clear(display, box(38, -23.63, 0, 14, 7, 7).val(), "elbow neck")
for part in (carrier, key):
    clear(display, part, "eye insert")
clear(key, carrier, "camera key")
clear(display, box(-53.15, -15, 22, 12.7, 30, 12.9).val(), "key insertion")
clear(display, box(-55.05, -14.75, 22, 8, 29.5, 12.9).val(), "carrier insertion")
clear(display, box(-59.55, -23, 22, 17, 13, 12.9).val(), "carrier travel")
if args.board:
    model = (
        cq.Shape.importBrep(str(args.board))
        if args.board.suffix == ".brep"
        else read(args.board)
    )
    items = model.Solids()
    assert len(items) == 326 and abs(items[-1].BoundingBox().xlen - 12.5) < 0.01
    # Supplier C assembly, remove the board-mounted camera for the eye option.
    for i in [1, 0, 2, 324, 310, 311, 314, 315, 316, 317, 134, 319, 325]:
        body = (
            items[i]
            .rotate((0, 0, 0), (1, 0, 0), 90)
            .rotate((0, 0, 0), (0, 1, 0), -90)
            .translate((-1.49, -40.4, 0))
        )
        clear(display, body, f"S3 part {i}")
if args.camera:
    # CAMER coordinates in the 2-C mechanical archive. Transform the lens axis to -X.
    from piglet_board import eye_camera

    cam = eye_camera(args.camera)
    for shape, label in [(carrier, "cradle"), (display, "shell"), (key, "key")]:
        clear(cam, shape, "OV5640 " + label)
    swept_camera(cam, display)
if failures:
    raise ValueError(failures)
