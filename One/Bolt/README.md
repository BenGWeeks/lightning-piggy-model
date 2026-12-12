# Matching yellow lightning bolts

[![The same bolt on the curved forehead and speaker grille](../../Renders/One-both.png)](../../Renders/One-both.png)

Both marks use the [Lightning Piggy mascot](https://lightningpiggy.com/images/mascot-head.png) outline. The forehead bolt splits at the existing seam. The second bolt sits inside the vents and prints as part of the back. Both are flush. There is no loose badge, glue or separate grille.

## Choose one pair

| Tail | Screen side | Speaker side | Other parts |
|---|---|---|---|
| Fixed pink lead | [Display.3mf](Display.3mf) | [Back.3mf](Back.3mf) | [Split sleeve](../../BUILD.md#usb-c-strain-relief) |
| Detachable USB-C | [Display.3mf](Panel/Display.3mf) | [Back.3mf](Panel/Back.3mf) | [Socket trays and fit trial](../Panel/) |

Keep both halves from the same row. These files replace only the two shell projects. Use the original [small parts](../PrusaSlicer/) and [assembly guide](../../BUILD.md). Both versions use the same speaker seat and eye recesses. The separate [Pi Hut Mini camera experiment](../PiMini/) requires a different display pocket.

**MK3S or MK3S+ with MMU3** · Open each 3MF as a project. Print seam down at 100% with pink PLA in slot 1 and yellow PLA in slot 2. Leave slots 3–5 unused. Check the wipe tower, PLA settings and supports in preview. Keep the tower enabled between the two yellow regions. The test used 140 mm³ per switch. Tune it for the actual filaments, particularly pink into yellow.

**Other multi-colour printers** · Import both STL files for each half together as one object with two parts. Keep their shared origin. Follow the [support guidance](../PrusaSlicer/#support-comparison) for the display pockets and back engraving when using STL files. BackYellow includes two separate regions. Keep the grille bolt at its original height, supported by the pink shell below. Dropping it to the bed or auto-arranging the parts will break the alignment.

| Shell | Pink | Yellow | SolidWorks |
|---|---|---|---|
| Fixed display | [Body](DisplayPink.stl) | [Forehead](DisplayYellow.stl) | [STEP](Display.step) |
| Fixed back | [Body](BackPink.stl) | [Forehead and grille](BackYellow.stl) | [STEP](Back.step) |
| Detachable display | [Body](Panel/DisplayPink.stl) | [Forehead](Panel/DisplayYellow.stl) | [STEP](Panel/Display.step) |
| Detachable back | [Body](Panel/BackPink.stl) | [Forehead and grille](Panel/BackYellow.stl) | [STEP](Panel/Back.step) |

**Single colour** · Use the unbroken [fixed](../PrusaSlicer/) or [detachable](../Panel/) shells. The pink STLs above have pockets for the yellow material.

## Add the red eye

[![The two flush bolts and the red diffuser opposite the reference camera](../../Renders/One-feature.png)](../../Renders/One-feature.png)

Print **one display and one LED back** from the same row. The back includes the internal wire path and both yellow inlays. Replace the grille-side black pupil with a separate [translucent red diffuser](../LED/PrusaSlicer/Piggy-RedEye.3mf). No third MMU filament is needed. Fit the [camera](../../BUILD.md#optional-camera) or a [black pupil](../PrusaSlicer/Piggy-Pupil.3mf) on the display side.

| Tail | Display | LED back | SolidWorks back | Matched back STLs |
|---|---|---|---|---|
| Fixed | [Display.3mf](Display.3mf) | [BackLED.3mf](BackLED.3mf) | [STEP](BackLED.step) | [Pink](BackLEDPink.stl) + [yellow](BackYellow.stl) |
| Detachable | [Display.3mf](Panel/Display.3mf) | [BackLED.3mf](Panel/BackLED.3mf) | [STEP](Panel/BackLED.step) | [Pink](Panel/BackLEDPink.stl) + [yellow](Panel/BackYellow.stl) |

Start with the [LED trial](../LED/PrusaSlicer/Piggy-Trial.3mf) and [J3 wiring guide](../LED/#connect-to-the-board). Test the camera and cable choices separately before printing full shells. The original yellow STLs fit both pink backs for the corresponding tail. Keep their shared origin. Follow the [support guidance](../PrusaSlicer/#support-comparison) for the display pockets and back engraving when using STL files.

## Print checks

PrusaSlicer 2.9.4 estimates include support material and purging on an MK3S+ MMU3 with a 0.4 mm nozzle, 0.20 mm layers, three walls and 10% grid infill.

| Tail and half | Pink | Yellow | Tool changes | Normal mode |
|---|---:|---:|---:|---:|
| Fixed display | 239.99 g | 9.16 g | 74 | 15 h 07 min |
| Fixed back | 294.05 g | 12.68 g | 81 | 18 h 41 min |
| Detachable display | 240.03 g | 9.25 g | 74 | 15 h 09 min |
| Detachable back | 295.85 g | 12.88 g | 81 | 18 h 57 min |
| Fixed LED back | 299.15 g | 12.89 g | 81 | 19 h 22 min |
| Detachable LED back | 300.86 g | 13.17 g | 81 | 19 h 38 min |

With the LED pocket, the two shells use **561.2 g and 34 h 29 min** for a fixed tail or **563.3 g and 34 h 47 min** for a detachable tail. Add about 1.06 g and 11 minutes for the diffuser. Both LED backs passed the STEP insertion and sampled wire checks. Both sliced with a 1.99 mm minimum skirt-to-tower path clearance. No physical prints have been checked.

Without the LED pocket, allow about **555.9 g and 33 h 48 min** for the fixed shells or **558.0 g and 34 h 06 min** for the detachable shells, before small parts. Each display wipe tower uses about 14.6 g of the total. Estimates are rounded independently.

The forehead uses yellow from the first layer to 14.8 mm. The grille uses the final seven 0.20 mm layers of the back. Check the preview by tool, including the top of the grille. After printing, clear the vents and dry-fit the seam. Print quality, colour bleed, speaker performance and fit still need physical checks.

## Geometry

The [shared outline](../../Source/flash.py) spans 29.8 × 36.2 mm on its sketch plane. It has slightly blunt tips for printing. The forehead follows the curved skin to a depth of 1.4 mm along the projection. The grille colour starts at 62.6 mm from the seam, leaving 3.1 mm of continuous pink plastic beneath it. The 22 open slots are 2.9 mm wide on a 4.3 mm pitch, with 1.4 mm between rows. The closest slot clears the bolt by 0.65 mm.

[STEP checks](../../Source/check_bolts.py) measure 1,277 mm² of open vent area on both versions, compared with 1,313 mm² on the single-colour shell. This retains 97.3% of the opening area. Loudness and tone have not been measured.

## Rebuild

Use the [CAD environment](../README.md#rebuild) from the repository root. The SolidCraft option changes the slot layout before the [colour split](../../Source/forehead.py). The display STEP has two solids. The back STEP has three. Assign pink to the largest solid and yellow to the remaining solids. Both STEP files use the assembly origin.

    work=$(mktemp -d)
    python Source/solidcraft_build.py --bolt-grille > "$work/fixed.json"
    solidcraft-cli run "$work/fixed.json" --out "$work/fixed.step"
    python Source/forehead.py "$work/fixed.step"
    python Source/solidcraft_build.py --panel --bolt-grille > "$work/panel.json"
    solidcraft-cli run "$work/panel.json" --out "$work/panel.step"
    python Source/forehead.py --panel "$work/panel.step"
    python Source/check_bolts.py
    python Source/led_parts.py --bolt
    python Source/led_parts.py --bolt --panel
    python Source/check_led.py --bolt

Use the [Blender environment and local assets](../README.md#hardware-and-renders) for these renders.

    python Source/studio.py plain 1600 6
    python Source/studio.py bolt 1600 6
    python Source/studio.py grille 1770 7
    python Source/studio.py both 1770 7
    python Source/studio.py feature 1840 10
    PIGGY_THUMBNAILS="$PWD/.vendor/Bolt" python Source/studio.py feature 256 4
    PIGGY_PANEL=1 PIGGY_THUMBNAILS="$PWD/.vendor/Bolt/Panel" python Source/studio.py feature 256 4
    PIGGY_THUMBNAILS="$PWD/.vendor/Bolt" python Source/studio.py bolt 256 4
    PIGGY_PANEL=1 PIGGY_THUMBNAILS="$PWD/.vendor/Bolt/Panel" python Source/studio.py bolt 256 4

Return to the CAD environment to write the aligned print STLs and 3MF projects. Supply the path to the installed PrusaResearch.ini file.

    python Source/bolt_project.py /path/to/PrusaResearch.ini
    python Source/bolt_project.py --panel /path/to/PrusaResearch.ini
    python Source/bolt_project.py --led /path/to/PrusaResearch.ini
    python Source/bolt_project.py --led --panel /path/to/PrusaResearch.ini

With the [local assembly and board meshes](../#hardware-and-renders), run `python Source/check_led.py --bolt --route` to include the wire path. Slice the two BackLED projects and check the forehead layers, top seven grille layers, engraving blockers and wipe tower clearance.
