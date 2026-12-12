"""Measure deposited support from PrusaSlicer PLA G-code with relative E."""

import argparse
import math
from collections import Counter
from pathlib import Path


def measure(path):
    grams_per_mm = math.pi * (1.75 / 2) ** 2 * 1.24 / 1000
    role = ""
    relative = False
    totals = Counter()
    levels = Counter()
    with path.open() as f:
        for line in f:
            if line.startswith(("M82", "M83")):
                relative = line.startswith("M83")
            elif line.startswith(";TYPE:"):
                role = line[6:].strip()
            elif line.startswith(";Z:"):
                z = float(line[3:])
            elif (
                role.startswith("Support material")
                and line.startswith("G1 ")
                and " E" in line
                and (" X" in line or " Y" in line)
            ):
                assert relative, "Expected relative E distances"
                distance = float(line.split(" E")[1].split()[0])
                if distance > 0:
                    totals[role] += distance * grams_per_mm
                    if role.endswith("interface"):
                        levels[z] += distance * grams_per_mm
    print(
        path.stem,
        "support g",
        round(sum(totals.values()), 2),
        "interface g",
        round(sum(levels.values()), 2),
        "largest interfaces (mm, g)",
        [(z, round(m, 2)) for z, m in levels.most_common(4)],
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("gcode", nargs="+", type=Path)
    for source in parser.parse_args().gcode:
        measure(source)
