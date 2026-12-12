"""Generate the optional LED diffuser or a subtractive tool in assembly coordinates."""

import argparse
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
_, y, z = json.loads((root / "One/design.json").read_text())["eye"]
y = -y
commands = []


def cmd(command, **params):
    commands.append({"command": command, "params": params})


def param(name, n):
    cmd("parameters.add", name=name, expression=f"{n} mm")


def profile(name, offset, points, plane="YZ"):
    cmd("sketch.create", name=name, plane=plane, offset=offset)
    cmd("sketch.line", points=points, closed=True)
    cmd("sketch.finish")


def insert():
    # The flange prints on the bed. Only the small blind bore needs bridging.
    param("Flange", 6.3)
    param("Radius", 4.8)
    param("Depth", 14)
    param("Skin", 1.2)
    param("Lens", 1.8)
    param("Leads", 2.8)
    section = [
        ["Leads", 0],
        ["Flange", 0],
        ["Flange", 2],
        ["Radius", 2],
        ["Radius", "Depth-0.7"],
        ["Radius-0.7", "Depth"],
        [0, "Depth"],
        [0, "Depth-Skin"],
        ["Lens", "Depth-Skin"],
        ["Lens", 8.0],
        ["Leads", "8+Lens-Leads"],
    ]
    # SolidCraft XZ sketch vertical coordinates point down.
    profile("Diffuser section", 0, [[x, f"-({z})"] for x, z in section], "XZ")
    cmd(
        "solid.revolve",
        name="RedEye",
        sketch="Diffuser section",
        axis={"origin": [0, 0, 0], "dir": [0, 0, 1]},
        angle=360,
        operation="new",
        body_name="RedEye",
    )
    cmd("appearance.assign", bodies=["RedEye"], color="#c61b24")
    cmd("body.print_face", body="RedEye", point=[4, 0, 0])
    cmd("body.print_faces")
    return "RedEye", [0, 0, 7], 32


def cutter():
    param("SeatRadius", 5)
    param("HalfWidth", 6.9)
    param("WireDepth", 4.6)
    param("Shoulder", 87)
    # Roof slopes close over the pocket on a seam-down print.
    profile(
        "Seam entry",
        "-Shoulder",
        [
            [-1, f"{z}-HalfWidth"],
            [38.5, f"{z}-HalfWidth"],
            [44.4, z - 1],
            [44.4, z + 1],
            [38.5, f"{z}+HalfWidth"],
            [-1, f"{z}+HalfWidth"],
        ],
    )
    cmd(
        "solid.extrude",
        name="Side pocket",
        distance="Shoulder-55",
        operation="new",
        body_name="EyeCut",
    )
    join = {"operation": "join", "targets": ["EyeCut"]}
    cmd(
        "solid.cylinder",
        name="Open pupil",
        axis="X",
        base=[-103, y, z],
        radius="SeatRadius",
        height=17,
        **join,
    )
    # This shallow L crosses the seam into the screen cavity below its boss.
    cmd(
        "solid.box",
        name="Wire bend",
        corner=[-69, -1, 13.5],
        length=11,
        width="WireDepth+1",
        height=11,
        **join,
    )
    cmd(
        "solid.box",
        name="Pair exit",
        corner=[-63, -1, 13.5],
        length=30,
        width="WireDepth+1",
        height=5.4,
        **join,
    )
    return "EyeCut", [-69, 18, 26], 115


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cut", action="store_true")
    parser.add_argument("--save", type=Path, required=True)
    args = parser.parse_args()
    name, target, distance = cutter() if args.cut else insert()
    cmd("browser.visibility", folder="sketches", visible=False)
    cmd(
        "view.set_home",
        camera={
            "target": target,
            "yaw": 0.7,
            "pitch": 0.55,
            "distance": distance,
            "fov": 0.79,
            "up": "z",
        },
    )
    cmd("file.save", path=str(args.save.resolve()), cache=True)
    print(json.dumps({"commands": commands}))
