"""Measure actual vent area and material around the yellow grille in both STEPs."""

import math
from pathlib import Path

import cadquery as cq
from flash import FLASH

ROOT = Path(__file__).resolve().parents[1] / "One"


def plane_at(body, depth):
    # The largest XZ face at this station is the throat floor or insert base.
    return max(
        (
            face
            for face in body.Faces()
            if face.geomType() == "PLANE"
            and abs(face.Center().y - depth) < 0.001
            and abs(face.normalAt().y) > 0.999
        ),
        key=lambda face: face.Area(),
    )


def vents(body):
    face = plane_at(body, 59.5)
    assert abs(face.outerWire().Length() - math.pi * 60.2) < 0.001
    return face.innerWires()


def area(wires):
    return sum(cq.Face.makeFromWires(w).Area() for w in wires)


def check(folder):
    main = cq.importers.importStep(str(ROOT / folder / "Piggy.step")).val()
    base = area(vents(max(main.Solids(), key=lambda s: s.Volume())))
    model = cq.importers.importStep(str(ROOT / "Bolt" / folder / "Back.step")).val()
    assert model.isValid() and len(model.Solids()) == 3
    pink, grille, forehead = sorted(model.Solids(), key=lambda s: -s.Volume())
    assert forehead.BoundingBox().ymax < 15
    underside = plane_at(grille, 62.6)
    # The same outline as the forehead, seen from the grille side.
    projected = {(-round(v.X, 2), round(v.Z, 2)) for v in underside.Vertices()}
    assert projected == set(FLASH)
    outline = underside.outerWire().translate((0, -3.1, 0))
    slots = vents(pink)
    gap = min(outline.distance(slot) for slot in slots)
    opened = area(slots)
    assert len(slots) == 22 and gap >= 0.649
    assert opened >= 0.97 * base
    print(
        folder or "Fixed",
        "slot area mm²",
        round(opened, 2),
        "stock",
        round(base, 2),
        "min border mm",
        round(gap, 3),
    )


if __name__ == "__main__":
    for variant in ("", "Panel"):
        check(variant)
