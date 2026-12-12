"""Static assembled lead and axial clearance for a slim 90 degree USB-C plug."""

from math import sqrt

from pig import W, box


def plug(C, y, stroke=0):
    return box(C + 62 + stroke / 2, y + 3, 8.598, 14 + stroke, 13.4, 11.6).union(
        box(C + 64 + stroke / 2, y + 12, 8.598, 7 + stroke, 7, 7)
    )


def lead(C, y):
    z = 8.598
    start = C + 64
    end = C + 84
    path = (
        W("XY", origin=(0, 0, z))
        .moveTo(start, y + 15.5)
        .lineTo(start, -20)
        .threePointArc((end - 20 / sqrt(2), -20 + 20 / sqrt(2)), (end, 0))
        .lineTo(C + 122, 0)
    )
    return W("XZ", origin=(start, y + 15.5, z)).circle(2.1).sweep(path)
