"""Update the Lightning Piggy PLA projects from the print STLs with PrusaSlicer 2.9."""

import argparse
import subprocess
import tempfile
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

import amplifier as amp
import speaker_mount as speaker

root = Path(__file__).resolve().parents[1] / "One"
config = "Metadata/Slic3r_PE.config"
thumb = "Metadata/thumbnail.png"


def settings(file):
    if file.suffix.lower() == ".3mf":
        with ZipFile(file) as archive:
            return archive.read(config).decode()
    return file.read_text()


def sole_recess(points, sole_y):
    """The shallow strokes print sideways. Keep support out of the letters only."""
    depths = [abs(y - sole_y) for _, y, _ in points]
    return (
        all(18 < z < 40 for _, _, z in points)
        and abs(max(depths) - 0.6) < 0.001
        and all(d < 0.001 or abs(d - 0.6) < 0.001 for d in depths)
    )


def block_inserts(target, piglet=False):
    """Block blind M4 pockets and isolated first-layer pads on seam-down displays."""
    model = "3D/3dmodel.model"
    with ZipFile(target) as z:
        files = {key: z.read(key) for key in z.namelist()}
    lines = files[model].splitlines(keepends=True)
    verts = [
        tuple(map(float, line.split(b'"')[1:6:2]))
        for line in lines
        if b"<vertex " in line
    ]
    # Single-colour exports recenter the mesh. MMU volumes use assembly X/Z.
    dx = min(x for x, _, _ in verts) + (77 if piglet else 108)
    dy = min(y for _, y, _ in verts) + (55 if piglet else 71)
    sole_y = dy - (55 if piglet else 71)
    hits = set()
    ribs = set()
    eye = False
    for i, line in enumerate(lines):
        if b"<triangle " not in line:
            continue
        pts = [verts[int(j)] for j in line.split(b'"')[1:6:2]]
        if sole_recess(pts, sole_y):
            lines[i] = line.replace(b"/>", b' slic3rpe:custom_supports="8"/>')
            continue
        # At 35 degrees the eye lip and ribs can leave detached first-layer
        # support pads. Limit the paint to those faces, clear of the camera bay.
        x0, y0, height = (sum(coord) / 3 for coord in zip(*pts))
        x0 -= dx
        y0 -= dy
        rib = (
            min(abs(x0 + 40.75), abs(x0 - 51.25)) < 5.4
            and 19 < abs(y0) < 31.71
            and 16.9 < height < 43.86
        )
        lip = -101 < x0 < -94.75 and 22 < y0 < 35 and height > 32
        if piglet:
            rib = (
                min(abs(x0 + 20.89), abs(x0 - 21.31)) < 3.1
                and 11.4 < abs(y0) < 28.51
                and 2.9 < height < 34.31
            )
            lip = -74 < x0 < -68.3 and 16 < y0 < 28 and height > 23
        if rib:
            ribs.add((x0 > 0, y0 > 0))
        if lip:
            eye = True
        if rib or lip:
            lines[i] = line.replace(b"/>", b' slic3rpe:custom_supports="8"/>')
            continue
        shoulder = all(abs(z - 6) < 0.001 for _, _, z in pts)
        if not shoulder and not all(19.999 <= z <= 21.36 for _, _, z in pts):
            continue
        for x in (-35, 35):
            for y in (-35.5, 35.5) if piglet else (-37, 37):
                if all(
                    (u - dx - x) ** 2 + (v - dy - y) ** 2 < 2.91**2 for u, v, _ in pts
                ):
                    hits.add((x, y, shoulder))
                    lines[i] = line.replace(b"/>", b' slic3rpe:custom_supports="8"/>')
    if len(ribs) != 4 or not eye:
        raise ValueError("Check support paint on the display ribs and outer eye lip")
    if len(hits) != 8:
        raise ValueError(f"Check M4 shoulders and tips before slicing: {hits}")
    files[model] = b"".join(lines)
    with ZipFile(target, "w", compression=ZIP_DEFLATED) as z:
        for name, data in files.items():
            z.writestr(name, data)


