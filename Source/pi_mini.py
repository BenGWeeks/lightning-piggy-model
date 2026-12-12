"""Experimental Pi Mini assembly gauge, internal relief and insertion checks.

All distances in mm. The camera is a trial envelope, not supplier CAD.
Coordinates are shared with One/Piggy.step. Run from the repository root.
"""

from math import cos, radians, sin
from pathlib import Path

import cadquery as cq
import numpy as np
import trimesh as tm

ONE = Path(__file__).resolve().parents[1] / "One"
OUT = ONE / "PiMini"
Y, Z = -31.395, 28.397
# Datum at the assumed camera flex mid-plane where it leaves the head.
X = -88.1
ANGLE = 35
A = radians(ANGLE)
RADIUS = 5
START = 6.6  # arc starts just below the 6.45 mm cradle rail
ARC_END = START + A * RADIUS
TIP = 35 - 4.25  # nominal distance along flex from lens axis
MOUTH = 4.65 - 2.89  # KiCad footprint origin relative to board top
EDGE = TIP - 3 - MOUTH  # assume 3 mm insertion, confirm on sample


def path(angle):
    return np.array([X + RADIUS * (1 - cos(angle)), Y, Z - START - RADIUS * sin(angle)])


U = np.array([sin(A), 0, -cos(A)])
N = np.array([cos(A), 0, sin(A)])
P = path(A) + U * (EDGE - ARC_END)


def block(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, (x0, y0, z0))


def slab(lo, hi, width, t0, t1, dy=0):
    # U along PCB, N from laminate towards the latches.
    a = block(lo, hi, dy - width / 2, dy + width / 2, t0, t1)
    return a.rotate((0, 0, 0), (0, 1, 0), 90 - ANGLE).translate(tuple(P))


def cutout():
    # Keep a sloping land for an insulating pad at the outer edge.
    pocket = block(-82, -49, -44, 1, -17.5, 19.5).intersect(slab(-50, 60, 90, -2.1, 50))
    # Clearance for the camera's 16 mm termination and populated region.
    throat = block(-89, -49, -40, 1, -10, 20.4)
    return pocket.fuse(throat).clean()


def bend():
    # Use the full tail width throughout the bend to bound the flare.
    def pt(a, offset):
        p = path(a) + offset * np.array([cos(a), 0, sin(a)])
        return (p[0], p[2])

    return (
        cq.Workplane("XZ", origin=(0, Y + 8, 0))
        .moveTo(*pt(0, -0.125))
        .threePointArc(pt(A / 2, -0.125), pt(A, -0.125))
        .lineTo(*pt(A, 0.125))
        .threePointArc(pt(A / 2, 0.125), pt(0, 0.125))
        .close()
        .extrude(16)
        .val()
    )


def components():
    # Conservative closed connector boxes. The flex is clipped at each mouth.
    return {
        "PCB": slab(0, 17.5, 23.2, -1.4, -0.6),
        "Molex": slab(MOUTH, 6.06, 21.6, -0.6, 1.4),
        "Hirose": slab(10.15, 17.05, 12.6, -0.6, 1.6),
        "Barrel": cq.Solid.makeCylinder(3.8, 4.0, (-93.82, Y, Z), (1, 0, 0)),
        "Head": block(-89.82, -87.75, Y - 4.25, Y + 4.25, Z - 4.25, Z + 4.25),
        "Neck": block(X - 0.125, X + 0.125, Y - 4.5, Y + 4.5, Z - START, Z - 4.25),
        "Curve": bend(),
        "Flex": slab(ARC_END - EDGE, MOUTH, 16, -0.125, 0.125),
        "Components": slab(11.2 - EDGE, 21 - EDGE, 16, 0.125, 1.75),
        "Shield": slab(11.2 - EDGE, 21 - EDGE, 16, -0.4, -0.125),
        "Exit": slab(17.05, 22.05, 8.2, -0.175, 0.175),
        "Mount": slab(1, 8.5, 2.4, -2.1, -1.4, -10.1),
    }


def clear(solid, tool, label):
    v = abs(solid.intersect(tool).Volume())
    assert v < 0.001, (label, round(v, 5))


