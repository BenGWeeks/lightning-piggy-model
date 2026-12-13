"""Generate the SolidCraft export commands for the current assembled design."""

import argparse
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "--wide-cradle", action="store_true", help="Export from CradleWide.sc"
)
parser.add_argument("--pupil", action="store_true", help="Export from Pupil.sc")
parser.add_argument("--piglet", action="store_true")
args = parser.parse_args()
if sum([args.pupil, args.wide_cradle, args.piglet]) > 1:
    parser.error("Choose one source document")
parts = (
    ("Pupil",)
    if args.pupil
    else ("CradleWide",)
    if args.wide_cradle
    else ("Display", "Back", "Adapter", "Strap", "Cradle", "Key", "Lower", "Upper")
)
commands = []
name_root = "Piglet" if args.piglet else "One"
output = root / name_root
for folder, bed in [(output / "Print", True), (root / ".vendor" / name_root, False)]:
    folder.mkdir(exist_ok=True, parents=True)
    for name in parts:
        if args.piglet and bed and name in ("Adapter", "Strap"):
            continue  # unchanged Classic prints
        if not bed and name == "Pupil":
            continue  # Reuse the print mesh in both eyes
        if bed and name in ("Lower", "Upper"):
            continue  # panel_trial.py lays out the two identical trays together
        commands.append(
            {
                "command": "file.export",
                "params": {
                    "bodies": [name],
                    "lay_on_print_faces": bed,
                    "path": str(folder / (name + ".stl")),
                },
            }
        )
print(json.dumps({"commands": commands}))
