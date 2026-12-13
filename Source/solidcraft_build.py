"""Write a SolidCraft 0.61 command script to stdout. See One/README.md."""

import argparse
import json
import math
from pathlib import Path

import speaker_mount as speaker

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
# Accept the original command line for existing build scripts.
parser.add_argument("size", nargs="?", choices=["B"], help=argparse.SUPPRESS)
parser.add_argument("variant", nargs="?", choices=["one"], help=argparse.SUPPRESS)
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
parser.add_argument(
    "--wide-cradle",
    action="store_true",
    help="Build only the interchangeable, shim-adjustable camera carrier",
)
parser.add_argument(
    "--pupil", action="store_true", help="Build the standalone black eye insert"
)
parser.add_argument(
    "--bolt-grille",
    action="store_true",
    help="Space the vents around the full mascot outline for MMU printing",
)
parser.add_argument(
    "--piglet",
    action="store_true",
    help="P1 ROBOTECHY — Piglet with ESP32-S3-Touch-LCD-2",
)
parser.add_argument(
    "--yingayou", action="store_true", help="Standalone YINGAYOU-106 tray"
)
args = parser.parse_args()
if args.yingayou and any(
    (args.piglet, args.wide_cradle, args.pupil, args.finish_only, args.bolt_grille)
):
    parser.error("The 106 tray is a separate part shared by both sizes")
mini = args.piglet
if mini and not args.finish_only:
    args.bolt_grille = True
if mini and (args.wide_cradle or args.pupil):
    parser.error("Use the dedicated OV5640 cradle and shared pupil")
if args.bolt_grille and (args.pupil or args.wide_cradle or args.finish_only):
    parser.error("The lightning grille requires a shell build")
if args.pupil and (args.wide_cradle or args.finish_only):
    parser.error("The pupil is a standalone part")
if args.finish_only and args.wide_cradle:
    parser.error("Choose either the full assembly finishing pass or the wide cradle")
metadata = json.loads(
    (ROOT / ("Piglet" if mini else "One") / "design.json").read_text()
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
        if mini and t < 1:
            # Full shoulders leave material behind the four screw heads.
            radius = (1 - 0.1 * t**2 - 0.9 * t**6) ** 0.25
        pts = []
        for i in range(40):
            a = math.tau * i / 40
            x, z = math.cos(a), math.sin(a)
            n = 2.7 if mini else 2.52
            r = radius * (abs(x) ** n + abs(z) ** n) ** (-1 / n)
            pts.append([f"LengthRadius*{x * r:.10f}", f"HeightRadius*{-z * r:.10f}"])
        cmd("sketch.spline.fit_point", points=pts, periodic=True)
        finish()
    loft("Body", "Display", "new", sections)


def character():
    param("SnoutRadius", N)
    param("EyeRadius", E)
    param("FootScale", F)
    param("PupilRadius", 5)
    param("NostrilRadius", 4.6 if mini else 5.4)
    param("SpeakerBore", speaker.BORE)
    param("TailHeight", 8.598)
    tip = 1.205 if mini else 1.115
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
            ["-Depth*.73", f"HeightRadius*{tip}"],
            ["-Depth*.73", "HeightRadius*.46"],
        ],
        True,
    )
    extrude("Folded ear", "Ear", "new", 10, taper="-9 deg")
    # Pick the nine edges of the tapered prism before the ear meets the flank.
    ear = [(-D * 0.19, H * 0.55), (-D * 0.73, H * tip), (-D * 0.73, H * 0.46)]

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
    centre = [ex, ey, ez]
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
    cyl(
        "Nostril",
        "Display",
        "cut",
        "X",
        ["-LengthRadius-10", -8 if mini else -9, 0],
        "NostrilRadius",
        5,
    )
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


def tray_parameters(y106=False):
    for key, value in (
        ("SocketSetback", 4),
        ("WingSpan", 25.6),
        ("WingHeight", 10.8 if y106 else 9.4),
        ("WingDepth", 5.6 if y106 else 6.6),
        ("RootDepth", 2.5),
        ("RootWidth", 18.4 if y106 else 19.4),
        ("NeckWidth", 16.4 if y106 else 15.6),
        ("NeckHeight", 11.4 if y106 else 10.8),
        ("PlugWidth", 18),
        ("PlugHeight", 11),
    ):
        param(key, value)


