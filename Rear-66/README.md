> Earlier design. Use [the shared shell](../One/) for the integral grille and camera-ready eye.

# Classic with a 66 mm rear speaker

[![Classic with illustrated playback controls and a pink USB-C tail](../Renders/B-sunrise66.png)](../Renders/B-sunrise66.png)

[![The 88 mm bolt grille opposite the touchscreen and pink USB-C tail](../Renders/B-coral66.png)](../Renders/B-coral66.png)

The **Same Sky GF0668** fits inside the existing Classic outline in CAD. Four screws pass through the removable grille and the speaker’s mounting ears into the printed back. The current SolidCraft version has shallow nostrils, no nose speaker cavity and a paired 45° cable exit. Use both halves from the same version.

[PrusaSlicer PLA projects](../SolidCraft/PrusaSlicer/) · [Editable SolidCraft model](../SolidCraft/Classic-66.sc) · [Native print set](../SolidCraft/Print/) · [Complete STEP](../SolidCraft/Classic-66.step)

**Earlier CadQuery set** · [Classic display half](../P4/B-Classic/Display.stl) · [Replacement back](Back.stl) · [Grille](Grille.stl) · [Test print](Well-test.stl) · [SolidWorks STEP](Rear.step) · [CAD checks](../Checks/Rear-66.txt)

[![Exploded view of the full Classic including both board microphones](../Renders/B-parts66.png)](../Renders/B-parts66.png)

The board faces the viewer so both microphones are visible. The acoustic path through the shell still needs testing. The screen interface is illustrative. The USB-C lead is shortened in the exploded view.

[![Exploded view of the grille, four screws, Same Sky speaker and mounting shoulder](../Renders/B-speaker66.png)](../Renders/B-speaker66.png)

These views use the Waveshare and Same Sky CAD models. Screws and USB hardware are simplified. Speaker wiring and compliant pads are omitted for clarity. **This prototype has yet to be printed or played.**

## Parts for one pig

Use the [standard BOM](../Previous-BOM.md) with these substitutions. Skip the 28 mm speaker and nose pads. No separate amplifier, battery or second USB lead is needed for this design.

| Qty | Part | What to check |
|---:|---|---|
| 1 | [Same Sky GF0668](https://www.sameskydevices.com/product/resource/gf0668.pdf) · [DigiKey UK GF0668-ND](https://www.digikey.co.uk/en/products/detail/same-sky-formerly-cui-devices/GF0668/304440) | 8 Ω, 3 W rated, 66 mm frame with solder eyelets. Check the mounting ears against the sample. |
| 1 | Two-wire locking GH 1.25 mm harness | Allow about 220 mm as a starting length. Check the latch, polarity and slack on your hardware. Insulate each solder joint. |
| 4 extra | 3 × 16 mm thread-forming screws for plastic | Head up to Ø6.2 × 2.6 mm. Keep both original shell screws. |
| 4 | Soft washers around the screws | Aim for Ø7–7.5 mm outside, Ø3.6 mm inside and 1 mm compressed thickness on the STEP geometry. Measure before fitting. |
| 1 | Soft foam ring | Fit the rigid rim only. The lip is Ø60.4 mm inside and Ø64.8 mm outside. Aim for about 2 mm compressed thickness. Keep the moving surround free. |

## Print and assemble

1. Start with the [two-piece USB trial](../SolidCraft/PrusaSlicer/). Print [Well-test.stl](Well-test.stl) and the [current grille](../SolidCraft/Print/Grille.stl) at 100% first. The sample reproduces the mounting shoulder, pilots, solder relief and top of the wiring hole. The grille prints outer face down. Check the small screw recess bridges in your slicer. Print the full back seam down once the sample fits.
2. Dry-fit the speaker from outside, cone out, with the terminals towards the tail. Its ears should lie flat. Try all four screws through the grille, washers and ears. Check the foam compresses gently and the grille seats without bowing the frame. Remove the driver for soldering.
3. With USB disconnected, feed the bare ends of the harness from the centre seam through the Ø7 mm hole into the well. Solder to the marked eyelets. [Waveshare H4](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3-schematic.pdf) pin 1 goes to + and pin 2 to −. Keep both wires isolated from ground. Leave service slack and secure the wire clear of the cone.
4. Seat the speaker, pads and grille. Tighten evenly in a diagonal pattern. The 15 rows of slots provide about 1,277 mm² of open area. Connect the harness to SPK, fit the [display and tail](../Previous-BUILD.md) and check for trapped wires before closing the halves.
5. Start playback at low volume. Check for buzz, clipping and resets with the screen and radio running. Compare the same mono clip from the screen side at the same listening distance before choosing a driver.

[![Waveshare onboard amplifier and alternative external amplifier connections](../Renders/Audio.svg)](../Renders/Audio.svg)

## Will it sound better?

The [Waveshare board](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-4.3) recommends an 8 Ω, 2 W speaker. The GF0668 matches that impedance. Its 3 W rating describes the speaker’s power handling. The onboard NS4150B determines the available clean output.

The [GF0668](https://www.sameskydevices.com/product/resource/gf0668.pdf) has a typical resonance of 300 Hz, below the [57 mm GF0573](https://www.sameskydevices.com/product/resource/gf0573.pdf) at 450 Hz. Their sensitivities are close at 91 and 92 dB respectively at 1 W and 0.5 m, measured over different bands. The [40 mm Adafruit](../Rear-40/) has a lower 150 Hz resonance and needs a separate amplifier in this build. The 66 mm version is a good candidate for a simple music build. Bass and loudness in the printed body remain open questions.

## Fit evidence and SolidWorks

The [manufacturer STEP](https://www.sameskydevices.com/product/resource/3dmodel/gf0668) spans 68.3 mm across the terminals, 66 mm vertically and 29 mm in depth. The [drawing on page 2](https://www.sameskydevices.com/product/resource/gf0668.pdf#page=2) gives 29.5 ±1 mm depth and a 52 mm square hole pattern. The STEP holes are about 52.33 mm apart. The printed pilots use 52.2 mm centres. Verify the actual hole pattern and ear thickness on the sample before tightening.

The [checks](../Checks/Rear-66.txt) cover the actual STEP, extra basket and terminal space, a straight insertion path, screw clearances, the wire passage and both original shell screw access holes. They exclude wire bends, physical thread engagement, diaphragm travel, print shrinkage and foam compression.

For the current version, use the [three-body STEP](../SolidCraft/Classic-66.step). For the earlier version, import [Rear.step](Rear.step) and [Display.step](../P4/B-Classic/Display.step) at their common origin. To add the speaker yourself, rotate the vendor STEP 180° around X, then translate by (0, 60.5, 0) mm. The supplier model stays local under [Same Sky’s terms](https://www.sameskydevices.com/cad-model-terms).

To regenerate, download STEP AP214 from the manufacturer. Use the [CAD and studio environments](../Previous-BUILD.md#studio-renders) and run the following from the repository root. The first command also writes the local SolidWorks reference assembly to `.vendor/Rear-66-reference.step`.

    python Source/grille.py /path/to/Same_Sky_GF0668.step
    python Source/studio.py B grille66 1500 9
    python Source/studio.py B speaker66 1600 10
    python Source/studio.py B night66 2200 14
    python Source/studio.py B reverse66 1920 10
    python Source/studio.py B assembly66 2800 10
