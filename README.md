<p align="center">
  <a href="https://www.lightningpiggy.com/"><img src="Renders/title.svg" width="740" alt="Lightning Piggy Model"></a>
</p>

<p align="center">
  <a href="https://www.lightningpiggy.com/">Lightning Piggy</a> ·
  <a href="One/">SolidCraft files</a> ·
  <a href="One/PrusaSlicer/">PrusaSlicer PLA</a> ·
  <a href="BOM.md">Bill of materials</a> ·
  <a href="BOM.md#where-to-buy-in-the-uk">UK suppliers</a> ·
  <a href="BUILD.md#optional-camera">Camera eye</a> ·
  <a href="BUILD.md">Build guide</a> ·
  <a href="https://github.com/BenGWeeks/lightning-piggy-model/archive/refs/heads/main.zip">Download ZIP</a> ·
  <a href="CONTRIBUTE.md">Contribute</a> ·
  <a href="LICENSE">MIT</a>
</p>

One compact, USB-powered enclosure for the Waveshare ESP32-P4-WIFI6-Touch-LCD-4.3. The two halves share a smooth crown, curved feet and a recessed glass seat. The pink power lead curls into the tail. The case measures **207 × 126 × 144 mm** to the nearest millimetre, excluding the cable.

[![Lightning Piggy with a flush yellow forehead bolt and pink USB-C tail](Renders/One-bolt.png)](One/Bolt/)

Print [matching yellow bolts](One/Bolt/) on the forehead and speaker grille with a multi-colour printer. Both are flush with the shell. Choose the fixed lead or detachable USB-C tail. For a single-colour printer use the original [all-pink shells](One/PrusaSlicer/) shown in the [side view](Renders/One-front.png).

**Download** · [SolidCraft](One/Piggy.sc) · [SolidWorks STEP](One/Piggy.step) · [PrusaSlicer PLA projects](One/PrusaSlicer/) · [STLs](One/Print/) · [Assembly instructions](BUILD.md)

## How much bigger is it?

| Assembled shell | Original Robotechy | Waveshare 4.3-inch | Change |
|---|---:|---:|---:|
| Length, snout to rump | 145.0 mm | 207.0 mm | +43% |
| Width, display to grille | 101.0 mm | 125.8 mm | +25% |
| Height, soles to ear tips | 100.0 mm | 143.7 mm | +44% |