def socket_tail():
    """Two identical open trays, one turned over around the socket axis."""
    tray_parameters()
    face = "LengthRadius-SocketSetback"
    sketch("Shroud outline", "YZ", face)
    cmd(
        "sketch.rectangle.rounded",
        p0=["-PlugWidth/2", "TailHeight-PlugHeight/2"],
        p1=["PlugWidth/2", "TailHeight+PlugHeight/2"],
        radius=4,
    )
    finish()
    cmd(
        "solid.extrude",
        name="Detachable lead access",
        distance="SocketSetback+1",
        operation="cut",
        targets=["Display", "Back"],
    )
    # Keep the shell interface independent of the purchased connector.
    for body in ("Display", "Back"):
        box(
            body + " socket stem",
            body,
            "cut",
            [37 if mini else 55, -9, "TailHeight-6.5"],
            face + ("-51" if mini else "-69"),
            18,
            13,
        )
        box(
            body + " tray seat",
            body,
            "cut",
            [face + "-14.5", -17.25, "TailHeight-8.75"],
            14.5,
            34.5,
            17.5,
        )
    box(
        "Loop return",
        "Back",
        "cut",
        [26 if mini else 38, -1, "TailHeight-11"],
        20,
        5,
        16,
    )

    open_trays(face, (("Lower", -8.5, 0.098), ("Upper", 0, 17.098)))


def open_trays(face, bodies):
    def slot(body, name, start, length, w, h):
        box(
            body + " " + name,
            body,
            "cut",
            [start, f"-{w}/2", f"TailHeight-{h}/2"],
            length,
            w,
            h,
        )

    mouth = face + "-2.4"
    wing = mouth + "-WingDepth"
    for tray, offset, bed in bodies:
        box(
            tray + " blank",
            tray,
            "new",
            [face + "-14.3", -17, f"TailHeight+({offset})"],
            14.1,
            34,
            8.5,
        )
        slot(
            tray,
            "neck",
            face + "-15",
            "12.6-WingDepth-RootDepth",
            "NeckWidth",
            "NeckHeight",
        )
        slot(tray, "root", wing + "-RootDepth", "RootDepth", "RootWidth", "NeckHeight")
        slot(tray, "flange", wing, "WingDepth", "WingSpan", "WingHeight")
        # Continue into the seat to admit a plug even with a thin flange.
        slot(tray, "plug", mouth + "-2", 5, "PlugWidth", "PlugHeight")
        cmd("appearance.assign", bodies=[tray], color="#454d67")
        cmd("body.print_face", body=tray, point=[L - 12, 0, bed])


