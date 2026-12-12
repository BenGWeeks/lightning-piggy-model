"""Write a SolidCraft 0.61 command script to stdout. See One/README.md."""

import argparse
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("size", choices=["A", "B", "C"])
parser.add_argument("variant", choices=["standard", "40", "66", "camera66", "one"])
parser.add_argument(
    "--save",
    type=Path,
    help="Save a native design to a new path when the script is run",
)
parser.add_argument(
    "--cache", action="store_true", help="Include a model cache for faster opening"
)
parser.add_argument(
    "--finish-only",
    action="store_true",
    help="Only set the views and save an existing build",
)
args = parser.parse_args()
size, variant = args.size, args.variant
one = variant == "one"
if size != "B" and variant != "standard":
    parser.error("Rear speakers and camera are only available for Classic")
metadata = (
    json.loads((ROOT / "One" / "design.json").read_text())
    if one
    else json.loads(next((ROOT / "P4").glob(size + "-*/design.json")).read_text())
)
L, H, D, E, F, N, C, inset, front = [
    metadata[k] for k in ("L", "H", "D", "E", "F", "N", "C", "inset", "front")
]
ex, ey, ez = metadata["eye"]
cmds = []


def cmd(op, **kw):
    cmds.append({"command": op, "params": kw})


def param(name, v):
    cmd("parameters.add", name=name, expression=f"{v} mm")


def op(mode, who):
    return dict(
        operation=mode, **({"body_name": who} if mode == "new" else {"targets": [who]})
    )


def cyl(n, who, mode, axis, base, r, h):
    cmd(
        "solid.cylinder",
        name=n,
        axis=axis,
        base=base,
        radius=r,
        height=h,
        **op(mode, who),
    )


def box(n, who, mode, corner, l, w, h):
    cmd(
        "solid.box", name=n, corner=corner, length=l, width=w, height=h, **op(mode, who)
    )


def round_edges(name, body, edges, r):
    cmd(
        "solid.fillet", name=name, body=body, edges=edges, radius=r, tangent_chain=False
    )


def combine(name, body, tools, mode="join"):
    cmd("solid.combine", name=name, target=body, tools=tools, operation=mode)


def sketch(name, plane, offset):
    cmd("sketch.create", name=name, plane=plane, offset=offset)


def finish():
    cmd("sketch.finish")


def extrude(name, body, mode, distance, **kw):
    finish()
    cmd("solid.extrude", name=name, distance=distance, **op(mode, body), **kw)


def line(points, closed=False):
    cmd("sketch.line", points=points, closed=closed)


def arc(p, q, r):
    cmd("sketch.arc.three_point", start=p, through=q, end=r)


def loft(n, body, mode, sections):
    cmd(
        "solid.loft",
        name=n,
        sections=[{"sketch": s} for s in sections],
        **op(mode, body),
    )