Allow **78% more desk space** for the rectangle around the shell, plus room for the USB tail. These measurements use both halves of each model in assembly coordinates, excluding the cable and the original flag. The [CAD notes](One/#verification) explain how to check the dimensions.

## One back, two speaker sizes

[![Matching yellow bolt inside the speaker slots](Renders/One-grille.png)](One/Bolt/)

The grille is part of the back. All speakers load from the open centre seam. Four recessed M4 × 50 mm screws around the grille fasten the back to brass inserts in the display half. [See the joint in section](BUILD.md#shell-inserts).

[![Inside views of the 66 mm driver screwed directly into the shell and the 40 mm driver in its adapter](Renders/One-speakers.png)](BUILD.md#speaker-installation)

| Choose one driver | How it fits | Additional printed parts |
|---|---|---|
| **Same Sky GF0668 · 66 mm** | Four mounting ears attach to the internal shoulder. Uses the board amplifier. | None |
| **Sourcing Map · 66 mm** | [Amazon UK alternative](BOM.md#66-mm-direct-mount) on the same four screws. Test the [seat](One/PrusaSlicer/Piggy-Seat.3mf) first. | None |
| **Adafruit 3968 · 40 mm** | An adapter uses the same four pilots. A padded strap holds the magnet. Requires its own amplifier. | [Adapter and strap](One/PrusaSlicer/) |

The back is marked **GF0668 SM66** for direct mounting. The **3968** adapter and strap fit that same back. The [exploded view](Renders/One-assembly.png) shows the 66 mm speaker wired to SPK / H4. The 40 mm speaker uses the separate amplifier and leaves SPK empty.

The pink USB-C tail has a [split silicone sleeve](BUILD.md#usb-c-strain-relief) inside the case. The two halves clamp it behind a narrow outlet. Test the grip with the actual cable before fitting the electronics.

Prefer a lead you can unplug at the pig? The [rear USB-C prototype](One/Panel/) captures a Pimoroni extension in two replaceable printed trays. Print the small fit samples first. The socket dimensions are estimates.

[![Removable pink USB-C cable connected to the recessed tail socket](Renders/One-connected.png)](One/Panel/)

## Black eye inserts

Print the same [black pupil](One/PrusaSlicer/Piggy-Pupil.3mf) **twice without a camera** or **once for the grille side with a camera**. It fits the existing eye recesses on both tail versions. [See how to secure it](BUILD.md#black-eye-inserts).

| Two inserts | One insert and a reference camera |
|---|---|
| [![Both printed pupils](Renders/One-pupils.png)](Renders/One-pupils.png) | [![Black pupil at left and the 3.5-inch kit lens at right](Renders/One-optic.png)](Renders/One-optic.png) |

The [optional camera](BUILD.md#optional-camera) uses an internal cradle and key behind the display-side eye. [See how the camera slides into place](Renders/One-eye.svg). Choose one [camera mount](BUILD.md#choose-the-cradle). **OV REF / 5647** follows the 3.5-inch kit reference. **OV ADJ / 5647** takes three shims for wider compact heads. Check the [camera and cable options](One/Camera.md) before ordering. Test the 4.3-inch module in the [eye sample](One/PrusaSlicer/Piggy-Eye.3mf) first.

## Optional red LED eye

[![Piggy with matching yellow bolts, red indicator, reference camera and pink cable tail](Renders/One-feature.png)](One/Bolt/#add-the-red-eye)

For the build shown here, choose the [two-colour LED back and matching display](One/Bolt/#add-the-red-eye). Print the [red diffuser](One/LED/PrusaSlicer/Piggy-RedEye.3mf) separately. The glow is illustrative.

Use a [diffused red LED and printed lens](One/LED/) in the grille-side eye. The opposite eye takes a black pupil or the camera. Choose the LED back **before printing** and keep the matching display half. The [parts list](BOM.md#optional-red-led-eye) uses Adafruit for the electronics.

| Black pupil opposite | Camera opposite |
|---|---|
| [![Red indicator and black pupil](Renders/One-led.png)](One/LED/) | [![Red insert opposite the reference camera lens](Renders/One-led-camera.png)](One/LED/) |

## Assembly

[![Exploded assembly with the integral grille, internal 66 mm driver, two-wire lead to SPK, screws, brass inserts, cable, display shell, Waveshare board and enlarged camera and LED harness details](Renders/One-assembly.png)](Renders/One-assembly.png)

The top row shows the two-colour back with a black pupil. The enlarged rows show the [display-side camera](BUILD.md#optional-camera) and the [grille-side LED and J3 connection](One/LED/#connect-to-the-board). For the LED, substitute the back with the internal wire channel.

[![Grille-side screw passages on the left and the display half with four brass inserts on the right](Renders/One-inside.png)](BUILD.md#shell-inserts)

The display half has four short, sloping ribs for [M2.5 × 6 mm countersunk screws](BUILD.md#display-and-tail). The four brass inserts take the longer M4 screws that join the case.

Start with the [shell joint test](One/PrusaSlicer/Piggy-Joint.3mf), [speaker seat](One/PrusaSlicer/Piggy-Seat.3mf) and [USB trial](One/PrusaSlicer/Piggy-Trial.3mf). The main parts print flat on their seams. PrusaSlicer estimates about **514 g of PLA and 28 h 43 min** for both single-colour shells, including support material. The fixed-tail [MMU3 option](One/Bolt/) takes about 556 g and 33 h 48 min including purging.

[![Two MK3S print plates with flat centre seams down](Renders/One-beds.png)](One/PrusaSlicer/)

**Prototype status** · The CAD and slicer checks are [documented here](One/#verification). The printed fit, screw grip, cable, camera, stability, microphone pickup and audio still need physical tests. The screen graphics are illustrative.

Open **Compare.html** in the downloaded repository to browse the renders, wiring and assembly diagrams offline.

For an existing build, see the [archived sizes, removable grilles and instructions](https://github.com/BenGWeeks/lightning-piggy-model/tree/662f15c1f50efee2509fd2adffb12ded4be7b1c3). Keep those parts separate from this version.

The shape follows the original Robotechy Lightning Piggy by Isaac Weeks, Ben Weeks and family. The title adapts the pink lettering from [Lightning Piggy Mobile](https://github.com/LightningPiggy/lightning-piggy-mobile). See [CONTRIBUTE.md](CONTRIBUTE.md) to share a print, propose a change or report a fit problem.

Released under the [MIT licence](LICENSE).