def piglet_display():
    """Landscape USB to the right. Dimensions from the S3 2-C STEP."""
    for part in ("Display", "Back"):
        cmd("appearance.assign", bodies=[part], color="#ff779c")
    for key, value in (
        ("ScreenX", C),
        ("GlassWidth", 58.8),
        ("GlassHeight", 37.1),
        ("GlassGap", 0.45),
        ("Recess", inset),
        ("MountPitchX", 42.2),
        ("MountPitchZ", 29),
        ("MountHole", 2.4),
        ("MountHead", 4),
        ("MountWeb", 2.3),
        ("DriverBore", 4.9),
    ):
        param(key, value)
    glass = "-Depth+Recess"
    # Seat the 1.1 mm glass lip, leaving the exposed edges free of pressure.
    rect("Board passage", "-Depth-2", "ScreenX", 52.4, 36, 1.0)
    extrude("Through window", "Display", "cut", "Depth+4")
    for name, offset, gap in (
        ("Glass outline", "-8.65", "GlassGap"),
        ("Inner bezel", "+0.25", "GlassGap"),
        ("Outer bezel", "-10", "GlassGap+10.25"),
    ):
        rect(
            name,
            glass + offset,
            "ScreenX",
            f"GlassWidth+2*({gap})",
            f"GlassHeight+2*({gap})",
            "2.6+" + gap,
        )
        if name == "Glass outline":
            extrude("Glass seat", "Display", "cut", 10)
    loft("Flared bezel", "Display", "cut", ["Inner bezel", "Outer bezel"])
    # Cavity beneath board for the extension service loop and flex coupler.
    box("Cable bay", "Display", "cut", [-48, -26, -28.5], 96, 27, 57)
    box("Elbow travel", "Display", "cut", [24.75, glass + "+1.5", -7.5], 23, 52, 15)
    box("Tail return", "Display", "cut", [33, -14, -4], 16, 15, 21)
    socket_tail()
    shell_joints([(x, z) for x in [-35, 35] for z in [-35.5, 35.5]])
    seat = glass + "+9.7"
    for i, (x, z) in enumerate(
        [
            (x, z)
            for x in ("ScreenX+0.21-MountPitchX/2", "ScreenX+0.21+MountPitchX/2")
            for z in ("-MountPitchZ/2", "MountPitchZ/2")
        ],
        1,
    ):
        # A short gusset ending outside the header row. Rise from the
        # edge of the rear wiring cavity at 60 degrees to the bed.
        sign = "-" if z.startswith("-") else ""
        box(
            f"Standoff web {i}",
            "Display",
            "join",
            [x + "-2.95", seat, -29 if sign else z],
            5.9,
            "Depth-Recess-9.7",
            14.5,
        )
        cyl(
            f"Standoff {i}",
            "Display",
            "join",
            "Y",
            [x, seat, z],
            2.95,
            "Depth-Recess-9.7",
        )
        sketch(f"Rib angle {i}", "YZ", x + "-3.1")
        line(
            [
                [1, sign + "28.5"],
                [-3, sign + "28.5"],
                [-34, sign + "10.6"],
                [1, sign + "10.6"],
            ],
            True,
        )
        extrude(f"Rib slope {i}", "Display", "cut", 6.2)
        head = seat + "+MountWeb"
        profile = f"M2 seat {i}"
        sketch(profile, "XY", z)
        line(
            [
                [x, seat + "-1"],
                [x + "+MountHole/2", seat + "-1"],
                [x + "+MountHole/2", head + "-(MountHead-MountHole)/2"],
                [x + "+DriverBore/2", head + "+(DriverBore-MountHead)/2"],
                [x + "+DriverBore/2", 1],
                [x, 1],
            ],
            True,
        )
        finish()
        cmd(
            "solid.revolve",
            name=f"M2 countersink {i}",
            sketch=profile,
            axis={"origin": [x, 0, z], "dir": [0, 1, 0]},
            angle=360,
            **op("cut", "Display"),
        )


