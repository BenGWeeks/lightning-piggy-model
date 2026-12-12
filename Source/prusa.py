"""Update the Lightning Piggy PLA projects from the print STLs with PrusaSlicer 2.9."""

import argparse
import subprocess
import tempfile
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

root = Path(__file__).resolve().parents[1] / "SolidCraft"
plates = root / "PrusaSlicer"
config = "Metadata/Slic3r_PE.config"
thumb = "Metadata/thumbnail.png"


def settings(file):
    with ZipFile(file) as archive:
        return archive.read(config).decode()


def generate(cli, source, slices, images, one=False, only=None):
    profile = settings(source)
    folder = root.parent / "One" if one else root
    dest = folder / "PrusaSlicer"
    dest.mkdir(exist_ok=True)
    names = (
        (
            "Display",
            "Back",
            "Trial",
            "Adapter",
            "Strap",
            "Cradle",
            "Key",
            "Seat",
            "Joint",
        )
        if one
        else ("Trial", "Display", "Back", "Grille")
    )
    if only and only not in names:
        raise ValueError(only)
    for name in [only] if only else names:
        output = dest / (("Piggy-" if one else "Classic-66-") + name + ".3mf")
        colour = "#F74466" if name == "Grille" else "#FF779C"
        overrides = {
            "support_material": "0",
            "support_material_auto": "0",
            "support_material_enforce_layers": "0",
            "filament_colour": colour,
            "notes": "Classic 66 / MK3S / 0.4 mm hardened nozzle / Generic PLA. Check bridges and flow before printing.",
            "print_settings_id": "Classic 66 - 0.20mm SPEED @MK3 - 10% - bridges",
        }
        supports = one and name in ("Display", "Back", "Trial")
        if one:
            overrides.update(
                notes="Piggy / MK3S / 0.4 mm hardened nozzle / Generic PLA. Check bridges and support access.",
                print_settings_id="Piggy 0.20mm @MK3 - 10% - "
                + ("snug" if supports else "no supports"),
            )
            if name in ("Key", "Cradle", "Strap", "Adapter"):
                overrides["filament_colour"] = "#394665"
            if name in ("Display", "Back", "Joint", "Trial"):
                overrides["perimeters"] = "3"
            if name in ("Trial", "Joint"):
                overrides.update(brim_width="4", brim_separation="0")
            if supports:
                overrides.update(
                    support_material="1",
                    support_material_auto="1",
                    support_material_style="snug",
                    support_material_buildplate_only="1",
                    support_material_threshold="35",
                    support_material_spacing="4",
                    support_material_contact_distance="0.2",
                    dont_support_bridges="0",
                )
        lines = []
        for line in profile.splitlines():
            if " = " in line and line.startswith("; "):
                key, val = line[2:].split(" = ", 1)
                lines.append(f"; {key} = {overrides.get(key, val)}")
        data = "\n".join(lines) + "\n"
        for key, value in {
            "printer_model": "MK3S",
            "nozzle_diameter": "0.4",
            "filament_type": "PLA",
            "layer_height": "0.2",
            "fill_density": "10%",
            "support_material": str(int(supports)),
            "post_process": "",
        }.items():
            assert f"; {key} = {value}\n" in data
        with tempfile.TemporaryDirectory() as d:
            target = Path(d) / output.name
            subprocess.run(
                [
                    cli,
                    "--center",
                    "125,105",
                    "--export-3mf",
                    "-o",
                    str(target),
                    str(folder / "Print" / (name + ".stl")),
                ],
                check=True,
            )
            # CLI mesh export omits the settings and the referenced PNG.
            with ZipFile(target, "a", compression=ZIP_DEFLATED) as archive:
                archive.writestr(config, data)
                if images:
                    archive.write(images / (name + ".png"), thumb)
                elif output.exists():
                    with ZipFile(output) as old:
                        if thumb in old.namelist():
                            archive.writestr(thumb, old.read(thumb))
            if slices:
                subprocess.run(
                    [
                        cli,
                        "--export-gcode",
                        "-o",
                        str(slices / (name + ".gcode")),
                        str(target),
                    ],
                    check=True,
                )
            output.write_bytes(target.read_bytes())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", default="prusa-slicer")
    parser.add_argument(
        "--source", type=Path, default=plates / "Classic-66-Display.3mf"
    )
    parser.add_argument(
        "--slice-dir", type=Path, help="Also slice to an existing scratch directory"
    )
    parser.add_argument("--images", type=Path, help="Directory with print thumbnails")
    parser.add_argument(
        "--one", action="store_true", help="Generate the current shared shell projects"
    )
    parser.add_argument("--only", help="Regenerate a single project by part name")
    args = parser.parse_args()
    generate(args.cli, args.source, args.slice_dir, args.images, args.one, args.only)
