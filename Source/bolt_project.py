"""Build separate seam-down PrusaSlicer 2.9.4 MMU3 projects for the two shells."""

import argparse
import re
import tempfile
from pathlib import Path
from xml.etree import ElementTree as et
from zipfile import ZIP_DEFLATED, ZipFile

import numpy as np
import trimesh as tm
from prusa import block_engraving, block_inserts

ROOT = Path(__file__).resolve().parents[1]
ONE = ROOT / "One"
PRINTER = "Original Prusa i3 MK3S & MK3S+ MMU3"
FILAMENT = "Generic PLA @MMU"
COLORS = "#FF779C;#FFCC18;#E8E8E8;#E8E8E8;#E8E8E8"
CFG = "Metadata/Slic3r_PE.config"
XML = "3D/3dmodel.model"
TOWER = "Metadata/Prusa_Slicer_wipe_tower_information.xml"
MODEL = "Metadata/Slic3r_PE_model.config"


def options(text):
    return dict(
        line.removeprefix("; ").split(" = ", 1)
        for line in text.splitlines()
        if " = " in line and not line.startswith("#")
    )


def settings(data, profile):
    # Use the local machine and filament presets, retaining the tuned print settings.
    cfg = options(data.decode())

    def inherit(section):
        d = options(profile.split("[" + section + "]\n", 1)[1].split("\n[", 1)[0])
        if "inherits" in d:
            base = d.pop("inherits")
            return inherit(section.split(":")[0] + ":" + base) | d
        return d

    printer = inherit("printer:" + PRINTER)
    filament = inherit("filament:" + FILAMENT)
    for key in cfg:
        if key in printer:
            cfg[key] = printer[key]
        if key in filament:
            cfg[key] = filament[key]
    cfg.update(
        printer_settings_id=PRINTER,
        print_settings_id="Piggy Bolt 0.20mm PLA MMU3",
        filament_settings_id=";".join(['"' + FILAMENT + '"'] * 5),
        extruder_colour=COLORS,
        filament_colour=COLORS,
        filament_type="PLA;PLA;PLA;PLA;PLA",
        wipe_tower="1",
        wipe_tower_x="90",
        wipe_tower_y="172",
        wipe_tower_width="65",
        wiping_volumes_matrix=",".join(
            "0" if i == j else "140" for i in range(5) for j in range(5)
        ),
        wiping_volumes_use_custom_matrix="1",
        support_material_extruder="0",
        support_material_interface_extruder="0",
    )
    assert (
        cfg["nozzle_diameter"] == "0.4,0.4,0.4,0.4,0.4"
        and cfg["single_extruder_multi_material"] == "1"
    )
    return "".join(f"; {k} = {v}\n" for k, v in cfg.items()).encode()


def project(name, profile, led=False, piglet=False):
    if led and name != "Back":
        raise ValueError("The LED changes only the back")
    stem = "BackLED" if led else name
    stock = ROOT / "Piglet" if piglet else ONE
    prefix = "Piglet" if piglet else "Piggy"
    variant = Path("Bolt")
    out = stock / variant
    mesh = ROOT / ".vendor" / ("Piglet/Bolt" if piglet else variant)
    with ZipFile(stock / "PrusaSlicer" / f"{prefix}-{name}.3mf") as f:
        data = {n: f.read(n) for n in f.namelist()}
    data[CFG] = settings(data[CFG], profile)
    thumb = mesh / (stem + ".png")
    if thumb.exists():
        data["Metadata/thumbnail.png"] = thumb.read_bytes()
    elif (out / (stem + ".3mf")).exists():
        with ZipFile(out / (stem + ".3mf")) as previous:
            if "Metadata/thumbnail.png" in previous.namelist():
                data["Metadata/thumbnail.png"] = previous.read("Metadata/thumbnail.png")
    tower = et.fromstring(data[TOWER])
    tower.attrib.update(position_x="90", position_y="172")
    data[TOWER] = et.tostring(tower, encoding="utf-8", xml_declaration=True)
    config = et.Element("config")
    obj = et.SubElement(config, "object", id="1", instances_count="1")
    et.SubElement(
        obj,
        "metadata",
        type="object",
        key="name",
        value=stem + (" with both bolts" if name == "Back" else " with forehead bolt"),
    )
    vertices = []
    faces = []
    for tool, color in enumerate(["Pink", "Yellow"], 1):
        # The LED channel only changes the pink volume. Reuse both yellow inlays.
        filename = (name if color == "Yellow" else stem) + color + ".stl"
        m = tm.load(mesh / filename)
        count = 2 if name == "Back" and tool == 2 else 1
        assert m.is_volume and m.body_count == count
        m.apply_transform(
            tm.transformations.rotation_matrix(
                np.pi / 2 if name == "Back" else -np.pi / 2, [1, 0, 0]
            )
        )
        m.vertices[np.abs(m.vertices) < 1e-6] = 0
        assert abs(m.bounds[0, 2]) < 0.001
        if led and color == "Yellow":
            released = tm.load(out / filename)
            assert np.allclose(m.triangles, released.triangles, atol=1e-5)
        else:
            m.export(out / filename)
        vol = et.SubElement(
            obj,
            "volume",
            firstid=str(len(faces)),
            lastid=str(len(faces) + len(m.faces) - 1),
        )
        for k, v in [
            (
                "name",
                color + (" body" if tool == 1 else " bolts" if count == 2 else " bolt"),
            ),
            ("volume_type", "ModelPart"),
            ("extruder", str(tool)),
        ]:
            et.SubElement(vol, "metadata", type="volume", key=k, value=v)
        faces.extend(
            f'<triangle v1="{a}" v2="{b}" v3="{c}"/>'
            for a, b, c in m.faces + len(vertices)
        )
        vertices.extend(
            f'<vertex x="{x:.9g}" y="{y:.9g}" z="{z:.9g}"/>' for x, y, z in m.vertices
        )
    xml = data[XML].decode().replace(prefix + "-" + name, "Bolt-" + stem)
    xml = (
        xml.split("<vertices>")[0]
        + "<vertices>\n"
        + "\n".join(vertices)
        + "</vertices>\n<triangles>\n"
        + "\n".join(faces)
        + "</triangles>"
        + xml.split("</triangles>")[1]
    )
    # Both volume meshes are in the same bed coordinate frame.
    data[XML] = re.sub(
        'transform="[^"]+"', 'transform="1 0 0 0 1 0 0 0 1 129.5 87 0"', xml
    ).encode()
    data[MODEL] = et.tostring(config, encoding="utf-8", xml_declaration=True)
    target = out / (stem + ".3mf")
    # Keep the previous plate if writing or painting the lettering fails.
    with tempfile.TemporaryDirectory(dir=out) as staging:
        staged = Path(staging) / target.name
        with ZipFile(staged, "w", compression=ZIP_DEFLATED) as z:
            for key, value in data.items():
                z.writestr(key, value)
        if name == "Back":
            block_engraving(staged)
        else:
            block_inserts(staged, piglet)
        staged.replace(target)
    print(target, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", type=Path)
    parser.add_argument("--led", action="store_true", help="Build only the LED back")
    parser.add_argument("--piglet", action="store_true")
    args = parser.parse_args()
    if args.led and args.piglet:
        parser.error("Piglet uses the black grille-side pupil")
    for shell in ["Back"] if args.led else ["Display", "Back"]:
        project(shell, args.profile.read_text(), args.led, args.piglet)
