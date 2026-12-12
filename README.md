<p align="center">
  <a href="https://www.lightningpiggy.com/"><img src="Renders/title.svg" width="740" alt="Lightning Piggy Model"></a>
</p>

<p align="center">
  <a href="https://www.lightningpiggy.com/">Lightning Piggy</a> ·
  <a href="BOM.md">Bill of materials</a> ·
  <a href="BUILD.md">Build guide</a> ·
  <a href="https://github.com/BenGWeeks/lightning-piggy-model/archive/refs/heads/main.zip">Download ZIP</a> ·
  <a href="CONTRIBUTE.md">Contribute</a> ·
  <a href="LICENSE">MIT</a>
</p>

A 3D-printable home for a [Lightning Piggy](https://www.lightningpiggy.com/) Bitcoin savings display. Two printed halves hold a 4.3-inch touchscreen and a speaker that plays through the nostrils. The pink USB-C power lead curls out of the rump to form the tail.

[![Classic in coral pink with a recessed side screen, rounded feet and a curly USB-C tail](Renders/B-hero.png)](Renders/B-hero.png)

**Prototype status** — All three sizes have passed [digital clearance checks](Checks/Interference.txt) against the Waveshare board model. Physical fit, printing and powered operation still need testing. The balance on the screen is an illustrative mock-up. This repository contains enclosure files only.

## Choose your pig

Each size fits the standard [Waveshare ESP32-P4-WIFI6-Touch-LCD-4.3](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-4.3) without camera. Start with **B · Classic** for the proportions of the original Robotechy piggy bank. Dimensions are length × depth × height in millimetres, excluding the cable.

| A · Pocket | B · Classic | C · Plump |
| :---: | :---: | :---: |
| [![Small pink pig](Renders/A-hero.png)](Renders/A-hero.png) | [![Classic pink pig](Renders/B-hero.png)](Renders/B-hero.png) | [![Round purple pig](Renders/C-hero.png)](Renders/C-hero.png) |
| 207 × 128 × 144 | 217 × 138 × 154 | 227 × 146 × 163 |
| Smallest footprint | Closest to the original | Deepest screen recess |
| [STEP](P4/A-Pocket/Piggy.step) · [Front STL](P4/A-Pocket/Display.stl) · [Back STL](P4/A-Pocket/Back.stl) | [STEP](P4/B-Classic/Piggy.step) · [Front STL](P4/B-Classic/Display.stl) · [Back STL](P4/B-Classic/Back.stl) | [STEP](P4/C-Plump/Piggy.step) · [Front STL](P4/C-Plump/Display.stl) · [Back STL](P4/C-Plump/Back.stl) |

For a closer comparison, download the ZIP and open **Compare.html** in a browser. The interactive view includes the previous Classic, the revised side profile and the rear cable exit.

## How it fits together

[![Exploded Classic assembly showing two screws, back half, speaker, USB-C plug, display half and touchscreen](Renders/B-exploded.png)](Renders/B-exploded.png)

1. **Check the fit first.** Print the [small test pieces](Fit-tests/) for your size and try the actual cable and speaker. The Classic uses a slim 90° USB-C lead, a 36 × 10 mm round speaker, two 3 × 16 mm screws and thin display tape.
2. **Print the two halves.** Both STLs are oriented with their centre seam down. Keep the scale at 100% and inspect the bridges over the nose pocket and cable channels in your slicer.
3. **Fit the electronics.** Route the speaker wire, seat the screen and connect the cable to the upper USB-to-UART port. Close the two halves around the lead and speaker. Follow the [assembly guide](BUILD.md) for dimensions, connector orientation and print settings.

## A tail that powers the pig

<p align="center">
  <a href="Renders/B-cable.png"><img alt="Pink cable exiting at the centre seam" src="Renders/B-cable.png" width="47%"></a>
  <a href="Renders/B-section.svg"><img alt="Section through the upper USB-C port and tail" src="Renders/B-section.svg" width="50%"></a>
</p>

The plug sits inside the body. A 20 mm bend guides the lead to the centre of the rump. A pre-coiled pink cable keeps the curl shown in the render. Both USB ports are internal, so fit a data-capable lead before closing the case if you plan to flash firmware over USB. The enclosure is designed for continuous USB power without a battery.

## Edit the design

Open the **Piggy.step** assembly in SolidWorks. Add **Hardware.step** at the same origin to see the simplified component layout. For dimensional changes, edit the [CadQuery source](Source/pig.py) and [regenerate the parts](BUILD.md#files-and-checks).

The shape follows the original Robotechy Lightning Piggy by Isaac Weeks, Ben Weeks and family. The title adapts the pink lettering from [Lightning Piggy Mobile](https://github.com/LightningPiggy/lightning-piggy-mobile). See [CONTRIBUTE.md](CONTRIBUTE.md) to share a print, propose a change or report a fit problem.

Released under the [MIT licence](LICENSE).