def piglet_camera():
    """Keep the 10 mm pupil. A wider lens and flex need their own insert."""

    def block(n, body, mode, a, b, c, d, e, f):
        box(n, body, mode, [a, c, e], b - a, d - c, f - e)

    for name, dims in [
        ("Cradle entry", (-59.8, -46.5, ey - 7.1, 1, ez - 6.8, ez + 6.8)),
        ("Camera seat", (-68.3, -53.5, ey - 6.85, ey + 6.85, ez - 6.8, ez + 6.8)),
        ("Flex throat", (-63.5, -46.5, ey - 7.6, 1, 7, ez - 6.6)),
        ("Coupler bay", (-61.5, -47, ey - 8.1, 1, -12, 10)),
        ("Ribbon space", (-50, -41, -30, 1, -10, 10)),
    ]:
        block(name, "Display", "cut", *dims)
    cyl("Open pupil", "Display", "cut", "X", [-75.5, ey, ez], 5, 9)
    block(
        "Sensor carrier",
        "Cradle",
        "new",
        -68.05,
        -60.05,
        ey - 6.5,
        ey + 6.5,
        ez - 6.45,
        ez + 6.45,
    )
    block(
        "Head and flex",
        "Cradle",
        "cut",
        -63.32,
        -58.5,
        ey - 4.65,
        ey + 4.65,
        ez - 7,
        ez + 4.65,
    )
    sketch("Piglet optics", "XY", ez)
    line(
        [
            [-69.5, ey],
            [-69.5, ey + 4.85],
            [-65.5, ey + 4.85],
            [-64.9, ey + 4.25],
            [-61.5, ey + 4.25],
            [-61.5, ey],
        ],
        True,
    )
    finish()
    cmd(
        "solid.revolve",
        name="Lens clearance",
        sketch="Piglet optics",
        axis={"origin": [-68.05, ey, ez], "dir": [1, 0, 0]},
        angle=360,
        **op("cut", "Cradle"),
    )
    block(
        "Camera lock", "Key", "new", -59.5, -46.8, ey - 6.7, -0.3, ez - 6.45, ez + 6.45
    )
    round_edges("Key lead-in", "Key", [[-59.5, ey - 6.7, ez]], 1.6)
    cmd("appearance.assign", bodies=["Cradle"], color="#263249")
    cmd("appearance.assign", bodies=["Key"], color="#4695dc")
    cmd("body.print_face", body="Cradle", point=[-68.05, ey + 5.6, ez])
    cmd("body.print_face", body="Key", point=[-46.8, ey, ez])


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
    param("MountWeb", 3)  # Standoff to top face of the countersunk screw
    param("MountHead", 4.7)
    param("RibStart", 17)
    param("WindowHeight", 63.4)
    param("USBTravel", 7)
    param("BoltSpan", 70)
    param("BoltDrop", 37)
    panel = "Display"
    for part in (panel, "Back"):
        cmd("appearance.assign", bodies=[part], color="#ff779c")
    rect("PCB opening", "-Depth-2", "ScreenX+1.25", 109.5, "WindowHeight", 1.2)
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
    socket_tail()
    fasteners = [
        (x, z) for x in ["-BoltSpan/2", "BoltSpan/2"] for z in ["-BoltDrop", "BoltDrop"]
    ]
    shell_joints(fasteners)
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
        # Trim just the part inside the window. Y is negative print height.
        sign = "-" if z.startswith("-") else ""
        edge = sign + "WindowHeight/2"
        toe = sign + "(MountPitchZ/2-6)"
        sketch(f"Rib angle {i}", "YZ", x + "-5.4")
        line(
            [
                [1, edge],
                ["-RibStart", edge],
                ["-RibStart-(WindowHeight/2-MountPitchZ/2+6)*1.732050808", toe],
                [1, toe],
            ],
            True,
        )
        extrude(f"60 degree rib {i}", panel, "cut", 10.8)
        # A 90 degree cone runs all the way to the tool bore. No flat ledge.
        head = y + "+MountWeb"
        section = f"Display screw profile {i}"
        sketch(section, "XY", z)
        line(
            [
                [x, y + "-1"],
                [x + "+MountHole/2", y + "-1"],
                [x + "+MountHole/2", head + "-(MountHead-MountHole)/2"],
                [x + "+DriverBore/2", head + "+(DriverBore-MountHead)/2"],
                [x + "+DriverBore/2", 1],
                [x, 1],
            ],
            True,
        )
        finish()
        cmd(
            "solid.revolve",
            name=f"Display countersink {i}",
            sketch=section,
            axis={"origin": [x, 0, z], "dir": [0, 1, 0]},
            angle=360,
            **op("cut", panel),
        )