def form():
    param("Depth", D)
    param("LengthRadius", L)
    param("HeightRadius", H)
    sections = []
    if one:
        # Smooth nested superellipse sections. The radius is even in Y,
        # with zero slope at the split and a broad shoulder at the glass.
        for t in (
            0,
            0.035,
            0.11,
            0.22,
            0.36,
            0.5,
            0.63,
            0.74,
            0.82,
            0.88,
            0.92,
            0.95,
            0.972,
            0.986,
            0.994,
            0.998,
            1,
        ):
            name = f"Contour{len(sections) + 1}"
            sections.append(name)
            sketch(name, "XZ", f"-Depth*{t}")
            radius = (1 - 0.18 * t**2 - 0.82 * t**4) ** 0.25 if t < 1 else 0.185
            pts = []
            for i in range(40):
                a = math.tau * i / 40
                x, z = math.cos(a), math.sin(a)
                n = 2.52
                r = radius * (abs(x) ** n + abs(z) ** n) ** (-1 / n)
                pts.append(
                    [f"LengthRadius*{x * r:.10f}", f"HeightRadius*{-z * r:.10f}"]
                )
            cmd("sketch.spline.fit_point", points=pts, periodic=True)
            finish()
        loft("Body", "Display", "new", sections)
        return
    # Recover the full untrimmed surface under the window, including the last
    # flat section at v=1. Each section becomes an editable native spline.
    import cadquery as cq

    src = next((ROOT / "P4").glob(size + "-*/Display.step"))
    part = cq.importers.importStep(str(src)).val()
    surface = max(
        (f for f in part.Faces() if f.geomType() == "BSPLINE"), key=lambda f: f.Area()
    )._geomAdaptor()
    positions = [
        0,
        0.023,
        0.064,
        0.128,
        0.2,
        0.32,
        0.46,
        0.60,
        0.73,
        0.84,
        0.92,
        0.97,
        1,
    ]
    if size == "C":
        # Denser around the seam and shoulder of the broader Plump loft.
        positions = [
            0,
            0.012,
            0.032,
            0.065,
            0.103,
            0.15,
            0.22,
            0.30,
            0.40,
            0.50,
            0.60,
            0.70,
            0.78,
            0.85,
            0.91,
            0.95,
            0.98,
            1,
        ]
    for t in positions:
        name = f"Contour{len(sections) + 1}"
        sections.append(name)
        y = surface.Value(0, t).Y()
        sketch(name, "XZ", f"-Depth*{abs(y) / D:.10f}")
        points = []
        for i in range(32):
            # Equal angular samples round the normalized outline keep the
            # profile correspondence stable through the loft.
            a = math.tau * i / 32
            x0 = surface.Value(0, t).X()
            z0 = surface.Value(0.25, t).Z()
            lo, hi = 0, 1
            for _ in range(40):
                u = (lo + hi) / 2
                x, _, z = surface.Value(u, t).Coord()
                if math.atan2(z / z0, x / x0) % math.tau < a:
                    lo = u
                else:
                    hi = u
            points.append([f"LengthRadius*{x / L:.10f}", f"HeightRadius*{-z / H:.10f}"])
        cmd("sketch.spline.fit_point", points=points, periodic=True)
        finish()
    loft("Body", "Display", "new", sections)


