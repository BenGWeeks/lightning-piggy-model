"""Group steep faces of assembled STL triangles by relative position on the bed."""

import glob
import sys

import numpy as np
import trimesh as tm
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

for p in sorted(sys.argv[1:] or glob.glob("P4/*/*.stl")):
    m = tm.load(p)
    print(p, "volume", m.is_volume, "bounds", m.extents.round(2))
    assert m.is_volume and np.min(m.bounds[0, 2]) > -0.01
    mask = (m.face_normals[:, 2] < -0.75) & (m.triangles_center[:, 2] > 0.25)
    print("Steep area mm2", round(m.area_faces[mask].sum(), 2))
    adj = m.face_adjacency
    i, j = adj[np.all(mask[adj], axis=1)].T
    n, lab = connected_components(
        coo_matrix((np.ones(len(i)), (i, j)), shape=(len(mask), len(mask))),
        directed=False,
    )
    area = np.bincount(lab, weights=mask * m.area_faces)
    for k in np.argsort(-area)[:12]:
        if area[k] < 1:
            break
        pts = m.triangles[lab == k].reshape(-1, 3)
        print(
            round(area[k], 1),
            "mm2",
            ((pts.max(0) + pts.min(0)) / 2).round(2),
            "extent",
            np.ptp(pts, axis=0).round(2),
        )
