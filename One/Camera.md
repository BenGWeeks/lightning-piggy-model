# Buying the optional camera

**Buying the display too?** Choose the [Waveshare 4.3-inch camera kit, SKU 33875](https://www.waveshare.com/esp32-p4-wifi6-touch-lcd-4.3.htm) and confirm the OV5647 appears on the selected packing list. [OpenELAB](https://openelab.io/products/waveshare-esp32-p4-wifi6-4) also lists the kit. The camera has a short flex. Test it directly before buying an extension.

**Already have SKU 33874?** Ask for the camera supplied with **33875** as a spare. Searches of Amazon UK, Pimoroni, The Pi Hut, Adafruit, AliExpress and Alibaba did not identify a verified standalone match. Marketplace indexing is incomplete. Request a photo of the flex code and contact face, a pinout and the head drawing or STEP. A listing labelled OV5647 identifies the sensor but leaves the lens, mounting and wiring unspecified. Fit [two black inserts](../BUILD.md#black-eye-inserts) until a module passes the checks below.

## Extension for the kit camera

The [board](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-4.3) takes a 15-contact **0.5 mm pitch** flex at J1. The intended path runs from the camera's short integral flex into a two-socket coupler below the eye, then by a separate ribbon to J1.

| Part to investigate | What is known | What to check |
|---|---|---|
| [Molex 150200839](https://www.molex.com/en-us/products/part-detail/150200839?display=pdf) · [Distributor](https://www.digikey.com/en/products/detail/molex/0150200839/2972761) | 15-way, 0.5 mm, 102 mm, Type A | Exposed contacts on the **same** side |
| [Molex 150200838](https://www.molex.com/en-us/products/part-detail/150200838) · [DigiKey UK](https://www.digikey.co.uk/en/products/detail/molex/0150200838/2972760) | 15-way, 0.5 mm, 102 mm, Type D | Exposed contacts on **opposite** sides |
| [15-way 0.5 mm coupler listing](https://www.ebay.com/itm/184559570842) | Example search result only | Need dimensions including latches, supported flex thickness and contact map before ordering |
| [MKTechnic AdB-FPC-YEB-15P](https://mktechnic.com/product/ffc-socket-connector-fpc-extension-board-0-5-15p-breakout/) | 19.8 × 21.2 × 1 mm bare PCB | **Reject at the planned location.** The board overlaps the shell by 38.16 or 49.50 mm³ depending on orientation, even without sockets. |

Choose **one** ribbon once the coupler is identified. Confirm the [Molex drawing](https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/salesdrawingpdf/150/15020/150200138_sd.pdf) matches the sockets. The ends are 0.30 ± 0.05 mm thick with 6 ± 2 mm reinforcement. Socket contact faces and coupler tracks together determine the correct ribbon. No complete coupler and cable pair has passed a streaming test.

### Space inside the pig

- The [eye model](README.md#camera-comparison) uses a **15 × 13 × 4.4 mm** block for the complete coupler. It clears the shell at the intended position. The short flex needs to reach the upper socket without folding. Check both latches and allow room for the insulating pad and assembly travel.
- The [102 mm route](Loop102.csv) leaves 96 mm free with 3 mm inside each socket and 5 mm straight outside each end. The [CAD check](../Source/check_camera_leads.py) also tests 99 and 105 mm overall to cover length tolerance. At all three lengths the closest sampled centreline point is 4.50 mm from printed parts. Allowing 4.1 mm on either side leaves only **0.40 mm** at that point.
- With [local board meshes](README.md#hardware-and-renders), the closest sampled point on an 8.2 mm wide strip was **0.248 mm** from the Waveshare model near J1. Sampling starts 0.25 mm past the assumed socket exit and ends beyond the PCB. This measures the ribbon mid-surface and excludes ribbon thickness, insertion and production tolerances.
- This is a length and clearance estimate. It cannot establish the minimum bend radius, twist, latch access, signal quality or actual flex position. The [100 mm layout](Loop.csv) remains a separate trial. Do not crease the ribbon or bend the reinforced ends to force a fit.

## Backup cameras

**[Pi Hut Mini prototype and fit diagram](PiMini/)** · A routed KiCad adapter, revised display half, eye cutaway and printable adapter blank are available for mechanical trials. The standard display half clashes with this board. Use the prototype's 76 mm cable study and test procedure. Keep the kit camera as the first choice for a new display purchase.

| Candidate | Reason to consider it | Obstacle |
|---|---|---|
| [The Pi Hut Mini Camera 104802](https://thepihut.com/products/mini-camera-module-for-raspberry-pi) | First UK sample to investigate. OV5647, 35 mm overall. | Full-size 15-pin Pi termination at **1 mm pitch**. Needs pitch conversion. The [trial assembly](PiMini/) clears in CAD using photo estimates. Confirm real dimensions and wiring before building. |
| [Adafruit 1937](https://www.adafruit.com/product/1937) | 8.5 × 11.3 mm head and Ø7.4 mm lens. The width and barrel look promising for OV ADJ. | The rectangular head extends beyond the square pocket. Measure from the lens axis to the closed top edge. There is only 5.2 mm before clearance. Check the open end, sensor revision, shoulder and routing of the 289 mm Pi cable. Requires pitch conversion. |
| [Pimoroni Pi Zero camera](https://shop.pimoroni.com/products/raspberry-pi-zero-camera-module) | Compact module | [22-pin Pi Zero interface](https://www.raspberrypi.com/documentation/accessories/camera.html#camera-connector-pinout-22-pin). Does not plug into J1. |
| [Arducam B0033](https://www.arducam.com/b0033b0087-arducam-5mp-ov5647-mini-camera-video-module-with-15-pin-1-0mm-pitch-to-22-pin-0-5mm-and-15pin-to-15pin-1-0mm-ribbon-cable-for-raspberry-pi-model-a-b-b-pi-2-pi-3-pi-4-and-pi-zero.html) | OV5647 | The roughly 25 × 24 mm board exceeds the 13 mm carrier. Neither supplied cable fits J1. |

The [Waveshare schematic, J1](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3-schematic.pdf) and the [Raspberry Pi 15-pin map](https://www.raspberrypi.com/documentation/accessories/camera.html#camera-connector-pinout-15-pin) place grounds at 1, 4, 7 and 10, data pairs at 2–3 and 5–6, clock at 8–9, SCL/SDA at 13–14 and 3.3 V at 15. Check the module's clock and enable requirements separately. Waveshare shows a pull-up at R47 and R48 unpopulated on the control lines at 11–12.

The [Pi Hut joiner](https://thepihut.com/products/camera-cable-joiner-extender-for-raspberry-pi) only takes full-size Pi flexes. A [150 mm pitch-changing cable](https://mlab.com.vn/cap-fpc-15pin-pit-1mm-to-15pin-pit-05mm-chieu-dai-150mm-mlab-com-vn) illustrates what a Pi backup would need after that joiner. It is sold for another camera. Its wiring, working length and space for the wider joiner are unverified. **Neither backup is ready to order as a drop-in replacement.**

## Bench test

1. Establish a working stream with the kit camera directly attached, then disconnect power. For another module, verify its pinout, supply, control lines and firmware support first.
2. With the extension isolated from camera and board, use a continuity meter and suitable breakouts. Check all 15 paths against the direct connection, including pin 1 orientation, power, ground and adjacent shorts. Do not infer the pin order from the blue tabs.
3. Connect the verified extension while powered off. Repeat the same camera test at the intended resolution and frame rate. Power down before releasing any latch.
4. Print the [eye sample](PrusaSlicer/Piggy-Eye.3mf) and [choose the cradle](../BUILD.md#choose-the-cradle). Check centring and focus with the key fitted. The sample omits part of the coupler bay. Recheck the loop and stream with the display installed before closing the shell.

[Bill of materials](../BOM.md) · [Camera installation](../BUILD.md#optional-camera) · [Mechanical checks](README.md#camera-comparison)