def character():
    param("SnoutRadius", N)
    if variant == "standard":
        param("SpeakerRadius", 14.5)
    param("EyeRadius", E)
    param("FootScale", F)
    param("PupilRadius", 5)
    param("NostrilRadius", 5.4)
    param("Pilot", 1.3)
    param("TailRadius", 2.65)
    param("TailHeight", 8.598)
    cyl("Nose", "Snout", "new", "X", ["-LengthRadius-9", 0, 0], "SnoutRadius", 32)
    round_edges("Nose edge", "Snout", [[front, 0, N]], 3)
    box("Split snout", "Snout", "cut", [-145, 0, -42], 110, 45, 84)
    combine("Attach snout", "Display", ["Snout"])
    sketch("Sole", "XY", "-HeightRadius-3")

    def footpt(x, y):
        return [f"FootScale*{x / 20}", f"FootScale*{y / 20}"]

    points = [
        (-38.301, 0),
        (-39.33, -7.765),
        (-42.32, -15),
        (-25, -45),
        (-5, -25),
        (0, -20),
        (5, -25),
        (25, -45),
        (42.32, -15),
        (39.86, -7.7),
        (38.87, 0),
    ]
    for i in range(0, 10, 2):
        arc(
            footpt(*points[i]) if not i else f"a{i // 2}.end",
            footpt(*points[i + 1]),
            footpt(*points[i + 2]),
        )
    line(["a5.end", "a1.start"])
    extrude("Round toes", "Feet", "new", "HeightRadius*0.55+3")
    round_edges(
        "Sole fillet",
        "Feet",
        [[x * F / 20, y * F / 20, -H - 3] for x, y in points[1::2]],
        1.25,
    )
    combine("Attach feet", "Display", ["Feet"])
    sketch("Ear fold", "YZ", "-LengthRadius*0.52")
    line(
        [
            ["-Depth*.19", "HeightRadius*.55"],
            ["-Depth*.73", "HeightRadius*1.115"],
            ["-Depth*.73", "HeightRadius*.46"],
        ],
        True,
    )
    extrude("Folded ear", "Ear", "new", 10, taper="-9 deg")
    # Pick the nine edges of the tapered prism before the ear meets the flank.
    ear = [(-D * 0.19, H * 0.55), (-D * 0.73, H * 1.115), (-D * 0.73, H * 0.46)]

    def normal(i):
        u, v = ear[i]
        p, q = ear[(i + 1) % 3]
        return ((v - q) / math.hypot(p - u, q - v), (p - u) / math.hypot(p - u, q - v))

    def endpt(i):
        a, b = normal(i - 1), normal(i)
        t = 10 * math.tan(math.radians(9)) / (1 + a[0] * b[0] + a[1] * b[1])
        return [ear[i][j] + t * (a[j] + b[j]) for j in range(2)]

    edgepts = []
    for i in range(3):
        for x, pts in (
            (-L * 0.52, ear),
            (-L * 0.52 + 10, [endpt(j) for j in range(3)]),
        ):
            edgepts.append([x] + [(a + b) / 2 for a, b in zip(pts[i], pts[i - 1])])
        edgepts.append(
            [-L * 0.52 + 5] + [(a + b) / 2 for a, b in zip(ear[i], endpt(i))]
        )
    round_edges("Ear fillet", "Ear", edgepts, 1.5)
    combine("Attach ear", "Display", ["Ear"])
    centre = (
        [ex, ey, ez]
        if one
        else ["-LengthRadius*.747", "-Depth*.455", "HeightRadius*.389"]
    )
    cmd(
        "solid.sphere",
        name="Eye",
        center=centre,
        radius="EyeRadius",
        **op("join", "Display"),
    )
    cyl(
        "Pupil recess",
        "Pupil",
        "new",
        "X",
        [f"{centre[0]}-EyeRadius-3", *centre[1:]],
        "PupilRadius",
        10,
    )
    round_edges("Pupil edge", "Pupil", [[ex - E + 7, ey, ez + 5]], 1.3)
    combine("Cut pupil", "Display", ["Pupil"], "cut")
    if variant == "standard":
        for n, x, r, h in [
            ("Sound chamber", 2.5, "SpeakerRadius", 7),
            ("Rim land", 9, 12.8, 3),
            ("Speaker seat", 11.4, "SpeakerRadius", 6.7),
        ]:
            cyl(n, "Display", "cut", "X", [f"-LengthRadius-9+{x}", 0, 0], r, h)
        box(
            "Lead space",
            "Display",
            "cut",
            ["-LengthRadius+6.4", -2.8, -25.2],
            11.6,
            5.6,
            13.2,
        )
        box("Lead bend", "Display", "cut", ["-LengthRadius+11", -3.5, -17], 7, 7, 18)
        box(
            "Lead channel",
            "Display",
            "cut",
            ["-LengthRadius+9", -3.5, -3],
            "LengthRadius-39",
            7,
            6,
        )
    cyl(
        "Nostril",
        "Display",
        "cut",
        "X",
        ["-LengthRadius-10", -9, 0],
        "NostrilRadius",
        5,
    )
    if not one:
        sketch("Coin recess", "YZ", -12)
        line(
            [
                [0, "HeightRadius-4.8"],
                [-10, "HeightRadius+5.2"],
                [10, "HeightRadius+5.2"],
            ],
            True,
        )
        extrude("Blind coin slot", "Display", "cut", 34)
    cmd("solid.mirror", bodies=["Display"], plane="XZ")
    cmd("body.rename", body="Display (2)", name="Back")