def camera(wide=False):
    # Position the cradle and key at the nominal pupil.
    param("LensRadius", 4.2 if wide else 4.0)
    param("SensorWidth", 10.4 if wide else 9.1)
    param("HeadDepth", 2.07)
    rear = -87.75

    def block(n, body, mode, a, b, c, d, e, f):
        box(n, body, mode, [a, c, e], b - a, d - c, f - e)

    if not wide:
        cheek = -91.65
        for name, dims in [
            ("Cradle entry", (-86.3, -73, ey - 7.1, 1, ez - 6.8, ez + 6.8)),
            ("Camera seat", (-94.8, -80, ey - 6.85, ey + 6.85, ez - 6.8, ez + 6.8)),
            ("Key throat", (cheek, -76, ey - 8.1, 1, 12, ez - 6.6)),
            ("Coupler bay", (cheek, -49, ey - 8.1, 1, -18, 14)),
            ("Ribbon space", (-73, -49, -46, 1, -18, 14)),
        ]:
            block(name, "Display", "cut", *dims)
    carrier = "CradleWide" if wide else "Cradle"
    block(
        "Sensor carrier",
        carrier,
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
        carrier,
        "cut",
        [f"{rear}-HeadDepth", f"{ey}-SensorWidth/2", ez - 7],
        "3+HeadDepth",
        "SensorWidth",
        "7+SensorWidth/2",
    )
    # The head seats on its corners. Widen towards the pupil with a 45°
    # transition so the outer face can print flat without an internal ledge.
    sketch("Sight line", "XY", ez)
    line(
        [
            [-96, ey],
            [-96, f"{ey}+LensRadius+0.8"],
            [-91.7, f"{ey}+LensRadius+0.8"],
            [-90.9, f"{ey}+LensRadius"],
            [-88, f"{ey}+LensRadius"],
            [-88, ey],
        ],
        True,
    )
    finish()
    cmd(
        "solid.revolve",
        name="Lens aperture",
        sketch="Sight line",
        axis={"origin": [-94.55, ey, ez], "dir": [1, 0, 0]},
        angle=360,
        **op("cut", carrier),
    )
    # Two flush lands for a strip of thin tape during handling. Keep the
    # original upper and lower rail ends to limit forward/backward movement.
    block("Tape lands", carrier, "cut", rear, -85, ey - 7, ey + 7, ez - 3, ez + 3)
    if wide:
        engrave(carrier, ["OVADJ", "5647"], 0.6, "XY", ez + 6.05, (-90.55, ey), 0.4)
        cmd("appearance.assign", bodies=[carrier], color="#365c72")
        cmd("body.print_face", body=carrier, point=[-94.55, ey + 5.75, ez])
        return
    block("Camera lock", "Key", "new", -86, -73.3, ey - 6.7, -0.3, ez - 6.45, ez + 6.45)
    # A rounded leading corner cams over the foam on the sensor. The flat
    # follows it without a lip that could hook the foam during withdrawal.
    round_edges("Key lead-in", "Key", [[-86, ey - 6.7, ez]], 1.6)
    cmd("appearance.assign", bodies=["Cradle"], color="#263249")
    cmd("appearance.assign", bodies=["Key"], color="#4695dc")
    cmd("body.print_face", body="Cradle", point=[-94.55, ey + 5, ez])
    cmd("body.print_face", body="Key", point=[-73.3, ey, ez])


