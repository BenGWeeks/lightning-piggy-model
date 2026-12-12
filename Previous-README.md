> Earlier design. For the shared shell see the [current build](BUILD.md).

<p align="center">
  <a href="https://www.lightningpiggy.com/"><img src="Renders/title.svg" width="740" alt="Lightning Piggy Model"></a>
</p>

<p align="center">
  <a href="https://www.lightningpiggy.com/">Lightning Piggy</a> ·
  <a href="SolidCraft/">SolidCraft files</a> ·
  <a href="SolidCraft/PrusaSlicer/">PrusaSlicer PLA</a> ·
  <a href="BOM.md">Bill of materials</a> ·
  <a href="Camera/">Camera eye</a> ·
  <a href="BUILD.md">Build guide</a> ·
  <a href="https://github.com/BenGWeeks/lightning-piggy-model/archive/refs/heads/main.zip">Download ZIP</a> ·
  <a href="CONTRIBUTE.md">Contribute</a> ·
  <a href="LICENSE">MIT</a>
</p>

A 3D-printable home for a [Lightning Piggy](https://www.lightningpiggy.com/) Bitcoin savings display. Two curved halves hold a recessed 4.3-inch touchscreen. The pink USB-C lead curls out of the rump to form the tail. Choose a small speaker in the snout or a larger one behind the removable lightning bolt grille.

[![Classic 66 in pink with the recessed screen and coiled USB-C tail](Renders/B-sunrise66.png)](Renders/B-sunrise66.png)

**Build the pictured Classic 66** · [PrusaSlicer PLA projects](SolidCraft/PrusaSlicer/) · [STLs](SolidCraft/Print/) · [SolidCraft](SolidCraft/Classic-66.sc) · [Three-body STEP](SolidCraft/Classic-66.step) · [Parts and assembly](Rear-66/)

Print the [USB trial](SolidCraft/PrusaSlicer/Classic-66-Trial.3mf) first. The two shells and grille slice on separate MK3S plates with supports off. The three finished parts take an estimated 520 g of PLA. The profiles use a 0.4 mm hardened nozzle, 0.20 mm layers and 10% infill.

[![Three print beds showing the two shells seam down and grille face down](Renders/B-plates66.png)](SolidCraft/PrusaSlicer/)

**Prototype status** — All three sizes have passed [digital clearance checks](Checks/Interference.txt) against the Waveshare board model. The [supplier speaker STEP](Checks/Speaker.txt) was checked separately. The USB elbow, fasteners and optional camera still need exact part checks. Physical fit, printing and powered operation remain untested. The balance on the screen is an illustrative mock-up. This repository contains enclosure files only.

## Three sizes with a nose speaker

Each size fits the standard [Waveshare ESP32-P4-WIFI6-Touch-LCD-4.3](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-4.3) without camera. Start with **B · Classic** for the proportions of the original Robotechy piggy bank. Dimensions are length × depth × height in millimetres, excluding the cable.

| A · Pocket | B · Classic | C · Plump |
| :---: | :---: | :---: |
| [![Small pink pig](Renders/A-hero.png)](Renders/A-hero.png) | [![Classic pink pig](Renders/B-hero.png)](Renders/B-hero.png) | [![Round purple pig](Renders/C-hero.png)](Renders/C-hero.png) |
| 207 × 128 × 144 | 217 × 138 × 154 | 227 × 146 × 163 |
| Smallest footprint | Closest to the original | Deepest screen recess |
| [STEP](P4/A-Pocket/Piggy.step) · [Front STL](P4/A-Pocket/Display.stl) · [Back STL](P4/A-Pocket/Back.stl) | [STEP](P4/B-Classic/Piggy.step) · [Front STL](P4/B-Classic/Display.stl) · [Back STL](P4/B-Classic/Back.stl) | [STEP](P4/C-Plump/Piggy.step) · [Front STL](P4/C-Plump/Display.stl) · [Back STL](P4/C-Plump/Back.stl) |

**Optional camera eye** · The [Classic camera prototype](Camera/) adds a removable holder and space for a 100 mm ribbon extension. Try the small eye sample first.

For a closer comparison, download the ZIP and open **Previous-Compare.html** in a browser. The interactive view includes the previous Classic, the revised side profile and the rear cable exit.

## Assembly with a nose speaker

[![Exploded Classic assembly showing two screws, back half, speaker, USB-C plug, display half and touchscreen](Renders/B-exploded.png)](Renders/B-exploded.png)

[![Rear exploded view showing the Waveshare PCB, four threaded standoffs, screw holes and driver access](Renders/B-mounts.png)](Renders/B-mounts.png)

The rear view uses [Waveshare’s 11 April 2026 STEP model](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3.zip). Colours and screen graphics are illustrative. The nose now holds the [Same Sky CMS-28588N-L152](Previous-BOM.md#fit-evidence). The exploded view uses the manufacturer’s 28 mm speaker geometry. Its wires point towards the feet.

1. **Check the fit first.** Try the [display mount gauge](Fit-tests/Display-mounts.stl), [cable and speaker samples](Fit-tests/) with your own hardware.
2. **Print the two halves.** Both STLs sit centre seam down. Keep the scale at 100% and inspect the bridges over the nose pocket and cable channels in your slicer.
3. **Secure the display.** Insert the module from the outside. With the shell open, drive four M2.5 × 6 mm screws through the integral mounts into the board’s rear standoffs. No screen adhesive is required.
4. **Close the pig.** Connect the slim right-angle USB-C lead to the upper USB-to-UART port. Close the halves around the lead and speaker with two 3 × 16 mm screws. See the [assembly guide](Previous-BUILD.md) for the sequence.

## Music on Classic

[![Classic 66 with the lightning bolt grille and curly tail](Renders/B-coral66.png)](Renders/B-coral66.png)

The [66 mm build](Rear-66/) uses the Waveshare board’s own amplifier and two onboard microphones. The music controls and balance are a screen mock-up. The shell has no dedicated microphone openings yet.

| [66 mm · onboard amplifier](Rear-66/) | [40 mm · separate amplifier](Rear-40/) |
| :---: | :---: |
| [![Classic with a large lightning bolt grille](Renders/B-grille66.png)](Rear-66/) | [![Classic with a smaller grille](Renders/B-grille.png)](Rear-40/) |
| Same Sky GF0668 · 8 Ω · 3 W | Adafruit 3968 · 4 Ω · 5 W |
| Four screws hold the grille and speaker together. | A MAX98357A board sits behind the display. |

Both options keep the Classic body size, screen and pink USB-C tail. Choose one speaker and leave the nose empty for these builds. The 66 mm version connects to the board’s SPK header and needs fewer electronic parts. The 40 mm driver has a lower published resonance. Music playback, volume and bass still need testing. [Compare the wiring](Renders/Audio.svg).

[![Exploded Classic with the Waveshare PCB, microphones, shell halves, USB-C cable, 66 mm driver, grille and screws](Renders/B-parts66.png)](Renders/B-parts66.png)

[Grille side](Renders/B-reverse66.png) · [Speaker mounting detail](Renders/B-speaker66.png) · [66 mm print files and assembly guide](Rear-66/)

## A tail that powers the pig

<p align="center">
  <a href="Renders/B-cable.png"><img alt="Pink cable exiting at the centre seam" src="Renders/B-cable.png" width="47%"></a>
  <a href="Renders/B-section.svg"><img alt="Section through the upper USB-C port and tail" src="Renders/B-section.svg" width="50%"></a>
</p>

The plug sits inside the body. A 20 mm bend guides the lead to the centre of the rump. A pre-coiled pink cable keeps the curl shown in the render. Both USB ports are internal, so fit a data-capable lead before closing the case if you plan to flash firmware over USB. The enclosure is designed for continuous USB power without a battery.

## Edit the design

**SolidCraft** · Start with [Classic-66.sc](SolidCraft/Classic-66.sc) for the rear speaker model. Its 33 user parameters control features including the glass seat, mount holes, cable exit and grille. The [native design guide](SolidCraft/) links all six models, the Classic 66 print files and the [checks](Checks/SolidCraft.md).

<p align="center">
  <a href="SolidCraft/Display.png"><img src="SolidCraft/Display.png" width="48%" alt="SolidCraft view of the display opening and mounts"></a>
  <a href="SolidCraft/Back.png"><img src="SolidCraft/Back.png" width="48%" alt="SolidCraft view of the rear speaker grille"></a>
</p>

**SolidWorks** · Import [Classic-66.step](SolidCraft/Classic-66.step) for the latest rear speaker model with all three parts aligned. Open the **Piggy.step** assembly for a standard nose build. The earlier [66 mm rear build](Rear-66/#fit-evidence-and-solidworks) pairs Rear.step with the Classic display half. Add **Hardware.step** at the same origin to see the simplified component layout. For a full board and speaker, [assemble the two supplier models locally](Previous-BUILD.md#supplier-models-in-solidworks). For dimensional changes, edit the [CadQuery source](Source/pig.py) and [regenerate the parts](Previous-BUILD.md#files-and-checks).

The shape follows the original Robotechy Lightning Piggy by Isaac Weeks, Ben Weeks and family. The title adapts the pink lettering from [Lightning Piggy Mobile](https://github.com/LightningPiggy/lightning-piggy-mobile). See [CONTRIBUTE.md](CONTRIBUTE.md) to share a print, propose a change or report a fit problem.

Released under the [MIT licence](LICENSE).