def rect(name, offset, x, w, h, r):
    sketch(name, "XZ", offset)
    cmd(
        "sketch.rectangle.rounded",
        p0=[f"{x}-({w})/2", f"-({h})/2"],
        p1=[f"{x}+({w})/2", f"({h})/2"],
        radius=r,
    )


def shell_joints(fasteners):
    """Robotechy v19 radial sections. Positive Y runs from the seam to the back."""
    param("InsertBore", 5.8)
    param("InsertDepth", 6)
    param("TipBore", 4.5)
    param("TipDepth", 20)
    param("ShellClearance", 4.75)
    param("HeadDiameter", 8)
    param("HeadPlane", 40)
    param("ToolDiameter", 10)
    # Each step is explicit. The 118 degree drill point is at the blind end.
    # The rear profile has a 90 degree countersink below a flat annular ledge.
    sections = [
        (
            "Display",
            "Insert",
            [
                ("0", 1),
                ("InsertBore/2", 1),
                ("InsertBore/2", "-InsertDepth"),
                ("TipBore/2", "-InsertDepth"),
                ("TipBore/2", "-TipDepth"),
                ("0", "-TipDepth-TipBore*0.30043030951"),
            ],
        ),
        (
            "Back",
            "Countersink",
            [
                ("0", -1),
                ("ShellClearance/2", -1),
                ("ShellClearance/2", "HeadPlane-(HeadDiameter-ShellClearance)/2"),
                ("HeadDiameter/2", "HeadPlane"),
                ("ToolDiameter/2", "HeadPlane"),
                ("ToolDiameter/2", "Depth+3"),
                ("0", "Depth+3"),
            ],
        ),
    ]
    for i, (x, z) in enumerate(fasteners, 1):
        for body, name, profile in sections:
            section = f"{name} profile {i}"
            sketch(section, "XY", z)
            line([[f"{x}+{r}", y] for r, y in profile], True)
            finish()
            cmd(
                "solid.revolve",
                name=f"{name} {i}",
                sketch=section,
                axis={"origin": [x, 0, z], "dir": [0, 1, 0]},
                angle=360,
                **op("cut", body),
            )


