"""Apply the optional seam pocket to each stock back, in assembly coordinates."""

import argparse
from pathlib import Path

import cadquery as cq
import trimesh as tm
from OCP.IFSelect import IFSelect_RetDone

root = Path(__file__).resolve().parents[1]
out = root / "One/LED"
assets = root / ".vendor/LED"
print_dir = out / "Print"


def read(path):
    return cq.importers.importStep(str(path)).val()


def mesh(shape, path):
    if not shape.exportStl(
        str(path), tolerance=0.02, angularTolerance=0.095, relative=False
    ):
        raise RuntimeError(path)
    m = tm.load(path)
    m.update_faces(m.nondegenerate_faces())
    m.update_faces(m.unique_faces())
    m.remove_unreferenced_vertices()
    assert m.is_volume and m.body_count == 1, path
    m.export(path)
    print(path.name, m.bounds.round(3), flush=True)


def bed(part):
    return part.rotate((0, 0, 0), (1, 0, 0), 90)


def build(panel):
    assets.mkdir(exist_ok=True, parents=True)
    print_dir.mkdir(exist_ok=True)
    stock = root / ("One/Panel" if panel else "One")
    name = "PanelBack" if panel else "Back"
    old, display = sorted(
        read(stock / "Piggy.step").Solids(), key=lambda s: -s.Volume()
    )[:2]
    cutter = read(out / "EyeCut.step")
    back = old.cut(cutter).clean()
    assert back.isValid() and len(back.Solids()) == 1
    target = out / (name + ".step")
    if back.exportStep(str(target)) != IFSelect_RetDone:
        raise RuntimeError(target)
    mesh(back, assets / (name + ".stl"))
    mesh(bed(back), print_dir / (name + ".stl"))
    if not panel:
        mesh(display, assets / "Display.stl")
        mesh(read(out / "RedEye.step"), print_dir / "RedEye.stl")
        # Clip the accessory before the wider passage into the screen bay.
        trial = back.intersect(cq.Solid.makeBox(55, 49, 31, (-106, 0, 9)))
        assert trial.isValid() and len(trial.Solids()) == 1
        mesh(bed(trial.translate((78, 0, -25))), print_dir / "Trial.stl")
        mesh(bed(cutter), out / "Subtract.stl")


def bolt_back(panel):
    """Reuse the released MMU split so only the pink back needs a new mesh."""
    sub = Path("Bolt/Panel" if panel else "Bolt")
    folder = root / "One" / sub
    mesh_dir = root / ".vendor" / sub
    mesh_dir.mkdir(parents=True, exist_ok=True)
    original = read(folder / "Back.step")
    pink, *yellow = sorted(original.Solids(), key=lambda part: -part.Volume())
    tool = read(out / "EyeCut.step")
    assert len(yellow) == 2 and all(part.distance(tool) > 0 for part in yellow)
    body = pink.cut(tool).clean()
    assert body.isValid() and len(body.Solids()) == 1
    assert all(abs(body.intersect(part).Volume()) < 0.001 for part in yellow)
    target = folder / "BackLED.step"
    model = cq.Compound.makeCompound([body, *yellow])
    if model.exportStep(str(target)) != IFSelect_RetDone:
        raise RuntimeError(target)
    check = read(target)
    assert check.isValid() and len(check.Solids()) == 3
    assert abs(check.Volume() - model.Volume()) < 0.01
    mesh(body, mesh_dir / "BackLEDPink.stl")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--panel", action="store_true")
    parser.add_argument("--bolt", action="store_true", help="Cut the two-colour back")
    args = parser.parse_args()
    if args.bolt:
        bolt_back(args.panel)
    else:
        build(args.panel)
