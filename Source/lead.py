"""Static assembled lead and axial clearance for a slim 90 degree USB-C plug."""

from pig import box


def plug(C, y, stroke=0):
    return box(C + 62 + stroke / 2, y + 3, 8.598, 14 + stroke, 13.4, 11.6).union(
        box(C + 64 + stroke / 2, y + 12, 8.598, 7 + stroke, 7, 7)
    )
