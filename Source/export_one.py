"""Generate the SolidCraft export commands for the current assembled design."""

import argparse
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "--wide-cradle", action="store_true", help="Export from CradleWide.sc"
)
parser.add_argument(
    "--panel", action="store_true", help="Export the CAB0909 shells and assembly trays"
)
args = parser.parse_args()
parts = (
    ("Display", "Back", "Lower", "Upper")
    if args.panel
    else ("CradleWide",)
    if args.wide_cradle
    else ("Display", "Back", "Adapter", "Strap", "Cradle", "Key")
)
commands = []
name_root = "Panel" if args.panel else "One"
output = root / ("One/Panel" if args.panel else "One")
for folder, bed in [(output / "Print", True), (root / ".vendor" / name_root, False)]:
    folder.mkdir(exist_ok=True, parents=True)
    for name in parts:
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
