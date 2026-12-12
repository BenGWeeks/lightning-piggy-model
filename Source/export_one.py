"""Generate the SolidCraft export commands for the current assembled design."""

import argparse
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "--wide-cradle", action="store_true", help="Export from CradleWide.sc"
)
parts = (
    ("CradleWide",)
    if parser.parse_args().wide_cradle
    else ("Display", "Back", "Adapter", "Strap", "Cradle", "Key")
)
commands = []
for folder, bed in [(root / "One/Print", True), (root / ".vendor/One", False)]:
    folder.mkdir(exist_ok=True, parents=True)
    for name in parts:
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
