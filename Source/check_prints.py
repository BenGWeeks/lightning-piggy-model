"""Check USB sockets and heat-set mounts in the published STLs and PLA projects."""

from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import amplifier as amp
import numpy as np
import speaker_mount as speaker
import trimesh as tm
from panel_route import Z

ROOT = Path(__file__).resolve().parents[1]


def mesh_signatures(path):
    # The plate builder copies mesh XML (including support paint) verbatim
    # apart from namespace prefixes. Placement lives outside the mesh.
    with ZipFile(path) as archive:
        model = ET.fromstring(archive.read("3D/3dmodel.model"))
    return [sha256(ET.tostring(mesh)).digest() for mesh in model.findall(".//{*}mesh")]


def check_piglet_plates(folder):
    expected = [
        mesh_signatures(folder / f"Piglet-{part}.3mf")[0]
        for part in ("Display", "Back")
    ]
    for name in ("Piglet-PLA.3mf", "Piglet-PLA-106.3mf"):
        assert mesh_signatures(folder / name)[:2] == expected, (
            f"{name} has stale shells or support paint. "
            "Run python Source/piglet_plate.py --both"
        )


def project(path, min_width=140):
    with ZipFile(path) as archive:
        model = ET.fromstring(archive.read("3D/3dmodel.model"))
    for obj in model.findall(".//{*}mesh"):
        vertices = np.array(
            [[float(v.attrib[k]) for k in "xyz"] for v in obj.find("{*}vertices")]
        )
        if np.ptp(vertices[:, 0]) < min_width:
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
    # Check both v1.0 engravings on each half, including mixed and MMU plates.
    # Project the triangles 0.6 mm inside the sole onto XZ. Their areas in
    # mm² distinguish the two model codes and the two nickname/version pairs.
    sole_y = lo[1] if display else hi[1]
    floors = mesh.triangles[
        np.all(abs(abs(mesh.triangles[:, :, 1] - sole_y) - 0.6) < 0.001, axis=1)
    ]
    expected = (64.766, 48.807) if mini else (125.065, 88.853)
    foot = 19 if mini else 26
    for side, area in zip((-1, 1), expected):
        x = hi[0] - (68 if mini else 99) + side * 1.25 * foot
        mark = floors[np.all(abs(floors[:, :, 0] - x) < 0.72 * foot, axis=1)]
        assert abs(tm.triangles.area(mark).sum() - area) < 0.02, (path, x)
        assert np.all(abs(mark[:, :, 2] - 1.25 * foot) < 0.23 * foot), path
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
        origin = hi[0] - (68 if mini else 99)
        seat = 36 if mini else 51
        for dx in (-speaker.HALF, speaker.HALF):
            for dz in (-speaker.HALF, speaker.HALF):
                for dr, depth in ((-0.05, speaker.DEPTH), (0.05, 0)):
                    hit, _, _ = mesh.ray.intersects_location(
                        [[origin + dx + speaker.BORE / 2 + dr, bottom - dz, -1]],
                        [[0, 0, 1]],
                        multiple_hits=False,
                    )
                    assert len(hit) == 1 and abs(hit[0, 2] - seat - depth) < 0.05, (
                        path,
                        dx,
                        dz,
                        hit,
                    )
        x = origin + amp.X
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


def check_accessories():
    """Reject an old 30.5 mm strap, a shallow trial or a plate with plastic pilots."""
    folder = ROOT / "One"
    for name, height in [
        ("Seat", 16.4),
        ("Adapter", 5 + speaker.ADAPTER_BOSS),
        ("Strap", speaker.STRAP_LENGTH),
    ]:
        reference = tm.load(folder / "Print" / (name + ".stl"))
        assert reference.is_volume and reference.body_count == 1
        assert abs(reference.extents[2] - height) < 0.01, name
        if name != "Strap":
            # The STL exporter centres the mesh, with a small XY offset.
            centres = (
                [(x, 0) for x in (-28, 28)]
                if name == "Adapter"
                else [
                    (x, z)
                    for x in (-speaker.HALF, speaker.HALF)
                    for z in (-speaker.HALF, speaker.HALF)
                ]
            )
            for xy in centres:
                radius = np.linalg.norm(
                    reference.vertices[:, :2] - reference.bounds.mean(axis=0)[:2] - xy,
                    axis=1,
                ).min()
                assert abs(radius - speaker.BORE / 2) < 0.01, (name, xy, radius)
        for plate in [name] if name == "Seat" else [name, "Eyes-Speaker"]:
            path = folder / "PrusaSlicer" / f"Piggy-{plate}.3mf"
            matches = [
                m
                for m in project(path, 60)
                if np.allclose(m.extents, reference.extents, atol=0.01)
            ]
            assert (
                len(matches) == 1 and abs(matches[0].volume - reference.volume) < 0.05
            ), (name, plate)
        print(name, "matched print and plates", flush=True)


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
        if path.name in ("Piglet-PLA.3mf", "Piglet-PLA-106.3mf"):
            assert count == 2, path
        elif "Display" in path.name or "Back" in path.name:
            assert count == 1, path


if __name__ == "__main__":
    check_piglet_plates(ROOT / "Piglet/PrusaSlicer")
    check_accessories()
    for folder in ("Piglet", "One"):
        verify(ROOT / folder)
