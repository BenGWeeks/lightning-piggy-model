"""Reject a mismatched USB socket in any printable shell, including multi-part plates."""

from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import amplifier as amp
import numpy as np
import trimesh as tm
from panel_route import Z

ROOT = Path(__file__).resolve().parents[1]


def project(path):
    with ZipFile(path) as archive:
        model = ET.fromstring(archive.read("3D/3dmodel.model"))
    for obj in model.findall(".//{*}mesh"):
        vertices = np.array(
            [[float(v.attrib[k]) for k in "xyz"] for v in obj.find("{*}vertices")]
        )
        if np.ptp(vertices[:, 0]) < 140:
            continue
        faces = np.array(
            [
                [int(f.attrib[k]) for k in ("v1", "v2", "v3")]
                for f in obj.find("{*}triangles")
            ]
        )
        yield tm.Trimesh(vertices, faces, process=False)


def check(mesh, path):
    # The slicer and SolidCraft translate the STL in the bed plane. Recover
    # the assembly datum from the rump and soles. Back is flipped for print.
    lo, hi = mesh.bounds
    mini = path.is_relative_to(ROOT / "Piglet")
    length, sole, seam = (145, 55, 48.95) if mini else (207, 71, 63)
    assert abs(hi[0] - lo[0] - length) < 0.01 and abs(lo[2]) < 0.001, path
    display = hi[2] < seam
    bottom = lo[1] + sole if display else hi[1] - sole
    center = bottom + (Z if display else -Z)
    # Cast from the seam towards the tray roof, the throat and the R4 bend.
    # A jacket-only outlet would hit plastic within the first few millimetres.
    probes = [(89, 0, 17.25), (89, 8, 17.25), (96, 0, 9), (96, 4.7, 7.4)]
    for x, offset, expected in probes:
        for sign in (-1, 1):
            origin = [hi[0] - 99 + x, center + sign * offset, -1]
            hit, _, _ = mesh.ray.intersects_location(
                [origin], [[0, 0, 1]], multiple_hits=False
            )
            assert len(hit) == 1 and abs(hit[0, 2] - expected) < 0.08, (
                path,
                x,
                offset,
                hit,
            )
    if not display:
        # Check the blind bore, annular seat and pocket floor in every
        # released back, including the MMU and mixed-part projects.
        x = hi[0] - (68 if mini else 99) + amp.X
        for z in amp.CENTRES:
            for offset, depth in [(0, amp.DEPTH), (2.4, 0), (3.8, amp.POST)]:
                hit, _, _ = mesh.ray.intersects_location(
                    [[x + offset, bottom - z, -1]], [[0, 0, 1]], multiple_hits=False
                )
                assert len(hit) == 1 and abs(hit[0, 2] - amp.SEAT - depth) < 0.05, (
                    path,
                    z,
                    offset,
                    hit,
                )
    print(
        path.relative_to(ROOT),
        "display" if display else "back",
        "socket OK",
        flush=True,
    )


def verify(folder):
    for path in sorted(folder.rglob("*.stl")):
        mesh = tm.load(path, process=False)
        if mesh.extents[0] > 140:
            check(mesh, path)
    for path in sorted(folder.rglob("*.3mf")):
        count = 0
        for mesh in project(path):
            check(mesh, path)
            count += 1
        if path.name == "Piglet-PLA.3mf":
            assert count == 2, path
        elif "Display" in path.name or "Back" in path.name:
            assert count == 1, path


if __name__ == "__main__":
    for folder in ("Piglet", "One"):
        verify(ROOT / folder)