def display():
    param("ScreenX", C)
    param("Recess", inset)
    param("GlassWidth", 114.4)
    param("GlassHeight", 66.8)
    param("GlassGap", 0.5)
    param("MountPitchX", 92)
    param("MountPitchZ", 50)
    param("MountHole", 3.1)
    param("DriverBore", 7)
    param("MountWeb", 3)
    param("USBTravel", 7)
    param("BoltSpan", 70)
    param("BoltDrop", 37 if one else 45)
    panel = "Display"
    for part in (panel, "Back"):
        cmd("appearance.assign", bodies=[part], color="#ff779c")
    rect("PCB opening", "-Depth-2", "ScreenX+1.25", 109.5, 63.4, 1.2)
    extrude("Through window", panel, "cut", "Depth+4")

    def glass(name, offset, gap="GlassGap"):
        rect(
            name,
            "-Depth+Recess" + offset,
            "ScreenX",
            f"GlassWidth+2*({gap})",
            f"GlassHeight+2*({gap})",
            "2.1+" + gap,
        )

    glass("Glass outline", "-16.95")
    extrude("Glass seat", panel, "cut", 20)
    glass("Inner bezel", "+1.05")
    glass("Outer bezel", "-13.95", "GlassGap+15")
    loft("Flared bezel", panel, "cut", ["Inner bezel", "Outer bezel"])
    sketch("Elbow profile", "YZ", "ScreenX+53")
    line(
        [
            [f"-Depth+Recess+10.32+({p})", f"TailHeight+({z})"]
            for p, z in [
                (-5.6, -4.5),
                (-2.5, -7.6),
                (80, -7.6),
                (80, 7.6),
                (-2.5, 7.6),
                (-5.6, 4.5),
            ]
        ],
        True,
    )
    extrude("USB plug travel", panel, "cut", "17+USBTravel")
    sketch("Cable path", "XY", "TailHeight-3.25")
    line([["ScreenX+70", -23], ["ScreenX+73", -23]])
    arc("l1.end", ["ScreenX+77", -9], ["ScreenX+89", -3])
    line(["a1.end", ["ScreenX+89", 1], ["ScreenX+70", 1], "l1.start"])
    extrude("Bend relief", panel, "cut", 6.5)
    sketch("Tail clearance", "YZ", "ScreenX+73")
    if one:
        # Flat crown leaves a shoulder behind the sleeve. Both halves print
        # seam down, with a short bridge between the 45 degree corners.
        line(
            [
                [y, f"TailHeight+({z})"]
                for y, z in [
                    ("TailRadius", "TailRadius-1"),
                    ("TailRadius-1", "TailRadius"),
                    ("1-TailRadius", "TailRadius"),
                    ("-TailRadius", "TailRadius-1"),
                    ("-TailRadius", "1-TailRadius"),
                    ("1-TailRadius", "-TailRadius"),
                    ("TailRadius-1", "-TailRadius"),
                    ("TailRadius", "1-TailRadius"),
                ]
            ],
            True,
        )
    else:
        tangent = "TailRadius/sqrt(2)"
        peak = "TailRadius*sqrt(2)"
        upper = "TailHeight+" + tangent
        lower = "TailHeight-" + tangent
        arc(["-" + tangent, upper], [0, "TailHeight+TailRadius"], [tangent, upper])
        line(["a1.end", [peak, "TailHeight"], [tangent, lower]])
        arc("l2.end", [0, "TailHeight-TailRadius"], ["-" + tangent, lower])
        line(["a2.end", ["-" + peak, "TailHeight"], "a1.start"])
    finish()
    cmd(
        "solid.extrude",
        name="Split tail exit",
        distance=62,
        operation="cut",
        targets=[panel, "Back"],
    )
    if one:
        # Split silicone tube wraps the jacket at the end of the bend.
        # Its outer end bears against the step down to the 5.3 mm opening.
        param("GripLength", 8.6)
        param("GripDepth", 3.8)
        param("GripWidth", 9.5)
        for target in (panel, "Back"):
            box(
                target + " sleeve pocket",
                target,
                "cut",
                ["ScreenX+84", "-GripDepth", "TailHeight-GripWidth/2"],
                "GripLength",
                "GripDepth*2",
                "GripWidth",
            )
    fasteners = [
        (x, z)
        for x in ["-BoltSpan/2", "BoltSpan/2"]
        for z in (["-BoltDrop", "BoltDrop"] if one else ["-BoltDrop"])
    ]
    if one:
        shell_joints(fasteners)
    else:
        for i, (x, z) in enumerate(fasteners, 1):
            cyl(f"Pilot {i}", panel, "cut", "Y", [x, -14, z], "Pilot", 15)
            cyl(f"Fastener {i}", "Back", "cut", "Y", [x, -1, z], 1.8, 9)
            cyl(f"Access {i}", "Back", "cut", "Y", [x, 6, z], 4, 90)
    y = "-Depth+Recess+13.15"
    h = "Depth-Recess-13.15"
    columns = ["ScreenX+2.25-MountPitchX/2", "ScreenX+2.25+MountPitchX/2"]
    rows = ["-MountPitchZ/2", "MountPitchZ/2"]
    for i, (x, z) in enumerate([(x, z) for x in columns for z in rows], 1):
        box(
            f"Support {i}",
            panel,
            "join",
            [x + "-5.25", y, z + "-8" if z.startswith("-") else z],
            10.5,
            h,
            8,
        )
        cyl(f"Boss {i}", panel, "join", "Y", [x, y, z], 5.25, h)
        cyl(
            f"Mount {i}",
            panel,
            "cut",
            "Y",
            [x, y + "-1", z],
            "MountHole/2",
            "MountWeb+2",
        )
        cyl(
            f"Counterbore {i}",
            panel,
            "cut",
            "Y",
            [x, y + "+MountWeb", z],
            "DriverBore/2",
            h + "+1",
        )


