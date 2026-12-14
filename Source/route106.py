"""Check the 238 mm flexible section of the YINGAYOU drawing. Local meshes required."""

import itertools
from pathlib import Path

import numpy as np
import trimesh as tm
from panel_route import route
from scipy.interpolate import BSpline
from scipy.spatial import cKDTree
from vtkmodules.util.numpy_support import numpy_to_vtk, numpy_to_vtkIdTypeArray
from vtkmodules.vtkCommonCore import reference, vtkPoints
from vtkmodules.vtkCommonDataModel import (
    vtkCellArray,
    vtkPolyData,
    vtkStaticCellLocator,
)

ASSETS = Path(__file__).resolve().parents[1] / ".vendor"
# Clamped cubic control points in Piglet assembly coordinates, from the elbow
# to the tail. End tangents follow the two strain reliefs.
CONTROL = [
    [34.5, -20.13, -0.0],
    [34.5, -16.13, 0.0],
    [35.3316, -8.8158, -2.9288],
    [34.2755, -2.8248, -13.377],
    [25.5975, -3.2544, -24.9089],
    [7.2904, -3.1742, -25.4107],
    [-2.7752, -3.4904, -12.4491],
    [-15.3423, -6.9112, -10.9617],
    [-24.7666, -7.8768, -17.1735],
    [-36.4365, -2.9153, -17.9957],
    [-51.1859, -3.4465, -5.6171],
    [-52.8018, -13.4721, 6.7405],
    [-41.671, -19.718, 16.3464],
    [-26.7391, -19.5104, 15.6006],
    [-16.0027, -31.291, 7.108],
    [-1.6335, -32.5173, 7.3866],
    [8.4848, -24.3646, 9.8094],
    [10.0746, -10.7669, 12.0308],
    [15.4238, -2.8276, 9.0573],
    [22.3, -0.0, 8.598],
    [26.3, -0.0, 8.598],
]


def jacket(mini):
    if mini:
        knots = np.r_[np.zeros(3), np.linspace(0, 1, len(CONTROL) - 2), np.ones(3)]
        curve = BSpline(knots, CONTROL, 3)
        p = curve(np.linspace(0, 1, 1201))
    else:
        # Female moulding runs 35 mm inwards from the 92.3 mm face.
        p = np.array(list(route(241.7)))
        p[-1, 0] = 57.3
        p = np.vstack(
            [
                np.linspace(
                    a, b, max(2, int(np.ceil(np.linalg.norm(b - a) / 0.49)) + 1)
                )[:-1]
                for a, b in itertools.pairwise(p)
            ]
            + [p[-1:]]
        )
    d = np.diff(p, axis=0)
    ds = np.linalg.norm(d, axis=1)
    radius = (ds[1:] + ds[:-1]) / (
        2 * np.linalg.norm(np.diff(d / ds[:, None], axis=0), axis=1) + 1e-16
    )
    print("Length, min radius, max step", ds.sum(), radius.min(), ds.max(), flush=True)
    assert abs(ds.sum() - 238) < 0.05 and radius.min() > 14.99 and ds.max() < 0.5
    assert np.allclose(p[-1], (26.3 if mini else 57.3, 0, 8.598))
    # Avoid the cable crossing itself in a tight loop.
    length = np.r_[0, ds.cumsum()]
    pairs = cKDTree(p).query_pairs(5.5, output_type="ndarray")
    assert np.max(np.abs(np.diff(length[pairs], axis=1))) < 6
    return p


def obstacles(mini, *, only=None):
    """Load only the requested obstacles, or the complete route by default."""

    def selected(name):
        return only is None or name in only

    folder = ASSETS / ("Piglet" if mini else "One")

    def load(name):
        return tm.load(name.with_suffix(".stl"), process=False)

    for key in ("Display", "Back", "Cradle", "Key", "Adapter"):
        if not selected(key):
            continue
        yield key, load(folder / key)
    for key in ("3968", "GF0668", "Amplifier"):
        if not selected(key):
            continue
        m = load(ASSETS / "One" / key)
        if mini and key != "Amplifier":
            m.apply_translation((0, -15, 0))
        yield key, m
    if mini:
        for key in ("bits", "headers", "board", "glass"):
            if not selected(key):
                continue
            m = load(folder / key)
            m.apply_transform(
                [[0, -1, 0, -1.49], [0, 0, -1, -40.4], [1, 0, 0, 0], [0, 0, 0, 1]]
            )
            yield key, m
        if selected("S3 insulated wire exit"):
            for x, z, w in [(15.45, 15.24, 5.38), (1.48, -15.24, 7.92)]:
                yield (
                    "S3 insulated wire exit",
                    tm.creation.box((w, 23, 2.9)).apply_translation([x, -22.76, z]),
                )
        if selected("camera"):
            yield "camera", load(folder / "Camera")
        if not (selected("Strap106") or selected("spaced strap")):
            return
        strap = load(ASSETS.parent / "One/Print/Strap106")
        strap.apply_transform(
            [[1, 0, 0, 0], [0, 0, 1, 0.5], [0, -1, 0, 0], [0, 0, 0, 1]]
        )
        if selected("Strap106"):
            yield "Strap106", strap
        if selected("spaced strap"):
            yield "spaced strap", strap.copy().apply_translation([0, -1.8, 0])
    else:
        if selected("Strap"):
            yield "Strap", load(folder / "Strap")
        for key in ("glass", "pcb", "posts", "pins", "silver", "nylon", "chip"):
            if not selected(key):
                continue
            m = load(ASSETS / key)
            m.apply_transform(
                [[0, 1, 0, 3], [0, 0, -1, -55], [-1, 0, 0, 0], [0, 0, 0, 1]]
            )
            yield key, m


def clearance(mesh, p):
    points = vtkPoints()
    points.SetData(numpy_to_vtk(np.asarray(mesh.vertices), deep=True))
    cells = vtkCellArray()
    cells.SetData(
        3,
        numpy_to_vtkIdTypeArray(
            np.ascontiguousarray(mesh.faces.ravel(), dtype=np.int64), deep=True
        ),
    )
    poly = vtkPolyData()
    poly.SetPoints(points)
    poly.SetPolys(cells)
    loc = vtkStaticCellLocator()
    loc.SetDataSet(poly)
    loc.BuildLocator()
    distances = []
    cell, sub, d = reference(0), reference(0), reference(0.0)
    for q in p:
        loc.FindClosestPoint(q, [0.0, 0.0, 0.0], cell, sub, d)
        distances.append(d.get())
    return np.sqrt(distances)


if __name__ == "__main__":
    for mini in (True, False):
        p = jacket(mini)
        name = "Piglet" if mini else "Daddy"
        for key, m in obstacles(mini):
            distances = clearance(m, p)
            print(
                name,
                key,
                round(distances.min(), 3),
                p[distances.argmin()].round(2),
                flush=True,
            )
            assert distances.min() > 2.75
        np.savetxt(ASSETS / "Tray106" / (name + ".csv"), p, delimiter=",", fmt="%.4f")
