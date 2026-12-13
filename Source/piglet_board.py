"""Extract local geometry from Waveshare's ESP32-S3-Touch-LCD-2-C STEP."""

import argparse
import hashlib
import re
from pathlib import Path

import cadquery as cq

REFERENCE = "e9a717ea12152fb3983b68b0758853315f5d503b7d88bca700dc47f753cefae8"
OUT = Path(__file__).resolve().parents[1] / ".vendor/Piglet"


def eye_camera(path):
    """Place the detached 2-C camera in the Piglet lens seat."""
    return (
        cq.importers.importStep(str(path))
        .val()
        .rotate((0, 0, 0), (0, 1, 0), -90)
        .rotate((0, 0, 0), (1, 0, 0), 90)
        .translate((-54.32, -6.86719638, -62.95))
    )


def extract(path):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != REFERENCE:
        raise ValueError(
            "Check the 2-C STEP revision before using these entity numbers"
        )
    OUT.mkdir(parents=True, exist_ok=True)
    # Follow only the camera shape definition and its dependencies. This keeps
    # the component in its own axes for the lens-first insertion check.
    header, body = data.split(b"\nDATA;", 1)
    entities = dict(re.findall(rb"#(\d+)\s*=\s*(.*?);", body, re.DOTALL))
    used = set()
    pending = [b"312397"]
    while pending:
        k = pending.pop()
        if k not in used:
            used.add(k)
            pending.extend(re.findall(rb"#(\d+)", entities[k]))
    assert b"312393" in used and entities[b"312393"].startswith(b"PRODUCT('CAMER'")
    chunk = b"".join(
        b"#" + k + b"=" + entities[k] + b";\n" for k in sorted(used, key=int)
    )
    (OUT / "Camera.step").write_bytes(
        header + b"\nDATA;\n" + chunk + b"ENDSEC;\nEND-ISO-10303-21;\n"
    )
    if not eye_camera(OUT / "Camera.step").exportStl(
        str(OUT / "Camera.stl"), tolerance=0.04, angularTolerance=0.2, relative=False
    ):
        raise RuntimeError("Failed to export the Piglet camera")
    s = cq.importers.importStep(str(path)).val().Solids()
    assert len(s) == 326
    hardware = [310, 311, 314, 315, 316, 317]
    for name, idx in [
        ("glass", [1]),
        ("board", [0, 2, 324]),
        ("headers", hardware),
        ("bits", [i for i in range(3, 324) if i not in hardware]),
    ]:
        group = cq.Compound.makeCompound([s[i] for i in idx])
        target = OUT / (name + ".stl")
        if not group.exportStl(
            str(target),
            tolerance=0.04,
            angularTolerance=0.2,
            relative=False,
            parallel=False,
        ):
            raise RuntimeError(f"Failed to export {target}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", type=Path)
    extract(parser.parse_args().step)
