> Earlier design. For the shared shell see the [current build](BUILD.md).

# Print and assembly guide

Start with the [bill of materials](Previous-BOM.md) for quantities, hardware specifications and links to the printed parts.

Open **Previous-Compare.html** locally to compare all three designs. Use [Piggy.step](P4/B-Classic/Piggy.step) for the Classic assembly in SolidWorks.

## What changed

The sole follows the v19 print's two 20 mm toe arcs, concave 5 mm join and curved waist at the seam. The feet scale with each pig. The softly squared cross sections give the display a wider landing area. The flared window is cut into the body itself. A concealed lead turns inside the case and emerges from a split 5.3 mm bore on the centreline of the rump, 8.6 mm above the body centre.

| Variant | Length | Visible screen width as a share of length | Glass depth from nominal flank |
|---|---:|---:|---:|
| A · Pocket | 207 mm | 45.6% | 8 mm |
| B · Classic | 217 mm | 43.5% | 9.5 mm |
| C · Plump | 227 mm | 41.6% | 11 mm |

The 145 mm original had a roughly 51 mm opening, about 35%. The 94.4 mm active width is identical across the three new variants. B is 8 mm longer than the earlier B. Check bed size, especially for C. Allow space behind the pig for the cable loop.

## Choose the lead before printing

Use a **pink, right-angle USB-C cable** with the moulding pointing off the back of the PCB towards the centre seam. A short pre-coiled section gives the tail in the render. A straight cable jacket will drape and will need a loose loop or suitable coil to keep that shape. No external elbow, panel connector or extension is included. Both sockets are now internal. The lower OTG socket has no external access. For USB programming, choose a data-capable lead.

The model assumes an overmould projecting up to 14 mm beyond the USB socket, 11.6 mm across, with 3.7 mm towards the glass and 9.7 mm towards the seam from the port axis. The narrower boot extends to 15.5 mm towards the seam. Jacket diameter is 4.2 mm. There is a 20 mm centreline bend inside the pig. Check the actual plug, bend limit and orientation against **Hardware.step**. It contains layout envelopes and the internal routing, with a short straight lead beyond the exit. The external curl is illustrative. No specific retail cable has been tested. The exit guides the wire and does not clamp it. Leave slack and secure the far end to the desk to isolate the socket from pulls.

## Check the standoffs

[![Rear assembly with standoffs and access holes](Renders/B-mounts.png)](Renders/B-mounts.png)

Print the [display gauge](Fit-tests/Display-mounts.stl) first. It contains all four mounts and a section of the glass seat shared across sizes. Check the **92 × 50 mm** pattern. Its centre is 2.25 mm towards the USB edge from the centre of the glass. The four threaded faces in the vendor model sit 11.15 mm behind the glass front. Check these dimensions on your board revision.

Each 7 mm access bore narrows to a Ø3.1 mm clearance hole through a 3 mm web. The nominal M2.5 × 6 mm screw engages 3 mm of the board standoff. Check usable thread depth before tightening. Stop if a screw bottoms out or the board bows. Use a slim driver with at least 50 mm reach and a shaft up to Ø6 mm.

## Nose and speaker

[![Side section showing speaker seat, forward sound chamber and wire routing](Renders/B-nose.svg)](Renders/B-nose.svg)

## Prototype in this order

