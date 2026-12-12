# Print and assembly guide

Start with the [bill of materials](BOM.md) for quantities, hardware specifications and links to the printed parts.

Open **Compare.html** locally to compare all three designs. Use [Piggy.step](P4/B-Classic/Piggy.step) for the Classic assembly in SolidWorks.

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

## Prototype in this order

1. Print the matching **TailDisplay** and **TailBack** sections in Fit-tests. The small rear piece covers the seam. Line up the cable grooves with the flat faces together. Dry-fit the actual plug using the right edge of the glass for alignment. Use temporary 0.5 mm spacers under the glass rim. Check insertion, closure and removal without forcing the socket or pressing on the glass.
2. Print two copies of **Speaker-half-print-twice.stl**. Turn the second around the nose axis to close the seat. The sample uses the B nose and the shared internal geometry. The assumed speaker is a round 8 Ω, 2 W, Ø36 × 10 mm driver, including terminals, with a GH 1.25 two-pin lead about 200 mm long. The cavity is Ø37.1 × 12 mm. Keep both nostrils and the cone clear. Use thin compliant pads at the rigid basket rim.
3. Print only **Display.stl** and **Back.stl** from one size. Both are already split-face down in mm. Try 0.2 mm layers, 3 perimeters, 5 top and bottom layers and 8–12% infill. The CAD solids rely on slicer infill. Check the 12 mm speaker bridge, 6 mm lead channel, 9 mm plug roof and the eyes in the slicer. Start with the coupons without supports. Use local support if bridging sags. Leave the crown recess decorative and keep coins outside.
4. Dry-fit the standard Waveshare ESP32-P4-WIFI6-Touch-LCD-4.3 (33874, no camera) in landscape, ports towards the tail, 40-pin header towards the feet. Check boot, display rotation, touch and sound. Feed the speaker lead into the screen cavity. Connect SPK before seating the board. Centre the cover glass from the outside using 0.5 mm removable display tape trimmed to the inactive underside rim. The seat is 115.4 × 67.8 mm for 114.4 × 66.8 mm glass. Avoid the flex cable. Allow for a narrow 1.7 mm land above and below the glass.
5. With the halves apart, support the board and insert the right-angle plug into **USB TO UART**, the upper socket. Feed the lead towards the seam and curve it out through the rump. The plug bay allows 7 mm of axial travel. Lay the speaker wire in the snout channel and check that both wires stay clear of the joint. Align the feet, close the halves and fasten from the rear with two 3 × 16 mm plastic thread-forming screws, heads below 7 mm. Check the 2.6 mm pilots for your material. Use a long slim driver and tighten by hand.
6. Power over USB. Leave BAT empty. The power button and card slot are inside. Check the first powered build for temperature, reception, touch and speaker performance. No battery holder or battery charging test is included.

## Files and checks

Open the STEP parts with a shared origin in millimetres. **Piggy.step** contains the two printed shells. Add **Hardware.step** at the same origin to see the simplified purchased parts. The model is a STEP solid assembly without a native SolidWorks history. The screen content in the renders is a visual example.

The test scripts use Open Cascade for STEP round trips, solids, nominal plug travel, internal cable and driver interference. They use the 11 April 2026 [Waveshare mechanical file](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3.zip). The vendor board is rotated to landscape. Solids bounded entirely by the through-opening are screened by bounding box. Remaining geometry is checked by Boolean intersection. See the [board documentation](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-4.3) and [connector layout on sheet 2](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3-schematic.pdf#page=2). These are nominal CAD checks. Printed fit, harness flexibility and thermal behaviour need bench testing.

From this directory use Python 3.12 with cadquery 2.8.0, trimesh 5.2.4, manifold3d, numpy, rtree and scipy. Regeneration replaces derived outputs. Run on a copy if you have made direct edits.

    python Source/pig.py
    python Source/hardware.py
    python Source/test.py /path/to/ESP32-P4-WIFI6-Touch-LCD-4.3_20260411.stp
    python Source/coupons.py
    python Source/overhangs.py
    python Source/walls.py
    python Source/section.py

For studio rendering use bpy 4.5.3 with the Space Grotesk font paths in Source/studio.py. The command is python Source/studio.py B hero 1600 12. Choose hero, side, exploded or cable as the second argument.
