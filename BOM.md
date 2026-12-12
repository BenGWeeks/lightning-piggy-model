# Bill of materials

Quantities cover **one USB-powered Lightning Piggy**. Pocket, Classic and Plump use the same purchased parts. Choose one size for both printed halves. Check any accessories supplied with your board before ordering duplicates.

## Parts to source

| Qty | Part | Specification and fit |
|---:|---|---|
| 1 | [Waveshare ESP32-P4-WIFI6-Touch-LCD-4.3](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-4.3) | **SKU 33874**, standard version without camera. Includes the 4.3-inch touchscreen. The glass measures 114.4 × 66.8 mm. |
| 1 | Round speaker | **8 Ω, 2 W**. Allow up to **Ø36 × 10 mm** including tabs and terminals. The printed nose pocket is Ø37.1 × 12 mm. |
| 1 | Speaker lead | About 200 mm of two-core wire with a locking **GH 1.25 mm two-pin** plug for SPK. A pre-wired speaker can cover both speaker rows. |
| 1 | Right-angle USB-C lead | Slim 90° plug at the board end. Choose a data-capable lead for programming. A pink pre-coiled section forms the tail shown in the renders. Check the plug dimensions below. |
| 1 | USB power source | A compatible USB supply or powered host port for continuous use. Match the far end of the cable to the source. |
| 2 | Thread-forming screws for plastic | **3 × 16 mm**, head diameter under 7 mm. The shells have 2.6 mm pilots, 3.6 mm clearance holes and 8 mm driver access. Check the pilot fit in your filament. |
| 1 set | Removable double-sided display tape | **0.5 mm thick**. Cut narrow strips for the inactive glass rim. The top and bottom supports are only 1.7 mm wide. |
| 1 set | Soft speaker pads | Thin foam or similar compliant material. Trim to the rigid rim to prevent rattling while leaving the diaphragm and nostrils clear. |

The board takes power through **USB TO UART**. Leave BAT empty. The design uses a single cable with an integral elbow, so there is no separate USB adapter, panel socket or battery to buy. See [Waveshare’s connector layout, sheet 2](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3-schematic.pdf#page=2).

## Parts to print

Print **one display half and one back half** from the same row. Use your slicer’s estimate for filament quantity with your chosen material, walls and infill. The fit samples are optional and stay out of the finished build.

| Size | Display half ×1 | Back half ×1 | Cable fit samples ×1 each |
|---|---|---|---|
| A · Pocket | [Display STL](P4/A-Pocket/Display.stl) | [Back STL](P4/A-Pocket/Back.stl) | [Display](Fit-tests/A-Pocket-TailDisplay.stl) · [Back](Fit-tests/A-Pocket-TailBack.stl) |
| B · Classic | [Display STL](P4/B-Classic/Display.stl) | [Back STL](P4/B-Classic/Back.stl) | [Display](Fit-tests/B-Classic-TailDisplay.stl) · [Back](Fit-tests/B-Classic-TailBack.stl) |
| C · Plump | [Display STL](P4/C-Plump/Display.stl) | [Back STL](P4/C-Plump/Back.stl) | [Display](Fit-tests/C-Plump-TailDisplay.stl) · [Back](Fit-tests/C-Plump-TailBack.stl) |

For any size, print **two copies** of the [speaker sample](Fit-tests/Speaker-half-print-twice.stl) to check the basket, terminals and lead before printing the full nose.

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

Have a 3D printer or printing service, a long slim driver matching the screw heads, a ruler or callipers and scissors for the tape and pads. A desk clip is optional for keeping cable pulls off the board.

[Exploded view](Renders/B-exploded.png) · [Print and assembly guide](BUILD.md) · [Project overview](README.md)