def audio(large):
    param("CoverRadius", 44 if large else 29.45)
    param("CoverGap", 0.35)
    param("FixingPitch", 52.2 if large else 50.4)
    param("GrillePilot", 1.3)
    param("BasketRadius", 33.3 if large else 21.6)
    param("HarnessRadius", 3.5)
    param("SlotWidth", 2.2)
    param("SlotPitch", 3.8 if large else 3.7)
    param("Plate", 4.4)
    screws = [
        (x, z)
        for x in ["-FixingPitch/2", "FixingPitch/2"]
        for z in (["-FixingPitch/2", "FixingPitch/2"] if large else [0])
    ]
    top = "Depth-Plate"
    cyl("Grille rebate", "Back", "cut", "Y", [0, top, 0], "CoverRadius+CoverGap", 10)
    if large:
        cyl("Speaker flange", "Back", "cut", "Y", [0, top + "-5.6", 0], 42.3, 12)
        cyl(
            "Speaker well",
            "Back",
            "cut",
            "Y",
            [0, top + "-52.6", 0],
            "BasketRadius",
            51,
        )
        rect("Terminal relief", top + "-52.6", 31, 19, 35, 4)
        extrude("Solder tag clearance", "Back", "cut", 50)
    else:
        cyl(
            "Magnet cavity",
            "Back",
            "cut",
            "Y",
            [0, top + "-38.6", 0],
            "BasketRadius",
            42,
        )
        cyl("Pad support", "Back", "join", "Y", [0, top + "-39.6", 0], 8.5, 10)
        for i, x in enumerate([-6.35, 6.35]):
            cyl(f"Amplifier mount {i + 1}", "Back", "cut", "Y", [x, -1, 6.51], 0.85, 8)
    cyl(
        "Wiring passage",
        "Back",
        "cut",
        "Y",
        [30 if large else 17, -1, 0],
        "HarnessRadius",
        25 if large else 41,
    )
    cap = "Grille"
    cyl("Grille plate", cap, "new", "Y", [0, top, 0], "CoverRadius", "Plate")
    if large:
        round_edges("Rolled grille edge", cap, [[44, 69, 0]], 1.4)
    cyl(
        "Rim",
        cap,
        "join",
        "Y",
        [0, top + ("-2.1" if large else "-2"), 0],
        32.4 if large else 20.4,
        2.3 if large else 2.2,
    )
    cyl("Throat", cap, "cut", "Y", [0, top + "-2.6", 0], 30.2 if large else 17.5, 2.6)
    for i, (x, z) in enumerate(screws, 1):
        cyl(
            f"Grille pilot {i}",
            "Back",
            "cut",
            "Y",
            [x, top + "-17", z],
            "GrillePilot",
            13 if large else 18,
        )
        if large:
            cyl(f"Ear pad {i}", cap, "join", "Y", [x, top + "-4.1", z], 3.75, 4.3)
        cyl(
            f"Grille screw {i}", cap, "cut", "Y", [x, top + "-4.6", z], 1.8, "Plate+5.6"
        )
        cyl(f"Screw head {i}", cap, "cut", "Y", [x, "Depth-2.8", z], 3.45, 4)
    rows, r, scale = (7, 29.6, 1.65) if large else (4, 17, 1)
    sketch("Vent rows", "XZ", top + "-1.6")
    for row in range(-rows, rows + 1):
        z = f"SlotPitch*({row})"
        length = f"sqrt(({r}-SlotWidth/2)^2-({z})^2)"
        cmd(
            "sketch.slot.center_to_center",
            p0=["-" + length, z],
            p1=[length, z],
            width="SlotWidth",
        )
    extrude("Horizontal slots", cap, "cut", "Plate+2.6")
    sketch("Lightning mark", "XZ", top)
    line(
        [
            [x * scale, -z * scale]
            for x, z in [
                (-7, 14),
                (1, 14),
                (7, -2),
                (1.3, -2),
                (5, -15),
                (-7, 2),
                (-1, 2),
            ]
        ],
        True,
    )
    extrude("Lightning bolt", cap, "join", "Plate")
    cmd("appearance.assign", bodies=[cap], color="#f74466")
    cmd("body.print_face", body=cap, point=[0, 69, 0])


