<p align="center">
  <a href="https://www.lightningpiggy.com/"><img src="Renders/title.svg" width="740" alt="Lightning Piggy Model"></a>
</p>

<p align="center">
  <a href="https://www.lightningpiggy.com/">Lightning Piggy</a> ·
  <a href="One/">P3 ROBOTECHY — Daddy</a> ·
  <a href="Piglet/">P1 ROBOTECHY — Piglet</a> ·
  <a href="BOM.md">Bill of materials</a> ·
  <a href="BOM.md#where-to-buy-in-the-uk">UK suppliers</a> ·
  <a href="BUILD.md#optional-camera">Camera eye</a> ·
  <a href="BUILD.md">Build guide</a> ·
  <a href="https://github.com/BenGWeeks/lightning-piggy-model/archive/refs/heads/main.zip">Download ZIP</a> ·
  <a href="Media/">Media kit</a> ·
  <a href="CONTRIBUTE.md">Contribute</a> ·
  <a href="LICENSE">MIT</a>
</p>

[![Lightning Piggy • P3 ROBOTECHY — Daddy with a 4.3-inch ESP32-P4 and P1 ROBOTECHY — Piglet with a 2-inch ESP32-S3, shown at the same scale](Renders/One-family.png)](Renders/One-family.png)

Choose your [Lightning Piggy](https://www.lightningpiggy.com/) by screen size. Both pigs have curved feet, an integrated speaker grille and a detachable pink USB-C tail. The Piglet has taller ears relative to its body and keeps the full-size pupils. For the yellow forehead and grille bolts shown above, use the two-colour files for [Daddy](One/Bolt/) or [Piglet](Piglet/Bolt/).

| Model | Waveshare display | Snout to rump × width × height | Files |
|---|---|---|---|
| [P3 ROBOTECHY — Daddy](One/) | ESP32-P4 · 4.3″ | 207 × 126 × 144 mm | [PLA projects](One/PrusaSlicer/) · [Build guide](BUILD.md) |
| [P1 ROBOTECHY — Piglet](Piglet/) | ESP32-S3 · 2″ | 145 × 98 × 114 mm | [One MK3S+ plate](Piglet/PrusaSlicer/Piglet-PLA.3mf) · [Prototype guide](Piglet/#assembly) |

Both cases are **v1.0**. Turn either half over with the snout on the left. The front sole identifies the model and maker, and the rear sole shows the name and case version. The 0.6 mm recesses print in the shell colour. The preview uses darker shading to show the cuts.

[![Soles of P3 Daddy and P1 Piglet with the model, ROBOTECHY, nickname and V1.0 on each half](Renders/One-soles.png)](Renders/One-soles.png)

See the [Lightning Piggy case guide](https://lightningpiggy.com/build/cases/) for other enclosures. P2 is reserved for the 3.5″ ESP32-S3. The original Classic uses a different board.

The **Piglet** takes up 46% less desk space, measured by the enclosing rectangle without the cable. It accepts the same 66 mm and 40 mm speakers. Sound requires an external amplifier on the S3. The [Piglet shopping list](BOM.md#p1-robotechy--piglet) covers the different display screws, amplifier and optional OV5640 eye.

Choose the standard **Pimoroni CAB0909** or the [YINGAYOU-106 trial mount](One/USB106.md) for the Amazon UK 30 cm cable. Both fit the same shell pocket. The pink tail unplugs at the pig. Two printed trays hold the socket when the case closes. Check the [socket trial](One/USB.md) before printing the shells. The fit still needs testing with the real extension and your external plug.

## P1 ROBOTECHY — Piglet

[![P1 ROBOTECHY — Piglet exploded assembly with the 66 mm speaker, I²S amplifier and optional OV5640 eye](Renders/One-piglet-assembly.png)](Renders/One-piglet-assembly.png)

**Choose sound or camera for the first build.** The [soldered five-wire harness](Piglet/#amplifier-connection) unplugs at one latch between the halves. The camera ribbon stays on the display side. The two options share three signal pins. For the [OV5640 trial](Piglet/Camera/), print the [8° cradle](Piglet/Camera/Piglet-Cradle8.3mf) separately and reuse the original key. The shell files are unchanged.

The [standard single-colour PLA project](Piglet/PrusaSlicer/Piglet-PLA.3mf) fits both shells, both USB trays, two pupils and the camera cradle and key on one MK3S+ plate. Allow **19 h 34 min and 281 g** for the 66 mm build. The 40 mm driver needs a separate [adapter and strap](BUILD.md#40-mm-adapter-mount). See the [speaker side](Renders/One-piglet-back.png), [both mounting options](Renders/One-piglet-speakers.png) and [Piglet print list](Piglet/#print-list) for the two-colour version and individual parts.

## P3 ROBOTECHY — Daddy

The following plates, wiring and exploded view cover the **4.3-inch P4**. For the 2-inch S3, use the [Piglet guide](Piglet/).

| Choose a print | Display half | Grille half |
|---|---|---|
| Single colour with the open LED eye and camera parts | [Display](One/PrusaSlicer/Piggy-Display.3mf) | [Seven-part plate](One/LED/PrusaSlicer/Piggy-USB-Back-LED-Camera-Bolt.3mf) |
| Single colour with a black grille-side pupil | [Display](One/PrusaSlicer/Piggy-Display.3mf) | [Standard back](One/PrusaSlicer/Piggy-Back.3mf) |
| Flush yellow bolts on the forehead and grille | [MMU display](One/Bolt/Display.3mf) | [Black pupil or LED back](One/Bolt/) |

The seven-part plate includes both camera cradles, their shared key, the raised grille bolt moulded into the back, and the [open LED holder, cap and sliding key](One/LED/#open-pupil-and-lock). Choose one cradle to install. The [two trays](One/PrusaSlicer/Piggy-Tray.3mf) print separately for every build. [Preview the first layer of both large plates](Renders/One-display-slice.png).

**Download** · [SolidCraft](One/Piggy.sc) · [SolidWorks STEP](One/Piggy.step) · [PrusaSlicer PLA projects](One/PrusaSlicer/) · [STLs](One/Print/) · [Assembly instructions](BUILD.md)

## How much bigger is it?

| Assembled shell | Original Robotechy | Waveshare 4.3-inch | Change |
|---|---:|---:|---:|
| Length, snout to rump | 145.0 mm | 207.0 mm | +43% |
| Width, display to grille | 101.0 mm | 125.8 mm | +25% |
| Height, soles to ear tips | 100.0 mm | 143.7 mm | +44% |

Allow **78% more desk space** for the rectangle around the shell, plus room for the USB tail. These measurements use both halves of each model in assembly coordinates, excluding the cable and the original flag. The [CAD notes](One/#verification) explain how to check the dimensions.

## One back, two speaker sizes

[![Daddy with matching yellow lightning bolts on the forehead and speaker grille](Renders/One-both.png)](One/Bolt/)

The grille is part of the back. The [two-colour shells](One/Bolt/) have flush yellow bolts. The [seven-part LED plate](One/LED/#choose-the-back-before-printing) has a raised pink bolt on the grille. All speakers load from the open centre seam. Both sizes use [four M3 brass inserts](BUILD.md#speaker-inserts) inside the speaker well. The 40 mm adapter takes two more for its strap. Four recessed M4 × 50 mm screws around the grille fasten the back to brass inserts in the display half. [See the joint in section](BUILD.md#shell-inserts).

[![Inside views of the 66 mm driver screwed directly into the shell and the 40 mm driver in its adapter](Renders/One-speakers.png)](BUILD.md#speaker-installation)

| Choose one driver | How it fits | Additional printed parts |
|---|---|---|
| **Same Sky GF0668 · 66 mm** | Four mounting ears attach to the internal shoulder. Uses the board amplifier. | None |
| **Sourcing Map · 66 mm** | [Amazon UK alternative](BOM.md#66-mm-direct-mount) on the same four screws. Test the [seat](One/PrusaSlicer/Piggy-Seat.3mf) first. | None |
| **Adafruit 3968 · 40 mm** | An adapter uses the same four inserts. A padded strap holds the magnet. Requires its own amplifier. | [Adapter and strap](One/PrusaSlicer/) |

[Test the amplifier mount](One/PrusaSlicer/Piggy-Amp.3mf) before printing Piglet or the 40 mm Daddy build. Both use [two M2 brass inserts and printed standoffs](BUILD.md#amplifier-mount).

The back is marked **GF0668 SM66** for direct mounting. The **3968** adapter and strap fit that same back. The [exploded view](Renders/One-assembly.png) shows the 66 mm speaker wired to SPK / H4. The 40 mm speaker uses the separate amplifier and leaves SPK empty.

## Detachable USB-C tail

[Fit the extension and check plug clearance](One/USB.md) with the split sample. A rounded 18 × 11 mm opening lets the external plug housing reach the recessed socket.

[![Removable pink USB-C cable connected to the recessed tail socket](Renders/One-connected.png)](One/USB.md)

## Black eye inserts

Print the same [black pupil](One/PrusaSlicer/Piggy-Pupil.3mf) **twice without a camera** or **once for the grille side with a camera**. With the LED back, only the display side can take this insert. [See how to secure it](BUILD.md#black-eye-inserts).

| Two inserts | One insert and a reference camera |
|---|---|
| [![Both printed pupils](Renders/One-pupils.png)](Renders/One-pupils.png) | [![Black pupil at left and the 3.5-inch kit lens at right](Renders/One-optic.png)](Renders/One-optic.png) |

The [optional camera](BUILD.md#optional-camera) uses an internal cradle and key behind the display-side eye. [See how the camera slides into place](Renders/One-eye.svg). Choose one [camera mount](BUILD.md#choose-the-cradle). **OV REF / 5647** follows the 3.5-inch kit reference. **OV ADJ / 5647** takes three shims for wider compact heads. Check the [camera and cable options](One/Camera.md) before ordering. Test the 4.3-inch module in the [eye sample](One/PrusaSlicer/Piggy-Eye.3mf) first.

## Optional red LED eye

[![Piggy with matching yellow bolts, red indicator, reference camera and pink cable tail](Renders/One-feature.png)](One/Bolt/#add-the-red-eye)

For the build shown here, choose the [two-colour LED back and matching display](One/Bolt/#add-the-red-eye). Print the [red diffuser](One/LED/PrusaSlicer/Piggy-RedEye.3mf) separately. The glow is illustrative.

The [open LED eye](One/LED/#open-pupil-and-lock) also accepts a diffused red LED. Its printed holder leaves the light path open. Choose the LED back before printing. The [parts list](BOM.md#optional-red-led-eye) uses Adafruit for the electronics.

| Raised grille bolt and black pupil opposite | Camera opposite |
|---|---|
| [![Single-colour back with raised lightning bolt, red diffuser and black pupil](Renders/One-led.png)](One/LED/#choose-the-back-before-printing) | [![Red insert opposite the reference camera lens](Renders/One-led-camera.png)](One/LED/) |

### Connecting both eyes on Daddy

Disconnect power before fitting the ribbons or the two-pin LED plug. These use separate connectors on the [4.3-inch P4 board](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-4.3#pinout-definition).

| Eye | Connection | Before closing |
|---|---|---|
| Display side · OV5647 | Camera flex → 15-way, 0.5 mm coupler → approximately 102 mm ribbon → J1 | [Match the contact faces and pin order](One/Camera.md#extension-for-the-kit-camera). The extension pair still needs a streaming test. |
| Grille side · red LED | J3 pin 39 (GPIO48) → 1 kΩ resistor → LED anode (+). LED cathode (−) → J3 pin 40 (GND). | [Check plug orientation](One/LED/#connect-to-the-board), keep GPIO48 free for the LED and leave slack to open the shell. |

Piglet uses a [different 24-way OV5640 connection](Piglet/#optional-camera) and has no LED holder.

## Assembly

[![Exploded assembly with the integral grille, internal 66 mm driver, two-wire lead to SPK, screws, brass inserts, cable, display shell, Waveshare board and enlarged camera and LED harness details](Renders/One-assembly.png)](Renders/One-assembly.png)

The top row shows the two-colour back with a black pupil. The enlarged rows show the [display-side camera](BUILD.md#optional-camera) and the [grille-side LED and J3 connection](One/LED/#connect-to-the-board). For the LED, substitute the back with the internal wire channel.

[![Inside the raised-bolt LED back on the left and the display half with four brass inserts on the right](Renders/One-inside.png)](BUILD.md#shell-inserts)

The display half has four short, sloping ribs for [M2.5 × 6 mm countersunk screws](BUILD.md#display-and-tail). The four brass inserts take the longer M4 screws that join the case.

Start with the [shell joint](One/PrusaSlicer/Piggy-Joint.3mf), [speaker seat](One/PrusaSlicer/Piggy-Seat.3mf) and [socket trial](One/USB.md). Print each shell on its centre seam. With both trays, allow **522 g and 29 h 46 min** for the standard pair or **539 g and 31 h 35 min** for the display and seven-part LED plate. These estimates exclude test pieces.

[![Daddy display plate and seven-part LED plate with the raised bolt, camera cradles, key and LED parts](Renders/One-led-beds.png)](Renders/One-led-beds.png)

The [display plate](One/PrusaSlicer/Piggy-Display.3mf) and [seven-part LED plate](One/LED/PrusaSlicer/Piggy-USB-Back-LED-Camera-Bolt.3mf) are shown in print orientation. The grille bolt stands 0.6 mm above the back and prints in the shell colour. The [standard back](One/PrusaSlicer/) has a flat grille and a black pupil.

**Prototype status** · The CAD and slicer checks are [documented here](One/#verification). The screen fitted a first print with this display seat. The extension, shell closure, screw grip, camera, stability, microphone pickup and audio still need physical tests. The screen graphics are illustrative.

Open **Compare.html** in the downloaded repository to browse the renders, wiring and assembly diagrams offline.

For an existing build, see the [archived sizes, removable grilles and instructions](https://github.com/BenGWeeks/lightning-piggy-model/tree/662f15c1f50efee2509fd2adffb12ded4be7b1c3). Keep those parts separate from this version.

The shape follows the original Robotechy Lightning Piggy by Isaac Weeks, Ben Weeks and family. The title adapts the pink lettering from [Lightning Piggy Mobile](https://github.com/LightningPiggy/lightning-piggy-mobile). See [CONTRIBUTE.md](CONTRIBUTE.md) to share a print, propose a change or report a fit problem.

Released under the [MIT licence](LICENSE).
