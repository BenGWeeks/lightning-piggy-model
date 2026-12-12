> Earlier design. Use [the shared shell](../One/) for the integral grille and camera-ready eye.

# Classic with a 40 mm rear speaker

[![The optional lightning bolt grille sits opposite the screen and the pink cable still exits the rump](../Renders/B-grille.png)](../Renders/B-grille.png)

**Mechanical prototype for a mono music player.** The removable grille sits on the broad flank opposite the screen. It leaves the USB-C tail in its original position. Use one speaker. Leave the nose empty for this version.

[Classic display half](../P4/B-Classic/Display.stl) · [Replacement back](Back.stl) · [Grille](Grille.stl) · [Test print](Well-test.stl) · [Back and grille STEP](Rear.step) · [CAD checks](../Checks/Rear-40.txt)

## How the audio connects

[![Standard speaker on SPK or optional external I²S amplifier and 40 mm speaker](../Renders/Audio.svg)](../Renders/Audio.svg)

The [Waveshare board](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-4.3) has an NS4150B amplifier at U15. The [schematic](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3-schematic.pdf) shows its outputs driving H4. The standard 8 Ω nose build uses this connection.

For the 4 Ω driver, this prototype uses a separate [MAX98357A breakout](https://learn.adafruit.com/adafruit-max98357-i2s-class-d-mono-amp/pinouts). Leave SPK empty. Never feed the amplified SPK signal to the digital input. The proposed connections are shown below.

| From | To |
|---|---|
| Pink USB-C lead | USB TO UART (H1), inside the tail |
| Available switched 5 V and GND, after checking the supply budget | Amplifier VIN and GND |
| ESP32-P4 I²S bit clock, word select and data out | Amplifier BCLK, LRC and DIN respectively |
| Amplifier speaker terminals + and − | Speaker + and −, both isolated from ground |

The same external cable can be retained in the mechanical design. The amplifier adds a load. Confirm the board power path and available current with the display, radio and audio running before relying on one supply. GPIO selection, I²S output, mono mixing and music playback require firmware work. This folder contains no firmware or tested pin allocation.

## What might sound different?

The [40 mm driver drawing](https://cdn-shop.adafruit.com/product-files/3968/H-23071740-02.pdf#page=2) gives 150 Hz free-air resonance and 78 ±3 dB at 1 W and 1 m. The [28 mm nose driver](https://www.sameskydevices.com/product/resource/cms-28588n-l152.pdf) gives 550 Hz and 99 ±3 dB at 1 W and 10 cm. Scaling the latter to 1 m in free space gives roughly 79 dB. The test bands differ. The larger driver could sound fuller, but neither the 5 W rating nor this estimate establishes a loudness advantage.

Compare both with the same mono music clip, matched input level, listening distance and orientation. Listen from the screen side as well as the grille side. The cavity, seal, wall behind the pig and maximum clean amplifier output all affect the result.

## Parts and assembly

Use the [standard BOM](../Previous-BOM.md) with the following changes. Omit the nose speaker, GH harness and nose pads.

| Qty | Part | Fit |
|---:|---|---|
| 1 | [Adafruit 3968](https://www.adafruit.com/product/3968) · [DigiKey UK](https://www.digikey.co.uk/en/products/detail/adafruit-industries-llc/3968/9745251) | 40 mm, 4 Ω, 5 W. Measure the rim, magnet and solder tabs. |
| 1 | [Adafruit 3006 MAX98357A](https://www.adafruit.com/product/3006) · [The Pi Hut](https://thepihut.com/products/adafruit-i2s-3w-class-d-amplifier-breakout-max98357a) | Two mounting holes at 12.7 mm centres. The STEP omits the terminal block and header. Check those on your board. |
| 2 each | M2 × 10 mm thread-forming screws and 3 mm insulating spacers | Amp mounts. Trial Ø1.7 mm pilots. Confirm engagement and clearance before tightening. |
| 2 extra | 3 × 16 mm thread-forming screws | Grille mounts. Heads up to Ø6.2 × 2.6 mm. Keep the original two shell screws. |
| 1 set | Compliant rim gasket, magnet pad and edge shims | Allow 0.6 mm compressed gasket thickness on the rigid rim. Keep the cone and vents clear. |
| 1 set | Insulated hookup wire | Five wires to the amplifier plus a flexible pair to the speaker. Leave service slack. |

1. Print the [well sample](Well-test.stl) and [grille](Grille.stl) at 100%. The grille prints face down. The full back prints seam down. Inspect the screw recess bridges in the slicer. The sample checks the speaker and grille only.
2. The [2022 supplier STEP](https://github.com/adafruit/Adafruit_CAD_Parts/tree/main/3968%20Speaker%2040mm) is 25 mm deep. The [later drawing, page 4](https://cdn-shop.adafruit.com/product-files/3968/H-23071740-02.pdf#page=4) gives 21 ±0.5 mm. Both were checked. Subtract the measured driver depth from 27 mm to estimate the compressed pad thickness behind the magnet. For example, a 21 mm driver leaves 6 mm. Do not cover a magnet vent.
3. Mount the amp inside the back on its spacers, components towards the screen. Feed the pair through the 7 mm passage. With power disconnected, connect the driver and insulate the terminals. Confirm nothing presses against the display PCB, microphone openings or wiring.
4. Seat the driver from the outside, cone towards the grille. Centre it with soft shims. Check the gasket bears on the rim, then tighten the two grille screws lightly. Leave the cone free to move. The nine rows of slots have about 418 mm² of open area.
5. Test audio and USB stability before closing the pig. Fit the display and tail as described in the [build guide](../Previous-BUILD.md).

## Rebuild

Download the [speaker STEP](https://github.com/adafruit/Adafruit_CAD_Parts/tree/main/3968%20Speaker%2040mm) and [amplifier STEP](https://github.com/adafruit/Adafruit_CAD_Parts/tree/main/3006%20MAX98357) locally. From the project root, run the CAD command below and use the [studio environment](../Previous-BUILD.md#studio-renders) for the second command.

    python Source/grille.py /path/to/3968.step /path/to/3006.step
    python Source/studio.py B grille 1500 9

In SolidWorks, align Rear.step with the Classic Display.step at the shared origin. Rotate the vendor models +90° around X. Then translate the speaker by (0, 62, 0) and the amplifier by (−8.89, −3, −10) mm. The [check log](../Checks/Rear-40.txt) covers rigid geometry. The wiring, fastener threads, foam compression, powered operation and acoustics need physical tests.
