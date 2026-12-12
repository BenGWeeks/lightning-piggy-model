"""Split a flush yellow flash out of both original STEP shells for MMU printing."""

from pathlib import Path

import cadquery as cq
import trimesh as tm

ROOT = Path(__file__).resolve().parents[1]
ONE = ROOT / "One"
OUT = ONE / "Bolt"
MESH = ROOT / ".vendor" / "Bolt"
# X in the sketch points right as viewed from the snout. Outline based on
# https://lightningpiggy.com/images/mascot-head.png with blunt printable tips.
PLANE = cq.Plane(origin=(-80, 0, 48), xDir=(0, -1, 0), normal=(-0.64, 0, 0.768))
FLASH = [
    (0.6, 18.3),
    (14.4, 17.1),
    (7.1, 6.2),
    (14.6, 6.2),
    (14.9, 5.0),
    (-8.1, -17.9),
    (-9.3, -17.6),
    (-4.9, -2.2),
    (-14.3, -2.2),
    (-14.9, -1.1),
]
DEPTH = 1.4


def build():
    MESH.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(exist_ok=True)
    prism = cq.Workplane(PLANE).polyline(FLASH).close().extrude(9, both=True).val()
    parts = sorted(
        cq.importers.importStep(str(ONE / "Piggy.step")).val().Solids(),
        key=lambda b: -b.Volume(),
    )
    inlays = []
    for name, body in [("Display", parts[1]), ("Back", parts[0])]:
        outer = body.intersect(prism)
        # Translating a copy of the skin preserves the curvature and avoids
        # thinning the bolt to a blade at its tips.
        core = body.translate(PLANE.zDir.multiply(-DEPTH).toTuple())
        bolt = outer.cut(core).clean()
        pink = body.cut(bolt).clean()
        assert abs(body.Volume() - pink.Volume() - bolt.Volume()) < 1
        assert abs(pink.intersect(bolt).Volume()) < 0.001
        for color, shape in [("Pink", pink), ("Yellow", bolt)]:
            assert shape.isValid() and len(shape.Solids()) == 1
            path = MESH / (name + color + ".stl")
            shape.exportStl(
                str(path), tolerance=0.018, angularTolerance=0.095, relative=False
            )
            mesh = tm.load(path)
            mesh.update_faces(mesh.nondegenerate_faces())
            mesh.update_faces(mesh.unique_faces())
            assert mesh.is_volume and mesh.body_count == 1
            mesh.export(path)
        output = OUT / (name + ".step")
        cq.Compound.makeCompound([pink, bolt]).exportStep(str(output))
        imported = cq.importers.importStep(str(output)).val()
        assert imported.isValid() and len(imported.Solids()) == 2
        print(name, round(bolt.Volume(), 2), "mm³ yellow", flush=True)
        inlays.append(bolt)
    # Cross-sections must meet at the existing join.
    assert inlays[0].distance(inlays[1]) < 0.001
    assert len(inlays[0].fuse(inlays[1]).Solids()) == 1


if __name__ == "__main__":
    build()
