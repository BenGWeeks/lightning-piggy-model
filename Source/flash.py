"""Shared mascot outline in millimetres, viewed from outside either face."""

# https://lightningpiggy.com/images/mascot-head.png with printable blunt tips.
FLASH = [
    (0.6, 18.3),
    (14.4, 17.1),
    (7.1, 6.2),
    (14.6, 6.2),
    (14.9, 5.0),
    (-8.1, -17.9),
    (-9.3, -17.6),
    (-4.9, -2.2),
    (-14.3, -2.2),
    (-14.9, -1.1),
]


def grille_gap(row, pitch, width):
    """Return inner slot centre limits in the XZ sketch, or a full-length vent."""
    # The sketch reverses both axes relative to the exterior view. Keep a
    # pink border around the yellow print, including at the round slot caps.
    low = -row * pitch - width / 2 - 0.65
    high = -row * pitch + width / 2 + 0.65
    edges = []
    for (x, z), (u, v) in zip(FLASH, FLASH[1:] + FLASH[:1], strict=True):
        if low <= z <= high:
            edges.append(x)
        for h in (low, high):
            if min(z, v) < h < max(z, v):
                edges.append(x + (u - x) * (h - z) / (v - z))
    if not edges:
        return None
    return -max(edges) - width / 2 - 0.65, -min(edges) + width / 2 + 0.65
