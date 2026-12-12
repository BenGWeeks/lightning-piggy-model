"""Robotechy Lightning Piggy | P4. Millimetres. X points to tail, -Y towards user, Z up."""

import json
import sys
from pathlib import Path

import cadquery as q
import numpy as np
import trimesh as tm

W = q.Workplane
root = Path(__file__).resolve().parents[1]
# length radius, half height, half depth, eye radius, foot radius, nose radius, screen offset
sizes = {
    "A-Pocket": (99, 68, 64, 20.5, 26, 26, 3),
    "B-Classic": (104, 73, 69, 22, 28, 28, 3),
    "C-Plump": (109, 77, 73, 23, 29.5, 29, 3),
}


def box(x, y, z, l, d, h):
    return W().box(l, d, h).translate((x, y, z))


def X(x, y, z, l, r):
    return W("YZ", origin=(x, y, z)).circle(r).extrude(l)


def Y(x, y, z, l, r):
    return W("XZ", origin=(x, y, z)).circle(r).extrude(-l)


def slab(x, y, z, l, d, h, r):
    return box(x, y, z, l, d, h).edges("|Y").fillet(r)


# From Waveshare drawing and the four SMTSO-M2_5-4ET parts in the 20260411 STEP.
# The hole pattern is offset 2.25 mm towards the USB edge of the glass.
STANDOFF_DEPTH = 11.15
WEB = 3.0
CLEARANCE = 3.1
ACCESS = 7.0


def mounts(C):
    return [(C + dx, z) for dx in (-43.75, 48.25) for z in (-25, 25)]


def retain_display(face, C, glass):
    """Four integral ribs, printed from the split face. Access before closing."""
    y = glass + STANDOFF_DEPTH
    ribs = []
    for x, z in mounts(C):
        # D-section ribs tie into the closest long wall of the opening.
        # Leave 3 mm of material under the head at the standoff end.
        rib = Y(x, y, z, -y, 5.25).union(box(x, y / 2, z + np.sign(z) * 4, 10.5, -y, 8))
        rib = rib.cut(Y(x, y - 1, z, WEB + 2, CLEARANCE / 2))
        rib = rib.cut(Y(x, y + WEB, z, -y + 1, ACCESS / 2))
        ribs.append(rib.val())
    return face.union(q.Compound.makeCompound(ribs))


