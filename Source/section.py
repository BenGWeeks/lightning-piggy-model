"""Section from exported Classic prints at the centre of the upper USB port."""

from pathlib import Path

import numpy as np
import trimesh as tm
from shapely.geometry import LineString

root = Path(__file__).resolve().parents[1]
out = [
    """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 580">
<rect width="900" height="580" rx="22" fill="#151c35"/>
<style>text{font-family:system-ui,sans-serif;fill:#f9f7ff;font-size:16px}.cap{font-size:13px;letter-spacing:1.5px;fill:#f9abbf;font-weight:bold}.label{font-size:15px;font-weight:600}.note{font-size:14px;fill:#c4cfee}</style>
<text x="38" y="38" class="cap">B  /  CLASSIC     •     TOP SECTION THROUGH USB-C</text>
<g transform="translate(367 303) scale(3.14 -3.14)">"""
]
for name, sign, fill in [("Display", -1, "#fcb1c2"), ("Back", 1, "#de839f")]:
    m = tm.load(root / "P4" / "B-Classic" / (name + ".stl"))
    m.apply_transform(tm.transformations.rotation_matrix(sign * -np.pi / 2, [1, 0, 0]))
    s = m.section([0, 0, 1], [0, 0, 8.598])
    paths = []
    for e in s.entities:
        pts = e.discrete(s.vertices)[:, :2]
        assert np.linalg.norm(pts[0] - pts[-1]) < 1e-4
        pts = np.asarray(LineString(pts).simplify(0.04).coords)
        paths.append("M" + " ".join(f"{x:.3f},{y:.3f}" for x, y in pts) + "Z")
    out.append(
        f'<path fill="{fill}" fill-rule="evenodd" stroke="#141b33" stroke-width=".32" d="{" ".join(paths)}"/>'
    )
out.append("""<rect x="-54.2" y="-59.5" width="114.4" height=".55" fill="#87f4eb"/>
<rect x="-46" y="-58.95" width="102" height="5" fill="#7188a0"/>
<rect x="-46" y="-53.95" width="102.45" height="1.6" fill="#54d2ac"/>
<rect x="50.5" y="-52.35" width="7.45" height="3.54" rx=".6" fill="#eceefa"/>
<rect x="-109.5" y="-15.7" width="10" height="31.4" fill="#615471" rx="1"/>
<path d="M67 -39 V-20 A20 20 0 0 0 87 0 H171" stroke="#ce3168" stroke-width="4.2" fill="none"/>
<path d="M67 -39 V-20 A20 20 0 0 0 87 0 H171" stroke="#ff83b2" stroke-width="2.6" fill="none"/>
<rect x="58" y="-54.88" width="14" height="13.4" rx="1.5" fill="#e42c6b"/>
<rect x="63.5" y="-42.7" width="7" height="7" rx="1" fill="#e42c6b"/>
</g>
<g fill="none" stroke="#fff" stroke-width="1.5"><path d="M575 452 L688 480 H716"/><path d="M593 323 L617 261 H713"/><path d="M685 304 L725 343 H741"/></g>
<g fill="#fff"><circle cx="575" cy="452" r="3"/><circle cx="593" cy="323" r="3"/><circle cx="685" cy="304" r="3"/></g>
<text x="723" y="250" class="label">20 mm bend</text><text x="723" y="271" class="note">Inside the pig</text>
<text x="749" y="347" class="label">5.3 mm exit</text><text x="749" y="368" class="note">On the split</text>
<text x="725" y="477" class="label">90° plug</text><text x="725" y="498" class="note">USB to UART</text>
<text x="211" y="524" class="label">4.3-inch touchscreen</text>
<text x="38" y="560" class="note">The section follows the printed shells. Hardware is simplified and the speaker wire runs below this cut.</text>
</svg>""")
(root / "Renders" / "B-section.svg").write_text("".join(out))