def inside_audio():
    # All seats are measured back from the same internal mounting plane.
    param("FixingPitch", speaker.PITCH)
    param("WellRadius", 42)
    param("EarSpan", 65)
    param("EarRound", 5)
    param("GrilleWeb", 4.5)
    width, pitch = (2.9, 4.3) if args.bolt_grille else (2.45, 4.05)
    param("SlotWidth", width)
    param("SlotPitch", pitch)
    seat = "Depth-13"
    back = "Back"
    screws = [
        (x, z)
        for x in ("-FixingPitch/2", "FixingPitch/2")
        for z in ("-FixingPitch/2", "FixingPitch/2")
    ]
    cyl("Inside speaker bay", back, "cut", "Y", [0, -1, 0], "WellRadius", seat + "+1")
    # Allow squarer speaker ears without thinning the whole circular wall.
    rect("Speaker corners", -1, 0, "EarSpan", "EarSpan", "EarRound")
    extrude("Frame clearance", back, "cut", seat + "+1")
    cyl("Cone clearance", back, "cut", "Y", [0, -1, 0], 30.1, "Depth-GrilleWeb+1")
    for i, (x, z) in enumerate(screws, 1):
        cyl(
            f"M3 speaker insert {i}",
            back,
            "cut",
            "Y",
            [x, seat + "-1", z],
            "SpeakerBore/2",
            speaker.DEPTH + 1,
        )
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
        if args.bolt_grille:
            from flash import grille_gap

            gap = grille_gap(row, pitch, width)
        intervals = (
            [("-" + length, length)]
            if not gap
            else [("-" + length, gap[0]), (gap[1], length)]
        )
        for a, b in intervals:
            cmd("sketch.slot.center_to_center", p0=[a, z], p1=[b, z], width="SlotWidth")
    extrude("Through vents", back, "cut", "GrilleWeb+3")
    # Opening the left edge into the speaker well gives both leads a straight
    # exit. The posts project from the floor towards the seam.
    import amplifier as amp

    param("AmpSeat", amp.SEAT)
    param("AmpPost", amp.POST)
    param("AmpPilot", amp.PILOT)
    box(
        "MAX98357A bay and wire exit",
        back,
        "cut",
        [35, -1, -25.2],
        26.5,
        "AmpSeat+AmpPost+1",
        20.4,
    )
    for i, z in enumerate(amp.CENTRES, 1):
        cyl(
            f"Amplifier standoff {i}",
            back,
            "join",
            "Y",
            [amp.X, "AmpSeat", z],
            amp.RADIUS,
            "AmpPost+0.5",
        )
        cyl(
            f"M2 heat insert {i}",
            back,
            "cut",
            "Y",
            [amp.X, "AmpSeat-1", z],
            "AmpPilot",
            amp.DEPTH + 1,
        )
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
        # Move 3 mm of the old spacer onto the plate for the same M3
        # insert. Retain the driver stack height and clear the USB neck.
        cyl(
            f"Spacer {i}",
            strap,
            "join",
            "Y",
            [x, seat + "-35.5", 0],
            speaker.STRAP_RADIUS,
            speaker.STRAP_LENGTH,
        )
        cyl(f"Strap screw {i}", strap, "cut", "Y", [x, seat + "-36.5", 0], 1.8, 33)
        boss = seat + f"-{5 + speaker.ADAPTER_BOSS}"
        cyl(
            f"Strap boss {i}",
            plate,
            "join",
            "Y",
            [x, boss, 0],
            4.55,
            speaker.ADAPTER_BOSS + 0.5,
        )
        cyl(
            f"M3 strap insert {i}",
            plate,
            "cut",
            "Y",
            [x, boss + "-1", 0],
            "SpeakerBore/2",
            7 + speaker.ADAPTER_BOSS,
        )
    cmd("body.print_face", body=plate, point=[0, D - 13, 25])
    cmd("body.print_face", body=strap, point=[0, D - 48.5, 0])
    cmd("appearance.assign", bodies=[plate, strap], color="#506e93")


