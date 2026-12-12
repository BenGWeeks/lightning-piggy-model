# Bill of materials

Quantities cover **one USB-powered Lightning Piggy**. Pocket, Classic and Plump use the same purchased parts. Choose one size for both printed halves. Check any accessories supplied with your board before ordering duplicates.

**Check the speaker before ordering.** The [Waveshare kit](https://www.waveshare.com/esp32-p4-wifi6-touch-lcd-4.3.htm) has two microphones on the PCB. The separate [rectangular module](https://www.waveshare.com/img/devkit/general/1217_speaker_8%CE%A9_2W_GH1.25_2PIN.jpg) is the speaker. Its housing and lead length have yet to be measured against this design. The round driver below is an alternative for the existing nose.

## Parts to source

| Qty | Part | Specification and fit |
|---:|---|---|
| 1 | [Waveshare ESP32-P4-WIFI6-Touch-LCD-4.3](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-4.3) | **SKU 33874**, standard version without camera. Includes the 4.3-inch touchscreen. The glass measures 114.4 × 66.8 mm. |
| 1 | Round replacement speaker | **8 Ω, 2 W**. Allow up to **Ø36 × 10 mm** including tabs and terminals. The printed nose pocket is Ø37.1 × 12 mm. |
| 1 | Speaker lead | About 200 mm of two-core wire with a locking **GH 1.25 mm two-pin** plug for SPK. A pre-wired speaker can cover both speaker rows. |
| 1 | Right-angle USB-C lead | Slim 90° plug at the board end. Choose a data-capable lead for programming. A pink pre-coiled section forms the tail shown in the renders. Check the plug dimensions below. |
| 1 | USB power source | A compatible USB supply or powered host port for continuous use. Match the far end of the cable to the source. |
| 2 | Thread-forming screws for plastic | **3 × 16 mm**, head diameter under 7 mm. The shells have 2.6 mm pilots, 3.6 mm clearance holes and 8 mm driver access. Check the pilot fit in your filament. |
| 4 | Display machine screws | **M2.5 × 6 mm** measured under the head. Use heads up to Ø5 × 2.4 mm. Verify thread depth with the actual standoffs. |
| Optional | Soft rim pads | Up to **0.5 mm** thick on the inactive glass rim only, if needed to stop rattling. The screws hold the module. |
| 1 set | Soft speaker pads | Thin foam or similar compliant material. Trim to the rigid rim to prevent rattling while leaving the diaphragm and nostrils clear. |

The board takes power through **USB TO UART**. Leave BAT empty. The design uses a single cable with an integral elbow, so there is no separate USB adapter, panel socket or battery to buy. See [Waveshare’s connector layout, sheet 2](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3-schematic.pdf#page=2).

## Parts to print

Print **one display half and one back half** from the same row. Use your slicer’s estimate for filament quantity with your chosen material, walls and infill. The fit samples are optional and stay out of the finished build.

| Size | Display half ×1 | Back half ×1 | Cable fit samples ×1 each |
|---|---|---|---|
| A · Pocket | [Display STL](P4/A-Pocket/Display.stl) | [Back STL](P4/A-Pocket/Back.stl) | [Display](Fit-tests/A-Pocket-TailDisplay.stl) · [Back](Fit-tests/A-Pocket-TailBack.stl) |
| B · Classic | [Display STL](P4/B-Classic/Display.stl) | [Back STL](P4/B-Classic/Back.stl) | [Display](Fit-tests/B-Classic-TailDisplay.stl) · [Back](Fit-tests/B-Classic-TailBack.stl) |
| C · Plump | [Display STL](P4/C-Plump/Display.stl) | [Back STL](P4/C-Plump/Back.stl) | [Display](Fit-tests/C-Plump-TailDisplay.stl) · [Back](Fit-tests/C-Plump-TailBack.stl) |

Try the [four-hole display gauge](Fit-tests/Display-mounts.stl) with the board and screws. For any size, print **two copies** of the [speaker sample](Fit-tests/Speaker-half-print-twice.stl) to check the basket, terminals and lead before printing the full nose.

## Check the cable before ordering

The elbow must point away from the glass towards the centre seam. Both sockets are inside the pig. Compare the supplier’s drawing with the [section through the tail](Renders/B-section.svg) and the [modelled plug](Source/lead.py).

| Feature | Modelled dimension |
|---|---:|
| Plug projection beyond the socket | 14 mm |
| Plug width across the board edge | 11.6 mm |
| Plug body from the socket axis | 3.7 mm towards the glass and 9.7 mm towards the seam |
| End of the narrower boot from the socket axis | 15.5 mm towards the seam |
| Cable jacket / printed exit diameter | 4.2 mm / 5.3 mm |
| Internal bend radius at the cable centreline | 20 mm |

These are [digitally checked dimensions](Checks/Interference.txt). No retail cable or speaker has been physically verified. Check the cable’s permitted bend radius and dry-fit both parts before closing the shells.

## Tools

Have a 3D printer or printing service, drivers matching the screws with at least 50 mm reach and shafts up to Ø6 mm for the display, a ruler or callipers and scissors for the pads. A desk clip is optional for keeping cable pulls off the board.

[Display mounts](Renders/B-mounts.png) · [Exploded view](Renders/B-exploded.png) · [Print and assembly guide](BUILD.md) · [Project overview](README.md)

## Sourcing for a UK build

I could not verify a single supplier for the complete build. Check the exact board suffix, connector pitch and mechanical drawings before ordering.

| Supplier | Useful parts and limits |
|---|---|
| [Waveshare](https://www.waveshare.com/esp32-p4-wifi6-touch-lcd-4.3.htm) | Choose **33874** for the standard build or **33875** for the [experimental camera eye](Camera/). Each includes a speaker. Measure it before buying an alternative. |
| [OpenELAB](https://openelab.io/products/waveshare-esp32-p4-wifi6-4) | Lists the 33875 camera kit. Check dispatch and UK shipping before ordering. |
| [The Pi Hut](https://thepihut.com/pages/faqs) | Lists Bitcoin at checkout. The [Adafruit fastener kit](https://thepihut.com/products/adafruit-black-nylon-screw-and-stand-off-set-m2-5-thread) contains M2.5 × 6 mm nylon screws. Check head clearance on the gauge. The [standalone P4 board](https://thepihut.com/products/esp32-p4-wi-fi-6-dev-board) has a different layout. [Suggest the exact kit](https://support.thepihut.com/hc/en-us/articles/360008931657-Product-suggestions). |
| [Adafruit](https://www.adafruit.com/product/6486) | Speaker #6486 matches the 36 mm diameter and 8 Ω, 2 W rating. Verify depth including terminals. Its roughly 80 mm leads need extending and a GH plug. [Fastener kit #3299](https://www.adafruit.com/product/3299) is also available through The Pi Hut. |
| [Pimoroni](https://shop.pimoroni.com/search?q=ESP32-P4) | No exact 4.3-inch kit verified. Its [payment FAQ](https://shop.pimoroni.com/pages/frequently-asked-questions) and [Adafruit’s payment guide](https://learn.adafruit.com/choosing-shipping-and-payment-options-on-adafruit-com?view=all) do not list Bitcoin. |

The camera adds a cradle, locking key, coupler, ribbon and pads. Use the [camera parts and fit checks](Camera/README.md) before sourcing them. Typical Raspberry Pi camera extensions have the wrong pitch.
