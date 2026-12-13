"""Check both backs, the board, insert seats and service access in mm."""

import argparse
from pathlib import Path

import amplifier as amp
import cadquery as cq

ROOT = Path(__file__).resolve().parents[1]


def y(x, start, z, r, h):
    return cq.Solid.makeCylinder(r, h, (x, start, z), (0, 1, 0))


def clear(a, b, tag):
    overlap = sum(p.Volume() for p in a.intersect(b).Solids())
    if abs(overlap) > 0.001:
        raise ValueError((tag, overlap))


def check(path, board):
    parts = cq.importers.importStep(str(path)).val().Solids()
    back = max(parts, key=lambda part: part.Volume() if part.Center().y > 0 else 0)
    assert back.isValid()
    tools = amp.gauges()
    if board is not None:
        tools["Adafruit STEP"] = board
    for label, tool in tools.items():
        for part in parts:
            clear(part, tool, (path, label))
    # No carrier seam or other plastic between the access side and either seat.
    for z in amp.CENTRES:
        x, seat = amp.X, amp.SEAT
        clear(back, y(x, -1, z, 3.1, seat + 1), "insert tool")
        clear(back, y(x, seat, z, amp.PILOT - 0.005, amp.DEPTH - 0.005), "insert bore")
        for h in (0.02, amp.POST - 0.02, amp.DEPTH - 0.02):
            for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                for r in (1.61, 3.18):
                    assert back.isInside((x + dx * r, seat + h, z + dz * r))
        assert back.isInside((x, seat + amp.DEPTH + 0.01, z))
        head = y(x, seat - amp.PCB - 1.7, z, 2, 1.7)
        clear(head, tools["terminal"], "head to terminal")
        clear(y(x, -1, z, 2.25, seat), tools["terminal"], "driver to terminal")
        if board is not None:
            clear(board, head, "pan head")
            clear(
                board, y(x, seat - amp.PCB, z, 1.2, amp.PCB), "M2 shaft plus allowance"
            )
        assert 4 < 6 - amp.PCB < amp.DEPTH - 1
    print(
        path.name,
        "two M2 seats, screw access, terminal, signal row and speaker exit clear",
        flush=True,
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--board", type=Path)
    p.add_argument("--insert", type=Path)
    args = p.parse_args()
    folder = ROOT / ".vendor/One"
    folder.mkdir(parents=True, exist_ok=True)
    board = None
    if args.board:
        board = amp.orient(cq.importers.importStep(str(args.board)).val())
        if not board.exportStl(
            str(folder / "Amplifier.stl"), tolerance=0.025, angularTolerance=0.1
        ):
            raise RuntimeError("Cannot export amplifier mesh")
    if args.insert:
        insert = cq.importers.importStep(str(args.insert)).val()
        b = insert.BoundingBox()
        assert all(
            abs(a - b) < 0.01
            for a, b in zip((b.xlen, b.ylen, b.zlen), (3.6, 3.6, 4), strict=True)
        )
        if not insert.rotate((0, 0, 0), (1, 0, 0), 90).exportStl(
            str(folder / "M2.stl"), tolerance=0.018, angularTolerance=0.12
        ):
            raise RuntimeError("Cannot export insert mesh")
    for path in [
        "Piglet/Piglet.step",
        "One/Piggy.step",
        "One/LED/Back.step",
        "One/LED/BackBolt.step",
        "One/Bolt/Back.step",
        "One/Bolt/BackLED.step",
        "Piglet/Bolt/Back.step",
    ]:
        check(ROOT / path, board)


if __name__ == "__main__":
    main()