# Simple closed outlines keep the part IDs editable without a font install.
# Coordinates run left to right, top to bottom on a 3 x 5 grid.
GLYPHS = {
    "B": (
        "0,0 2.4,0 3,0.6 3,2.1 2.6,2.5 3,2.9 3,4.4 2.4,5 0,5",
        "1,1 1,2 2,2 2,1",
        "1,3 1,4 2,4 2,3",
    ),
    "C": ("0,0 3,0 3,1 1,1 1,4 3,4 3,5 0,5",),
    "H": ("0,0 1,0 1,2 2,2 2,0 3,0 3,5 2,5 2,3 1,3 1,5 0,5",),
    "I": ("0,0 3,0 3,1 2,1 2,4 3,4 3,5 0,5 0,4 1,4 1,1 0,1",),
    "L": ("0,0 1,0 1,4 3,4 3,5 0,5",),
    "P": ("0,0 3,0 3,3 1,3 1,5 0,5", "1,1 1,2 2,2 2,1"),
    "T": ("0,0 3,0 3,1 2,1 2,5 1,5 1,1 0,1",),
    "Y": ("0,0 1,0 1,1.6 1.5,2.1 2,1.6 2,0 3,0 3,2 2,3 2,5 1,5 1,3 0,2",),
    ".": ("1,4 2,4 2,5 1,5",),
    "S": ("0,0 3,0 3,1 1,1 1,2 3,2 3,5 0,5 0,4 2,4 2,3 0,3",),
    "M": ("0,0 1,0 2,1.6 3,0 4,0 4,5 3,5 3,1.8 2,3.4 1,1.8 1,5 0,5",),
    " ": (),
    "A": ("0,0 3,0 3,5 2,5 2,3 1,3 1,5 0,5", "1,1 1,2 2,2 2,1"),
    "D": ("0,0 2,0 3,1 3,4 2,5 0,5", "1,1 1,4 2,4 2,1"),
    "J": ("2,0 3,0 3,5 0,5 0,3 1,3 1,4 2,4",),
    "R": ("0,0 3,0 3,3 2,3 3,5 2,5 1,3 1,5 0,5", "1,1 1,2 2,2 2,1"),
    "E": ("0,0 3,0 3,1 1,1 1,2 3,2 3,3 1,3 1,4 3,4 3,5 0,5",),
    "O": ("0,0 3,0 3,5 0,5", "1,1 1,4 2,4 2,1"),
    "V": ("0,0 1,0 1.5,3 2,0 3,0 2,5 1,5",),
    "G": ("0,0 3,0 3,1 1,1 1,4 2,4 2,3 1.5,3 1.5,2 3,2 3,5 0,5",),
    "F": ("0,0 3,0 3,1 1,1 1,2 3,2 3,3 1,3 1,5 0,5",),
    "0": ("0,0 3,0 3,5 0,5", "1,1 1,4 2,4 2,1"),
    "1": ("0,1 1,0 2,0 2,4 3,4 3,5 0,5 0,4 1,4 1,1",),
    "3": ("0,0 3,0 3,5 0,5 0,4 2,4 2,3 0,3 0,2 2,2 2,1 0,1",),
    "4": ("0,0 1,0 1,2 2,2 2,0 3,0 3,5 2,5 2,3 0,3",),
    "5": ("0,0 3,0 3,1 1,1 1,2 3,2 3,5 0,5 0,4 2,4 2,3 0,3",),
    "6": ("0,0 3,0 3,1 1,1 1,2 3,2 3,5 0,5", "1,3 1,4 2,4 2,3"),
    "7": ("0,0 3,0 3,1 1,5 0,5 2,1 0,1",),
    "8": ("0,0 3,0 3,5 0,5", "1,1 1,2 2,2 2,1", "1,3 1,4 2,4 2,3"),
    "9": ("0,0 3,0 3,5 0,5 0,4 2,4 2,3 0,3", "1,1 1,2 2,2 2,1"),
}
# Open counters join the centres to the rest of the first layer.
STENCIL = {
    "0": ("0,0 3,0 3,5 0,5 0,3 1,3 1,4 2,4 2,1 1,1 1,2 0,2",),
    "6": (
        "0,0 3,0 3,1 1,1 1,2 3,2 3,3.15 2,3.15 2,3 1,3 1,4 2,4 2,3.85 3,3.85 3,5 0,5",
    ),
    "8": (
        "0,0 3,0 3,3.15 2,3.15 2,3 1,3 1,4 2,4 2,3.85 3,3.85 3,5 0,5 0,1.85 1,1.85 1,2 2,2 2,1 1,1 1,1.15 0,1.15",
    ),
    "9": (
        "0,0 3,0 3,5 0,5 0,4 2,4 2,3 0,3 0,1.85 1,1.85 1,2 2,2 2,1 1,1 1,1.15 0,1.15",
    ),
}


def engrave(body, rows, pitch, plane, offset, centre, depth=0.6, *, sole=False):
    title = body + " " + "".join(rows)
    sketch(title + " outline", plane, offset)
    for j, row in enumerate(rows):
        for i, letter in enumerate(row):
            glyphs = (
                STENCIL
                if not sole and body in ("Back", "Strap") and letter in STENCIL
                else GLYPHS
            )
            for loop in glyphs[letter]:
                points = []
                for vertex in loop.split():
                    x, y = map(float, vertex.split(","))
                    u = (4 * i + x - (4 * len(row) - 1) / 2) * pitch
                    if "M" in row:
                        u += (0.5 if i > row.index("M") else -0.5) * pitch
                    if row in ("OVREF", "OVADJ"):
                        u += 0.3 if i >= 2 else -0.3
                    v = (6 * j + y - (6 * len(rows) - 1) / 2) * pitch
                    a, b = centre
                    if sole:
                        # Looking up at the soles with the snout on the left.
                        points.append([a + u, b + v])
                    elif body == "Tray106":
                        points.append([a + u, b - v])
                    elif plane == "XY":
                        points.append([a + v, b + u])
                    else:
                        points.append([a + u, -b + v])
                line(points, True)
    extrude(title, body, "cut", depth + 0.2)


