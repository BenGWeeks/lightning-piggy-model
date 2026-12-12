"""A seam-down slice of the real shell, printable without camera supplier CAD."""

from pathlib import Path

import cadquery as cq
import trimesh

ONE = Path(__file__).resolve().parents[1] / "One"


def section(display):
    # Keep the full seam entrance, key channel and pupil.
    eye = display.intersect(cq.Solid.makeBox(40, 42, 40, (-110, -42, 0)))
    assert eye.isValid() and len(eye.Solids()) == 1
    return eye


def trial(eye, stl):
    eye.rotate((0, 0, 0), (1, 0, 0), -90).translate((90, -20, 0)).exportStl(
        str(stl), tolerance=0.02, angularTolerance=0.1, relative=False
    )
    mesh = trimesh.load(stl)
    assert mesh.is_volume and mesh.body_count == 1 and abs(mesh.bounds[0, 2]) < 0.001


if __name__ == "__main__":
    parts = cq.importers.importStep(str(ONE / "Piggy.step")).val().Solids()
    display = sorted(parts, key=lambda p: -p.Volume())[1]
    trial(section(display), ONE / "Print/Eye.stl")
