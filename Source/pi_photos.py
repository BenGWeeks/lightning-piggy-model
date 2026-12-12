"""Reproduce the rough planar estimates for The Pi Hut SKU 104802.

Listing images 1, 3, 4, 5 at 750 px square. Sampled points approximate
the flex plane. The far head edge is partially hidden and down-weighted.
This assumes 35 mm overall, 16 mm tail and a weak perspective penalty.
The result cannot establish shoulder depth, lens height or bend limits.
"""

import numpy as np
from scipy.optimize import least_squares

# Four views, head start centre estimate, lower head corners, flare start and finish, and terminal corners
photos = np.array(
    [
        [
            [103, 145],
            [140, 287],
            [273, 204],
            [181, 329],
            [317, 236],
            [169, 400],
            [440, 246],
            [441, 657],
            [710, 484],
        ],
        [
            [96, 194],
            [93, 310],
            [216, 256],
            [114, 345],
            [239, 292],
            [87, 402],
            [333, 313],
            [234, 639],
            [487, 538],
        ],
        [
            [623, 101],
            [446, 186],
            [596, 253],
            [405, 229],
            [571, 306],
            [300, 243],
            [593, 388],
            [35, 531],
            [342, 696],
        ],
        [
            [107, 129],
            [158, 274],
            [287, 180],
            [200, 310],
            [331, 222],
            [205, 421],
            [437, 231],
            [488, 676],
            [728, 481],
        ],
    ]
)


def model(p):
    w, h, n, f, stop = p[:5]
    pos = np.array(
        [
            [0, 0],
            [-w / 2, h],
            [w / 2, h],
            [-n / 2, f],
            [n / 2, f],
            [-8, stop],
            [8, stop],
            [-8, 35],
            [8, 35],
        ]
    )
    return pos


def err(p, photo):
    H = np.r_[p[5:], 1].reshape(3, 3)
    pts = np.c_[model(p), np.ones(9)] @ H.T
    return np.r_[
        (
            (pts[:, :2] / pts[:, 2:] - photo)
            * np.array([0.3, 1, 1, 1, 1, 1, 1, 1, 1])[:, None]
        ).ravel(),
        p[11:13] * 900,
    ]


for photo in photos:
    x0 = [8.5, 8.5, 8.5, 11.5, 15]
    x = np.linalg.lstsq(np.c_[model(x0), np.ones(9)], photo, rcond=None)[0].T
    p = least_squares(err, np.r_[x0, x.ravel(), 0, 0], args=(photo,)).x
    print(
        "Head W, H, neck W, flare start and end from lens axis (mm)",
        np.round(np.r_[p[:3], p[3:5] - p[1] / 2], 2),
    )
