"""Cut through the actual Classic nose and draw the simplified lead path."""

from pathlib import Path

import numpy as np
import trimesh as tm
from shapely.geometry import LineString

root = Path(__file__).resolve().parents[1]
mesh = tm.load(root / "P4/B-Classic/Display.stl")
# Print axes X,Z,-Y. Slice along the red wire at 1 mm from the centre.
profile = mesh.section([0, 0, 1], [0, 0, 1])
paths = []
for e in profile.entities:
    pts = e.discrete(profile.vertices)[:, :2] + [113, 0]
    assert np.linalg.norm(pts[0] - pts[-1]) < 1e-4
    line = LineString(pts).simplify(0.02)
    paths.append("M" + " ".join(f"{x:.2f},{z:.2f}" for x, z in line.coords) + "Z")
(
    root / "Renders/B-nose.svg"
).write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 600">
<title>Classic nose section and speaker wire route</title>
<defs><clipPath id="clip"><rect x="30" y="80" width="425" height="475" rx="12"/></clipPath></defs>
<rect width="960" height="600" fill="#0b1936" rx="22"/>
<g font-family="Arial,sans-serif" fill="#eff4ff"><text x="36" y="51" font-size="27" font-weight="bold">Classic   /   inside the nose</text>
<text x="923" y="51" text-anchor="end" font-size="17" fill="#c7d9ed">Side section   ·   1 mm from the seam</text>
<g clip-path="url(#clip)"><g transform="translate(62 309) scale(8.36 -8.36)">
<path fill="#f49cb6" fill-rule="evenodd" d="{" ".join(paths)}"/>
<path fill="#2a3d60" stroke="#eaf3ff" stroke-width=".2" d="M12 -14H15.8V-8H17.5V8H15.8V14H12Z"/>
<path stroke="#8edadd" stroke-width=".65" d="M12 -12V12"/>
<path stroke="#ffc359" stroke-width="1" fill="none" d="M16.4 -12.5V-19A3.55 3.55 0 0 1 23.5 -19V-4A4 4 0 0 0 27.5 0H49"/>
</g></g>
<g fill="none" stroke="#fff" stroke-width="1.7"><path d="M179 195L292 118H484"/><path d="M400 309H484"/><path d="M229 498L358 461H484"/></g>
<g font-size="22" font-weight="bold"><text x="502" y="125">28 mm driver</text><text x="502" y="310">To the SPK connector</text><text x="502" y="468">Wire relief</text></g>
<g font-size="18" fill="#c7d9ed"><text x="502" y="163">Seat the cone towards the nose, on the left.</text>
<text x="502" y="190">The two nostrils sit either side of this cut.</text>
<text x="502" y="348">Run the pair along the centre channel.</text><text x="502" y="375">Keep the splices inside the display opening.</text>
<text x="502" y="506">Turn the wires gently towards the back</text><text x="502" y="533">without pulling on the speaker terminals.</text></g>
<text x="35" y="582" font-size="15" fill="#c7d9ed">Shell from the print mesh   ·   speaker and wire simplified   ·   pads omitted</text>
</g></svg>""")