def block_engraving(target):
    """Keep supports out of the speaker lettering and M2/M3 heat-set bores."""
    model = "3D/3dmodel.model"
    with ZipFile(target) as z:
        files = {key: z.read(key) for key in z.namelist()}
    vertices = []
    marked = 0
    seats = set()
    speaker_seats = set()
    datum = None
    lines = files[model].splitlines(keepends=True)
    for i, line in enumerate(lines):
        if b"<vertex " in line:
            vertices.append(tuple(map(float, line.split(b'"')[1:6:2])))
        if b"<triangle " in line:
            corners = [vertices[int(j)] for j in line.split(b'"')[1:6:2]]
            if datum is None:
                xmax = max(v[0] for v in vertices)
                mini = xmax - min(v[0] for v in vertices) < 160
                datum = (
                    xmax - (68 if mini else 99),
                    max(v[1] for v in vertices) - (55 if mini else 71),
                )
            if sole_recess(corners, datum[1] + (55 if mini else 71)):
                lines[i] = line.replace(b"/>", b' slic3rpe:custom_supports="8"/>')
                continue
            # Block the 3.2 mm roof only. Support under each annular
            # post face and the rest of the bay stays active.
            if all(abs(h - amp.SEAT - amp.DEPTH) < 0.001 for _, _, h in corners):
                for centre in amp.CENTRES:
                    if all(
                        (x - datum[0] - amp.X) ** 2 + (y - datum[1] + centre) ** 2
                        < (amp.PILOT + 0.01) ** 2
                        for x, y, _ in corners
                    ):
                        seats.add(centre)
                        lines[i] = line.replace(
                            b"/>", b' slic3rpe:custom_supports="8"/>'
                        )
            # Leave the bearing face supported. Only block the four small
            # roofs inside the blind M3 bores, on either size of back.
            roof = (36 if mini else 51) + speaker.DEPTH
            if all(abs(h - roof) < 0.001 for _, _, h in corners):
                for dx in (-speaker.HALF, speaker.HALF):
                    for dy in (-speaker.HALF, speaker.HALF):
                        if all(
                            (x - datum[0] - dx) ** 2 + (y - datum[1] - dy) ** 2
                            < (speaker.BORE / 2 + 0.01) ** 2
                            for x, y, _ in corners
                        ):
                            speaker_seats.add((dx, dy))
                            lines[i] = line.replace(
                                b"/>", b' slic3rpe:custom_supports="8"/>'
                            )
            # Back.stl is seam-down. The 0.6 mm-deep lettering lies above
            # the speaker bay, outside its 42 mm radius.
            if all(
                abs(z - 0.6) < 1e-5 and abs(x) < 24 and -60 < y < -42
                for x, y, z in corners
            ):
                lines[i] = line.replace(b"/>", b' slic3rpe:custom_supports="8"/>')
                marked += 1
    if len(speaker_seats) != 4:
        raise ValueError(f"Check M3 pocket blockers {speaker_seats}")
    if len(seats) != 2:
        raise ValueError(f"Check amplifier pocket blockers {seats}")
    if not marked:
        raise ValueError("Check speaker ID location and 3MF coordinates")
    files[model] = b"".join(lines)
    with ZipFile(target, "w", compression=ZIP_DEFLATED) as z:
        for name, data in files.items():
            z.writestr(name, data)


def generate(cli, source, slices, images, only=None, led=False, piglet=False):
    profile = settings(source)
    model = root / "LED" if led else root
    if piglet:
        model = root.parent / "Piglet"
    dest = model / "PrusaSlicer"
    dest.mkdir(exist_ok=True)
    names = (
        "Display",
        "Back",
        "Trial",
        "Tray",
        "Tray106",
        "Strap106",
        "Adapter",
        "Strap",
        "Cradle",
        "Key",
        "Seat",
        "Amp",
        "Joint",
        "Eye",
        "CradleWide",
        "Pupil",
    )
    if led:
        names = ("RedEye", "Trial", "Back")
    if piglet:
        names = ("Display", "Back", "Cradle", "Key")
    prefix = "Piglet" if piglet else "Piggy"
    if only and only not in names:
        raise ValueError(only)
    for name in [only] if only else names:
        output = dest / f"{prefix}-{name}.3mf"
        supports = name in ("Display", "Back", "Trial", "Eye")
        overrides = {
            "support_material": "0",
            "support_material_auto": "0",
            "support_material_enforce_layers": "0",
            "filament_colour": "#CA1526"
            if name == "RedEye"
            else "#141720"
            if name == "Pupil"
            else "#394665"
            if name
            in (
                "Key",
                "Cradle",
                "CradleWide",
                "Strap",
                "Adapter",
                "Tray",
                "Tray106",
                "Strap106",
            )
            else "#FF779C",
            "perimeters": "3"
            if name
            in (
                "Display",
                "Back",
                "Joint",
                "Trial",
                "Eye",
                "Tray",
                "Tray106",
                "Strap106",
                "Amp",
                "Adapter",
                "Seat",
                "Strap",
            )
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
                support_material_spacing="6" if name in ("Display", "Back") else "4",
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
            if name == "Back":
                block_engraving(target)
            if name == "Display":
                block_inserts(target, piglet)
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
    parser.add_argument(
        "--led",
        action="store_true",
        help="Optional lit eye projects, including both backs",
    )
    parser.add_argument("--piglet", action="store_true")
    args = parser.parse_args()
    if args.piglet and args.led:
        parser.error("The LED back is only available for P3 ROBOTECHY — Daddy")
    generate(
        args.cli,
        args.source,
        args.slice_dir,
        args.images,
        args.only,
        args.led,
        args.piglet,
    )