def sole_marks():
    # Version belongs to the printable enclosure, independent of the board generation.
    model = metadata["case_code"]
    name = metadata["case_name"].upper()
    version = "V" + metadata["case_version"]
    for body, side in (("Display", -1), ("Back", 1)):
        for x, rows in ((-1.25, [model, "ROBOTECHY"]), (1.25, [name, version])):
            engrave(
                body,
                rows,
                F * 0.04,
                "XY",
                -H - 3.2,
                (F * x, side * F * 1.25),
                depth=0.6,
                sole=True,
            )


def markings():
    sole_marks()
    # XZ looks into the open shell. Avoid the gasket, screw seats and strap pad.
    engrave("Back", ["GF0668 SM66"], 1, "XZ", -0.2, (0, 47 if mini else 52))
    engrave("Adapter", ["3968"], 1.2, "XZ", "Depth-18.2", (0, 31))
    engrave("Strap", ["3968"], 1.2, "XZ", "Depth-48.7", (0, 0))
    if mini:
        engrave("Cradle", ["OVREF", "5640"], 0.6, "XY", ez + 6.05, (-64.05, ey), 0.4)
        return
    engrave("Cradle", ["OVREF", "5647"], 0.6, "XY", ez + 6.05, (-90.55, ey), 0.4)


def build():
    form()
    character()
    if mini:
        piglet_display()
    else:
        display()
    inside_audio()
    if mini:
        piglet_camera()
    else:
        camera()
    markings()
    for body in ["Display", "Back"]:
        cmd("body.print_face", body=body, point=[0, 0, -49 if mini else -52])


def finish_design(wide=False):
    cmd("browser.visibility", folder="sketches", visible=False)
    views = (
        [("Sensor", -1.1), ("Lens", 2.1)]
        if wide
        else [("Display side", 0.60), ("Back", 2.54)]
    )
    for name, yaw in views:
        cam = {
            "target": [-90.55, ey, ez] if wide else [-5, 0, 0],
            "yaw": yaw,
            "pitch": 0.58 if wide else 0.32,
            "distance": 35 if wide else 345,
            "fov": 0.79,
            "up": "z",
        }
        cmd("view.save", name=name, camera=cam)
        if name in ("Display side", "Lens"):
            cmd("view.set_home", camera=cam)
    cmd("body.print_faces")


def pupil():
    param("PupilDiameter", 9.6)
    param("PupilDepth", 4)
    param("PupilRound", 0.9)
    cyl("Pupil blank", "Pupil", "new", "Z", [0, 0, 0], "PupilDiameter/2", "PupilDepth")
    round_edges("Soft front edge", "Pupil", [[4.8, 0, 4]], "PupilRound")
    cmd("appearance.assign", bodies=["Pupil"], color="#141720")
    cmd("body.print_face", body="Pupil", point=[0, 0, 0])
    cmd("body.print_faces")
    cmd(
        "view.set_home",
        camera={
            "target": [0, 0, 2],
            "yaw": 0.7,
            "pitch": 0.55,
            "distance": 18,
            "fov": 0.79,
            "up": "z",
        },
    )


def tray106():
    # Same assembly datum as One/Tray.step. Piglet translates this part by -31 mm.
    param("LengthRadius", L)
    param("TailHeight", 8.598)
    tray_parameters(y106=True)
    open_trays("LengthRadius-SocketSetback", (("Tray106", -8.5, 0.098),))
    engrave("Tray106", ["106"], 0.6, "XY", 7.998, (87.75, 14.9), 0.6)
    cmd("browser.visibility", folder="sketches", visible=False)
    cmd("body.print_faces")
    cmd(
        "view.set_home",
        camera={
            "target": [87.75, 0, 4],
            "yaw": 0.65,
            "pitch": 0.85,
            "distance": 55,
            "fov": 0.79,
            "up": "z",
        },
    )


if __name__ == "__main__":
    if args.yingayou:
        tray106()
    elif args.pupil:
        pupil()
    else:
        if args.wide_cradle:
            camera(wide=True)
        elif not args.finish_only:
            build()
        finish_design(args.wide_cradle)
    if args.save:
        cmd("file.save", path=str(args.save.resolve()), cache=args.cache)
    print(json.dumps({"commands": cmds}))
