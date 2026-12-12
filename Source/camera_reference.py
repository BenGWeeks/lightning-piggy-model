"""Extract the 3.5-inch Waveshare CAMERA for local comparison only.

This is a candidate for the 4.3-inch kit, not a confirmed part match.
Pass the Waveshare 3.5-inch mechanical ZIP. No vendor solid is published.
"""

import argparse
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZipFile

import cadquery as cq
import trimesh

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / ".vendor" / "Camera"
# The STEP entity numbers and local coordinates below apply to this revision.
SHA256 = "5d66816c7158821cd36162f79c73880aadb7a49f97b84a17e83ec380a3d3c711"


def extract(archive):
    with ZipFile(archive) as z:
        data = z.read("ESP32-P4-WIFI6-Touch-LCD-3.5.stp")
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError(
            "Different Waveshare revision. Check the CAMERA entity and coordinates first."
        )
    # Preserve the supplier's B-rep, units and metadata. Follow references
    # from CAMERA's shape definition without its parent placement or case.
    header, body = data.split(b"\nDATA;", 1)
    entities = dict(re.findall(rb"#(\d+)=(.*?);", body, re.DOTALL))
    used = set()
    pending = [b"408790"]
    while pending:
        key = pending.pop()
        if key not in used:
            used.add(key)
            pending.extend(re.findall(rb"#(\d+)", entities[key]))
    assert b"408786" in used and entities[b"408786"].startswith(b"PRODUCT('CAMERA'")
    output = DEST / "Waveshare-3.5-CAMERA.step"
    with output.open("wb") as f:
        f.write(header + b"\nDATA;\n")
        for key in sorted(used, key=int):
            f.write(b"#" + key + b"=" + entities[key] + b";\n")
        f.write(b"ENDSEC;\nEND-ISO-10303-21;\n")
    camera = cq.importers.importStep(str(output)).val()
    assert camera.isValid() and len(camera.Solids()) == 1
    b = camera.BoundingBox()
    assert all(
        abs(a - b) < 0.001 for a, b in zip((b.xlen, b.ylen, b.zlen), (8.5, 25.5, 4.52))
    )
    return camera


def compare(camera):
    _, y, z = json.loads((ROOT / "One/design.json").read_text())["eye"]
    parts = cq.importers.importStep(str(ROOT / "One/Piggy.step")).val().Solids()
    _, display, _, key, _, cradle = sorted(parts, key=lambda p: -p.Volume())
    # Align the supplier lens axis with the pupil, keep the flex pointing
    # towards the feet and use the trial sensor back plane from check_eye.py.
    x = -87.75
    camera = (
        camera.rotate((0, 0, 0), (1, 0, 0), 90)
        .rotate((0, 0, 0), (0, 0, 1), -90)
        .translate((x, y, z))
    )
    for label, part in [("display", display), ("cradle", cradle), ("key", key)]:
        overlap = camera.intersect(part).Volume()
        print(label, "intersection mm³", round(overlap, 5), flush=True)
        assert abs(overlap) < 0.001
    print(
        "Minimum camera-to-cradle gap in mm",
        round(camera.distance(cradle), 4),
        flush=True,
    )
    # The head fits inside the cradle envelope checked in check_eye.py.
    # Check the longer and wider populated flex through both translations.
    for label, dx, end_y in [("entry", 9, 1), ("slide", 0, y + 4.25)]:
        start = x - 1.3 + dx
        sweep = cq.Solid.makeBox(
            x + 9 - start, end_y - y + 4.25, 17.30, (start, y - 4.25, z - 21.25)
        )
        assert abs(display.intersect(sweep).Volume()) < 0.001, label
        print("Flex", label, "clear", flush=True)
    # This sample preserves both channels, the full entrance and the shell lip.
    eye = display.intersect(cq.Solid.makeBox(40, 42, 40, (-110, -42, 0)))
    assert eye.isValid() and len(eye.Solids()) == 1
    assembly = cq.Assembly(name="Eye comparison")
    for name, part, rgb in [
        ("Eye section", eye, (1.0, 0.37, 0.53)),
        ("Cradle", cradle, (0.14, 0.2, 0.34)),
        ("Key", key, (0.15, 0.58, 0.9)),
        ("3.5-inch reference only", camera, (0.9, 0.51, 0.08)),
    ]:
        assembly.add(part, name=name, color=cq.Color(*rgb))
    path = DEST / "Eye-comparison.step"
    assembly.export(str(path))
    check = cq.importers.importStep(str(path)).val()
    assert check.isValid() and len(check.Solids()) == 4
    stl = DEST / "Eye-trial.stl"
    eye.rotate((0, 0, 0), (1, 0, 0), -90).translate((90, -20, 0)).exportStl(
        str(stl), tolerance=0.02, angularTolerance=0.1, relative=False
    )
    mesh = trimesh.load(stl)
    assert mesh.is_volume and mesh.body_count == 1 and abs(mesh.bounds[0, 2]) < 0.001
    print("Local comparison files", DEST)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    DEST.mkdir(parents=True, exist_ok=True)
    compare(extract(parser.parse_args().archive))