def camera():
    # Positions in the original Classic cradle and key at the nominal pupil.
    param("LensRadius", 3.4)
    param("SensorWidth", 8.6)

    def block(n, body, mode, a, b, c, d, e, f):
        box(n, body, mode, [a, c, e], b - a, d - c, f - e)

    cheek = -91.65 if one else -92.8
    for name, dims in [
        ("Cradle entry", (-86.3, -73, ey - 7.1, 1, ez - 6.8, ez + 6.8)),
        ("Camera seat", (-94.8, -80, ey - 6.85, ey + 6.85, ez - 6.8, ez + 6.8)),
        ("Key throat", (cheek, -76, ey - 8.1, 1, 12, ez - 6.6)),
        ("Coupler bay", (cheek, -49, ey - 8.1, 1, -18, 14)),
        ("Ribbon space", (-73, -49, -46, 1, -18, 14)),
    ]:
        block(name, "Display", "cut", *dims)
    block(
        "Sensor carrier",
        "Cradle",
        "new",
        -94.55,
        -86.55,
        ey - 6.5,
        ey + 6.5,
        ez - 6.45,
        ez + 6.45,
    )
    box(
        "Flex slot",
        "Cradle",
        "cut",
        [-92.95, f"{ey}-SensorWidth/2", ez - 7],
        7.95,
        "SensorWidth",
        11.3,
    )
    cyl("Lens aperture", "Cradle", "cut", "X", [-96, ey, ez], "LensRadius", 6)
    block("Camera lock", "Key", "new", -86, -73.3, ey - 6.7, -0.3, ez - 6.45, ez + 6.45)
    block(
        "Pad recess", "Key", "cut", -87, -84.9, ey - 4.6, ey + 4.6, ez - 4.6, ez + 4.6
    )
    cmd("appearance.assign", bodies=["Cradle"], color="#263249")
    cmd("appearance.assign", bodies=["Key"], color="#4695dc")
    cmd("body.print_face", body="Cradle", point=[-94.55, ey + 5, ez])
    cmd("body.print_face", body="Key", point=[-73.3, ey, ez])


