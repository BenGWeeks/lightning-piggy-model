# Piglet camera and sound trials

For the first build, fit **two plain pupils and sound**. Disconnect USB and any battery before changing connections. For camera use, unplug the five-way lead, insulate the display-side contacts and disable I²S. The entire camera connection stays on the display side. The [stock one-plate projects](../#print-list) still print the original upright carrier. The inline extender and sound builds use the stock shells.

**Using a two-socket PCB?** Print the [alternate display half and 8° cradle](PCB/) for either Sourcing Map board. Reuse the same back, sliding key and tail trays. The slim inline extender also fits this version.

## Camera insert for Adafruit 4524

![Straight and rolled camera positions in the Piglet coupler bay](Clearance.svg)

[Print the 8° cradle in PLA](Piglet-Cradle8.3mf) · [Bed-oriented STL](Cradle8.stl) · [STEP in assembly coordinates](Cradle8.step) · [Shopping list](../../BOM.md#p1-robotechy--piglet)

**Trial part.** The camera rolls 8° around its optical axis to move the wide latch towards the centre seam. The lens stays centred and points in the same direction. Expect a tilted picture unless the receiving software compensates. The new insert replaces only the cradle. PrusaSlicer 2.9.4 estimates 9 min 20 s and 0.83 g of PLA on an MK3S+ with a 0.4 mm nozzle, 0.20 mm layers and supports off.

| Interface | Evidence | What to check on the bench |
|---|---|---|
| Waveshare 2-C OV5640 | [V2 schematic](https://files.waveshare.com/wiki/ESP32-S3-Touch-LCD-2/ESP32-S3-Touch-LCD-2_V2.pdf) shows J1, 24 contacts on 0.5 mm pitch, bottom contact. The [2-C CAD](https://files.waveshare.com/wiki/ESP32-S3-Touch-LCD-2/ESP32-S3-Touch-LCD-2-C.rar) models the tip as 12.5 mm wide and 0.30 mm thick. | Confirm your board revision, tip dimensions, contact length, stiffener and exposed side. Photograph the original orientation. |
| [Adafruit 4524](https://www.adafruit.com/product/4524) | [24-way dimension table](https://cdn-shop.adafruit.com/product-files/4524/diagram+measurements.jpg) and [drawing](https://cdn-shop.adafruit.com/product-files/4524/diagram.jpg) give 18.30 × 10.30 × 2.00 mm nominal. The coupler takes 0.30 mm flex, contacts up. Its numbering reverses across the two sockets. | Verify engagement and free movement of both latches. Follow Adafruit’s **Type A** instruction for this part. |
| 100 mm 24-way Type A · [ten](https://www.amazon.co.uk/dp/B09R9T4D57) or [five](https://www.amazon.co.uk/dp/B0F4JTNVHG) | The ten-pack listing and the [five-pack drawing](https://m.media-amazon.com/images/I/3175hXfXMqL.jpg) give **12.5 mm width**, matching the flared end of the short flex. Same-side contacts, 0.5 mm pitch. The seller does not specify tip thickness. | Check both reinforced ends against the drawing, including 0.30 ± 0.03 mm thickness and at least 3 mm of exposed contact. Actual reach, bend limits and image quality remain open. |

The original flex plugs directly into J1 for the bench test. At the eye, extend it with **OV5640 short flex → ADA4524 → 100 mm Type A ribbon → J1**. Compare the full width of the two stiffened ends. The flex narrows near the sensor. At J1, copy the original contact orientation. At the 4524, both sets of exposed contacts face up relative to the coupler as shown by Adafruit. A Type A cable presents its contacts on the same face at both ends. Viewed contacts-up with each tip pointing away, the conductor order reverses from end to end. This compensates for the 4524’s 1-to-24 reversal. Verify that the finished path preserves the direct connection before powering it.

### Fit and test in this order

1. Run the [Waveshare camera example](https://docs.waveshare.com/ESP32-S3-Touch-LCD-2/Resources-And-Documents) directly on the kit camera first. Save a reference frame. Disconnect power and remove the camera.
2. With the extension **isolated from the board and camera**, use test flexes or breakouts to map every contact through the coupler and ribbon. Number the contacts from the original direct connection. The assembled path must deliver each camera signal to its original J1 pad, including supplies and grounds. Check all 24 positions for opens, reversals and adjacent shorts. A coupler marked 1→24 alone does not prove the finished mapping. Stop if uncertain.
3. Test the extended camera on the bench with the amplifier unplugged. Check several cold starts and sustained streaming at the intended resolution with Wi-Fi active. Compare against the direct connection. Power down before moving the ribbon.
4. Fit the module to the **8°** pocket with the flex leaving downwards towards the seam. Support the rigid module in the cradle with thin insulating tape on the sides. Keep adhesive off the optics. Latch the short flex and ribbon in the coupler outside the shell. Support its body and slide the ears evenly. Insulate any exposed metal.
5. Before routing USB, feed the free ribbon in through the seam. Slide the carrier in at the retracted position, then about 9 mm towards the snout. Keep the coupler below the eye, free of pressure. Slide in the original key, rounded end first. If needed, shim only the rigid housing. Check the pupil for clipping.
6. Turn the ribbon gently towards the display. Use a paper strip of the same width to plan the route to J1 first. Keep bends away from the stiffeners and latches. Leave service slack, avoid creases and keep clear of the USB loop, seam, screw posts and moving speaker. Anchor the insulated coupler body with a removable tape bridge to the inner wall if needed. Keep the latch accessible and the short flex unloaded. A rigid clip needs measurements of the fitted stack.
7. Connect the ribbon to J1 in the verified orientation. Fit USB last. Test with the halves loosely together, checking image rotation, focus, noise and cable movement. Stop if a latch lifts, the key binds or the halves need force. Revert to two pupils if needed.

### What the CAD check covers

The [clearance check](../../Source/check_piglet_extension.py) compares closed rectangular gauges against the current STEP. With a straight flex the 4524 overlaps the shell by **21.63 mm³** at an assumed 3.35 mm engagement. A generic 20 × 24 × 3.5 mm board also fails in both straight orientations. That larger size is a [comparable board](https://crowcrowcrow.com/p/uxcell-0-5mm-pitch-pins-pin-extension-connector-adapter/nfu4085), independent of the Amazon listing.

With the 8° insert, the trial allows 18.45 mm width, 2.16 mm thickness, 3.0–3.35 mm engagement and up to 13.2 mm length with latches open. The nearest printed surface is **0.79 mm** away. The closed coupler and camera pass the entry and seating checks. For the first turn only, a 12.5 mm wide envelope with room for 2 mm straight and a trial 4 mm radius clears the printed parts by 1.78 mm. Respect the actual cable’s minimum bend radius.

The conservative gaps from that exit to the simulated 5 mm USB jacket are at least 8.63 mm for CAB0909 and 2.68 mm for YINGAYOU-106. The check excludes tape, tolerances in the printed shell, fingertip access, full routing to J1 and electrical operation. No physical fit or live video test has been performed.

## Why sound and camera are separate

The [original schematic](https://files.waveshare.com/wiki/ESP32-S3-LCD-2/ESP32-S3-Touch-LCD-2-SchDoc.pdf), [V2 schematic](https://files.waveshare.com/wiki/ESP32-S3-Touch-LCD-2/ESP32-S3-Touch-LCD-2_V2.pdf) and both camera examples agree. The [audio harness](../#amplifier-connection) drives GPIO15, GPIO13 and GPIO11. The camera drives those same nets as D2, D1 and D3. Do not rely on a software switch while both are attached.

| Board | Bench investigation for simultaneous use | Constraint |
|---|---|---|
| Original schematic only | BCLK on P2.4 / GPIO44, LRC on P1.6 / GPIO18 and DIN on P2.3 / GPIO43 | First verify GPIO18 is uncommitted on your board. Move the console to native USB, release both UART0 pins and unplug any UART adapter. Check boot/reset traffic, clocks and audio before connecting a speaker. |
| V2 or unknown | Keep the two modes separate. **Do not drive GPIO18** on V2. | V2 adds charge detection on GPIO18. Removing the battery does not isolate that circuit. After reserving camera, USB, touch and IMU, only GPIO43/44 remain on the headers even if UART0 is released. |

A V2 bench experiment could reserve the empty microSD slot and expose SD_CS (TF1 contact 2, GPIO41) through a passive breakout for the third output. Keep SD disabled and verify continuity and pin loading first. This needs extra hardware, firmware work and a separate space check. It is outside the build list. See Espressif’s [GPIO matrix](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/gpio.html) and [standard I²S transmission](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/i2s.html). No simultaneous configuration has been tested.

## Reproduce the checks

Run from the repository root with the [CAD environment and extracted camera](../#rebuild). The basic geometry check also runs without the optional camera argument. Download the [Waveshare demo ZIP](https://files.waveshare.com/wiki/ESP32-S3-Touch-LCD-2/ESP32-S3-Touch-LCD-2-Demo.zip) locally. The checked archive has SHA-256 `f7fc300a7710b221a9bfe33fc0cae588fd03d02fc655d509e09069fd60475e48`.

    python Source/check_piglet_pins.py --demo ESP32-S3-Touch-LCD-2-Demo.zip
    python Source/check_piglet_extension.py --camera .vendor/Piglet/Camera.step --export

The second command generates the STEP and STL. To make the separate project, use the [standard cradle settings](../PrusaSlicer/Piglet-Cradle.3mf), replace the part with Cradle8.stl and keep the flat lens face on the bed.
