"""Shared geometry for the USB and supplier fit checks, in millimetres."""

import cadquery as q

W = q.Workplane


def box(x, y, z, l, d, h):
    return W().box(l, d, h).translate((x, y, z))


def Y(x, y, z, l, r):
    return W("XZ", origin=(x, y, z)).circle(r).extrude(-l)


# From Waveshare drawing and the four SMTSO-M2_5-4ET parts in the 20260411 STEP.
# The hole pattern is offset 2.25 mm towards the USB edge of the glass.
def mounts(C):
    return [(C + dx, z) for dx in (-43.75, 48.25) for z in (-25, 25)]