def make(key):
    L, H, D, E, F, N, C = sizes[key]
    path = root / "P4" / key
    path.mkdir(exist_ok=True, parents=True)
    print("build", key, flush=True)
    # Nested oval sections broaden gently near the glass. No exterior frame.
    sections = []
    power = {"A": 2.28, "B": 2.16, "C": 2.08}[key[0]]
    for t, a, b, n in [
        (0, 1, 1, power),
        (0.22, 0.99, 0.982, power),
        (0.47, 0.954, 0.921, power + 0.08),
        (0.67, 0.9, 0.837, power + 0.28),
        (0.81, 0.843, 0.756, 2.93),
        (0.91, 0.773, 0.668, 3.46),
        (0.97, 0.698, 0.572, 3.85),
        (1, 0.555, 0.415, 3.93),
    ]:
        pts = []
        for u in np.arange(48) * np.pi / 24:
            sn, cs = np.sin(u), np.cos(u)
            r = (abs(cs) ** n + abs(sn) ** n) ** (-1 / n)
            pts.append(q.Vector(L * a * r * cs, -t * D, H * b * r * sn))
        sections.append(q.Wire.assembleEdges([q.Edge.makeSpline(pts, periodic=True)]))
    body = W(obj=q.Solid.makeLoft(sections))
    # Features crossing the parting plane are clipped after blending.
    front = -L - 9
    snout = X(front, 0, 0, 32, N).edges("<X").fillet(3)
    half = box(0, -60, 0, 300, 120, 240)
    body = body.union(snout.intersect(half))
    # Original v19 sole traced at Z=-50. Its toe arcs have radius 20,
    # with a concave 5 mm arc between them. A joining waist crosses the split.
    k = F / 20

    def pt(x, y):
        return (k * x, k * y)

    foot = (
        W("XY", origin=(0, 0, -H - 3))
        .moveTo(*pt(-38.301, 0))
        .threePointArc(pt(-39.33, -7.765), pt(-42.32, -15))
        .threePointArc(pt(-25, -45), pt(-5, -25))
        .threePointArc(pt(0, -20), pt(5, -25))
        .threePointArc(pt(25, -45), pt(42.32, -15))
        .threePointArc(pt(39.86, -7.7), pt(38.87, 0))
        .close()
        .extrude(0.55 * H + 3)
    )
    foot = foot.edges("<Z").filter(lambda e: e.geomType() != "LINE").fillet(1.25)
    body = body.union(foot)
    # Sloping folded ear. Rounded leading edge and tip.
    ear = (
        W("YZ", origin=(-L * 0.52, 0, 0))
        .polyline(
            [(-D * 0.19, H * 0.55), (-D * 0.73, H * 1.115), (-D * 0.73, H * 0.46)]
        )
        .close()
        .extrude(10, taper=9)
    )
    ear = (
        ear.edges("|X").fillet(2) if ear.edges("|X").size() else ear.edges().fillet(1.5)
    )
    body = body.union(ear)
    ex, ey, ez = -0.747 * L, -0.455 * D, 0.389 * H
    body = body.union(W(origin=(ex, ey, ez)).sphere(E))
    body = body.cut(X(ex - E - 3, ey, ez, 10, 5.0).edges(">X").fillet(1.3))
    # Same Sky CMS-28588N-L152. Centreline split captures the 28 mm basket.
    # The sound chamber feeds both nostrils. An annular land stops the rim.
    body = body.cut(X(front + 2.5, 0, 0, 7, 14.5))
    body = body.cut(X(front + 9, 0, 0, 3, 12.8))
    body = body.cut(X(front + 11.4, 0, 0, 6.7, 14.5))
    body = body.cut(X(front - 1, -9, 0, 5, 5.4))
    # Leads leave the basket towards the feet. Leave the full vendor wire
    # stubs clear and give the flexible pair space to return to the seam.
    body = body.cut(box(front + 21.2, 0, -18.6, 11.6, 5.6, 13.2))
    body = body.cut(box(front + 23.5, 0, -8, 7, 7, 18))
    start = front + 18
    body = body.cut(box((start - 30) / 2, 0, 0, -30 - start, 7, 6))
    # Blind coin recess. Keep metal and debris out of the electronics.
    body = body.cut(
        W("YZ", origin=(-12, 0, 0))
        .polyline([(0, H - 4.8), (-10, H + 5.2), (10, H + 5.2)])
        .close()
        .extrude(34)
    )
    back = body.mirror("XZ")
    # The flared window is cut directly into the flank. Front load the glass.
    inset = {"A": 6, "B": 7.5, "C": 9}[key[0]]
    face = body
    seat = -D + 3.05 + inset
    face = face.cut(slab(C + 1.25, -D / 2, 0, 109.5, D + 4, 63.4, 1.2))
    face = face.cut(slab(C, seat - 10, 0, 115.4, 20, 67.8, 2.6))
    if inset:
        # Flare the face so the edges of the touchscreen are reachable.
        flare = [
            slab(C, seat - 2 - t - 0.5, 0, 115.4 + 2 * t, 1, 67.8 + 2 * t, 2.6 + t)
            .faces(">Y")
            .val()
            .outerWire()
            for t in (0, 15)
        ]
        face = face.cut(q.Solid.makeLoft(flare, ruled=True))
    # Right-angle USB-C plug points to centre seam. Include a 7 mm insertion
    # stroke along X after the board is seated. The open seam gives tool access.
    portY = seat - 1.05 + 8.32
    z = 8.598
    profile = [
        (-5.6, -4.5),
        (-2.5, -7.6),
        (80, -7.6),
        (80, 7.6),
        (-2.5, 7.6),
        (-5.6, 4.5),
    ]
    face = face.cut(
        W("YZ", origin=(C + 53, portY, z)).polyline(profile).close().extrude(24)
    )
    # Curved cable relief at the end of the bay. R20 centreline bends to X.
    relief = (
        W("XY", origin=(0, 0, z - 3.25))
        .moveTo(C + 70, -23)
        .lineTo(C + 73, -23)
        .threePointArc((C + 77, -9), (C + 89, -3))
        .lineTo(C + 89, 1)
        .lineTo(C + 70, 1)
        .close()
        .extrude(6.5)
    )
    face = face.cut(relief)
    exit_tool = X(C + 73, 0, z, 60, 2.65)
    face = face.cut(exit_tool)
    back = back.cut(X(C + 54, 0, z, 79, 2.65))
    for x in [-35, 35]:
        face = face.cut(Y(x, -14, -45, 15, 1.30))
        back = back.cut(Y(x, -1, -45, 9, 1.8)).cut(Y(x, 6, -45, 90, 4))
    face = retain_display(face, C, seat - 1.05)
    # assembly and print outputs
    assembly = q.Assembly(name="Piggy-" + key)
    for name, part, rot in [("Display", face, -90), ("Back", back, 90)]:
        s = part.val()
        print(name, s.isValid(), len(s.Solids()), round(s.Volume()), flush=True)
        assert s.isValid() and len(s.Solids()) == 1
        assembly.add(s, name=name, color=q.Color(0.94, 0.37, 0.54))
        s.exportStep(str(path / (name + ".step")))
        stl = path / (name + ".stl")
        s.rotate((0, 0, 0), (1, 0, 0), rot).exportStl(
            str(stl), tolerance=0.035, angularTolerance=0.08, relative=False
        )
        mesh = tm.load(stl)
        print(mesh.bounds, mesh.is_volume, len(mesh.faces), flush=True)
        if not mesh.is_volume:
            mesh.update_faces(mesh.nondegenerate_faces(height=1e-10))
            mesh.export(str(stl))
            print("filtered", mesh.is_volume, flush=True)
        assert mesh.is_volume
    assembly.export(str(path / "Piggy.step"))
    meta = {
        "inset": inset,
        "L": L,
        "H": H,
        "D": D,
        "E": E,
        "N": N,
        "F": F,
        "C": C,
        "portY": portY,
        "front": front,
        "eye": [ex, ey, ez],
    }
    (path / "design.json").write_text(json.dumps(meta, indent=2))


if __name__ == "__main__":
    for key in sizes:
        if len(sys.argv) < 2 or key[0] in sys.argv[1:]:
            make(key)
