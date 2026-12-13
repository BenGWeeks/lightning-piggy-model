# Optional red indicator eye

[Parts and order links](../../BOM.md#optional-red-led-eye) · [Print projects](PrusaSlicer/) · [STLs](Print/) · [Wiring](#connect-to-the-board)

Choose an open holder with a mechanical lock or a closed printed diffuser for the grille-side eye. The opposite eye takes the [black insert](../../BUILD.md#black-eye-inserts) or [camera](../../BUILD.md#optional-camera). The render illustrates the diffuser.

[![Red LED and camera](../../Renders/One-led-camera.png)](../../Renders/One-led-camera.png)

## Choose the back before printing

The stock recess has a solid floor. The LED back opens that recess from inside, with a shoulder for the holder and a shallow wire channel into the display bay. **Only the back changes.** Use the matching display half and the normal speaker and tail hardware.

For [yellow bolts](../Bolt/#add-the-red-eye), use the MMU3 display and LED back with the same trays. The single-colour plates below use the [standard display](../PrusaSlicer/Piggy-Display.3mf) and [two required socket trays](../USB.md).

| Print | MK3S / MK3S+ project | PLA | Normal time |
|---|---|---:|---:|
| Start here | [Eye trial](PrusaSlicer/Piggy-Trial.3mf) | 29.17 g | 2 h 04 min |
| Printed diffuser only | [RedEye](PrusaSlicer/Piggy-RedEye.3mf) | 1.06 g | 11 min |
| Raised lightning bolt, open pupil | [Back and six small parts](PrusaSlicer/Piggy-USB-Back-LED-Camera-Bolt.3mf) | 299.80 g | 17 h 57 min |
| Standard grille, LED pocket | [Back](PrusaSlicer/Piggy-Back.3mf) | 287.95 g | 16 h 45 min |

Estimates cover each named project alone. Open at 100% in PrusaSlicer 2.9.4 with PLA, a 0.4 mm nozzle and 0.20 mm layers. The insert prints flange down without supports. The trial and backs print seam down with snug supports. Clear the side passage, roof and wire channel before assembly. The trial includes the seat and first bend only. Check extrusion and light transmission with your actual filament and hardened nozzle.

## Connect to the board

Use the 40-way female **J3** on the **Waveshare ESP32-P4-WIFI6-Touch-LCD-4.3**. With the RTC socket on the right, the two contacts form the far left column across the short dimension. The drawing follows the case markings. Check the [Waveshare pinout](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-4.3#pinout-definition) and [schematic, sheet 1](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3-schematic.pdf) for your revision. With power disconnected, identify ground by continuity to a known GND. Mark that side of the unkeyed plug.

![J3 end pair and series resistor circuit](../../Renders/One-led-wiring.svg)

1. Solder **J3 pin 39 (GPIO48) → 1 kΩ → yellow wire → LED anode (+)**. Keep the resistor in the flexible harness near the board, away from the plug bend and the eye. Solder **LED cathode (−) → black wire → J3 pin 40 (GND)**. Check polarity in diode mode before cutting the legs. Insulate each joint and the resistor separately, leaving only the mating pins exposed.
2. Start with 220 mm of each wire. The proposed path is about 180 mm to the plug area. Trim after a dry fit, leaving enough slack to open the case and unplug by the plastic body. Keep the plug on the cable so the board remains removable. Leave the speaker and camera connectors free.
3. Check GPIO48 is unused in the running firmware, including any separate I²S amplifier. Configure it as a 3.3 V output, initially low. Drive high for light and low for off. With about 2 V forward drop the estimate is (3.3 − 2) / 1000 ≈ 1.3 mA. Actual brightness and current need measurement. Never bypass the resistor or connect to 5 V. The CAD project includes no firmware.

## Open pupil and lock

[![Exploded LED holder and assembly sequence](../../Renders/One-open-eye.png)](../../Renders/One-open-eye.png)

The seven-part project prints the raised back, two alternative camera cradles, a camera key, [OpenEye](OpenEye.sc), [LEDKeeper](LEDKeeper.sc) and [LEDKey](LEDKey.sc). The last three layers raise the grille bolt 0.6 mm. The project uses one filament throughout. To make a black pupil, reprint [just the open holder](PrusaSlicer/Piggy-OpenEye.3mf). The [lock project](PrusaSlicer/Piggy-LED-Lock.3mf) supplies the cap and key as spares.

1. With power off, test the holder, cap and key separately in the printed sample. Use the diffused 3 mm LED. The 2.5 mm throat leaves the light path open.
2. Fit the LED dome first. Keep the insulated leads at most 1.6 mm thick each, one above the other at 2.54 mm centres. Slide the slotted cap over the leads sideways, then push the fingers into the holder.
3. Before installing the speaker, lower the assembly from the seam about 13 mm behind the seat. Slide it towards the snout. Insert the key full-width end first with the rails towards the snout and the tab towards the seam.
4. Route the pair between the rails and through the tab relief into the shallow groove. Check that the closed shell traps the key without pinching the wires. Stop if the seat rattles or needs force. For removal, free the wires and pull the tab towards the open seam.

In assembly coordinates rotate [OpenEye](OpenEye.step), [LEDKeeper](LEDKeeper.step) and [LEDKey](LEDKey.step) by −90° about Y. Translate each to Z = 28.397 mm with XY offsets (−85, 31.395), (−83, 31.395) and (−55.3, 0.4) mm respectively. [Check insertion and retention](../../Source/check_lock.py) against the raised back and display.

## Fit the eye

For the closed RedEye diffuser only, use the adhesive method below.

1. Test the LED through the printed diffuser with the resistor in circuit. Disconnect power before soldering or fitting. Keep the insulated joints within Ø1.6 mm each, leads on 2.54 mm centres and the rigid length within 13 mm from the rear of the LED package. Finish all heating away from the PLA.
2. Insert the LED from the open flange end. Aim for the back of the LED body about **5.8 mm inside** the insert. Check the dome clears the 1.2 mm skin. Secure the LED with a small amount of nonconductive flexible adhesive at the rear. Keep it off the optical surfaces.
3. Before fitting the speaker, lay the back open. Hold the diffuser parallel to the eye bore, face towards the snout. Start about **13 mm towards the tail** from the final seat. Feed the flexible wires back towards the seam. Lower the assembly through the seam until the pupil is aligned, then slide it towards the snout. The Ø12.6 flange stops inside the Ø10 opening. Check it sits flush at the rim, then bond the flange to the shoulder to resist pushes from outside.
4. Guide both wires back to the seam, down the shallow groove and towards the tail under the screw boss. Tape them below the mating plane. Cross into the screen cavity at the open end, pass above the camera ribbon and route on the board side of the USB loop. Keep joints and slack out of screw paths, speaker and socket trays. Plug into J3 and check the halves meet freely before tightening.
5. Confirm the adhesive has cured, nothing can come loose, and the unit can be opened without straining J3. Test off, on and reset with the camera and audio active. This prototype has no physical fit, brightness, retention or child-safety testing. Keep loose small parts away from children.

## CAD and checks

For SolidWorks replace the original back at the assembly origin with [Back.step](Back.step) or [BackBolt.step](BackBolt.step). Rotate [RedEye.step](RedEye.step) −90° about Y and place the rear centre at (−85, 31.395, 28.397) mm. The Ø9.6 body has 0.20 mm nominal clearance per side. Edit the [diffuser](RedEye.sc) or [cut tool](EyeCut.sc) separately in SolidCraft.

For a custom back, subtract [EyeCut.step](EyeCut.step) from the pink solid at the original assembly origin. [Subtract.stl](Subtract.stl) is the same **negative volume** in back print coordinates. Preserve its relative origin. Neither cutter is printable hardware. The supplied LED backs already include the cut. The [two-colour LED back](../Bolt/#add-the-red-eye) uses the same cut in the pink solid. Both yellow solids remain unchanged.

The [clearance check](../../Source/check_led.py) uses an envelope from the [Adafruit 4202 red LED drawing](https://cdn-shop.adafruit.com/product-files/4202/C176-001_Fedy____FD-3AR40-1.pdf). No supplier STEP was available for this part. The envelope uses a Ø3.2 × 5.5 mm cylinder and a Ø5 mm flange allowance including flash. At 5.85 mm insertion the minimum CAD gap is 0.177 mm. Check actual flash and print tolerances. Both backs passed the two insertion sweeps. The optional route check samples a wire centreline against local meshes, two camera paths and two panel lead lengths. It excludes plug and resistor geometry, slack, solder variation and wire bending forces.

### Rebuild

Start with the [CAD dependencies, local supplier meshes and render setup](../#hardware-and-renders). Run from the repository root. Use the Blender Python environment for the studio commands.

    work=$(mktemp -d)
    python Source/led.py --save "$work/RedEye.sc" > "$work/RedEye.json"
    python Source/led.py --cut --save "$work/EyeCut.sc" > "$work/EyeCut.json"
    for part in RedEye EyeCut; do
        solidcraft-cli run "$work/$part.json" --out "$work/$part.step" || exit 1
        cp "$work/$part.sc" "$work/$part.step" One/LED/
    done
    python Source/led_parts.py
    python Source/raised.py
    python Source/check_lock.py
    python Source/check_led.py --route
    python Source/studio.py led 1380 6
    python Source/studio.py led-camera 1380 6
    mkdir "$work/thumb"
    PIGGY_LED=1 PIGGY_THUMBNAILS="$work/thumb" python Source/studio.py beds 600 3
    python Source/prusa.py --led --images "$work/thumb" --slice-dir "$work"
    python Source/support_report.py "$work"/*.gcode

Run the [MMU build](../Bolt/) first if the grille or LED cut has changed. The raised back uses its BackLED.step. Omit the route flag to check just the supplied STEP files without local supplier meshes.

### Update the seven-part project

Use [Piggy-USB-Back-LED-Camera-Bolt.3mf](PrusaSlicer/Piggy-USB-Back-LED-Camera-Bolt.3mf) as the layout template. The single-part project generator leaves this file alone. Export the three eye parts from their SolidCraft files in print orientation. After regenerating the raised back, replace each changed part in PrusaSlicer, keeping its position. Save a new project and run [check_prints.py](../../Source/check_prints.py).

| Object | Bed centre X, Y in mm | Rotation about Z | Walls |
|---|---|---:|---:|
| [BackBolt](Print/BackBolt.stl) | 125, 105 | 0° | 3 |
| [LEDKey](Print/LEDKey.stl) | 51, 18 | 90° | 3 |
| [Cradle](../Print/Cradle.stl) | 87, 18 | 0° | 2 |
| [CradleWide](../Print/CradleWide.stl) | 110, 18 | 0° | 2 |
| [Key](../Print/Key.stl) | 145, 18 | 90° | 2 |
| [LEDKeeper](Print/LEDKeeper.stl) | 182, 18 | 0° | 3 |
| [OpenEye](Print/OpenEye.stl) | 205, 18 | 0° | 3 |

Keep supports off for the six small parts. Use the LED back profile for the shell. Check the support paint on the speaker lettering and outer eye lip after replacing the mesh. Block the four Ø4.1 mm M3 pocket roofs at 60 mm and the two Ø3.2 mm amplifier bore roofs at 20.8 mm above the bed. Keep the rings at 15.2 mm supported. Keep support under the eye channel, grille and USB pocket. In Preview, check for a clear pupil opening, three solid layers of raised bolt at Z = 64.2–64.6 mm and separation between the front row and the shell supports.
