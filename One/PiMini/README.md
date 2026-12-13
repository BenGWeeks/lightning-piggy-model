# Pi Hut Mini camera · A0 fit study

**The estimated camera fits the modified eye in CAD. The adapter clashes with the standard shell.** Print the small test pieces first. The actual camera, socket engagement, pin orientation and image stream still need testing. Keep this prototype unpowered until the electrical checks below are complete.

![Side view of the eye camera, bent flex, adhesive seat and the routed pitch adapter](Fit.svg)

## Start with the fit test

| File | Purpose | MK3S PLA estimate |
|---|---|---|
| [Dummy.3mf](Dummy.3mf) · [STL](Dummy.stl) | Solid blank matching the adapter and closed sockets. Wide end towards camera. | 0.88 g, 5 minutes, no supports |
| [EyeMini.3mf](EyeMini.3mf) · [STL](EyeMini.stl) | Cutaway with the full adapter ledge, eye, slide and key channel | 51.21 g, 3 h 40 min, snug supports |
| [OV ADJ cradle](../PrusaSlicer/Piggy-CradleWide.3mf) and [key](../PrusaSlicer/Piggy-Key.3mf) | Shared with the Waveshare option | Print separately at 100% |

Use a 0.4 mm nozzle and 0.20 mm layers. The blank checks space only. Keep real flexes out of it. Remove the supports from the cutaway and check the ledge before fitting any hardware.

