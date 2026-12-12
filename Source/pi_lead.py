"""Trial centreline only for the Mini camera's 76 mm extension."""

import numpy as np
import trimesh as tm
from check_camera_leads import check_board, length
from pi_mini import OUT, P, U
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq


def route(peak):
    start = np.linspace([-23.51, -46.85, 0], [-28.51, -46.85, 0], 21)
    end = P + np.linspace(22.05, 17.05, 21)[:, None] * U
    knots = [start[-1], [-47, peak, -6], [-58, -31, -11.4], end[0]]
    spline = CubicSpline(
        [0, 1, 1.6, 2], knots, bc_type=((1, [-32, 0, 0]), (1, -U * 16))
    )
    return np.vstack([start[:-1], spline(np.linspace(0, 2, 301)), end[1:]])


if __name__ == "__main__":
    peak = brentq(lambda p: length(route(p)) - 70, -34, -2)
    curve = route(peak)
    panel = tm.load(OUT / "DisplayMini.stl")
    panel.apply_transform(tm.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
    d = tm.proximity.closest_point(panel, curve)[1]
    print(
        "Free length and minimum centreline distance to display shell",
        length(curve),
        d.min(),
    )
    assert (
        abs(length(curve) - 70) < 0.001
        and d.min() > 4.1
        and not panel.contains(curve).any()
    )
    check_board([curve])
    np.savetxt(
        OUT / "Lead76.csv",
        curve,
        fmt="%.3f",
        header="x_mm,y_mm,z_mm",
        delimiter=",",
        comments="",
    )
