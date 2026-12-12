"""Draw the two candidate paths in plan, in the Classic coordinate frame."""

from pathlib import Path

import numpy as np

dest = Path(__file__).resolve().parents[1] / "Camera"


def points(name):
    path = np.loadtxt(dest / (name + ".csv"), delimiter=",", skiprows=1)
    return " ".join(f"{(x + 107) * 8:.1f},{100 - y * 8:.1f}" for x, y, z in path)


(
    dest / "Extension.svg"
).write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1030 620">
<title>Plan view of the camera extension in Classic</title>
<rect width="1030" height="620" rx="22" fill="#0b1936"/>
<g font-family="Arial, sans-serif" fill="#eef6ff">
<text x="40" y="55" font-size="30" font-weight="bold">Classic   /   camera extension</text>
<text x="989" y="54" text-anchor="end" font-size="19" fill="#bed3ea">Plan view   ·   display side</text>
<path d="M35 100 H995" stroke="#8498bc" stroke-width="2" stroke-dasharray="6 7"/>
<text x="753" y="133" font-size="19">Centre seam</text>
<rect x="168" y="103" width="102" height="302" rx="4" fill="#668dd4"/>
<rect x="100" y="299" width="64" height="104" rx="4" fill="#fc85ae"/>
<rect x="132.8" y="291" width="35.2" height="120" rx="4" fill="#152644" stroke="#ffbd59" stroke-width="3"/>
<rect x="422" y="519" width="570" height="57" rx="7" fill="#28777e"/>
<rect x="669" y="502" width="44" height="19" rx="2" fill="#ebefff"/>
<circle cx="554" cy="497" r="17" stroke="#86baae" stroke-width="3" fill="#0b1936"/>
<polyline points="{points("Route")}" fill="none" stroke="#96b3d4" stroke-width="4" stroke-dasharray="7 6"/>
<polyline points="{points("Loop")}" fill="none" stroke="#ffbd59" stroke-width="9" stroke-linecap="round"/>
<g font-size="19">
<text x="319" y="154" fill="#ffbd59" font-weight="bold">94 mm between sockets</text>
<text x="319" y="180">+ 3 mm at each end ≈ 100 mm</text>
<text x="319" y="208" fill="#96b3d4">Dashed line   ·   77 mm short route</text>
<text x="220" y="137" transform="rotate(90 220 137)" fill="#051531" font-weight="bold">Sliding key</text>
<text x="34" y="257" fill="#fc85ae">Cradle</text>
<path d="M75 267 L110 306" stroke="#fc85ae" stroke-width="2"/>
<text x="39" y="465">Coupler under eye</text>
<path d="M148 438 V411" stroke="#ffbd59" stroke-width="2"/>
<path d="M692 501 V457 H725" stroke="#bed3ea" fill="none" stroke-width="2"/>
<text x="736" y="464">J1   /   camera</text>
<text x="703" y="555">Waveshare PCB</text>
<text x="38" y="543" fill="#bed3ea">← Nose</text>
<text x="38" y="576" fill="#bed3ea">Trial geometry   ·   lengths in 3D</text>
</g></g></svg>""")