1. Try the empty cradle, key and blank. The blank's flat rear face sits on the inclined ledge. Use a temporary **7.5 × 2.4 mm insulating pad** at the outside edge, about 0.7 mm compressed. Test pad adhesion, rocking and access. The shelf only supports one edge. The flex must never carry the PCB.
2. Measure the real camera against the table below. Check focus and centring with the [shim and key instructions](../../BUILD.md#choose-the-cradle). Keep any supplied backing adhesive clear of the key. Stop if the neck is stiffened, the flex needs a crease or the tape interferes.
3. After electrical verification, connect both sockets on the bench while unpowered. The module slides in with both latches closed. Support the adapter independently and leave the board end of the extension free. Follow the [same two movements](../../BUILD.md#optional-camera) as the kit cradle. Slide 9 mm towards the nose, fit the key, then secure the adapter. Check the slack before connecting the display. Verify the image corners and the microphone path before closing.
4. Only after the test passes, replace the standard Display half with [DisplayMini.stl](DisplayMini.stl). The back, speaker options, key and adjustable cradle stay the same. The full display half sliced at 232.68 g and 13 h 06 min with [the Display profile](../PrusaSlicer/Piggy-Display.3mf). Use the same [countersunk display screws](../../BUILD.md#display-and-tail). Replace the model in the slicer and keep the seam flat. Replacing the STL can invalidate support paint. Check and reapply the [blockers](../PrusaSlicer/#support-comparison) on the four insert pockets, the four display ribs and the outer eye lip before slicing. Avoid printing both display halves.

## What the photographs establish

[The Pi Hut 104802](https://thepihut.com/products/mini-camera-module-for-raspberry-pi) lists an OV5647, 35 mm length and a full-size 15-contact Raspberry Pi interface. See the [front](https://cdn.shopify.com/s/files/1/0176/3274/products/mini-camera-module-for-raspberry-pi-the-pi-hut-104802-32948929560771.jpg?v=1646360476), [opposite angle](https://cdn.shopify.com/s/files/1/0176/3274/products/mini-camera-module-for-raspberry-pi-the-pi-hut-104802-32948931100867.jpg?v=1646362624) and [rear components](https://cdn.shopify.com/s/files/1/0176/3274/products/mini-camera-module-for-raspberry-pi-the-pi-hut-104802-32948932706499.jpg?v=1646362627).

[Four catalogue views](../../Source/pi_photos.py) were scaled against the listed length and an assumed 16 mm tail with 1 mm contact pitch. Perspective fits to the corners suggest an 8.1–8.6 mm head width, an 8.3–9.1 mm neck and a flare beginning roughly 7–8 mm from the optical axis. These ranges show variation between estimates. They are not manufacturing tolerances. No dimensioned STEP for this SKU was found.

| Feature | Geometry used for the test | Confirm on a sample |
|---|---|---|
| Head | 8.5 mm square, 2.07 mm shoulder depth, Ø7.6 × 4 mm barrel | Measure lens offset, barrel, projection, backing and head depth. The 10.4 mm pocket and Ø8.4 mm bore leave 0.95 and 0.40 mm per side before shims. |
| Integral flex | 9 mm neck, widening to 16 mm. Trial 35° arc of 5 mm radius, 6.6–9.65 mm from lens axis along flex | Verify bending is permitted across the flare and remains clear of the stiffener and parts. The full 16 mm width bounds the whole arc. |
| Rear components | Up to 1.75 mm from the flex centre plane, 11.2–21 mm along the path | Measure component positions, shield and first stiff section. |
| Cable entry | 30.75 mm from lens axis to tip, 3 mm assumed engagement | Confirm exposed contact length, thickness, keying and retention with both actual sockets. |

## Adapter and cable

Open [Pitch.kicad_pro](Pitch.kicad_pro) with [Pitch.kicad_pcb](Pitch.kicad_pcb) alongside it in KiCad 9. The routing uses a grounded rear copper zone. The two 15-way connectors face away from each other on the same side of a **23.2 × 17.5 × 0.8 mm** board. This custom PCB requires fabrication. There is no verified Amazon UK equivalent.

| Position | Selected part | Function |
|---|---|---|
| J1 | [Molex 200528-0150](https://www.molex.com/en-us/products/part-detail/2005280150) | 1 mm bottom-contact camera socket |
| J2 | [Hirose FH12-15S-0.5SH(55)](https://www.hirose.com/en/product/p/CL0586-0523-6-55) | 0.5 mm bottom-contact extension socket |
| J2 to Waveshare J1 | 15-way, 0.5 mm FFC. [Molex 150200837](https://www.molex.com/en-us/products/part-detail/150200837?display=pdf) is a same-side 76 mm candidate | Determine contact sides first. The 100–102 mm kit route belongs to a different adapter position. |

**Do not fabricate from the silkscreen alone.** Numbers in the illustration and on the board indicate the proposed signal order when viewed from the component side. J1 is rotated. Its KiCad pad 15 connects to J2 pad 1, J1 pad 14 to J2 pad 2, and so on. The four ground positions share a plane. **J1 pad 1 is assigned 3.3 V.** A reversed contact order could short power to ground. Verify the camera contact drawing and both socket mating views before fabrication. The PCB has no level shifting, clock generation or power sequencing.

KiCad 9.0.8 reported zero DRC violations and zero unconnected pads. This is a layout-only check. Compare every signal with the [pin references](../Camera.md#backup-cameras), including IO11 and IO12, and confirm the sensor clock, enable and firmware. Review the MIPI differential impedance, return paths and pair skew against the fabricator's stack-up. Then perform the [unpowered continuity and bench tests](../Camera.md#bench-test). No fabrication files are released.

## Mechanical results and SolidWorks

- Import [DisplayMini.step](DisplayMini.step), [Gauge.step](Gauge.step), [CradleWide.step](../CradleWide.step) and the original key at their shared assembly origin. Hide the stock display half and original cradle. Gauge includes the adapter and trial camera. [Adapter.step](Adapter.step) isolates the board and closed connector envelopes. [Relief.step](Relief.step) is the subtractive tool. [EyeMini.step](EyeMini.step) is the cutaway.
- The bare board overlaps the stock display half by **27.56 mm³** at the proposed position. The experimental cut removes approximately 7.91 cm³ of internal material. The loaded cradle, closed connectors, mounting pad and first 5 mm of outgoing ribbon clear the modified shell during insertion and sliding. Printed tolerances, retention, cable handling, latch operation and the full display installation still require a physical test.
- The [76 mm route](Lead76.csv) uses 70 mm free length with two assumed 3 mm insertions. Minimum sampled centreline clearance to the display shell was 4.70 mm. Near the board, the sampled ribbon mid-surface came within 0.248 mm of the local Waveshare model. This estimates available space. The full ribbon twist and safe bend radius have not been established.
- Rebuild the STEP and STL files with `python Source/pi_mini.py` from the repository root. Run `python Source/pi_lead.py` after [generating local Waveshare meshes](../README.md#hardware-and-renders). Run `kicad-cli pcb drc --exit-code-violations One/PiMini/Pitch.kicad_pcb` with the standard KiCad 9 footprint libraries.

[Bill of materials](../../BOM.md) · [Camera choices](../Camera.md) · [Assembly guide](../../BUILD.md)