def inside_audio():
    # All seats are measured back from the same internal mounting plane.
    param("FixingPitch", 52.2)
    param("WellRadius", 42)
    param("GrilleWeb", 4.5)
    param("SlotWidth", 2.45)
    param("SlotPitch", 4.05)
    seat = "Depth-13"
    back = "Back"
    screws = [
        (x, z)
        for x in ("-FixingPitch/2", "FixingPitch/2")
        for z in ("-FixingPitch/2", "FixingPitch/2")
    ]
    cyl("Inside speaker bay", back, "cut", "Y", [0, -1, 0], "WellRadius", seat + "+1")
    cyl("Cone clearance", back, "cut", "Y", [0, -1, 0], 30.1, "Depth-GrilleWeb+1")
    for i, (x, z) in enumerate(screws, 1):
        cyl(f"Inside pilot {i}", back, "cut", "Y", [x, seat + "-1", z], "Pilot", 10)
    # Integral louvres leave the lightning silhouette in the parent wall.
    # Z is reversed in an XZ sketch, +X points left from the rear.
    sketch("Lightning grille", "XZ", "Depth-GrilleWeb-1")
    for row in range(-6, 7):
        z = f"SlotPitch*({row})"
        length = f"sqrt((29.55-SlotWidth/2)^2-({z})^2)"
        gap = {
            -5: (-1.5, 10),
            -4: (-3, 8),
            -3: (-5, 6),
            -2: (-7, 4),
            -1: (-9, 2),
            0: (-11, 10),
            1: (-3, 8),
            2: (-5, 6),
            3: (-7, 3),
            4: (-8, 0),
            5: (-9, -5),
        }.get(row)
        intervals = (
            [("-" + length, length)]
            if not gap
            else [("-" + length, gap[0]), (gap[1], length)]
        )
        for a, b in intervals:
            cmd("sketch.slot.center_to_center", p0=[a, z], p1=[b, z], width="SlotWidth")
    extrude("Through vents", back, "cut", "GrilleWeb+3")
    box("Optional amplifier pocket", back, "cut", [37, -1, -28], 29, 13, 25)
    for i, x in enumerate([46.15, 58.85], 1):
        cyl(f"Optional amp pilot {i}", back, "cut", "Y", [x, 11, -8.49], 0.85, 8)
    # Optional 40 mm driver. Four identical fixing positions, plus a
    # magnet strap with a footprint clear of the 40 mm frame.
    plate = "Adapter"
    cyl("Small speaker baffle", plate, "new", "Y", [0, seat + "-5", 0], 41, 5)
    cyl("Locating rim", plate, "join", "Y", [0, seat + "-7.6", 0], 22.6, 3)
    cyl("Frame pocket", plate, "cut", "Y", [0, seat + "-8", 0], 20.65, 3)
    cyl("Small throat", plate, "cut", "Y", [0, seat + "-9", 0], 17.5, 11)
    for i, (x, z) in enumerate(screws, 1):
        cyl(f"Baffle hole {i}", plate, "cut", "Y", [x, seat + "-6", z], 1.8, 7)
    strap = "Strap"
    box("Magnet bridge", strap, "new", [-28, seat + "-35.5", -5], 56, 4, 10)
    for i, x in enumerate([-28, 28], 1):
        cyl(f"Spacer {i}", strap, "join", "Y", [x, seat + "-35.5", 0], 4.55, 30.5)
        cyl(f"Strap screw {i}", strap, "cut", "Y", [x, seat + "-36.5", 0], 1.8, 33)
        cyl(f"Strap pilot {i}", plate, "cut", "Y", [x, seat + "-6", 0], 1.3, 5.6)
    cmd("body.print_face", body=plate, point=[0, 51, 25])
    cmd("body.print_face", body=strap, point=[0, 15.5, 0])
    cmd("appearance.assign", bodies=[plate, strap], color="#506e93")


def build():
    form()
    character()
    display()
    if variant.endswith(("66", "40")):
        audio(variant.endswith("66"))
    if one:
        inside_audio()
    if one or variant.startswith("camera"):
        camera()
    for body in ["Display", "Back"]:
        cmd("body.print_face", body=body, point=[0, 0, -52])


def finish_design():
    cmd("browser.visibility", folder="sketches", visible=False)
    for name, yaw in [("Display side", 0.60), ("Back", 2.54)]:
        cam = {
            "target": [-5, 0, 0],
            "yaw": yaw,
            "pitch": 0.32,
            "distance": 345,
            "fov": 0.79,
            "up": "z",
        }
        cmd("view.save", name=name, camera=cam)
        if name == "Display side":
            cmd("view.set_home", camera=cam)
    cmd("body.print_faces")
    if args.save:
        cmd("file.save", path=str(args.save.resolve()), cache=args.cache)


if __name__ == "__main__":
    if not args.finish_only:
        build()
    finish_design()
    print(json.dumps({"commands": cmds}))
