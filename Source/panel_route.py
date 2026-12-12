"""Nominal free jacket path in mm. Shared by the fit check and Blender."""

from math import atan, cos, hypot, pi, sin

Z = 8.598


def route(length=195):
    # Inward elbow to a flat hairpin in the display bay, then two tangent
    # arcs in a tilted plane to return to the socket on the seam.
    rise = hypot(11, 30)
    run = 44
    radius = (run**2 + rise**2) / (4 * rise)
    turn = 2 * atan(rise / run)
    x0 = 56 - run
    x = (15 * pi * 1.5 + 52 + x0 + 2 * radius * turn + 5 - length) / 2
    if not -34 < x < x0:
        raise ValueError("Length outside this routing pattern")

    def arc(angle):
        return (angle * i / 100 for i in range(1, 101))

    yield (67, -26, Z)
    for a in arc(pi / 2):
        yield (52 + 15 * cos(a), -26 + 15 * sin(a), Z)
    yield (x, -11, Z)
    for a in arc(pi):
        yield (x - 15 * sin(a), -11, Z - 15 * (1 - cos(a)))
    yield (x0, -11, Z - 30)
    for a in arc(turn):
        t = radius * (1 - cos(a)) / rise
        yield (x0 + radius * sin(a), -11 * (1 - t), Z - 30 * (1 - t))
    for b in arc(turn):
        a = turn - b
        t = radius * (1 - cos(a)) / rise
        yield (56 - radius * sin(a), -11 * t, Z - 30 * t)
    yield (61, 0, Z)
