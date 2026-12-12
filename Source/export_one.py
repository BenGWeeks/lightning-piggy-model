"""Generate the SolidCraft export commands for the current assembled design."""

import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
commands = []
for folder, bed in [(root / "One/Print", True), (root / ".vendor/One", False)]:
    folder.mkdir(exist_ok=True, parents=True)
    for name in ("Display", "Back", "Adapter", "Strap", "Cradle", "Key"):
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
