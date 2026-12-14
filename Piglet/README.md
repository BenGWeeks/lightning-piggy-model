# P1 ROBOTECHY — Piglet

Both halves have [engraved soles](../Renders/One-soles.png). The front foot reads `P1 ROBOTECHY` and the rear foot reads `PIGLET V1.0`. The lettering is recessed 0.6 mm so the feet sit flat.

[SolidCraft](Piglet.sc) · [STEP for SolidWorks](Piglet.step) · [STLs](Print/) · [PLA projects](PrusaSlicer/) · [Two-colour files](Bolt/) · [Shopping list](../BOM.md#p1-robotechy--piglet)

| Display side | Speaker side |
|---|---|
| [![Piglet with its two-inch screen and detachable tail](../Renders/One-piglet.png)](../Renders/One-piglet.png) | [![Piglet with the yellow bolt set into the grille](../Renders/One-piglet-back.png)](../Renders/One-piglet-back.png) |

**Prototype for the [Waveshare ESP32-S3-Touch-LCD-2-C, SKU 29668](https://www.waveshare.com/esp32-s3-touch-lcd-2.htm?sku=29668).** The screen graphic is illustrative. This release covers the enclosure. Firmware, camera extension, audio and a physical build still need testing. Start with two black pupils.

The shell measures **145 × 97.6 × 114.0 mm** from snout to rump, display to grille and soles to ear tips. It is 30% shorter than the [4.3-inch P3 ROBOTECHY — Daddy](../One/). The ears stand taller relative to the body, the eye domes are 41 mm across and the pupils retain the full 10 mm openings. The two halves mate only with each other.

## Packing the Piglet

Use a box measuring **120 × 150 × 100 mm inside**. Unplug the external tail. Lay the Piglet on its grille with the display facing up and its snout pointing along the 150 mm side. Keep the cable separate. Check that the lid clears the bezel without pressure on the glass.

| Box axis | Piglet dimension | Total clearance |
|---|---:|---:|
| 120 mm | Soles to ear tips · 114.0 mm | 6.0 mm |
| 150 mm | Snout to rump · 145.0 mm | 5.0 mm |
| 100 mm | Grille to display surround · 97.6 mm | 2.4 mm |

These are nominal CAD clearances before print tolerances, packaging and any liner. A 90 mm lid height is too shallow. Allow a larger box for protective padding.

Use the 145 mm shells and matching short key together. The revised amplifier back still mates with the previous 145 mm USB extension display half. The 145 mm Piglet moves the four shell screws to a 70 × 71 mm pattern and shortens the camera key. Keep the shared USB trays, pupils and speaker hardware at 100%.

## Print list

Open each 3MF as a **project** at 100%. The single-colour plates use an Original Prusa MK3S/+, 0.4 mm nozzle, PLA and 0.20 mm layers. Shells print seam down with three walls, 10% infill and snug supports from the bed. Check the supports around the bezel and eye in preview. Keep the saved layout when slicing the combined project.

**Camera PCB option** · Use the [alternate one-plate projects](Camera/PCB/) for either 24-pin Sourcing Map board. They include the relieved display half and the 8° cradle. The following stock plates suit the inline extender with a cradle change.

**One MK3S+ print with Pimoroni trays** · [Piglet-PLA.3mf](PrusaSlicer/Piglet-PLA.3mf) · **280.80 g · 19 h 34 min** in PrusaSlicer 2.9.4. This eight-piece plate covers the 66 mm build. Choose two pupils or one pupil and the camera cradle and key during assembly. Paint the pupils black or print them separately in black PLA. For the 40 mm speaker, also print the adapter and strap below.

[![Both shells seam down, two pupils, two USB trays, a sliding key and a camera cradle on the MK3S+ bed](../Renders/One-piglet-plate.png)](../Renders/One-piglet-plate.png)

**Amazon USB-C option** · [Piglet-PLA-106.3mf](PrusaSlicer/Piglet-PLA-106.3mf) uses the [YINGAYOU-106 trays and longer cable route](../One/USB106.md). Allow **280.72 g and 19 h 35 min**. Both 66 mm plates use the same shells. With the 106 cable and a 40 mm driver, print the adapter and [Strap106](../One/PrusaSlicer/Piggy-Strap106.3mf) in place of the standard strap.

### Individual plates

Use these projects to print parts separately or in different colours.

| Quantity | Project | PrusaSlicer 2.9.4 estimate |
|---|---|---:|
| 1 | [Display](PrusaSlicer/Piglet-Display.3mf) | 132.39 g · 8 h 39 min |
| 1 | [Back with integral grille](PrusaSlicer/Piglet-Back.3mf) | 141.17 g · 10 h 09 min |
| 1 plate | [Both USB trays](../One/PrusaSlicer/Piggy-Tray.3mf) | 4.65 g · 27 min |
| 2, or 1 with camera | [Black pupil](../One/PrusaSlicer/Piggy-Pupil.3mf) | Print one per eye without a lens |
| 1 each for 40 mm only | [Adapter](../One/PrusaSlicer/Piggy-Adapter.3mf) and [strap](../One/PrusaSlicer/Piggy-Strap.3mf) | Reuse the shared prints |
| 1 each for camera only | [OV5640 cradle](PrusaSlicer/Piglet-Cradle.3mf) and [key](PrusaSlicer/Piglet-Key.3mf) | 3.20 g · 23 min combined. For ADA4524 substitute the [8° cradle](Camera/Piglet-Cradle8.3mf) and keep this key. |

For **yellow bolts**, replace the first two projects with [MMU3 display](Bolt/Display.3mf) and [MMU3 back](Bolt/Back.3mf). Allow 303 g of PLA and 21 h 45 min including purges. Load pink in slot 1 and yellow in slot 2. Keep the two yellow islands on the back together. If using the [split STLs](Bolt/), import both colours of each half as a single multipart object with a shared origin. The single-colour option has a smooth forehead and a lightning silhouette in the vents.

## Assembly

[![Exploded P1 ROBOTECHY — Piglet with GF0668, amplifier, USB trays, brass inserts, S3 display and enlarged OV5640 parts](../Renders/One-piglet-assembly.png)](../Renders/One-piglet-assembly.png)

The 66 mm assembly shows the rim seal and four ear washers. The enlarged OV5640 detail uses the [8° trial cradle](Camera/). The lower diagrams show the display-side ribbon, the locking lead between the two halves and the USB tray choices. The amplifier model is the Adafruit 3006 reference. The wire colours, socket mouldings and coupler are illustrative. Use the tables for pin numbers. **Choose sound or camera before wiring.**

[![Piglet mating faces with the back on the left and the display, brass inserts and OV5640 slot on the right](../Renders/One-piglet-inside.png)](../Renders/One-piglet-inside.png)

1. **Test the interfaces.** Print the [shell joint](../One/PrusaSlicer/Piggy-Joint.3mf), [speaker seat](../One/PrusaSlicer/Piggy-Seat.3mf) and [split USB sample](../One/USB.md). Check the selected extension’s flange, elbow direction and external plug insertion on real parts. Test the screen and one option at a time on the bench. For sound, [solder and insulate the leads](#amplifier-connection) before fitting either board.
2. **Prepare the shells.** Remove support, clear all 22 vents and check both seam planes meet without rocking. Fit [four M4 inserts](../BUILD.md#shell-inserts) flush in the display half. The Ø5.8 × 6 mm pockets continue into screw-tip reliefs. Before installing electronics, [fit four M3 speaker inserts](../BUILD.md#speaker-inserts) in the back, plus two in the adapter for the 40 mm option. For sound, fit two M2 inserts in the amplifier posts. Fit Ø9.6 × 4 mm black pupils level with each lip using small dots of flexible adhesive on the sides. Keep the display-side eye clear for a camera.
3. **Fit the display from outside.** With the snout on your left, orient the USB-C socket towards the tail. The 58.8 × 37.1 mm cover has a nominal 0.45 mm perimeter gap. Support the frame and start all four M2 × 4 mm countersunk screws from the seam. The post pattern is 42.2 × 29 mm. Check that the 90° heads sit flush, the nominal 1.7 mm protrusion engages the threads and no screw bottoms out. Tighten gently in diagonal pairs. Stop if glass lifts or a rib spreads.
4. **Fit the optional camera** before the power lead covers the wiring bay. Follow the [camera checks](#optional-camera) below.
5. **For sound, fit the [amplifier](../BUILD.md#amplifier-mount) before the speaker.** Point the terminal towards the speaker well and route the leads through the open edge. Use the shared [66 mm hardware](../BUILD.md#66-mm-direct-mount) for Same Sky GF0668 or the trial Sourcing Map SM66. For Adafruit 3968 use the [40 mm adapter and strap](../BUILD.md#40-mm-adapter-mount). The shoulder is 36 mm from the seam. Use M3 × 10 mm screws for the 66 mm ears or M3 × 12 mm for the adapter and M3 × 35 mm for its strap. Check gasket compression and cone travel. The 25 mm reference speaker leaves zero space for a magnet pad. Add equal spacer washers under the posts for that depth and verify screw engagement. Measure the real driver first.
6. **Skip this connection for the camera.** Follow the [S3 amplifier wiring](#amplifier-connection) for either speaker. For sound, unplug the camera from J1 before applying power. The P4 H4 harness and GPIO48 LED instructions apply only to Daddy.
7. **Route USB-C.** Insert the right-angle plug with power disconnected. Run a relaxed loop towards the snout in the bay behind the display, then return to the tail at the seam. [Capture the socket between the two trays](../One/USB.md#install) without the supplied panel screws. Check for pinched wires, full insertion both ways and strain on the board socket. Keep the speaker leads and camera ribbon clear of the loop and seam.
8. **Close the shell.** Check the seam meets by hand. Start four M4 × 50 mm countersunk screws from the grille side. Tighten evenly without drawing a gap closed by force. Check all four feet, plug retention, touch response, your chosen function and heat under load.

### Amplifier connection

For **sound**, the [prewired five-way locking pair](../BOM.md#electronics-and-power) is the one disconnect between halves. Solder the free ends to the boards. Leave the camera socket **J1 empty**. Disconnect USB and any battery before changing the wiring.

Check the [Waveshare schematic](https://files.waveshare.com/wiki/ESP32-S3-Touch-LCD-2/ESP32-S3-Touch-LCD-2_V2.pdf), [board markings](https://docs.waveshare.com/ESP32-S3-Touch-LCD-2) and [amplifier pad labels](https://learn.adafruit.com/adafruit-max98357-i2s-class-d-mono-amp/pinouts) against the parts in hand. The rows below are suggested wire assignments. The illustration groups signals for readability. Physical pad order and lead colours can differ.

| Wire | Display half · Waveshare S3 | Grille half · MAX98357A |
|---|---|---|
| 1 | P1 pin 14 · 5 V | VIN |
| 2 | P1 pin 13 · GND | GND |
| 3 | P2 pin 7 · GPIO15 | BCLK |
| 4 | P2 pin 8 · GPIO13 | LRC / WS |
| 5 | P2 pin 9 · GPIO11 | DIN |

1. **Match the leads.** Use one supplied pair. Put the recessed contacts on the powered display side. Latch the two housings together, trace each conductor end to end with a meter and label both ends. Check for shorts. Verify supply capacity and contact ratings. Keep clear of VBAT on P2.
2. **Display half.** Dry-route the five 22 AWG wires. Leave enough slack to open the seam and release the latch. Slip heat shrink over each wire, solder to the existing male pin and insulate each joint separately. Support the wires so opening the case cannot pull on the pins. The inline connector mates only with its supplied partner.
3. **Grille half.** Omit the loose header. Check that each stripped conductor fits its pad without force. Solder the five leads directly. Keep tails below the 3.2 mm standoff height. Solder the terminal block if supplied loose. Solder and sleeve a separate wire pair at the speaker tabs and clamp the other ends to the matching + and − terminals. Keep both outputs isolated from ground.
4. **Close and test.** Verify continuity and polarity again with power off. Latch the harness, keep the bundle clear of the USB loop and speaker, then test at low volume with firmware configured for the pins above. To open, disconnect power and pull the housings apart by the latch. For camera use, isolate the loose display-side connector and disable I²S. The camera uses the [same three GPIOs](Camera/#why-sound-and-camera-are-separate).

A [CAD check](../Source/check_piglet_extension.py) reserves a 30 × 11 × 20 mm box on the display side, just towards the snout from the centre. This leaves 3.34 mm to the nearest part in the standard STEP and over 4 mm to the simulated USB jackets. With local route106 meshes, add `--hardware` to check both speakers and the spaced 106 strap. The strap leaves 2.2 mm. The box is a trial allowance. Measure the latched housing and check wire bends, retention and slack before closing. No bench audio test has been performed.

### Speaker options

[![Shared amplifier pocket with heat-set inserts and leads facing the driver](../Renders/One-amp.png)](../BUILD.md#amplifier-mount)

Print the [small amplifier trial](../One/PrusaSlicer/Piggy-Amp.3mf) to check the terminal, insert fit and two M2 × 6 screws. The [amplifier check](../Source/check_amplifier.py) allows an 8 × 8 mm terminal footprint up to 12 mm high. For the BTFO alternative, check 12.7 mm mounting centres and the terminal with the block fitted. The seller gives the PCB outline only. Do this before fitting inserts in the full shell.

[![Internal mounts for the 66 mm Same Sky GF0668 and the 40 mm Adafruit 3968 with its adapter and strap](../Renders/One-piglet-speakers.png)](../Renders/One-piglet-speakers.png)

Both options use the same grille half and a separate MAX98357A amplifier. The [40 mm exploded view](../Renders/One-adapter.png) shows which inserts go into the adapter. Check the gasket and any spacers on the real hardware before tightening the strap.

## Optional camera

The **eye opening** is shared. The Piglet uses the 2-C kit's OV5640 with its own cradle marked **OVREF 5640** and a shorter key. The S3 parallel camera connector differs from the 15-contact P4 CSI interface. The larger pig's OV5647 carriers, ribbon and LED holder are unsuitable here.

**Disconnect power and unplug the five-way amplifier lead before installing the camera.** The camera and amplifier share GPIOs. Insulate the exposed contacts and disable I²S. Follow the [wiring and bench checks](Camera/#fit-and-test-in-this-order) to test the camera directly, verify all 24 connections and then test the extension. Disconnect power again before assembly.

- **Stock upright cradle** — Use only with an extension you have checked for clearance. Seat the lens towards the snout with the flex down through the open edge. Tape the rigid sides clear of the glass. Guide the flex through the throat as you slide the carrier in from the seam, then move it about 9 mm towards the snout. Slide the key in behind it, rounded end first. Shim only the rigid housing if loose. Keep pressure off the lens, sensor and flex.
- **Adafruit 4524** — Keep the stock shell and key. [Print the 8° cradle](Camera/Piglet-Cradle8.3mf) and follow the [angled installation steps](Camera/#fit-and-test-in-this-order). The extender fouls the shell in the upright position.
- **Either Sourcing Map 24-pin PCB** — Use the [relieved display half and 8° cradle](Camera/PCB/) with the original key.

Stop if the key binds. Check for clipped corners, focus and reliable streaming with the halves loosely together. For an audio build, use a second black pupil.

## Verification

The STEP has eight solids. The checks rotate each STL reference to its print orientation and compare both surfaces to within 0.12 mm at mesh vertices. The camera check sweeps separate bounding boxes for the housing and flex through the entry slot and the entire 9 mm seating stroke. The two trays, adapter and strap match the Daddy parts after translation. The [fit check](../Source/check_piglet.py) tests the speaker envelope, insert bores, shell screws, USB gauges, board parts, camera, cradle and key. The reference assembly comes from [Waveshare's 2-C archive](https://files.waveshare.com/wiki/ESP32-S3-Touch-LCD-2/ESP32-S3-Touch-LCD-2-C.rar). The supplier geometry stays local. STEP imports into SolidWorks as solids without feature history.

For CAB0909, the [USB route check](../Source/piglet_route.py) samples two example lengths of free jacket, 189 and 195 mm, at Ø5 mm with a minimum centreline radius of 15.6 mm. Both are assumptions for a nominal 25 cm extension. Measure the flexible length between mouldings. Simultaneous routing with the camera extension and the actual socket and elbow still need checking. The [USB trial](../One/USB.md) checks the connector interface only. The revised horizontal strap clears the estimated neck even with the socket shifted 0.73 mm towards the snout and 0.40 mm down. A full 250 mm flexible section hits the display shell on the same loop. Check your actual lead and reroute any excess before closing.

## Rebuild

Use the [shared toolchain](../One/#rebuild) from the repository root. Edit [design.json](design.json) and the Piglet features in [solidcraft_build.py](../Source/solidcraft_build.py). Generate the new pair in a scratch directory. After inspection copy both native and STEP files into this directory before regenerating the other files.

    work=$(mktemp -d)
    python Source/solidcraft_build.py --piglet --save "$work/Piglet.sc" --cache > "$work/build.json"
    solidcraft-cli run "$work/build.json" --out "$work/Piglet.step"
    cp "$work/Piglet.sc" "$work/Piglet.step" Piglet/
    python Source/export_one.py --piglet > "$work/export.json"
    solidcraft-cli run "$work/export.json" --in Piglet/Piglet.sc --results
    python Source/forehead.py --piglet Piglet/Piglet.step
    python Source/prusa.py --piglet
    python Source/piglet_plate.py --both
    python Source/bolt_project.py --piglet ~/.config/PrusaSlicer/vendor/PrusaResearch.ini
    python Source/check_piglet.py
    python Source/check_amplifier.py
    python Source/piglet_route.py
    python Source/check_prints.py

For the supplier checks, extract the archive and set BOARD to the path of ESP32-S3-Touch-LCD-2-C.stp. The extractor checks the file digest before isolating the camera.

    python Source/piglet_board.py "$BOARD"
    python Source/check_piglet.py --board "$BOARD" --camera .vendor/Piglet/Camera.step

For the exploded view, retain [Cradle8.stl](Camera/Cradle8.stl) and generate the [106 tray meshes](../One/USB106.md) as well. For Blender, also prepare the [Daddy render assets](../One/#hardware-and-renders). Run these in the Blender Python environment. To refresh the project previews, pass the thumbnails directory as the value of the Prusa exporter’s --images option and rerun the MMU exporter. Run `python Source/piglet_plate.py --both` last to refresh both combined plates and their previews. Run `python Source/check_prints.py` to check the shells and painted supports against the individual projects.

    python Source/studio.py piglet 1500 7
    python Source/studio.py piglet-back 1500 8
    python Source/studio.py piglet-inside 1600 6
    python Source/studio.py piglet-speakers 1600 6
    python Source/studio.py piglet-assembly 2000 12
    python Source/studio.py piglet-plate 1200 5
    python Source/studio.py family 2000 8
    python Source/studio.py social 1280 6
    python Source/soles.py
    mkdir -p "$work/thumbs"
    PIGGY_PIGLET=1 PIGGY_THUMBNAILS="$work/thumbs" python Source/studio.py beds 640 3
    PIGGY_PIGLET=1 PIGGY_THUMBNAILS="$PWD/.vendor/Piglet/Bolt" python Source/studio.py bolt 500 3
