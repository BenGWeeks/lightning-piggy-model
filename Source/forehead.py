"""Cut matching flush forehead and speaker bolts from the MMU shell STEP."""

import argparse
from pathlib import Path

import cadquery as cq
import trimesh as tm
from flash import FLASH
from OCP.IFSelect import IFSelect_RetDone

ROOT = Path(__file__).resolve().parents[1]
# Local X points to the viewer's right on both faces, local Y points up.
PLANE = cq.Plane(origin=(-80, 0, 48), xDir=(0, -1, 0), normal=(-0.64, 0, 0.768))
DEPTH = 1.4


def build(source, piglet=False):
    sub = Path("Bolt")
    mesh_dir = ROOT / ".vendor" / ("Piglet/Bolt" if piglet else sub)
    out = ROOT / ("Piglet" if piglet else "One") / sub
    mesh_dir.mkdir(parents=True, exist_ok=True)
    out.mkdir(exist_ok=True, parents=True)
    plane = PLANE
    outline = FLASH
    depth = 64
    if piglet:
        plane = cq.Plane(origin=(-63, 0, 44), xDir=(0, -1, 0), normal=(-0.64, 0, 0.768))
        outline = [(x * 0.76, y * 0.76) for x, y in FLASH]
        depth = 57
    prism = cq.Workplane(plane).polyline(outline).close().extrude(9, both=True).val()
    rear = cq.Plane(origin=(0, depth - DEPTH, 0), xDir=(-1, 0, 0), normal=(0, 1, 0))
    badge = cq.Workplane(rear).polyline(FLASH).close().extrude(DEPTH + 1).val()
    parts = sorted(
        cq.importers.importStep(str(source)).val().Solids(),
        key=lambda b: -b.Volume(),
    )
    assert len(parts) == 8
    parts[:2] = sorted(parts[:2], key=lambda s: -s.Center().y)
    inlays = []
    for name, body in [("Display", parts[1]), ("Back", parts[0])]:
        outer = body.intersect(prism)
        # Translating a copy of the skin preserves the curvature and avoids
        # thinning the forehead bolt to a blade at its tips.
        core = body.translate(plane.zDir.multiply(-DEPTH).toTuple())
        bolt = outer.cut(core).clean()
        inlays.append(bolt)
        yellow = [bolt]
        if name == "Back":
            # Leave the continuous pink web behind the flash. The planar
            # colour change starts at a layer boundary on a seam-down print.
            grille = body.intersect(badge).clean()
            assert len(grille.Solids()) == 1
            assert abs(grille.Volume() - badge.Volume() * DEPTH / (DEPTH + 1)) < 18
            yellow.append(grille)
        pink = body.cut(*yellow).clean()
        colour = cq.Compound.makeCompound(yellow)
        assert abs(body.Volume() - pink.Volume() - colour.Volume()) < 1
        assert abs(pink.intersect(colour).Volume()) < 0.001
        for color, shape, count in [("Pink", pink, 1), ("Yellow", colour, len(yellow))]:
            assert shape.isValid() and len(shape.Solids()) == count
            path = mesh_dir / (name + color + ".stl")
            if not shape.exportStl(
                str(path), tolerance=0.018, angularTolerance=0.095, relative=False
            ):
                raise RuntimeError(f"STL export failed for {path}")
            mesh = tm.load(path)
            mesh.update_faces(mesh.nondegenerate_faces())
            mesh.update_faces(mesh.unique_faces())
            assert mesh.is_volume and mesh.body_count == count
            mesh.export(path)
        output = out / (name + ".step")
        result = cq.Compound.makeCompound([pink, *yellow]).exportStep(str(output))
        if result != IFSelect_RetDone:
            raise RuntimeError(f"STEP export failed for {output}: {result}")
        imported = cq.importers.importStep(str(output)).val()
        assert imported.isValid() and len(imported.Solids()) == 1 + len(yellow)
        print(name, [round(y.Volume(), 2) for y in yellow], "mm³ yellow", flush=True)
    assert inlays[0].distance(inlays[1]) < 0.001
    assert len(inlays[0].fuse(inlays[1]).Solids()) == 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "source", type=Path, help="SolidCraft STEP built with --bolt-grille"
    )
    parser.add_argument("--piglet", action="store_true")
    args = parser.parse_args()
    build(args.source, args.piglet)
