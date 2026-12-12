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


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--panel", action="store_true")
    build(parser.parse_args().panel)