def sweep(o, dx=0, dy=0):
    # Convex hull of the XZ projection and its translated copy. Exact for
    # boxes extruded along Y, conservative for the lens and curved section.
    from scipy.spatial import ConvexHull

    verts, _ = o.tessellate(0.005, 0.04)
    pts = np.array([(v.x, v.z) for v in verts])
    pts = np.vstack((pts, pts + [dx, 0]))
    bb = o.BoundingBox()
    outline = pts[ConvexHull(pts).vertices].tolist()
    return (
        cq.Workplane("XZ", origin=(0, bb.ymax + dy, 0))
        .polyline(outline)
        .close()
        .extrude(bb.ylen + dy)
        .val()
    )


def stl(o, name):
    # Display side, flat seam on the bed.
    o.rotate((0, 0, 0), (1, 0, 0), -90).exportStl(
        str(OUT / name), tolerance=0.025, angularTolerance=0.1, relative=False
    )
    mesh = tm.load(OUT / name)
    # STEP tessellation can collapse two vertices at a pole in binary STL.
    mesh.update_faces(mesh.nondegenerate_faces())
    mesh.update_faces(mesh.unique_faces())
    mesh.export(OUT / name)
    mesh = tm.load(OUT / name)
    assert mesh.is_volume and mesh.body_count == 1 and abs(mesh.bounds[0, 2]) < 0.001


def main():
    parts = cq.importers.importStep(str(ONE / "Piggy.step")).val().Solids()
    back, stock, _, key, _, _ = sorted(parts, key=lambda s: -s.Volume())
    cradle = cq.importers.importStep(str(ONE / "CradleWide.step")).val()
    tool = cutout()
    face = stock.cut(tool).clean()
    assert face.isValid() and len(face.Solids()) == 1
    # Recheck the channel, key travel and insertion common to OV ADJ.
    clear(face, sweep(cradle.translate((9, 0, 0)), dy=40), "carrier feed")
    clear(face, sweep(cradle, dx=9), "carrier slide")
    clear(face, sweep(key, dy=40), "key feed")
    items = components()
    print("Relief mm³", round(stock.Volume() - face.Volume(), 2), flush=True)
    for n, o in items.items():
        assert o.isValid()
        feed = sweep(o.translate((9, 0, 0)), dy=-o.BoundingBox().ymin + 1)
        slide = sweep(o, dx=9)
        clear(face, feed, n + " feed")
        clear(face, slide, n + " slide")
        for other in [cradle, key, back]:
            clear(other, o, n + " final")
        print(n, "clear", flush=True)
    for n, o in items.items():
        for m, q in items.items():
            if m < n:
                clear(o, q, n + " vs " + m)
    # Establish pad contact and test that the unmodified design rejects it.
    seat = items["Mount"]
    assert abs(seat.intersect(stock).Volume() - seat.Volume()) < 0.001
    assert face.intersect(seat.translate(tuple(-0.1 * N))).Volume() > 1.7
    print(
        "Stock interference mm³",
        round(stock.intersect(items["PCB"]).Volume(), 2),
        flush=True,
    )
    assert stock.intersect(items["PCB"]).Volume() > 1
    sample = face.intersect(block(-110, -49, -58, 0.5, -21, 40))
    assert sample.isValid() and len(sample.Solids()) == 1
    for n, o in [("Relief", tool), ("DisplayMini", face), ("EyeMini", sample)]:
        o.exportStep(str(OUT / (n + ".step")))
    for n, o in [("EyeMini", sample), ("DisplayMini", face)]:
        stl(o, n + ".stl")
    adapter = cq.Compound.makeCompound([items[k] for k in ["PCB", "Molex", "Hirose"]])
    adapter.exportStep(str(OUT / "Adapter.step"))
    # A solid connector dummy for checking the shelf before ordering a PCB.
    dummy = items["PCB"].fuse(items["Molex"], items["Hirose"]).clean()
    dummy = (
        dummy.translate(tuple(-P))
        .rotate((0, 0, 0), (0, 1, 0), ANGLE - 90)
        .translate((0, 0, 1.4))
    )
    dummy.exportStl(str(OUT / "Dummy.stl"))
    check = tm.load(OUT / "Dummy.stl")
    assert (
        check.is_volume
        and check.body_count == 1
        and np.allclose(check.extents, [17.5, 23.2, 3.0])
    )
    gauge = cq.Compound.makeCompound(list(items.values()))
    gauge.exportStep(str(OUT / "Gauge.step"))
    assert len(cq.importers.importStep(str(OUT / "Gauge.step")).val().Solids()) == len(
        items
    )
    print("Verified pad seat, gauge and shell", flush=True)


if __name__ == "__main__":
    main()
