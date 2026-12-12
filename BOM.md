# Bill of materials

Quantities cover **one USB-powered Lightning Piggy**. Pocket, Classic and Plump use the same purchased parts. Choose one size for both printed halves. Check any accessories supplied with your board before ordering duplicates.

**Start with the two STEP-checked assemblies.** Buy the Waveshare screen and the exact Same Sky driver below. Try the small print samples before committing to a full build. The cable, fasteners, wiring and optional camera still need supplier models or a physical trial. [See what was checked](#fit-evidence).

The [Waveshare kit](https://www.waveshare.com/esp32-p4-wifi6-touch-lcd-4.3.htm) has two microphones on the PCB. The separate [rectangular module](https://www.waveshare.com/img/devkit/general/1217_speaker_8%CE%A9_2W_GH1.25_2PIN.jpg) is a speaker. No matching STEP was available for that accessory. Keep it for testing the board separately.

## Parts to source

| Qty | Part | Specification and fit |
|---:|---|---|
| 1 | [Waveshare ESP32-P4-WIFI6-Touch-LCD-4.3](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-4.3) | **SKU 33874**, standard version without camera. Includes the 4.3-inch touchscreen. The glass measures 114.4 × 66.8 mm. |
| 1 | **Same Sky CMS-28588N-L152** · [Farnell UK 4893252](https://uk.farnell.com/same-sky/cms-28588n-l152/speaker-550hz-8ohm-2w-28mmx5-5mm/dp/4893252) · [DigiKey UK](https://www.digikey.co.uk/en/products/detail/same-sky-formerly-cui-devices/CMS-28588N-L152/6137743) | 8 Ω, 2 W, Ø28 × 5.5 mm. Order the **unsuffixed** version with 152 mm bare leads. The A and B suffixes use other connector families. |
| 1 | Speaker harness | Locking two-position GH 1.25 mm plug with tails. Allow about 220 mm of wire overall, including the speaker leads. See [termination options](#speaker-wiring). |
| 2 | Heat-shrink sleeves | Insulate each splice separately and leave the joints inside the screen opening. |
| 1 | Right-angle USB-C lead | Slim 90° plug at the board end. Choose a data-capable lead for programming. A pink pre-coiled section forms the tail shown in the renders. Check the plug dimensions below. |
| 1 | USB power source | A compatible USB supply or powered host port for continuous use. Match the far end of the cable to the source. |
| 2 | Thread-forming screws for plastic | **3 × 16 mm**, head diameter under 7 mm. The shells have 2.6 mm pilots, 3.6 mm clearance holes and 8 mm driver access. Check the pilot fit in your filament. |
| 4 | Display machine screws | **M2.5 × 6 mm** measured under the head. Use heads up to Ø5 × 2.4 mm. Verify thread depth with the actual standoffs. |
| Optional | Soft rim pads | Up to **0.5 mm** thick on the inactive glass rim only, if needed to stop rattling. The screws hold the module. |
| 1 set | Soft speaker pads | Thin foam or similar compliant material. Trim to the rigid rim to prevent rattling while leaving the diaphragm and nostrils clear. |

The board takes power through **USB TO UART**. Leave BAT empty. The design uses a single cable with an integral elbow, so there is no separate USB adapter, panel socket or battery to buy. See [Waveshare’s connector layout, sheet 2](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3-schematic.pdf#page=2).

## Fit evidence

| Part | Evidence and remaining checks |
|---|---|
| Waveshare display and PCB | [Manufacturer STEP in ZIP](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3.zip) · [Enclosure and mount checks](Checks/Interference.txt). Verify actual thread depth before fitting screws. |
| Same Sky speaker | [Manufacturer STEP AP214](https://www.sameskydevices.com/product/resource/3dmodel/cms-28588n-l152) · [Drawing, page 2](https://www.sameskydevices.com/product/resource/cms-28588n-l152.pdf#page=2) · [STEP and wire checks](Checks/Speaker.txt). The Ø29 × 6.7 mm seat has nominal clearance of 0.5 mm per side and 1.2 mm total in depth. At the drawing’s maximum Ø28.2 × 5.7 mm, these become 0.4 mm and 1.0 mm before print tolerances. |
| USB cable, fasteners and speaker plug | Specification only. No exact purchased part has passed a supplier STEP check. The USB and screw volumes in Hardware.step are layout aids. The board STEP includes its sockets. |
| Camera, coupler and extension | [Experimental](Camera/). No verified component STEP files for the detachable hardware. Cable length and retention use trial dimensions. |
| Filament, flexible pads and external power | Size to the print and chosen cable. There is no internal battery or power supply cavity. |

## Speaker wiring

[![Standard and optional audio connections](Renders/Audio.svg)](Renders/Audio.svg)

**For the standard speaker**, the [board schematic](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3-schematic.pdf) shows U15 driving SPK (H4). Pin 1 is speaker positive and pin 2 is speaker negative. Neither lead goes to ground. The [40 mm rear speaker option](Rear-40/) has a separate amplifier and a different parts list.

[See the cutaway and wire path](Renders/B-nose.svg).

The board needs a **locking GH 1.25 mm** plug. Use a matching prewired pigtail or, if appropriate for your board revision, make one from a [JST GHR-02V-S housing](https://uk.farnell.com/jst-japan-solderless-terminals/ghr-02v-s/conn-housing-rcpt-2pos-1row-1/dp/5113036) and a [JST AGHGH28K152 double-ended lead](https://www.digikey.co.uk/en/products/detail/jst-sales-america-inc/AGHGH28K152/6009449) cut at its midpoint. That yields two pre-crimped tails about 76 mm long. Label polarity before assembly. Compare the latch and pin order against the supplied plug before connecting. Dry-route the wires before trimming, then join them to the speaker leads with power disconnected. The harness is a candidate pending a mating check.

## Parts to printion with 152 mm bare leads. The A and B suffixes use other connector families. |
| 1 | Speaker harness | Locking two-position GH 1.25 mm plug with tails. Allow about 220 mm of wire overall, including the speaker leads. See [termination options](#speaker-wiring). |
| 2 | Heat-shrink sleeves | Insulate each splice separately and leave the joints inside the screen opening. |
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

Try the [four-hole display gauge](Fit-tests/Display-mounts.stl) with the board and screws. For any size, print **one each** of the [display-side nose](Fit-tests/Speaker-display.stl) and [back-side nose](Fit-tests/Speaker-back.stl). The downward wire relief makes this pair handed. Align the two channels before checking the fit.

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

These dimensions describe a [checked cable envelope](Checks/Interference.txt). No retail cable or speaker has been physically verified. Check the cable’s permitted bend radius and dry-fit both parts before closing the shells.

## Tools

Have a 3D printer or printing service, drivers matching the screws with at least 50 mm reach and shafts up to Ø6 mm for the display, a ruler or callipers and scissors for the pads. For a spliced harness, allow for wire strippers, a soldering iron, solder and heat-shrink tubing. A desk clip is optional for keeping cable pulls off the board.

[Display mounts](Renders/B-mounts.png) · [Exploded view](Renders/B-exploded.png) · [Print and assembly guide](BUILD.md) · [Project overview](README.md)

## Sourcing for a UK build

Amazon UK availability for the exact parts is unverified. No single supplier was confirmed for the complete build. Check the exact board suffix, connector pitch and mechanical drawings before ordering.

| Supplier | Useful parts and limits |
|---|---|
| [Waveshare](https://www.waveshare.com/esp32-p4-wifi6-touch-lcd-4.3.htm) | Choose **33874** for the standard build or **33875** for the [experimental camera eye](Camera/). Each includes a rectangular speaker. This nose is sized for the separate Same Sky driver. |
| [OpenELAB](https://openelab.io/products/waveshare-esp32-p4-wifi6-4) | Lists the 33875 camera kit. Check dispatch and UK shipping before ordering. |
| [The Pi Hut](https://thepihut.com/pages/faqs) | Lists Bitcoin at checkout. The [Adafruit fastener kit](https://thepihut.com/products/adafruit-black-nylon-screw-and-stand-off-set-m2-5-thread) contains M2.5 × 6 mm nylon screws. Check head clearance on the gauge. The [standalone P4 board](https://thepihut.com/products/esp32-p4-wi-fi-6-dev-board) has a different layout. [Suggest the exact kit](https://support.thepihut.com/hc/en-us/articles/360008931657-Product-suggestions). |
| [Adafruit](https://www.adafruit.com/product/6486) | Speaker #6486 is too large for this revision. The 36 mm pocket in older files has been retired. [Fastener kit #3299](https://www.adafruit.com/product/3299) is also available through The Pi Hut. |
| [Pimoroni](https://shop.pimoroni.com/search?q=ESP32-P4) | No exact 4.3-inch kit verified. Its [payment FAQ](https://shop.pimoroni.com/pages/frequently-asked-questions) and [Adafruit’s payment guide](https://learn.adafruit.com/choosing-shipping-and-payment-options-on-adafruit-com?view=all) do not list Bitcoin. |

**Substitution warning.** The [CMS-28528N-L152](https://www.sameskydevices.com/product/resource/cms-28528n-l152.pdf#page=2) has tabs spanning 37.6 mm despite the 28 mm basket. Check the complete part number before ordering.

The camera adds a cradle, locking key, coupler, ribbon and pads. Use the [camera parts and fit checks](Camera/README.md) before sourcing them. Typical Raspberry Pi camera extensions have the wrong pitch.
