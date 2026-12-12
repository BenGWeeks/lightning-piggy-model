"""Update the Lightning Piggy PLA projects from the print STLs with PrusaSlicer 2.9."""

import argparse
import subprocess
import tempfile
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

root = Path(__file__).resolve().parents[1] / "One"
config = "Metadata/Slic3r_PE.config"
thumb = "Metadata/thumbnail.png"


def settings(file):
    if file.suffix.lower() == ".3mf":
        with ZipFile(file) as archive:
            return archive.read(config).decode()
    return file.read_text()


def block_engraving(target):
    """Paint only the speaker ID letter floors as support blockers in PrusaSlicer."""
    model = "3D/3dmodel.model"
    with ZipFile(target) as z:
        files = {key: z.read(key) for key in z.namelist()}
    vertices = []
    marked = 0
    lines = files[model].splitlines(keepends=True)
    for i, line in enumerate(lines):
        if b"<vertex " in line:
            vertices.append(tuple(map(float, line.split(b'"')[1:6:2])))
        if b"<triangle " in line:
            corners = [vertices[int(j)] for j in line.split(b'"')[1:6:2]]
            # Back.stl is seam-down. The 0.6 mm-deep lettering lies above
            # the speaker bay, outside its 42 mm radius.
            if all(
                abs(z - 0.6) < 1e-5 and abs(x) < 24 and -60 < y < -48
                for x, y, z in corners
            ):
                lines[i] = line.replace(b"/>", b' slic3rpe:custom_supports="8"/>')
                marked += 1
    if not marked:
        raise ValueError("Check speaker ID location and 3MF coordinates")
    files[model] = b"".join(lines)
    with ZipFile(target, "w", compression=ZIP_DEFLATED) as z:
        for name, data in files.items():
            z.writestr(name, data)


def generate(cli, source, slices, images, only=None, panel=False, led=False):
    profile = settings(source)
    model = root / "LED" if led else root / "Panel" if panel else root
    dest = model / "PrusaSlicer"
    dest.mkdir(exist_ok=True)
    names = (
        "Display",
        "Back",
        "Trial",
        "Adapter",
        "Strap",
        "Cradle",
        "Key",
        "Seat",
        "Joint",
        "Eye",
        "CradleWide",
        "Pupil",
    )
    if panel:
        names = ("Tray", "Trial", "Display", "Back")
    if led:
        names = ("RedEye", "Trial", "Back", "PanelBack")
    if only and only not in names:
        raise ValueError(only)
    for name in [only] if only else names:
        output = dest / f"Piggy-{name}.3mf"
        supports = name in ("Display", "Back", "PanelBack", "Trial", "Eye")
        overrides = {
            "support_material": "0",
            "support_material_auto": "0",
            "support_material_enforce_layers": "0",
            "filament_colour": "#CA1526"
            if name == "RedEye"
            else "#141720"
            if name == "Pupil"
            else "#394665"
            if name in ("Key", "Cradle", "CradleWide", "Strap", "Adapter", "Tray")
            else "#FF779C",
            "perimeters": "3"
            if name in ("Display", "Back", "PanelBack", "Joint", "Trial", "Eye", "Tray")
            else "2",
            "print_settings_id": "Piggy 0.20mm @MK3 - 10% - "
            + ("snug" if supports else "no supports"),
        }
        if name in ("Trial", "Joint"):
            overrides.update(brim_width="4", brim_separation="0")
        if supports:
            overrides.update(
                support_material="1",
                support_material_auto="1",
                support_material_style="snug",
                support_material_buildplate_only="1",
                support_material_threshold="35",
                support_material_spacing="6"
                if name in ("Display", "Back", "PanelBack")
                else "4",
                support_material_contact_distance="0.2",
                dont_support_bridges="0",
            )
        lines = []
        for line in profile.splitlines():
            key, sep, val = line.removeprefix("; ").partition(" =")
            if sep:
                lines.append(f"; {key} = {overrides.get(key, val.removeprefix(' '))}")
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
                    str(model / "Print" / (name + ".stl")),
                ],
                check=True,
            )
            if name in ("Back", "PanelBack"):
                block_engraving(target)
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
        "--source", type=Path, default=Path(__file__).with_name("PLA.ini")
    )
    parser.add_argument(
        "--slice-dir", type=Path, help="Also slice to an existing scratch directory"
    )
    parser.add_argument("--images", type=Path, help="Directory with print thumbnails")
    parser.add_argument("--one", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--only", help="Regenerate a single project by part name")
    parser.add_argument("--panel", action="store_true", help="Build the CAB0909 plates")
    parser.add_argument(
        "--led",
        action="store_true",
        help="Optional lit eye projects, including both backs",
    )
    args = parser.parse_args()
    if args.led and args.panel:
        parser.error("--led includes PanelBack")
    generate(
        args.cli,
        args.source,
        args.slice_dir,
        args.images,
        args.only,
        args.panel,
        args.led,
    )
