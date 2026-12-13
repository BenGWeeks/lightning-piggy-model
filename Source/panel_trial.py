"""Cut a split CAB0909 sample from the STEP and lay out both open trays."""

from pathlib import Path

import cadquery as cq
import trimesh as tm

root = Path(__file__).resolve().parents[1] / "One"


def parts():
    solids = cq.importers.importStep(str(root / "Piggy.step")).val().Solids()
    assert len(solids) == 8 and all(p.isValid() for p in solids)
    shells = sorted(
        sorted(solids, key=lambda s: -s.Volume())[:2], key=lambda s: s.Center().y
    )
    trays = sorted([s for s in solids if s.Center().x > 80], key=lambda s: s.Center().z)
    assert len(trays) == 2
    return shells, trays


def write_stl(shape, path, **options):
    """A failed CadQuery write can leave an older, still readable mesh."""
    if not shape.exportStl(str(path), **options):
        raise OSError(f"Could not export STL to {path}")


def export(pair, name):
    path = root / "Print" / (name + ".stl")
    write_stl(
        cq.Compound.makeCompound(pair),
        path,
        tolerance=0.02,
        angularTolerance=0.1,
        relative=False,
    )
    mesh = tm.load(path)
    assert mesh.is_volume and mesh.body_count == 2
    assert all(abs(p.bounds[0, 2]) < 0.001 for p in mesh.split())
    print(name, mesh.extents)


if __name__ == "__main__":
    shells, trays = parts()
    trays[0].exportStep(str(root / "Tray.step"))
    samples = []
    for body, sign in zip(shells, (-1, 1), strict=True):
        clip = cq.Solid.makeBox(32, 44, 26, (73, -22, 8.598 - 13))
        sample = (
            body.intersect(clip)
            .rotate((0, 0, 0), (1, 0, 0), 90 * sign)
            .translate((0, -sign * 27, 0))
        )
        assert sample.isValid() and len(sample.Solids()) == 1
        samples.append(sample)
    export(samples, "Trial")
    # Print two copies of the same trough, both channel up.
    tray = trays[0].translate((0, 0, -trays[0].BoundingBox().zmin))
    export([tray, tray.translate((21, 0, 0))], "Tray")