1. Print the matching **TailDisplay** and **TailBack** sections in Fit-tests. The small rear piece covers the seam. Line up the cable grooves with the flat faces together. Dry-fit the actual plug using the right edge of the glass for alignment. Use temporary 0.5 mm spacers under the glass rim. Check insertion, closure and removal without forcing the socket or pressing on the glass.
2. Print the [display-side](Fit-tests/Speaker-display.stl) and [back-side](Fit-tests/Speaker-back.stl) nose samples. Each contains half of the same stepped seat. The wider chamber behind the nostrils carries sound. Put the [Same Sky speaker](Previous-BOM.md#fit-evidence) in the rear recess with its cone facing the nostrils and wires pointing down. Small soft pads on the rigid rim and rear magnet take up the nominal 1.2 mm total depth clearance. Keep the moving diaphragm and rear vent holes free. Fold the wire pair gently into the lower relief, then back up into the centre channel. Check that both samples meet without compressing the wire insulation. See [speaker wiring](Previous-BOM.md#speaker-wiring) for the GH termination.
3. Print only **Display.stl** and **Back.stl** from one size. Both are already split-face down in mm. Try 0.2 mm layers, 3 perimeters, 5 top and bottom layers and 8–12% infill. The CAD solids rely on slicer infill. Check the 7 mm sound chamber, 6.7 mm speaker seat, 11.6 mm wire relief, 6 mm lead channel, 9 mm plug roof and the eyes in the slicer. Start with the coupons without supports. Use local support if bridging sags. Leave the crown recess decorative and keep coins outside.
4. Dry-fit the standard Waveshare ESP32-P4-WIFI6-Touch-LCD-4.3 (33874, no camera) in landscape, ports towards the tail, 40-pin header towards the feet. Check boot, display rotation, touch and sound. Feed the speaker lead into the screen cavity. Connect SPK before seating the board. Lower the board into the display shell from outside. Centre the 114.4 × 66.8 mm glass in its 115.4 × 67.8 mm seat. Avoid trapping the flex.
5. From the open seam, start all four machine screws by hand through the printed mounts into the standoffs. Tighten lightly in diagonal order. The mounts carry the load. The nominal 0.5 mm gap under the glass rim can take soft anti-rattle pads if needed. Keep them on the narrow inactive land (1.7 mm top and bottom) and avoid pressure on the glass.
6. With the halves apart, support the board and insert the right-angle plug into **USB TO UART**, the upper socket. Feed the lead towards the seam and curve it out through the rump. The plug bay allows 7 mm of axial travel. Lay the speaker wire in the snout channel and check that both wires stay clear of the joint. Align the feet, close the halves and fasten from the rear with two 3 × 16 mm plastic thread-forming screws, heads below 7 mm. Check the 2.6 mm pilots for your material. Use a long slim driver and tighten by hand.
7. Power over USB. Leave BAT empty. The power button and card slot are inside. Check the first powered build for temperature, reception, touch and speaker performance. No battery holder or battery charging test is included.

## Files and checks

For a parameter-driven design, open the [SolidCraft version](SolidCraft/). Each native design contains its own sketches, dimensions and features. See the [SolidCraft checks](Checks/SolidCraft.md) before mixing parts across versions.

Open the STEP parts with a shared origin in millimetres. **Piggy.step** contains the two printed shells. Add **Hardware.step** at the same origin to see the simplified purchased parts. The model is a STEP solid assembly without a native SolidWorks history. The screen content in the renders is a visual example.

The test scripts use Open Cascade for STEP round trips, solids, nominal plug travel, internal cable and driver interference. They use the 11 April 2026 [Waveshare mechanical file](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3.zip). The vendor board is rotated to landscape. Solids bounded entirely by the through-opening are screened by bounding box. Remaining geometry is checked by Boolean intersection. See the [board documentation](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-4.3) and [connector layout on sheet 2](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3-schematic.pdf#page=2). These are nominal CAD checks. Printed fit, harness flexibility and thermal behaviour need bench testing.

From this directory use Python 3.12 with cadquery 2.8.0, trimesh 5.2.4, manifold3d, numpy, rtree and scipy. Regeneration replaces derived outputs. Run on a copy if you have made direct edits.

    python Source/pig.py
    python Source/hardware.py
    python Source/camera.py
    python Source/speaker.py /path/to/Same_Sky_CMS-28588N-L152.step
    python Source/test.py /path/to/ESP32-P4-WIFI6-Touch-LCD-4.3_20260411.stp
    python Source/coupons.py
    python Source/overhangs.py
    python Source/walls.py
    python Source/section.py
    python Source/nose.py

## Supplier models in SolidWorks

Download the board ZIP above and extract its STEP. Download **STEP AP214** for the [CMS-28588N-L152](https://www.sameskydevices.com/product/resource/3dmodel/cms-28588n-l152) under [Same Sky’s CAD terms](https://www.sameskydevices.com/cad-model-terms). Run the following from the repository root to generate `.vendor/B-Classic-components.step`. Replace B with A or C for another size. The [Classic STEP round trip](Checks/Reference.txt) preserved 1,223 solids in Open Cascade. The assembly includes both printed halves, the actual display assembly and the speaker with the supplier’s short straight wire ends. The vendor files and derived geometry stay local, outside this repository’s MIT licence.

    python Source/reference.py B /path/to/ESP32-P4-WIFI6-Touch-LCD-4.3_20260411.stp /path/to/Same_Sky_CMS-28588N-L152.step

For manual placement, transform the Classic display coordinates (u, v, w) in millimetres to (3 + v, −59.5 − w, −u) and the speaker to (−95.5 − w, u, −v). The full 152 mm flexible wires are absent from the vendor STEP. [Speaker checks](Checks/Speaker.txt) include the vendor solid and an independent 1 mm diameter wire pair routed through the printed channel. The trial bend radius is 3.55 mm. The check ends inside the display opening. Leave the final run loose for connection to SPK.

## Studio renders

Run Source/speaker.py above and Source/board.py below in the CAD environment. These commands prepare local meshes for the renders. Run Source/studio.py with bpy 4.5.3 and the Space Grotesk font paths in that script.

    python Source/board.py /path/to/ESP32-P4-WIFI6-Touch-LCD-4.3_20260411.stp
    python Source/studio.py B hero 1540 10
    python Source/studio.py B exploded 2000 10
    python Source/studio.py B mounts 2000 10

Use side or cable for the other views. Hardware.step remains a lightweight layout for SolidWorks.
