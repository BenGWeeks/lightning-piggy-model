"""Section the current assembly STLs through the pupil for the camera guide."""

import json
from pathlib import Path

import trimesh as tm

root = Path(__file__).resolve().parents[1]
_, ey, ez = json.loads((root / "One/design.json").read_text())["eye"]
meshes = {
    k: tm.load(root / ".vendor/One" / f"{k}.stl") for k in ("Display", "Cradle", "Key")
}


def section(part, side=False):
    normal = (0, 1, 0) if side else (0, 0, 1)
    cut = meshes[part].section(plane_origin=[0, ey, ez], plane_normal=normal)
    paths = []
    # Stitch line and arc fragments at their shared section vertices.
    pending = [list(e.points) for e in cut.entities]
    while pending:
        loop = pending.pop()
        while loop[0] != loop[-1]:
            i = next(
                i for i, edge in enumerate(pending) if loop[-1] in (edge[0], edge[-1])
            )
            edge = pending.pop(i)
            if loop[-1] != edge[0]:
                edge.reverse()
            loop.extend(edge[1:])
        ring = cut.vertices[loop]
        x = -ring[:, 0]
        y = ez - ring[:, 2] if side else -ring[:, 1]
        paths.append("M" + " ".join(f"{i:.3f},{j:.3f}" for i, j in zip(x, y)) + "Z")
    return f'<path class="{part}" fill-rule="evenodd" d="{"".join(paths)}"/>'


def sensor(y):
    return f"""<g transform="translate(0 {y})">
      <rect x="87.75" y="-4.25" width="2.07" height="8.50" fill="#083836"/>
      <rect x="89.82" y="-3.6" width="1.95" height="7.2" fill="#13dcc0"/>
      <rect x="91.77" y="-2.75" width=".5" height="5.5" fill="#8affe5"/>
      <rect x="87.65" y="{-6.5 if y else -2.5}" width=".1" height="{13 if y else 5}" fill="#ffe786"/>
      <rect x="86" y="-2.5" width="1.65" height="5" fill="#ded9fa"/>
    </g>"""


out = [
    """<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="965" viewBox="0 0 1440 965">
<title>Fitting the optional eye camera in the display half</title>
<desc>Three horizontal slices through the eye show the loaded cradle entering the seam then moving towards the snout. The key fills the slot behind it. A vertical slice shows the flex leaving below the sensor.</desc>
<defs>
<style>
text{font:21px DejaVu Sans,sans-serif;fill:#e8f4ff}
.title{font-weight:bold;font-size:27px}
.note{font-size:18px;fill:#c1d6f4}
.Display{fill:#ff93ad}.Cradle{fill:#7892b6}.Key{fill:#419df6}
.move{fill:none;stroke:#ffd575;stroke-width:5;marker-end:url(#arrow)}
</style>
<marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse">
<path d="M0 0L10 5L0 10Z" fill="#ffd575"/></marker>
<clipPath id="crop"><rect x="25" y="138" width="420" height="352" rx="12"/></clipPath>
<clipPath id="side"><rect x="34" y="611" width="490" height="290" rx="12"/></clipPath>
</defs>
<rect width="1440" height="965" rx="22" fill="#081c39"/>
<text x="36" y="50" class="title">Display half   /   Optional eye camera</text>
<text x="1400" y="50" text-anchor="end" class="note">Section at lens height    ·    Snout to the right   →</text>
<path d="M480 83V545 M960 83V545 M35 570H1405" stroke="#385673" stroke-width="2"/>"""
]
for i, (title, caption) in enumerate(
    [
        ("1   Slide in from the seam", "Load the lens facing the snout."),
        ("2   Slide 9 mm to the snout", "Line up the lens with the pupil."),
        ("3   Slide the key in", "Close the back to trap the key."),
    ]
):
    # Positive screen X points towards the snout. The seam is at the top.
    out.append(f"""<g transform="translate({480 * i} 0)">
    <text x="32" y="107" class="title">{title}</text>
    <text x="32" y="530">{caption}</text>
    <g clip-path="url(#crop)">
    <rect x="25" y="138" width="420" height="352" fill="#112d50"/>
    <g transform="translate(-426 158) scale(8)">
    {section("Display")}""")
    if i == 2:
        out.append(section("Key"))
    else:
        out.append(f'<g opacity=".32">{section("Cradle")}</g>')
    out.append(
        f'<g transform="translate({-9 if i < 2 else 0} {-21 if i == 0 else 0})">{section("Cradle")}{sensor(-ey)}</g></g>'
    )
    out.append(
        '<path d="M25 158H445" stroke="#fff" stroke-dasharray="6 6" stroke-width="2"/>'
    )
    if i == 0:
        out.append(
            '<path d="M226 315V435" class="move"/><text x="38" y="188" style="fill:#321933">Seam</text>'
        )
    elif i == 1:
        out.append('<path d="M269 409H332" class="move"/>')
    else:
        out.append(
            '<path d="M211 186V294" class="move"/><path d="M320 409H445" stroke="#13dcc0" stroke-width="3" stroke-dasharray="6 5"/>'
        )
    out.append("</g></g>")
out.append(f"""<g clip-path="url(#side)">
<rect x="34" y="611" width="490" height="290" fill="#112d50"/>
<g transform="translate(-351 677) scale(7.2)">
{section("Display", True)}{section("Key", True)}{section("Cradle", True)}
{sensor(0)}
<path d="M87.85 4.25V20.8" fill="none" stroke="#ffb343" stroke-width=".8"/>
<rect x="84.6" y="17.4" width="4.4" height="13" rx=".3" fill="#287865"/>
<path d="M93 0H109" stroke="#13dcc0" stroke-width=".3" stroke-dasharray=".6 .45"/>
</g></g>
<text x="41" y="938" class="note">Vertical section · ribbon towards the feet</text>
<text x="560" y="627" class="title">What holds the camera?</text>
<rect x="560" y="655" width="22" height="22" fill="#7892b6"/>
<text x="603" y="674">The 9.1 mm slot cradles the head. The flex exits below.</text>
<rect x="560" y="699" width="22" height="22" fill="#13dcc0"/>
<text x="603" y="718">Seat the rigid corners. Keep the Ø8 mm bore clear of the lens.</text>
<rect x="560" y="743" width="22" height="22" fill="#ded9fa"/>
<text x="603" y="762">Tape across the two rails. Centre soft foam on the rigid back.</text>
<rect x="560" y="787" width="22" height="22" fill="#419df6"/>
<text x="603" y="806">Slide the key in rounded edge first, flat face against the foam.</text>
<rect x="560" y="831" width="22" height="22" fill="#ffb343"/>
<text x="603" y="850">Connect the coupler first and guide it with the cradle.</text>
<text x="560" y="906" class="note">Pink shell, cradle and key are sections of the current CAD.</text>
<text x="560" y="937" class="note">3.5-inch camera outline and trial coupler. Verify the 4.3-inch kit before use.</text>
</svg>""")
(root / "Renders/One-eye.svg").write_text("\n".join(out))
