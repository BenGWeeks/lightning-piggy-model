"""Shared Adafruit 3006 mounting datums in mm. +Y runs into the grille half."""

X = 44.3
Z = -15
SEAT = 15.2
POST = 3.2
RADIUS = 3.2
PILOT = 1.6
DEPTH = 5.6
CENTRES = (Z - 6.35, Z + 6.35)
PCB = 1.57


def orient(board):
    """Turn the terminal towards the speaker. Local pin row lies at X + 13.97."""
    return (
        board.rotate((0, 0, 0), (1, 0, 0), 90)
        .rotate((0, 0, 0), (0, 1, 0), -90)
        .translate((X + 16.51, SEAT, Z - 8.89))
    )


def gauges():
    """Illustrative plug and lead envelopes supplement the pre-terminal STEP."""
    import cadquery as cq

    face = SEAT - PCB
    return {
        "board": cq.Solid.makeBox(
            19.05, 2.58, 17.78, (X - 2.54, SEAT - 2.58, Z - 8.89)
        ),
        "terminal": cq.Solid.makeBox(8, 12, 8, (X - 3, face - 12, Z - 4)),
        "signal row": cq.Solid.makeBox(3, 12, 17.78, (X + 12.47, face - 12, Z - 8.89)),
        "speaker exit": cq.Solid.makeBox(9, 3, 6, (X - 12, face - 4, Z - 3)),
    }
