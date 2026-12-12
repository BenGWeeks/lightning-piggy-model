"""Check native designs and trial edits with SolidCraft 0.61, without saving changes."""

import argparse
import json
import subprocess
from pathlib import Path

import trimesh as tm

root = Path(__file__).resolve().parents[1] / "SolidCraft"
variants = {
    "Classic-66": ["Display", "Back", "Grille"],
    "Classic-40": ["Display", "Back", "Grille"],
    "Classic-66-Camera": ["Display", "Back", "Grille", "Cradle", "Key"],
    "Pocket": ["Display", "Back"],
    "Classic": ["Display", "Back"],
    "Plump": ["Display", "Back"],
}


def verify(model, report, edits=None):
    assert {b["name"] for b in report["bodies"]} == set(variants[model])
    assert all(
        b["closed"] and b["volume_mm3"] > 0 and b["kernel"]["shells"] == 1
        for b in report["bodies"]
    )
    assert not report["total"]["open_bodies_skipped"]
    for f in report["timeline"]:
        assert not (
            f.get("warning") or f.get("error") or f["rolled_back"] or f["suppressed"]
        ), f
        assert f["type"] != "BaseFeature", f
    assert all(p["error"] is None for p in report["params"])
    params = {p["name"]: p["value"] for p in report["params"] if not p["model"]}
    assert all(abs(params[k] - v) < 1e-6 for k, v in (edits or {}).items())
    bodies = {b["name"]: b for b in report["bodies"]}
    panel = bodies["Display"]["bbox"]
    back = bodies["Back"]["bbox"]
    assert abs(panel["max"][1]) < 1e-5 and abs(back["min"][1]) < 1e-5
    for box in [panel, back]:
        assert abs(box["min"][0] + params["LengthRadius"] + 9) < 0.001
        assert abs(box["min"][2] + params["HeightRadius"] + 3) < 0.001
    if "Grille" in bodies:
        assert "SpeakerRadius" not in params
        assert abs(bodies["Grille"]["bbox"]["max"][1] - params["Depth"]) < 0.001
        assert abs(bodies["Grille"]["bbox"]["max"][0] - params["CoverRadius"]) < 0.001
    print(
        f"{model} {len(report['timeline'])} timeline entries, {len(params)} user parameters, {len(bodies)} closed solids",
        edits or "",
        flush=True,
    )
    return bodies


def inspect(cli, model, edits=None):
    command = [cli, "eval", str(root / (model + ".sc"))]
    for key, v in (edits or {}).items():
        command.extend(["--param", f"{key}={v}"])
    result = subprocess.run(command, check=True, capture_output=True, text=True)
    return verify(model, json.loads(result.stdout), edits)


def check_print(bodies):
    for name, body in bodies.items():
        part = tm.load(root / "Print" / (name + ".stl"))
        assert (
            part.is_volume and part.body_count == 1 and abs(part.bounds[0, 2]) < 0.001
        )
        assert abs(part.volume / body["volume_mm3"] - 1) < 0.001
        print(name, "STL closed and on bed", part.extents.round(3), flush=True)


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--cli", default="solidcraft-cli")
    args.add_argument(
        "--all", action="store_true", help="Also rebuild the five other designs"
    )
    cli = args.parse_args()
    main = inspect(cli.cli, "Classic-66")
    check_print(main)
    fit = inspect(
        cli.cli,
        "Classic-66",
        {"GlassGap": 0.6, "TailRadius": 2.85, "MountHole": 3.3, "SlotWidth": 2.35},
    )
    for key, base in main.items():
        assert fit[key]["volume_mm3"] < base["volume_mm3"]
    inspect(cli.cli, "Classic-66", {"LengthRadius": 105, "HeightRadius": 74})
    shifted = inspect(
        cli.cli, "Classic-66", {"Depth": 70, "MountPitchX": 92.5, "GlassWidth": 114.6}
    )
    assert (
        abs(shifted["Grille"]["bbox"]["min"][1] - main["Grille"]["bbox"]["min"][1] - 1)
        < 0.001
    )
    if cli.all:
        for model in variants:
            if model != "Classic-66":
                inspect(cli.cli, model)
