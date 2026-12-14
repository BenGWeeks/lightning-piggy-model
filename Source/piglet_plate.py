"""Arrange both Piglet shells, socket trays and eye options for one MK3S+ PLA print."""

import argparse
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "Piglet/PrusaSlicer"
TITLE = "Piglet-PLA"
MODEL = "3D/3dmodel.model"
CFG = "Metadata/Slic3r_PE_model.config"
THUMB = "Metadata/thumbnail.png"
# Object centres in bed coordinates. Rotate only in the XY plane.
PARTS = [
    ("Display", 64, 88, True),
    ("Back", 186, 88, True),
    ("Pupil", 56, 184, False),
    ("Pupil", 76, 184, False),
    ("Tray", 125, 184, False),
    ("Key", 174, 184, False),
    ("Cradle", 199, 184, False),
]


def layout(yingayou=False):
    return [
        ("Tray106" if yingayou and name == "Tray" else name, x, y, r)
        for name, x, y, r in PARTS
    ]


def build(yingayou=False, pcb=None):
    title = TITLE + ("-106" if yingayou else "")
    if pcb:
        title += "-PCB"
    config = ET.Element("config")
    for i, (name, x, y, rotate) in enumerate(layout(yingayou), 1):
        source = (
            ROOT / f"One/PrusaSlicer/Piggy-{name}.3mf"
            if name in ("Pupil", "Tray", "Tray106")
            else OUT / f"Piglet-{name}.3mf"
        )
        if pcb and name == "Display":
            source = pcb / "Display-PCB.3mf"
        if pcb and name == "Cradle":
            source = pcb.parent / "Piglet-Cradle8.3mf"
        with ZipFile(source) as archive:
            xml = ET.fromstring(archive.read(MODEL))
            meta = ET.fromstring(archive.read(CFG)).find("object")
            if i == 1:
                files = {n: archive.read(n) for n in archive.namelist() if n != THUMB}
                model = xml
                ns = model.tag.split("}")[0] + "}"
                ET.register_namespace("", ns[1:-1])
                ET.register_namespace(
                    "slic3rpe", "http://schemas.slic3r.org/3mf/2017/06"
                )
                for field in model.findall(ns + "metadata"):
                    if field.get("name") in ("Title", "Description"):
                        field.text = title
        (obj,) = xml.find(ns + "resources")
        (item,) = xml.find(ns + "build")
        obj.set("id", str(i))
        item.set("objectid", str(i))
        meta.set("id", str(i))
        # All source projects are centred on the MK3S+ bed. Preserve the
        # STL offsets, print orientation and per-facet support blockers.
        matrix = list(map(float, item.get("transform").split()))
        assert matrix[:9] == [1, 0, 0, 0, 1, 0, 0, 0, 1]
        dx, dy = matrix[9] - 125, matrix[10] - 105
        if rotate:
            matrix[:9] = [0, 1, 0, -1, 0, 0, 0, 0, 1]
            dx, dy = -dy, dx
        matrix[9:11] = [x + dx, y + dy]
        item.set("transform", " ".join(map(str, matrix)))
        if name not in ("Display", "Back"):
            for key in ("support_material", "support_material_auto"):
                ET.SubElement(meta, "metadata", type="object", key=key, value="0")
        if i > 1:
            model.find(ns + "resources").append(obj)
            model.find(ns + "build").append(item)
        config.append(meta)
    for path, tree in [(MODEL, model), (CFG, config)]:
        files[path] = ET.tostring(tree, encoding="utf-8", xml_declaration=True)
    preview = ROOT / (
        "Renders/One-piglet-plate106.png"
        if yingayou
        else "Renders/One-piglet-plate.png"
    )
    if not pcb and preview.exists():
        files[THUMB] = preview.read_bytes()
    target = (pcb or OUT) / (title + ".3mf")
    with ZipFile(target, "w", ZIP_DEFLATED) as z:
        for key, data in files.items():
            z.writestr(key, data)
    print(target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    variants = parser.add_mutually_exclusive_group()
    variants.add_argument("--yingayou", action="store_true", help="Only the 106 plate")
    variants.add_argument(
        "--both", action="store_true", help="Rebuild both USB options"
    )
    args = parser.parse_args()
    build(args.yingayou)
    if args.both:
        build(True)
