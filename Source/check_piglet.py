"""Piglet STEP clearances. Optional arguments use the Waveshare S3 2-C assembly and its detached camera."""

import argparse
from pathlib import Path

import cadquery as cq
import trimesh as tm
from check_speakers import swept_frame
from led_parts import read, root
from pig import Y, box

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


parts = read(folder / "Piglet.step").Solids()
assert len(parts) == 8
display, back, adapter, key, strap, lower, upper, carrier = sorted(
    parts, key=lambda p: -p.Volume()
)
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
# Match the shared prints by geometry. The two shells change volume order.
classic = sorted(read(root / "One/Piggy.step").Solids(), key=lambda p: -p.Volume())
for i, part in [(2, adapter), (4, strap), (5, lower), (6, upper)]:
    shift = (0, -7, 0) if i in (2, 4) else (-19, 0, 0)
    reference = classic[i].translate(shift)
    error = reference.Volume() + part.Volume() - 2 * reference.intersect(part).Volume()
    print("Shared part", i, "difference", error, flush=True)
    assert abs(error) < 0.01
for tray in (lower, upper):
    clear(display, tray, "display tray")
    clear(back, tray, "back tray")
for shell in (back, display):
    clear(shell, box(68.75, 0, 8.598, 14.1, 34, 17).val(), "closed trays")
    clear(shell, box(85, 0, 8.598, 20, 14, 8).edges("|X").fillet(2).val(), "plug")
    clear(shell, box(46.5, 0, 8.598, 9, 8, 8).val(), "socket neck")
    clear(shell, box(59.3, 0, 8.598, 16.6, 13, 9).val(), "socket stem")
for x in [-35, 35]:
    for z in [-37, 37]:
        clear(display, Y(x, -11, z, 11, 2).val(), "M4 tip")
        clear(back, Y(x, 0, z, 38, 2).val(), "M4 shank")
        assert back.isInside((x + 4.5, 39.95, z))
# Same 66 mm gauge and same 40 mm adapter as the Classic, 7 mm further in.
clear(back, swept_frame().translate((0, -7, 0)), "66 mm speaker envelope")
for part in (adapter, strap):
    clear(back, part, "40 mm hardware")
for x in (-26.1, 26.1):
    for z in (-26.1, 26.1):
        assert back.isInside((x, 53.1, z)) and not back.isInside((x, 52.9, z))
        clear(back, Y(x, -1, z, 44.9, 3.1).val(), "speaker driver")
for x in (-20.89, 21.31):
    for z in (-14.5, 14.5):
        clear(display, Y(x, -44, z, 5, 1).val(), "M2 shank")
        clear(display, Y(x, -39.5, z, 40, 2.3).val(), "M2 driver")
        clear(display, cq.Solid.makeCone(2, 1, 1, (x, -40, z), (0, -1, 0)), "M2 head")
# Bound a 14 mm overmould and 7 mm insertion stroke into the S3.
clear(display, box(36, -40.63, 0, 21, 13.4, 11.6).val(), "USB elbow")
clear(display, box(38, -31.63, 0, 14, 7, 7).val(), "elbow neck")
for part in (carrier, key):
    clear(display, part, "eye insert")
clear(key, carrier, "camera key")
clear(display, box(-63.65, -16.7, 24.6, 12.7, 33.4, 12.9).val(), "key insertion")
clear(display, box(-65.55, -16.45, 24.6, 8, 32.9, 12.9).val(), "carrier insertion")
clear(display, box(-70.05, -26.4, 24.6, 17, 13, 12.9).val(), "carrier travel")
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
            .translate((-1.49, -48.4, 0))
        )
        clear(display, body, f"S3 part {i}")
if args.camera:
    # CAMER coordinates in the 2-C mechanical archive. Transform the lens axis to -X.
    cam = (
        read(args.camera)
        .rotate((0, 0, 0), (0, 1, 0), -90)
        .rotate((0, 0, 0), (1, 0, 0), 90)
        .translate((-64.82, -10.26719638, -60.35))
    )
    for shape, label in [(carrier, "cradle"), (display, "shell"), (key, "key")]:
        clear(cam, shape, "OV5640 " + label)
    for x in (9, 6, 3, 0):
        clear(display, cam.translate((x, 0, 0)), "camera travel")
if failures:
    raise ValueError(failures)
