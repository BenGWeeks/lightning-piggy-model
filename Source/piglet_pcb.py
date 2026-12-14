"""Make an optional display half with space for either camera PCB from the standard Piglet SolidCraft project."""

import argparse
import json
import math
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

from piglet_plate import build
from prusa import block_inserts, config

ROOT = Path(__file__).resolve().parents[1]
PIG = ROOT / "Piglet"
OUT = PIG / "Camera/PCB"

# The openings run through the seam so the latched board can move with the eye.
# Keep the deeper return narrower to leave material around the snout.
# (Y,Z) in assembly coordinates. Follow the rotated PCB edge to protect
# the cheek. The lower step allows a 24 mm long board without deepening
# the full width of the recess.
BAY = [
    (1, 12.2),
    (-34.1, 12.2),
    (-34.1, 7.0),
    (-31.1, -14.6),
    (-29.0, -14.6),
    (-29.0, -18.4),
    (1, -18.4),
]


def design(cli):
    commands = []

    def add(command, **params):
        commands.append({"command": command, "params": params})

    add("sketch.create", name="Camera PCB envelope", plane="YZ", offset=-62.7)
    add("sketch.line", closed=True, points=BAY)
    add("sketch.finish")
    add(
        "solid.extrude",
        name="21 or 24 mm camera PCB",
        distance=16.2,
        operation="cut",
        targets=["Display"],
    )
    add(
        "solid.box",
        name="Ribbon turn below PCB",
        corner=[-60.6, -26.5, -24.8],
        length=20.6,
        width=27.5,
        height=15.3,
        operation="cut",
        targets=["Display"],
    )
    # Same fill and local slot as check_piglet_extension.cradle, with the lens
    # shoulder and print face left in place in the editable assembly.
    add(
        "solid.box",
        name="Fill vertical flex slot",
        corner=[-63.32, -27.65, 15.55],
        length=3.27,
        width=9.30,
        height=11.10,
        operation="join",
        targets=["Cradle"],
    )
    angle = math.radians(8)
    c, s = math.cos(angle), math.sin(angle)
    add("sketch.create", name="Rolled OV5640", plane="YZ", offset=-63.32)
    add(
        "sketch.line",
        closed=True,
        points=[
            [-23 + c * y - s * z, 22 + s * y + c * z]
            for y, z in [(-4.65, -10), (4.65, -10), (4.65, 4.65), (-4.65, 4.65)]
        ],
    )
    add("sketch.finish")
    add(
        "solid.extrude",
        name="8 degree cradle slot",
        distance=6,
        operation="cut",
        targets=["Cradle"],
    )
    for suffix, bed in (("step", False), ("stl", True)):
        add(
            "file.export",
            bodies=["Display"],
            lay_on_print_faces=bed,
            path=str(OUT / f"Display-PCB.{suffix}"),
        )
    with TemporaryDirectory() as d:
        script = Path(d) / "pcb.json"
        script.write_text(json.dumps({"commands": commands}))
        subprocess.run(
            [
                cli,
                "run",
                str(script),
                "--in",
                str(PIG / "Piglet.sc"),
                "--save",
                str(Path(d) / "Piglet-PCB.sc"),
                "--results",
            ],
            check=True,
        )
        (OUT / "Piglet-PCB.sc").write_bytes((Path(d) / "Piglet-PCB.sc").read_bytes())


def project(stl, profile, paint=False):
    target = stl.with_suffix(".3mf")
    with TemporaryDirectory() as d:
        temp = Path(d) / target.name
        subprocess.run(
            [
                "prusa-slicer",
                "--center",
                "125,105",
                "--export-3mf",
                "-o",
                str(temp),
                str(stl),
            ],
            check=True,
        )
        if paint:
            block_inserts(temp, piglet=True)
        with (
            ZipFile(profile) as src,
            ZipFile(temp, "a", compression=ZIP_DEFLATED) as dst,
        ):
            dst.writestr(config, src.read(config))
        target.write_bytes(temp.read_bytes())


def prints():
    import cadquery as cq
    from led_parts import mesh, read

    shell = read(OUT / "Display-PCB.step")
    sample = shell.intersect(cq.Solid.makeBox(37, 45, 58, (-79, -45, -26)))
    assert sample.isValid() and len(sample.Solids()) == 1
    sample = sample.rotate((0, 0, 0), (1, 0, 0), -90)
    mesh(sample, OUT / "Eye-test.stl")
    profile = PIG / "PrusaSlicer/Piglet-Display.3mf"
    project(OUT / "Eye-test.stl", profile)
    project(OUT / "Display-PCB.stl", profile, True)
    for yingayou in [False, True]:
        build(yingayou, OUT)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", default="solidcraft-cli")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    design(args.cli)
    prints()
