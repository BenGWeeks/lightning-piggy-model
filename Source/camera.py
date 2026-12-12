"""Classic experimental eye. Hardware envelopes are assumptions, see Camera/README.md."""

import json

import cadquery as cq
import numpy as np
import trimesh as tm
from pig import X, box, root

base = root / "P4/B-Classic"
dest = root / "Camera"
dest.mkdir(exist_ok=True)
m = json.loads((base / "design.json").read_text())
_, y, z = m["eye"]
face = cq.importers.importStep(str(base / "Display.step"))


def block(a, b, c, d, e, f):
    return box((a + b) / 2, (c + d) / 2, (e + f) / 2, b - a, d - c, f - e)


# Enter from the open seam, then slide the loaded cradle forward to the eye.
top = block(-86.3, -73, y - 7.1, 1, z - 6.8, z + 6.8)
seat = block(-94.8, -80, y - 6.85, y + 6.85, z - 6.8, z + 6.8)
# Narrower throat below the key, followed by a bay for the coupler and loop.
throat = block(-92.8, -76, y - 8.1, 1, 12, z - 6.6)
bay = block(-92.8, -49, y - 8.1, 1, -18, 14)
lead = block(-73, -49, -46, 1, -18, 14)
for cut in (top, seat, throat, bay, lead):
    face = face.cut(cut)
# 8.6 mm U-pocket, open below the camera for its integral tail.
cradle = block(-94.55, -86.55, y - 6.5, y + 6.5, z - 6.45, z + 6.45)
cradle = cradle.cut(block(-92.95, -85, y - 4.3, y + 4.3, z - 7, z + 4.3))
cradle = cradle.cut(X(-96, y, z, 6, 3.4))
# The unmodified back stops this key sliding out when the halves close.
key = block(-86.0, -73.3, y - 6.7, -0.3, z - 6.45, z + 6.45)
# Recess for a compliant pad behind the rigid sensor back.
key = key.cut(block(-87, -84.9, y - 4.6, y + 4.6, z - 4.6, z + 4.6))
# Stub and coupler trial volumes. Their dimensions must be verified on the bench.
sensor = block(-92.95, -87.75, y - 4, y + 4, z - 4, z + 4)
stub = block(-90.3, -87.75, y - 4, y + 4, 11, z - 3.9)
join = block(-90.4, -86.0, y - 7.5, y + 7.5, -2, 11)


def clear(a, b, name):
    v = a.val().intersect(b.val()).Volume()
    print(name, "intersection mm3", round(v, 5), flush=True)
    assert v < 0.001


for part, label in [
    (cradle, "cradle"),
    (key, "key"),
    (sensor, "sensor"),
    (stub, "flex"),
    (join, "coupler"),
]:
    clear(face, part, label)
clear(key, cradle, "key and cradle")
clear(cradle, sensor, "sensor seat")
clear(cradle, stub, "flex relief")
# Rectangular volumes swept by each part. First along -Y then towards -X.
for item, label in [(cradle, "cradle"), (stub, "flex"), (join, "coupler")]:
    b = item.val().BoundingBox()
    for i, (a, c, d) in enumerate(
        [(b.xmin + 9, b.xmax + 9, 1), (b.xmin, b.xmax + 9, b.ymax)]
    ):
        clear(face, block(a, c, b.ymin, d, b.zmin, b.zmax), f"{label} travel {i + 1}")

# A cubic Bezier from the J1 housing edge to a hypothetical coupler.
# Last 90 degrees are a quarter circle. Sample clearance for a 4 mm radius
# after leaving the board. This checks space, not elastic twist or impedance.
start = np.array([-23.51, -51.35, 0])
curve = np.array([start, [-41, -51.35, 0], [-50, y, -12], [-70, y, -12]])
t = np.linspace(0, 1, 101)[:, None]
path = (
    (1 - t) ** 3 * curve[0]
    + 3 * t * (1 - t) ** 2 * curve[1]
    + 3 * t * t * (1 - t) * curve[2]
    + t**3 * curve[3]
)
arc = np.array(
    [
        [-78.2 - 10 * np.sin(a), y, -2 - 10 * np.cos(a)]
        for a in np.linspace(0, np.pi / 2, 51)
    ]
)
path = np.vstack([path, np.linspace(path[-1], arc[0], 20)[1:-1], arc])
length = np.linalg.norm(np.diff(path, axis=0), axis=1).sum()
print(
    "J1 to outside of pupil mm",
    round(np.linalg.norm(start - [m["eye"][0] - m["E"], y, z]), 2),
)
print(
    "Extension centreline mm",
    round(length, 2),
    "plus 6 mm insertion and 10 mm slack",
    round(length + 16, 2),
)
# Trial service loop for a 100 mm extension seated 3 mm at each end.
loop = path.copy()
phase = np.clip((-loop[:, 0] - 30) / 48, 0, 1)
loop[:, 1] += 18 * np.sin(np.pi * phase) ** 2
routed = np.linalg.norm(np.diff(loop, axis=0), axis=1).sum()
print("Loop mm", round(routed, 2), "with insertion", round(routed + 6, 2))
assert abs(routed + 6 - 100) < 0.1
np.savetxt(
    dest / "Loop.csv",
    loop,
    delimiter=",",
    fmt="%.3f",
    header="x_mm,y_mm,z_mm",
    comments="",
)
np.savetxt(
    dest / "Route.csv",
    path,
    delimiter=",",
    fmt="%.3f",
    header="x_mm,y_mm,z_mm",
    comments="",
)
ass = cq.Assembly(name="Eye-study")
for name, part, rot in [("Display", face, -90), ("Cradle", cradle, 0), ("Key", key, 0)]:
    s = part.val()
    assert s.isValid() and len(s.Solids()) == 1
    ass.add(
        s,
        name=name,
        color=cq.Color(
            *{
                "Display": (0.99, 0.3, 0.5),
                "Cradle": (0.2, 0.2, 0.3),
                "Key": (0.3, 0.6, 1),
            }[name]
        ),
    )
    if rot:
        s = s.rotate((0, 0, 0), (1, 0, 0), rot)
    else:
        s = s.rotate((0, 0, 0), (0, 1, 0), (-90 if name == "Cradle" else 90))
    fn = dest / (name + ".stl")
    s.exportStl(str(fn), tolerance=0.035, angularTolerance=0.08, relative=False)
    mesh = tm.load(fn)
    if not mesh.is_volume:
        mesh.update_faces(mesh.nondegenerate_faces(height=1e-10))
        mesh.export(str(fn))
        mesh = tm.load(fn)
    print(name, mesh.is_volume, mesh.extents.round(2))
    assert mesh.is_volume
    if name == "Display":
        test = mesh.copy()
        test.apply_transform(tm.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
        points = np.vstack([path, loop])
        assert not test.contains(points).any()
        _, dist, _ = tm.proximity.closest_point(test, points)
        print("Minimum sampled centreline distance to shell mm", round(min(dist), 2))
        assert min(dist) > 4.2
        region = tm.creation.box(extents=(56, 46, 62))
        region.apply_translation((-77, 10, 22))
        cut = tm.boolean.intersection([mesh, region], engine="manifold")
        assert cut.is_volume
        cut.export(str(dest / "Eye-test.stl"))
ass.export(str(dest / "Eye.step"))

check = cq.importers.importStep(str(dest / "Eye.step")).val()
assert check.isValid() and len(check.Solids()) == 3
print("STEP round trip, solids", len(check.Solids()))
